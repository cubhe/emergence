#!/usr/bin/env python
"""Activation correlation of each neuron with itself across checkpoints of one training run.

For checkpoints c = 1..C of the same run (same neuron indexing), compute on the probe set,
per neuron i, the Pearson correlation between a_i at checkpoint c and a_i at checkpoint c'.
This measures whether a neuron keeps its tuning over training, independent of any
cross-seed matching.

Output .npz: labels (C,), mean/std/frac_pos (C, N), pair_index (P, 2), corr (P, N) float32,
n_tokens. Global neuron index = layer * d_ff + channel.
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.neuron_stats import NeuronMoments  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rosetta_match import capture, load_model, probe_batches  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkpoints", type=Path, nargs="+", required=True)
    ap.add_argument("--labels", nargs="+", required=True)
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=4)
    args = ap.parse_args()
    if len(args.labels) != len(args.checkpoints):
        raise SystemExit("--labels must match --checkpoints")
    if args.out.exists():
        raise SystemExit(f"refusing to overwrite {args.out}")
    dev = torch.device("cuda")
    t0 = time.time()

    probe = dict(np.load(args.probe))
    models = [load_model(p, dev) for p in args.checkpoints]
    n = models[0].config.num_hidden_layers * models[0].config.intermediate_size
    moms = [NeuronMoments(n, dev) for _ in models]
    pair_index = list(itertools.combinations(range(len(models)), 2))
    cross = torch.zeros(len(pair_index), n, dtype=torch.float64, device=dev)

    for ids, mask in probe_batches(probe, args.num_tokens, args.batch_size, dev):
        xs = [capture(m, ids, mask).gather(mask) for m in models]
        for mom, x in zip(moms, xs):
            mom.update(x)  # sets each shift on the first batch
        ds = [x.sub_(mom.shift) for x, mom in zip(xs, moms)]
        for k, (c, c2) in enumerate(pair_index):
            cross[k] += (ds[c] * ds[c2]).sum(0).double()
        del xs, ds

    n_tok = moms[0].n
    stats = [m.finalize() for m in moms]
    d_means = [m.s1 / n_tok for m in moms]
    corr = torch.empty(len(pair_index), n, dtype=torch.float32)
    for k, (c, c2) in enumerate(pair_index):
        cov = cross[k] / n_tok - d_means[c] * d_means[c2]
        r = cov * stats[c]["inv_std"] * stats[c2]["inv_std"]
        corr[k] = r.float().cpu()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    np.savez(args.out, labels=np.array(args.labels), n_tokens=n_tok,
             mean=np.stack([s["mean"].cpu().numpy() for s in stats]),
             std=np.stack([s["std"].cpu().numpy() for s in stats]),
             frac_pos=np.stack([s["frac_pos"].cpu().numpy() for s in stats]),
             pair_index=np.array(pair_index), corr=corr.numpy())
    med = {f"{args.labels[c]}~{args.labels[c2]}": float(corr[k].median()) for k, (c, c2) in enumerate(pair_index)}
    print(json.dumps({"n_tokens": n_tok, "seconds": round(time.time() - t0, 1), "median_corr": med}, indent=1))


if __name__ == "__main__":
    main()
