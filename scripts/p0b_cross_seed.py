#!/usr/bin/env python
"""Phase 0b (PLAN 2c; former 0a item 4): cross-seed Rosetta matching of 0b checkpoints, twin copies merged first.

For each pair of checkpoints (--pairs a:b ...; normally one branch and step in two seeds) one pass over the
probe accumulates the per-neuron moments of both models, the cross-covariance of every neuron of a with every
neuron of b (all layers; fp32 matmul per batch without TF32, fp64 totals) and, in a split checkpoint (each
FFN layer one block of width 2n, copies j and j + n), the covariance of each twin pair. From these moments:
  units: the neurons, except that each twin pair with D = 1 - Corr(copy 1, copy 2) < delta is replaced by the
      mean of its two copies (Cov and Var of the mean follow from the moments); delta = 0 merges nothing,
      delta = inf merges every twin pair (parent-level matching);
  Rosetta pairs: mutual global top-1 partners over all layers with corr >= --min-corr, as in
      scripts/rosetta_match.py; units with std < 1e-6 never match.
Reported per delta (--deltas; PLAN 2c registers 0.02, 0.05, 0.10, main 0.05): Rosetta count and per-layer
counts, merged units in a and b. Without merging (delta = 0), the twin pairs of a split model are classified
by how many copies are matched (0, 1, 2), and pairs whose two copies match the two copies of one twin pair
of the other model are counted (same-parent double pairs, twins_a_same_parent_double; formerly "double
counted", twins_a_double_counted; their random baseline is in scripts/report_p0b_cross_seed.py).
Output: <out>/<name>__<probe>.json and .npz (per delta, the Rosetta pairs as neuron ids, a merged unit named
by its copy 1, and their correlations); the .json records the sha256 of this script and of docs/PLAN.md at
run time and the git HEAD.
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
from analyze_p0b import provenance  # noqa: E402
from p0b_divergence import hidden_activations, load_model  # noqa: E402

DEAD_STD = 1e-6


class CrossMoments:
    """Shifted sums over tokens for two activation matrices a (N, Ma) and b (N, Mb) and the twin pairs of each."""

    def __init__(self, ma: int, mb: int, twins_a: torch.Tensor | None, twins_b: torch.Tensor | None, device):
        f64 = lambda *s: torch.zeros(*s, dtype=torch.float64, device=device)
        self.n = 0
        self.shift_a = self.shift_b = None
        self.sa, self.saa, self.sb, self.sbb = f64(ma), f64(ma), f64(mb), f64(mb)
        self.sab = f64(ma, mb)
        self.twins = {"a": twins_a, "b": twins_b}            # (n_twins, 2) column indices, or None
        self.stw = {k: (f64(len(t)) if t is not None else None) for k, t in self.twins.items()}

    def update(self, a: torch.Tensor, b: torch.Tensor) -> None:
        if self.shift_a is None:
            self.shift_a, self.shift_b = a.mean(0), b.mean(0)
        self.n += a.shape[0]
        da, db = a - self.shift_a, b - self.shift_b
        self.sa += da.sum(0).double()
        self.sb += db.sum(0).double()
        self.saa += da.square().sum(0).double()
        self.sbb += db.square().sum(0).double()
        self.sab += (da.T @ db).double()
        for k, d in (("a", da), ("b", db)):
            t = self.twins[k]
            if t is not None:
                self.stw[k] += (d[:, t[:, 0]] * d[:, t[:, 1]]).sum(0).double()

    def finalize(self) -> dict:
        n = self.n
        ma, mb = self.sa / n, self.sb / n
        out = {"var_a": (self.saa / n - ma.square()).clamp_min(0), "var_b": (self.sbb / n - mb.square()).clamp_min(0),
               "cov_ab": self.sab / n - torch.outer(ma, mb)}
        for k, m in (("a", ma), ("b", mb)):
            t = self.twins[k]
            out[f"cov_twin_{k}"] = None if t is None else self.stw[k] / n - m[t[:, 0]] * m[t[:, 1]]
        return out


def units(var: torch.Tensor, twins: torch.Tensor | None, cov_twin: torch.Tensor | None, delta: float):
    """Unit definitions for one model. Returns (first, second, var_u, merged) with first, second (U,) column
    indices (second = -1 for a single neuron), var_u (U,) the unit variance and merged (n_twins,) bool."""
    m = var.shape[0]
    if twins is None:
        return torch.arange(m, device=var.device), torch.full((m,), -1, device=var.device), var, None
    v1, v2 = var[twins[:, 0]], var[twins[:, 1]]
    with torch.no_grad():
        corr = (cov_twin / (v1 * v2).sqrt().clamp_min(1e-30)).clamp(-1, 1)
        D = torch.where((v1 > 0) & (v2 > 0), 1 - corr, torch.full_like(corr, float("nan")))
    merged = (D < delta) if np.isfinite(delta) else torch.ones_like(D, dtype=torch.bool)   # NaN D: merged only at inf
    keep = torch.ones(m, dtype=torch.bool, device=var.device)
    keep[twins[merged, 1]] = False                       # copy 2 of a merged pair is folded into copy 1
    first = torch.arange(m, device=var.device)[keep]
    second = torch.full((m,), -1, device=var.device)
    second[twins[merged, 0]] = twins[merged, 1]
    second = second[keep]
    var_u = var[first].clone()
    is_m = second >= 0
    ct = torch.zeros(m, dtype=var.dtype, device=var.device)
    ct[twins[:, 0]] = cov_twin
    var_u[is_m] = (var[first[is_m]] + var[second[is_m]] + 2 * ct[first[is_m]]) / 4
    return first, second, var_u, merged


def unit_cov(cov: torch.Tensor, first: torch.Tensor, second: torch.Tensor, dim: int) -> torch.Tensor:
    """Covariance with merged units along dim: mean of the two copies' rows (dim 0) or columns (dim 1)."""
    x = cov.index_select(dim, first).clone()
    is_m = second >= 0
    if is_m.any():
        idx = torch.nonzero(is_m).squeeze(1)
        other = cov.index_select(dim, second[is_m])
        x.index_copy_(dim, idx, (x.index_select(dim, idx) + other) / 2)
    return x


def mutual_top1(corr: torch.Tensor, min_corr: float) -> torch.Tensor:
    """(P, 2) row / column indices that are each other's argmax with corr >= min_corr."""
    row_best = corr.argmax(1)
    col_best = corr.argmax(0)
    rows = torch.arange(corr.shape[0], device=corr.device)
    ok = (col_best[row_best] == rows) & (corr[rows, row_best] >= min_corr)
    return torch.stack([rows[ok], row_best[ok]], 1)


def match(fin: dict, twins_a, twins_b, delta: float, min_corr: float, layer_width_a: int) -> dict:
    fa, sa, va, ma = units(fin["var_a"], twins_a, fin["cov_twin_a"], delta)
    fb, sb, vb, mb = units(fin["var_b"], twins_b, fin["cov_twin_b"], delta)
    cov = unit_cov(unit_cov(fin["cov_ab"], fa, sa, 0), fb, sb, 1)
    std_a, std_b = va.clamp_min(0).sqrt(), vb.clamp_min(0).sqrt()
    corr = (cov / torch.outer(std_a, std_b).clamp_min(1e-30)).float()
    corr[std_a < DEAD_STD] = -float("inf")
    corr[:, std_b < DEAD_STD] = -float("inf")
    del cov
    pairs = mutual_top1(corr, min_corr)
    pc = corr[pairs[:, 0], pairs[:, 1]]
    del corr
    ga, gb = fa[pairs[:, 0]], fb[pairs[:, 1]]           # neuron index of the (first copy of the) unit
    res = {"delta": delta, "n_units_a": int(len(fa)), "n_units_b": int(len(fb)),
           "n_merged_a": None if ma is None else int(ma.sum()), "n_merged_b": None if mb is None else int(mb.sum()),
           "n_rosetta": int(len(pairs)),
           "rosetta_per_layer_a": torch.bincount(ga // layer_width_a, minlength=fin["n_layers"]).tolist(),
           "pair_corr_median": float(pc.median()) if len(pc) else None}
    if delta == 0 and twins_a is not None:
        partner = torch.full((fin["var_a"].shape[0],), -1, device=pairs.device)
        partner[ga] = gb
        p1, p2 = partner[twins_a[:, 0]], partner[twins_a[:, 1]]
        k = (p1 >= 0).long() + (p2 >= 0).long()
        res["twins_a_matched_copies"] = torch.bincount(k, minlength=3).tolist()
        if twins_b is not None:
            twin_id_b = torch.full((fin["var_b"].shape[0],), -1, device=pairs.device)
            twin_id_b[twins_b[:, 0]] = torch.arange(len(twins_b), device=pairs.device)
            twin_id_b[twins_b[:, 1]] = torch.arange(len(twins_b), device=pairs.device)
            both = k == 2
            t1, t2 = twin_id_b[p1[both]], twin_id_b[p2[both]]
            res["twins_a_same_parent_double"] = int(((t1 == t2) & (t1 >= 0)).sum())   # same-parent double pairs
    return res, torch.stack([ga, gb], 1).cpu().numpy(), pc.cpu().numpy()   # neuron ids (first copy of a unit)


def twin_columns(model) -> torch.Tensor | None:
    """(n_layers * n, 2) global column indices (layer * width + channel) of the twin copies j, j + n if every
    FFN layer is one block of width 2 d_ff (a split checkpoint; E has two blocks, B one of width d_ff)."""
    n = model.cfg.d_ff
    if any(len(blk.ffn.up_w) != 1 or blk.ffn.width != 2 * n for blk in model.blocks):
        return None
    j = torch.arange(n)
    return torch.cat([torch.stack([l * 2 * n + j, l * 2 * n + n + j], 1) for l in range(len(model.blocks))])


@torch.no_grad()
def accumulate(ma, mb, probe: dict, num_tokens: int, batch_size: int, device: torch.device) -> tuple[dict, dict]:
    ta, tb = twin_columns(ma), twin_columns(mb)
    width_a, width_b = ma.blocks[0].ffn.width, mb.blocks[0].ffn.width
    acc = CrossMoments(width_a * len(ma.blocks), width_b * len(mb.blocks),
                       None if ta is None else ta.to(device), None if tb is None else tb.to(device), device)
    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)
    use_amp = device.type == "cuda"
    for start in range(0, n_seq, batch_size):
        rows = np.arange(start, min(start + batch_size, n_seq))
        lens = torch.from_numpy(lengths[rows].astype(np.int64))
        t_max = int(lens.max())
        ids = torch.from_numpy(probe["tokens"][rows, :t_max].astype(np.int64)).to(device)
        mask = (torch.arange(t_max)[None, :] < lens[:, None]).to(device)
        a = torch.cat([h[mask].float() for h in hidden_activations(ma, ids, use_amp)], 1)
        b = torch.cat([h[mask].float() for h in hidden_activations(mb, ids, use_amp)], 1)
        acc.update(a, b)
    fin = acc.finalize()
    fin["n_layers"], fin["n_tokens"] = len(ma.blocks), acc.n
    return fin, {"a": acc.twins["a"], "b": acc.twins["b"], "width_a": width_a}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pairs", nargs="+", required=True, help="checkpoint pairs a.pt:b.pt")
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--deltas", type=float, nargs="+", default=[0.0, 0.02, 0.05, 0.10, float("inf")])
    ap.add_argument("--min-corr", type=float, default=0.0)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--device", default=None)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    dev = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    probe = dict(np.load(args.probe))
    for spec in args.pairs:
        pa, pb = (Path(p) for p in spec.split(":"))
        name = "__".join(f"{p.parent.parent.name}-{p.parent.name}-{p.stem}" for p in (pa, pb))
        fj = args.out / f"{name}__{args.probe.stem}.json"
        if fj.exists():
            continue
        missing = [str(p) for p in (pa, pb) if not p.exists()]
        if missing:
            print(json.dumps({"missing": missing}), flush=True)
            continue
        t0 = time.time()
        fin, tw = accumulate(load_model(pa, dev), load_model(pb, dev), probe, args.num_tokens, args.batch_size, dev)
        t_acc = time.time() - t0
        results, arrays = [], {}
        for d in args.deltas:
            res, pairs, pc = match(fin, tw["a"], tw["b"], d, args.min_corr, tw["width_a"])
            results.append(res)
            arrays[f"pairs_delta{d}"], arrays[f"corr_delta{d}"] = pairs, pc
        summary = {"a": str(pa), "b": str(pb), "probe": args.probe.stem, "n_tokens": int(fin["n_tokens"]),
                   "split_a": tw["a"] is not None, "split_b": tw["b"] is not None, "min_corr": args.min_corr,
                   "results": results, "seconds_accumulate": round(t_acc, 1), "seconds_total": round(time.time() - t0, 1),
                   "provenance": provenance(__file__)}
        np.savez(args.out / f"{name}__{args.probe.stem}.npz", **arrays)
        fj.write_text(json.dumps(summary, indent=1))
        print(json.dumps({"name": name, "n_rosetta": [r["n_rosetta"] for r in results],
                          "seconds": summary["seconds_total"]}), flush=True)


if __name__ == "__main__":
    main()
