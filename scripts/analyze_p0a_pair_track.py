#!/usr/bin/env python
"""Phase 0a item 1b report: fate of Rosetta pairs between checkpoints, classified on held-out halves.

Main analysis (registered in docs/PLAN.md, plan v2.4 item 1b): a pair found by the half-probe matching
on document half p at step s is evaluated on the other half e = 1 - p: corr_s and corr_t are its
correlations at steps s and t on half e. Controls are random pairs stratified by (a layer group,
b layer group), groups of 4 consecutive layers. Classes (mutually exclusive):
  kept       corr_t >= q99 of the same-group controls at t (on half e) and corr_t >= 0.5 corr_s
  vanished   corr_t <  q95 of the same-group controls at t (on half e)
  weakened   otherwise
The ratio corr_t / a_best_val_t (a_best_val_t: best partner correlation of the a neuron at t on half e,
from the half-probe matching of half e) is reported as quartiles. Counts from p = 0 and p = 1 are summed.
Descriptive: the union of full-probe pairs, with pooled correlations and pooled control percentiles
(selection bias: the same tokens chose and score them).
Writes <runs>/pair_track/pair_track_report.json and .md.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

LAYERS_PER_GROUP = 4


def quartiles(x: np.ndarray) -> list[float] | None:
    x = x[np.isfinite(x)]
    return np.percentile(x, [25, 50, 75]).tolist() if len(x) else None


def group_of(a_idx, b_idx, d_ff: int, n_groups: int) -> np.ndarray:
    return (a_idx // d_ff // LAYERS_PER_GROUP) * n_groups + (b_idx // d_ff // LAYERS_PER_GROUP)


def thresholds(ctrl_corr: np.ndarray, ctrl_group: np.ndarray, n_cells: int) -> tuple[np.ndarray, np.ndarray]:
    q95, q99 = np.full(n_cells, np.nan), np.full(n_cells, np.nan)
    for g in range(n_cells):
        v = ctrl_corr[(ctrl_group == g) & np.isfinite(ctrl_corr)]
        if len(v):
            q95[g], q99[g] = np.percentile(v, [95, 99])
    return q95, q99


def classify(corr_s, corr_t, grp, q95, q99) -> dict:
    """Registered classes; pairs with a non-finite correlation or threshold are 'invalid' (not weakened)."""
    valid = np.isfinite(corr_s) & np.isfinite(corr_t) & np.isfinite(q95[grp]) & np.isfinite(q99[grp])
    kept = valid & (corr_t >= q99[grp]) & (corr_t >= 0.5 * corr_s)
    vanished = valid & (corr_t < q95[grp])
    weakened = valid & ~kept & ~vanished
    return {"kept": kept, "weakened": weakened, "vanished": vanished, "invalid": ~valid}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0a_rosetta"))
    ap.add_argument("--d-ff", type=int, default=4096)
    ap.add_argument("--n-layers", type=int, default=24)
    args = ap.parse_args()
    pt_dir = args.runs / "pair_track"
    pl = np.load(pt_dir / "pairs.npz")
    steps = [int(s) for s in pl["steps"]]
    z = {s: np.load(pt_dir / f"step{s}" / "pair_track.npz") for s in steps
         if (pt_dir / f"step{s}" / "pair_track.npz").exists()}
    missing = [s for s in steps if s not in z]
    a_idx, b_idx = pl["a_idx"], pl["b_idx"]
    is_ctrl = pl["is_control"].astype(bool)
    n_g = args.n_layers // LAYERS_PER_GROUP
    grp = group_of(a_idx, b_idx, args.d_ff, n_g)
    ctrl_grp = np.where(is_ctrl, pl["ctrl_group"], -1)
    assert np.all(ctrl_grp[is_ctrl] == grp[is_ctrl]), "control group labels disagree with layer groups"
    n_cells = n_g * n_g

    best_half = {}
    for s in steps:
        for e in (0, 1):
            f = args.runs / "half" / f"match_step{s}_par{e}" / "matches.npz"
            if f.exists():
                best_half[(s, e)] = np.load(f)["a_best_val"]
    rep = {"steps": steps, "missing_pair_track": missing, "n_controls": int(is_ctrl.sum()),
           "main": [], "descriptive_full": []}

    for i, s in enumerate(steps):
        for t in steps[i + 1:]:
            if s not in z or t not in z:
                continue
            j = steps.index(t)
            counts = {"kept": 0, "weakened": 0, "vanished": 0, "invalid": 0}
            ratios, cs_all, ct_all = [], [], []
            n_sel = 0
            for p in (0, 1):
                e = 1 - p
                sel = ((pl["half_mask"] & (1 << (2 * i + p))) != 0) & ~is_ctrl
                q95, q99 = thresholds(z[t]["corr_half"][e][is_ctrl], grp[is_ctrl], n_cells)
                cs, ct = z[s]["corr_half"][e][sel].astype(np.float64), z[t]["corr_half"][e][sel].astype(np.float64)
                cl = classify(cs, ct, grp[sel], q95, q99)
                for k in counts:
                    counts[k] += int(cl[k].sum())
                n_sel += int(sel.sum())
                cs_all.append(cs)
                ct_all.append(ct)
                if (t, e) in best_half:
                    ratios.append(ct / best_half[(t, e)][a_idx[sel]].astype(np.float64))
            rep["main"].append({"s": s, "t": t, "n": n_sel, **counts,
                                **{f"frac_{k}": (v / n_sel if n_sel else None) for k, v in counts.items()},
                                "corr_s_q": quartiles(np.concatenate(cs_all)), "corr_t_q": quartiles(np.concatenate(ct_all)),
                                "ratio_corr_t_to_best_t_q": quartiles(np.concatenate(ratios)) if len(ratios) == 2 else None})
            # descriptive: full-probe pairs of step s, pooled correlations
            sel = ((pl["full_mask"] & (1 << i)) != 0) & ~is_ctrl
            q95, q99 = thresholds(z[t]["corr_pooled"][is_ctrl], grp[is_ctrl], n_cells)
            cs, ct = z[s]["corr_pooled"][sel].astype(np.float64), z[t]["corr_pooled"][sel].astype(np.float64)
            cl = classify(cs, ct, grp[sel], q95, q99)
            n = int(sel.sum())
            rep["descriptive_full"].append({"s": s, "t": t, "n": n, **{k: int(v.sum()) for k, v in cl.items()},
                                            **{f"frac_{k}": float(v.mean()) if n else None for k, v in cl.items()}})

    (pt_dir / "pair_track_report.json").write_text(json.dumps(rep, indent=1))
    md = render(rep)
    (pt_dir / "pair_track_report.md").write_text(md)
    print(md)


def render(r: dict) -> str:
    f2 = lambda q: "—" if q is None else f"{q[1]:.2f} [{q[0]:.2f}, {q[2]:.2f}]"
    pct = lambda x: "—" if x is None else f"{x:.1%}"
    L = ["# Phase 0a 第 1b 项：配对关系的直接追踪", "",
         "由 scripts/analyze_p0a_pair_track.py 从 pair_track_report.json 生成。", ""]
    if r["missing_pair_track"]:
        L.append("缺少存档：" + "，".join(map(str, r["missing_pair_track"])))
    L += ["## 主分析：半探针选出、另一半评价（两半合计）", "",
          "| s → t | 配对数 | 保持 | 减弱 | 消失 | 无效 | corr_s 中位数 [四分位] | corr_t | corr_t / a_best_val_t |",
          "|---|---:|---:|---:|---:|---:|---|---|---|"]
    for x in r["main"]:
        L.append(f"| {x['s']} → {x['t']} | {x['n']:,} | {x['kept']:,} ({pct(x['frac_kept'])}) | "
                 f"{x['weakened']:,} ({pct(x['frac_weakened'])}) | {x['vanished']:,} ({pct(x['frac_vanished'])}) | "
                 f"{x['invalid']:,} | {f2(x['corr_s_q'])} | {f2(x['corr_t_q'])} | {f2(x['ratio_corr_t_to_best_t_q'])} |")
    L += ["", "## 描述：全探针配对（同一批 token 选出并评价，有选择偏差）", "",
          "| s → t | 配对数 | 保持 | 减弱 | 消失 |", "|---|---:|---:|---:|---:|"]
    for x in r["descriptive_full"]:
        L.append(f"| {x['s']} → {x['t']} | {x['n']:,} | {pct(x['frac_kept'])} | {pct(x['frac_weakened'])} | "
                 f"{pct(x['frac_vanished'])} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
