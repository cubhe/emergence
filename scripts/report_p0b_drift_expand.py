"""Descriptive drift of old units in the width-expansion controls (R6 pilot item).

For each seed, probe and step, the median correlation between a unit at that
step and its parent at the growth step (trunk step 4578), over parents active
on at least 1% of probe tokens (freq_parent >= 0.01):
  B: same neuron (rho_B); E, E_prime: old unit j (new units have no parent);
  center, center_rep: both copies pooled, and the better-tracking copy (max).
Inputs are the p0b_drift.py outputs in runs/p0b/seed*/drift and drift_expand.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

STEPS = (4731, 5341, 6104, 7630, 10682, 12207, 15259)
PROBES = ("probe_fineweb_edu_10M", "probe_pile_val_10M")
BRANCHES = ("B", "E", "E_prime", "center", "center_rep")
MIN_FREQ = 0.01


def load(runs: Path, seed: int, branch: str, step: int, probe: str):
    sub = "drift_expand" if branch in ("E", "E_prime") else "drift"
    f = runs / f"seed{seed}" / sub / f"{branch}__step{step:06d}__{probe}.npz"
    with np.load(f) as z:
        return {k: z[k] for k in z.files}, f


def summarize(runs: Path):
    rows, files = [], {}
    for seed in (0, 1):
        for probe in PROBES:
            for step in STEPS:
                row = dict(seed=seed, probe=probe, step=step)
                for b in BRANCHES:
                    z, f = load(runs, seed, b, step, probe)
                    files[str(f)] = hashlib.sha256(f.read_bytes()).hexdigest()
                    keep = z["freq_parent"] >= MIN_FREQ
                    r1 = z["rho_1"][keep]
                    if b in ("center", "center_rep"):
                        r2 = z["rho_2"][keep]
                        row[b] = float(np.nanmedian(np.concatenate([r1, r2])))
                        row[b + "_max"] = float(np.nanmedian(np.fmax(r1, r2)))
                    else:
                        row[b] = float(np.nanmedian(r1))
                    row["n_" + b] = int(np.isfinite(r1).sum())
                rows.append(row)
    return rows, files


def render(rows, out_json: Path) -> str:
    lines = ["# Phase 0b 扩容对照中旧单元的漂移（R6 试算项，描述）", "",
             "表中为某步单元与扩容时（第 4,578 步）母体的激活相关的中位数，只取母体在探针上激活频率 ≥1% 的单元。",
             "B 为同一神经元；E、E′ 为旧单元 j（新单元没有母体）；center、center_rep 为两个副本合并取中位数，“较高副本”为每对中相关较高的那一个。",
             "数据来自 `scripts/p0b_drift.py` 的输出，由 `scripts/report_p0b_drift_expand.py` 生成，结果 JSON：`" + str(out_json) + "`。", ""]
    for probe in PROBES:
        for seed in (0, 1):
            lines += [f"## {probe}，种子 {seed}", "",
                      "| 步 | B | E 旧单元 | E′ 旧单元 | center 副本 | center 较高副本 | center_rep 副本 | center_rep 较高副本 |",
                      "|---|---|---|---|---|---|---|---|"]
            for r in rows:
                if r["seed"] == seed and r["probe"] == probe:
                    lines.append(f"| {r['step']:,} | {r['B']:.3f} | {r['E']:.3f} | {r['E_prime']:.3f} | "
                                 f"{r['center']:.3f} | {r['center_max']:.3f} | {r['center_rep']:.3f} | {r['center_rep_max']:.3f} |")
            lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b"))
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--md", type=Path, required=True)
    a = ap.parse_args()
    for p in (a.json, a.md):
        if p.exists():
            raise SystemExit(f"{p} exists; refusing to overwrite")
    rows, files = summarize(a.runs)
    script = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    a.json.write_text(json.dumps(dict(script_sha256=script, min_freq=MIN_FREQ, inputs=files, rows=rows), indent=1))
    a.md.write_text(render(rows, a.json) + "\n")


if __name__ == "__main__":
    main()
