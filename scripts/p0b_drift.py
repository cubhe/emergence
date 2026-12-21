#!/usr/bin/env python
"""Phase 0b, descriptive drift control (not part of V1 / V2): is copy-pair divergence more than each copy's own drift?

For each branch checkpoint, every FFN neuron j of the parent (the trunk at the growth step, step 4,578) is
paired with neuron j of the branch (B: the same neuron; A: copy 1; E / E': old neuron j, column j of the
first FFN block) and, for split checkpoints, with neuron j + n (copy 2). In E / E' the new neurons (second
block) have no parent and are not measured, so rho_1 there is rho_old, defined as rho_B is in B. Over the
probe tokens it accumulates the paired moments (src/emergence/divergence.py) and reports, per (layer, j):
  rho_1 = Corr(parent_j at the growth step, copy 1 / neuron j at t), rho_2 = the same for copy 2 (split only),
  c_12  = Corr(copy 1, copy 2) at t (split only; 1 - c_12 is D).
Under independent drift (a_c = rho_c p + sqrt(1 - rho_c^2) e_c with e_1, e_2 uncorrelated with p and with
each other) c_12 = rho_1 rho_2; the partial correlation (c_12 - rho_1 rho_2) / sqrt((1 - rho_1^2)(1 - rho_2^2))
measures shared (> 0) or opposed (< 0) drift. B gives the drift of an unsplit neuron over the same window.
Which of B, A and E / E' a checkpoint is comes from its recorded args.grow, checked against its FFN blocks.
Output: <out>/<branch>__<ckpt stem>__<probe stem>.npz with arrays (n_layers, n): rho_1, rho_2, c_12, freq_parent.
Forward passes use bf16 autocast on CUDA, as in training.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emergence.divergence import CopyPairMoments  # noqa: E402
from p0b_divergence import hidden_activations, load_model  # noqa: E402


@torch.no_grad()
def measure(parent, child, probe: dict, num_tokens: int, batch_size: int, device: torch.device, grow: str) -> dict:
    """grow: the child's recorded growth method (its saved args.grow). The layout alone does not identify a split:
    a model trained from scratch at width 2n (group C, grow none) also has one block of 2n per layer, and its
    neurons j and j + n are unrelated."""
    n = parent.blocks[0].ffn.width
    if any([w.shape[0] for w in blk.ffn.up_w] != [n] for blk in parent.blocks):
        raise SystemExit(f"expects a parent with one FFN block of width {n} in every layer (the trunk)")
    if len(child.blocks) != len(parent.blocks):      # zip below would drop the extra layers silently
        raise SystemExit(f"parent has {len(parent.blocks)} layers, the checkpoint {len(child.blocks)}")
    blocks = [[w.shape[0] for w in blk.ffn.up_w] for blk in child.blocks]
    # E / E' (grow.expand): the old neurons keep block 0, i.e. columns 0..n-1 of the concatenated activations,
    # and the new ones are appended as block 1; old j is then paired with parent j exactly as in B
    layout = {"none": lambda b: b == [n], "split": lambda b: b == [2 * n],
              "expand": lambda b: len(b) == 2 and b[0] == n}
    if grow not in layout or not all(layout[grow](b) for b in blocks):
        raise SystemExit(f"expects an unsplit (B, grow none), a split (A, grow split) or an expanded (E / E', grow "
                         f"expand) checkpoint of the parent's width {n}; got grow={grow!r}, FFN blocks {blocks}")
    split = grow == "split"
    acc = {k: [CopyPairMoments(n, device) for _ in parent.blocks] for k in (("p1", "p2", "12") if split else ("p1",))}
    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)
    use_amp = device.type == "cuda"
    for start in range(0, n_seq, batch_size):
        rows = np.arange(start, min(start + batch_size, n_seq))
        lens = torch.from_numpy(lengths[rows].astype(np.int64))
        t_max = int(lens.max())
        ids = torch.from_numpy(probe["tokens"][rows, :t_max].astype(np.int64)).to(device)
        mask = (torch.arange(t_max)[None, :] < lens[:, None]).to(device)
        for layer, (hp, hc) in enumerate(zip(hidden_activations(parent, ids, use_amp),
                                             hidden_activations(child, ids, use_amp))):
            p, c = hp[mask].float(), hc[mask].float()
            acc["p1"][layer].update(p, c[:, :n])
            if split:
                acc["p2"][layer].update(p, c[:, n:])
                acc["12"][layer].update(c[:, :n], c[:, n:])
    fin = {k: [m.finalize() for m in v] for k, v in acc.items()}
    st = lambda k, key: np.stack([f[key].cpu().numpy() for f in fin[k]])
    nan = np.full((len(parent.blocks), n), np.nan)
    return {"rho_1": st("p1", "corr"), "rho_2": st("p2", "corr") if split else nan,
            "c_12": st("12", "corr") if split else nan, "freq_parent": st("p1", "freq_a"),
            "n_tokens": np.array(int(fin["p1"][0]["n"]))}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parent", type=Path, required=True, help="trunk checkpoint at the growth step")
    ap.add_argument("--ckpts", type=Path, nargs="+", required=True)
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--device", default=None)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    dev = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    probe = dict(np.load(args.probe))
    parent = load_model(args.parent, dev)
    for ck in args.ckpts:
        f = args.out / f"{ck.parent.name}__{ck.stem}__{args.probe.stem}.npz"
        if f.exists():
            continue
        if not ck.exists():
            print(json.dumps({"missing": str(ck)}), flush=True)
            continue
        # growth record from the metadata (mmap: the pickle only); train.py saves args as strings
        grow = (torch.load(ck, map_location="cpu", weights_only=False, mmap=True).get("args") or {}).get("grow")
        t0 = time.time()
        res = measure(parent, load_model(ck, dev), probe, args.num_tokens, args.batch_size, dev, grow)
        np.savez(f, **res)
        print(json.dumps({"ckpt": str(ck), "median_rho_1": float(np.nanmedian(res["rho_1"])),
                          "median_c_12": float(np.nanmedian(res["c_12"])) if np.isfinite(res["c_12"]).any() else None,
                          "seconds": round(time.time() - t0, 1)}), flush=True)


if __name__ == "__main__":
    main()
