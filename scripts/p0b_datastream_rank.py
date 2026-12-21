#!/usr/bin/env python
"""Phase 0b 2i supplement (docs/PLAN.md, registered after T3; descriptive, no verdict sentence).

Cross-branch rank correlations of the divergence D_i and the decoupling U_i between center (A), center_rep (R)
and center_data (D), with the 2c confound function analyze_p0b.confound reused unchanged: per layer, on pairs
effective in both branches of a pair with finite drift quantities, Spearman of D and of U across the two
branches, the same with the rank of the parent's own drift in B (1 - rho_B^2) regressed out, and the atrophy
overlap enrichment; medians over layers. Pairs (A,R), (R,D), (A,D); steps 5341, 10682, 15259 (the steps with
D's divergence statistics); FineWeb-Edu probe. (A,R) must reproduce the 2c confound numbers of
runs/p0b/report_20261220_u/p0b_report.json, else the script stops.

Writes <out>/result.json (refuses an existing <out>) and renders <out>/report.md from it.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_p0b as ap  # noqa: E402

STEPS = (5341, 10682, 15259)
PROBE = "probe_fineweb_edu_10M"
PAIRS = (("A", "R"), ("R", "D"), ("A", "D"))
BRANCH = {"A": "center", "R": "center_rep", "D": "center_data"}
KEYS = ("spearman_D_layer_median", "spearman_D_given_B_layer_median", "spearman_U_layer_median",
        "spearman_U_given_B_layer_median", "atrophy_enrichment_layer_median", "n")
LABEL = {"spearman_D_layer_median": "D 的 Spearman", "spearman_D_given_B_layer_median": "D，控制 B 漂移",
         "spearman_U_layer_median": "U 的 Spearman", "spearman_U_given_B_layer_median": "U，控制 B 漂移",
         "atrophy_enrichment_layer_median": "萎缩重叠富集", "n": "对数"}


def run(runs: Path, ref: dict) -> dict:
    out = {"seeds": {}, "reference_check": []}
    for seed in (0, 1):
        sd = runs / f"seed{seed}"
        div, drift = sd / "divergence", sd / "drift"
        zg = np.load(div / f"center__grown_step{ap.GROW:06d}__{PROBE}.npz")
        per = {}
        for step in STEPS:
            z = {k: ap.load(div, b, step, PROBE) for k, b in BRANCH.items()}
            d = {k: ap.load(drift, b, step, PROBE) for k, b in BRANCH.items()}
            db = ap.load(drift, "B", step, PROBE)
            missing = [f"{k}:{n}" for k, n in [*(("div", x) for x in z if z[x] is None),
                                                  *(("drift", x) for x in d if d[x] is None)]]
            if db is None or missing:
                raise SystemExit(f"seed {seed} step {step}: missing inputs {missing or ['drift:B']}")
            per[str(step)] = {f"{x},{y}": ap.confound(z[x], z[y], d[x], d[y], db, zg) for x, y in PAIRS}
            # (A,R) must equal 2c's confound result on the same files
            want = ref["seeds"][f"seed{seed}"]["confound"][PROBE][str(step)]
            got = per[str(step)]["A,R"]
            bad = [k for k in KEYS if want.get(k) != got.get(k)]
            out["reference_check"].append({"seed": seed, "step": step, "mismatched": bad})
            if bad:
                raise SystemExit(f"(A,R) does not reproduce 2c at seed {seed} step {step}: {bad}")
        out["seeds"][str(seed)] = per
    return out


def render(res: dict) -> str:
    fmt = lambda v: "—" if v is None else (f"{v:,}" if isinstance(v, int) else f"{v:.3f}")
    L = ["# Phase 0b 2i 补充：D_i 与 U_i 的跨数据流排序相关（描述）", "",
         "A 为 center，R 为 center_rep，D 为 center_data（同主干、同噪声于 A、不相交数据流）。"
         "复用 2c 混淆检验的函数 analyze_p0b.confound，不改口径：两分支都有效的对，层内 Spearman，取层间中位数；"
         "“控制 B 漂移”为对 1 − ρ_B² 的秩回归后的偏 Spearman。(A,R) 逐项复现 2c（runs/p0b/report_20261220_u）。"
         "只作描述，不设判定句，(R,D) 与 (A,R) 并列，不作比值或分解。方法见 [PLAN](../PLAN.md) 2i 补充。", "",
         f"脚本 SHA-256 `{res['provenance']['script_sha256']}`；运行时 PLAN SHA-256 `{res['provenance']['plan_sha256']}`；"
         f"git HEAD `{res['provenance']['git_head']}`；漂移作业 {', '.join(res['drift_jobs'])}。", ""]
    for seed, per in res["seeds"].items():
        L += [f"## 种子 {seed}", "", "| 步 | 量 | (A,R) | (R,D) | (A,D) |", "| --- | --- | --- | --- | --- |"]
        for step, pairs in per.items():
            for k in KEYS:
                L.append(f"| {int(step):,} | {LABEL[k]} | " + " | ".join(fmt(pairs[p].get(k)) for p in ("A,R", "R,D", "A,D")) + " |")
        L.append("")
    return "\n".join(L) + "\n"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b"))
    p.add_argument("--ref", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b/report_20261220_u/p0b_report.json"))
    p.add_argument("--drift-jobs", nargs="+", required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    if a.out.exists():
        raise SystemExit(f"{a.out} exists; refusing to overwrite")
    res = run(a.runs, json.loads(a.ref.read_text()))
    res["provenance"] = ap.provenance(__file__)
    res["drift_jobs"] = a.drift_jobs
    a.out.mkdir(parents=True)
    (a.out / "result.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    (a.out / "report.md").write_text(render(res))
    print(render(res))


if __name__ == "__main__":
    main()
