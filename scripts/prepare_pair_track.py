#!/usr/bin/env python
"""Build the pair list tracked in PLAN v2.4 item 1b (run once, before scripts/rosetta_pair_track.py).

Real pairs: the union of mutual-best pairs from the full-probe matching (full/match_step{S}) and
the split-half matching (half/match_step{S}_par{P}); full_mask bit i marks steps[i] (full probe),
half_mask bit 2*i+p marks steps[i] on document half p. Controls: random (a, b) pairs stratified by
layer group of a and of b (groups of 4 consecutive layers, 6 x 6 groups, --per-group pairs each).
Output: pairs.npz with a_idx, b_idx (int64 global neuron indices), is_control, full_mask, half_mask,
ctrl_group (-1 for real pairs), steps.
"""
import argparse
import json
from pathlib import Path

import numpy as np

STEPS = [0, 1000, 10000, 25000, 143000]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0a_rosetta"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--n-layers", type=int, default=24)
    ap.add_argument("--d-ff", type=int, default=4096)
    ap.add_argument("--layers-per-group", type=int, default=4)
    ap.add_argument("--per-group", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"refusing to overwrite {args.out}")

    full_mask: dict[tuple[int, int], int] = {}
    half_mask: dict[tuple[int, int], int] = {}
    for i, s in enumerate(STEPS):
        for a, b in np.load(args.runs / f"full/match_step{s}/matches.npz")["pairs"].tolist():
            full_mask[a, b] = full_mask.get((a, b), 0) | (1 << i)
        for p in (0, 1):
            path = args.runs / f"half/match_step{s}_par{p}/matches.npz"
            if not path.exists():
                raise SystemExit(f"missing {path}: run the split-half matching (item 1e) first")
            for a, b in np.load(path)["pairs"].tolist():
                half_mask[a, b] = half_mask.get((a, b), 0) | (1 << (2 * i + p))
    real = sorted(set(full_mask) | set(half_mask))

    rng = np.random.default_rng(args.seed)
    n_groups = args.n_layers // args.layers_per_group
    width = args.layers_per_group * args.d_ff
    ctrl_a, ctrl_b, ctrl_g = [], [], []
    for ga in range(n_groups):
        for gb in range(n_groups):
            ctrl_a.append(ga * width + rng.integers(0, width, args.per_group))
            ctrl_b.append(gb * width + rng.integers(0, width, args.per_group))
            ctrl_g.append(np.full(args.per_group, ga * n_groups + gb))
    n_real = len(real)
    a_idx = np.concatenate([np.array([p[0] for p in real], dtype=np.int64)] + ctrl_a)
    b_idx = np.concatenate([np.array([p[1] for p in real], dtype=np.int64)] + ctrl_b)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    np.savez(args.out, a_idx=a_idx, b_idx=b_idx,
             is_control=np.r_[np.zeros(n_real, bool), np.ones(len(a_idx) - n_real, bool)],
             full_mask=np.r_[np.array([full_mask.get(p, 0) for p in real], dtype=np.int64),
                             np.zeros(len(a_idx) - n_real, np.int64)],
             half_mask=np.r_[np.array([half_mask.get(p, 0) for p in real], dtype=np.int64),
                             np.zeros(len(a_idx) - n_real, np.int64)],
             ctrl_group=np.r_[np.full(n_real, -1), np.concatenate(ctrl_g)], steps=np.array(STEPS))
    print(json.dumps({"n_real": n_real, "n_full": len(full_mask), "n_half": len(half_mask),
                      "n_control": int(len(a_idx) - n_real)}, indent=1))


if __name__ == "__main__":
    main()
