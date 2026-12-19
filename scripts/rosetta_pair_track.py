#!/usr/bin/env python
"""Track given neuron pairs at one checkpoint (PLAN v2.4, items 1b and 1a(3)).

For every pair (a, b) in --pairs (from scripts/prepare_pair_track.py), on each document half
(probe row parity) separately: the Pearson correlation of a in model A and b in model B at this
checkpoint. For the real pairs found on the full probe, also the cross-fitted token share tau
(src/emergence/token_stats.py). One pass over the probe; nothing per token is stored.
Output pair_track.npz: the pair list arrays plus n_half (2,), corr_half (2, P), corr_pooled (P,),
tau (P,) float64 (NaN where not computed).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from emergence.neuron_stats import PairedMoments  # noqa: E402
from emergence.token_stats import TokenConditionalSums, token_share  # noqa: E402
from rosetta_match import capture, load_model, probe_batches  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model-a", type=Path, required=True)
    ap.add_argument("--model-b", type=Path, required=True)
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--pairs", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--vocab", type=int, default=50_304)
    args = ap.parse_args()
    if (args.out / "pair_track.npz").exists():
        raise SystemExit(f"refusing to overwrite {args.out}")
    args.out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = False
    dev = torch.device("cuda")
    t0 = time.time()

    probe = dict(np.load(args.probe))
    pl = dict(np.load(args.pairs))
    a_idx = torch.from_numpy(pl["a_idx"]).to(dev)
    b_idx = torch.from_numpy(pl["b_idx"]).to(dev)
    n_pairs = len(pl["a_idx"])
    tau_rows = np.flatnonzero(pl["full_mask"] > 0)
    ua, inv_a = np.unique(pl["a_idx"][tau_rows], return_inverse=True)
    ub, inv_b = np.unique(pl["b_idx"][tau_rows], return_inverse=True)
    ua_t, ub_t = torch.from_numpy(ua).to(dev), torch.from_numpy(ub).to(dev)

    model_a, model_b = load_model(args.model_a, dev), load_model(args.model_b, dev)
    moments = [PairedMoments(2, n_pairs, dev) for _ in (0, 1)]
    tok_a = TokenConditionalSums(args.vocab, len(ua), dev)
    tok_b = TokenConditionalSums(args.vocab, len(ub), dev)

    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), args.num_tokens)) + 1)
    row0 = 0
    for ids, mask in probe_batches(probe, args.num_tokens, args.batch_size, dev):
        xa = capture(model_a, ids, mask).gather(mask)
        xb = capture(model_b, ids, mask).gather(mask)
        seq_of_token = torch.nonzero(mask)[:, 0] + row0
        half = seq_of_token % 2
        tok = ids[mask]
        for h in (0, 1):
            rows = half == h
            if rows.any():
                moments[h].update([xa[rows][:, a_idx], xb[rows][:, b_idx]])
        tok_a.update(tok, half, xa[:, ua_t])
        tok_b.update(tok, half, xb[:, ub_t])
        row0 += ids.shape[0]
        del xa, xb
    assert row0 >= n_seq

    n_half, mean_a, mean_b, std_a, std_b, corr_half = [], [], [], [], [], []
    for h in (0, 1):
        stats, corr = moments[h].finalize()
        n_half.append(moments[h].moments[0].n)
        mean_a.append(stats[0]["mean"]); mean_b.append(stats[1]["mean"])
        std_a.append(stats[0]["std"]); std_b.append(stats[1]["std"])
        corr_half.append(corr[0].double().to(dev))
    n = torch.tensor(n_half, dtype=torch.float64, device=dev)
    mu_a = (n[0] * mean_a[0] + n[1] * mean_a[1]) / n.sum()
    mu_b = (n[0] * mean_b[0] + n[1] * mean_b[1]) / n.sum()
    # pooled moments over both halves (law of total covariance)
    cov = sum(n[h] * (corr_half[h] * std_a[h] * std_b[h] + (mean_a[h] - mu_a) * (mean_b[h] - mu_b)) for h in (0, 1)) / n.sum()
    var_a = sum(n[h] * (std_a[h] ** 2 + (mean_a[h] - mu_a) ** 2) for h in (0, 1)) / n.sum()
    var_b = sum(n[h] * (std_b[h] ** 2 + (mean_b[h] - mu_b) ** 2) for h in (0, 1)) / n.sum()
    corr_pooled = cov / (var_a * var_b).sqrt().clamp_min(1e-30)

    tau = torch.full((n_pairs,), float("nan"), dtype=torch.float64, device=dev)
    tau[torch.from_numpy(tau_rows).to(dev)] = token_share(
        tok_a, tok_b, torch.from_numpy(inv_a).to(dev), torch.from_numpy(inv_b).to(dev),
        cov[torch.from_numpy(tau_rows).to(dev)], chunk=1024)

    def np_(t):
        return t.detach().cpu().numpy()

    np.savez(args.out / "pair_track.npz", **pl, n_half=np.array(n_half),
             corr_half=np.stack([np_(c) for c in corr_half]), corr_pooled=np_(corr_pooled), tau=np_(tau))
    summary = {"n_pairs": n_pairs, "n_tau": int(len(tau_rows)), "n_half": n_half,
               "seconds_total": round(time.time() - t0, 1), "gpu": torch.cuda.get_device_name(dev),
               "args": {k: str(v) for k, v in vars(args).items()}}
    (args.out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
