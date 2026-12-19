#!/usr/bin/env python
"""Phase 0a item 1e report: split-half retest of Rosetta matching (document parity halves).

For each checkpoint, the matching was run separately on the even (p = 0) and odd (p = 1) probe rows.
Reported (docs/PLAN.md, plan v2.4 item 1e):
  * retest at the same step, neuron level (model a and model b sets) and pair level, with the
    layer-wise random-overlap expectation sum_l n0_l n1_l / d_ff;
  * cross-step overlap across halves, s (half p) -> t (half 1 - p), next to the same-step retest
    s (half p) -> s (half 1 - p). The retest is a reference, not a strict upper bound.
Writes <runs>/half/halves_report.json and .md.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

STEPS = [0, 1000, 10000, 25000, 143000]


def overlap(x: np.ndarray, y: np.ndarray, d_ff: int, n_layers: int) -> dict:
    """x, y: global neuron indices (unique). Fraction of x also in y, and its layer-random expectation."""
    common = len(np.intersect1d(x, y))
    nx, ny = (np.bincount(v // d_ff, minlength=n_layers) for v in (x, y))
    expected = float((nx * ny).sum() / d_ff)
    return {"n_x": int(len(x)), "n_y": int(len(y)), "common": int(common), "expected": expected,
            "frac_x_in_y": common / len(x) if len(x) else None,
            "expected_frac": expected / len(x) if len(x) else None}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0a_rosetta"))
    ap.add_argument("--d-ff", type=int, default=4096)
    ap.add_argument("--n-layers", type=int, default=24)
    args = ap.parse_args()
    pairs = {}
    for s in STEPS:
        for p in (0, 1):
            f = args.runs / "half" / f"match_step{s}_par{p}" / "matches.npz"
            if f.exists():
                pairs[(s, p)] = np.load(f)["pairs"]
    rep = {"available": sorted([list(k) for k in pairs]), "retest": [], "cross": []}
    ov = lambda x, y: overlap(np.unique(x), np.unique(y), args.d_ff, args.n_layers)

    for s in STEPS:
        if (s, 0) in pairs and (s, 1) in pairs:
            p0, p1 = pairs[(s, 0)], pairs[(s, 1)]
            set0, set1 = set(map(tuple, p0.tolist())), set(map(tuple, p1.tolist()))
            rep["retest"].append({"step": s, "n_pairs": [int(len(p0)), int(len(p1))],
                                  "a": [ov(p0[:, 0], p1[:, 0]), ov(p1[:, 0], p0[:, 0])],
                                  "b": [ov(p0[:, 1], p1[:, 1]), ov(p1[:, 1], p0[:, 1])],
                                  "pairs_common": len(set0 & set1),
                                  "frac_pairs_common": [len(set0 & set1) / len(set0), len(set0 & set1) / len(set1)]})
    for i, s in enumerate(STEPS):
        for t in STEPS[i + 1:]:
            for p in (0, 1):
                if (s, p) in pairs and (t, 1 - p) in pairs and (s, 1 - p) in pairs:
                    x = pairs[(s, p)][:, 0]
                    rep["cross"].append({"s": s, "t": t, "p": p, "cross": ov(x, pairs[(t, 1 - p)][:, 0]),
                                         "same_step_retest": ov(x, pairs[(s, 1 - p)][:, 0])})
    out = args.runs / "half"
    (out / "halves_report.json").write_text(json.dumps(rep, indent=1))
    md = render(rep)
    (out / "halves_report.md").write_text(md)
    print(md)


def render(r: dict) -> str:
    pct = lambda x: "—" if x is None else f"{x:.1%}"
    L = ["# Phase 0a 第 1e 项：半探针重测", "", "由 scripts/analyze_p0a_halves.py 从 halves_report.json 生成。"
         "半 0 为偶数行文档，半 1 为奇数行文档。", "",
         "## 同一存档两半之间", "",
         "| step | 配对数（半 0 / 半 1） | a 神经元重合（占半 0 / 随机期望） | b 神经元重合 | 相同配对（占半 0 / 半 1） |",
         "|---|---|---|---|---|"]
    for x in r["retest"]:
        a, b = x["a"][0], x["b"][0]
        L.append(f"| {x['step']} | {x['n_pairs'][0]:,} / {x['n_pairs'][1]:,} | {a['common']:,} "
                 f"({pct(a['frac_x_in_y'])} / {pct(a['expected_frac'])}) | {b['common']:,} "
                 f"({pct(b['frac_x_in_y'])} / {pct(b['expected_frac'])}) | {x['pairs_common']:,} "
                 f"({pct(x['frac_pairs_common'][0])} / {pct(x['frac_pairs_common'][1])}) |")
    L += ["", "## 跨存档、跨半（model a 神经元）", "",
          "| s（半 p）→ t（另一半） | p | 跨存档保留 | 随机期望 | 同存档重测 s → s（另一半） |", "|---|---|---|---|---|"]
    for x in r["cross"]:
        c, rt = x["cross"], x["same_step_retest"]
        L.append(f"| {x['s']} → {x['t']} | {x['p']} | {pct(c['frac_x_in_y'])} | {pct(c['expected_frac'])} | "
                 f"{pct(rt['frac_x_in_y'])} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
