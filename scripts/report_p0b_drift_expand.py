"""Descriptive drift of old units in the width-expansion controls (R6 pilot item).

For each seed, probe and step, the median correlation between a unit at that
step and its parent at the growth step (trunk step 4578), over parents active
on at least 1% of probe tokens (freq_parent >= 0.01):
  B: same neuron (rho_B); E, E_prime: old unit j (new units have no parent);
  center, center_rep: both copies pooled, and the better-tracking copy (max); and the copies' sum a1 + a2,
  Corr(a1 + a2, p) = (rho_1 s_1 + rho_2 s_2) / sqrt(s_1^2 + s_2^2 + 2 c_12 s_1 s_2), exact per pair: rho_1, rho_2
  and c_12 = Corr(a1, a2) from the drift file, the copies' standard deviations s_1, s_2 from the divergence file
  of the same seed, branch, step and probe (runs/p0b/seed*/divergence, p0b_divergence.py). The two files must
  agree on the token count and on the copies' correlation (c_12 = 1 - D: the same activations), else stop.
Inputs are the p0b_drift.py outputs in runs/p0b/seed*/drift and drift_expand. The parent's activation frequency
and the token count must be the same in every file of a seed and probe (one parent, one probe).
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np

STEPS = (4731, 5341, 6104, 7630, 10682, 12207, 15259)
PROBES = ("probe_fineweb_edu_10M", "probe_pile_val_10M")
BRANCHES = ("B", "E", "E_prime", "center", "center_rep")
MIN_FREQ = 0.01
C12_TOL = 1e-12        # drift c_12 against 1 - D of the divergence file (float64 round-off only)
REPO = Path(__file__).resolve().parents[1]


def load(runs: Path, seed: int, branch: str, step: int, probe: str):
    sub = "drift_expand" if branch in ("E", "E_prime") else "drift"
    f = runs / f"seed{seed}" / sub / f"{branch}__step{step:06d}__{probe}.npz"
    with np.load(f) as z:
        return {k: z[k] for k in z.files}, f


def load_divergence(runs: Path, seed: int, branch: str, step: int, probe: str):
    f = runs / f"seed{seed}" / "divergence" / f"{branch}__step{step:06d}__{probe}.npz"
    with np.load(f) as z:
        return {k: z[k] for k in z.files}, f


def sum_corr(rho_1, rho_2, s_1, s_2, c_12):
    """Corr(a1 + a2, p) from rho_c = Corr(a_c, p), the standard deviations s_c of a_c and c_12 = Corr(a1, a2).
    A constant copy (s_c = 0; its rho_c and c_12 undefined) adds a constant: the other copy's rho. The variance of
    the sum is clipped at 0 against round-off; a sum of zero variance (both copies constant, or c_12 = -1 with
    s_1 = s_2) is undefined (NaN)."""
    var = np.clip(s_1 ** 2 + s_2 ** 2 + 2 * c_12 * s_1 * s_2, 0, None)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(var > 0, (rho_1 * s_1 + rho_2 * s_2) / np.sqrt(var), np.nan)
    out = np.where((s_1 > 0) & (s_2 == 0), rho_1, out)
    return np.where((s_1 == 0) & (s_2 > 0), rho_2, out)


def check_same_source(z, d, f, fd, branch, step, probe, seed=None):
    """Drift file z (f) and divergence file d (fd) must come from the same checkpoint and probe tokens: the same
    token count, the copies' correlation c_12 = 1 - D to round-off (with the same undefined pairs), and, where the
    divergence file records its sources, this branch, step, probe and (given seed) seed directory. Neither file has
    a checkpoint hash."""
    if int(z["n_tokens"]) != int(d["n_tokens"]):
        raise ValueError(f"{f}: n_tokens {int(z['n_tokens'])}, but {fd}: {int(d['n_tokens'])}")
    c, c_div = z["c_12"], 1 - d["D"]
    if (c.shape != c_div.shape or not np.array_equal(np.isnan(c), np.isnan(c_div))
            or np.nanmax(np.abs(c - c_div), initial=0.0) > C12_TOL):
        raise ValueError(f"{f}: c_12 differs from 1 - D of {fd}: not the same checkpoint and probe tokens")
    if "ckpt_step" in d and (int(d["ckpt_step"]) != step or Path(str(d["ckpt_path"])).parent.name != branch
                             or Path(str(d["probe_path"])).stem != probe
                             or (seed is not None and Path(str(d["ckpt_path"])).parent.parent.name != f"seed{seed}")):
        raise ValueError(f"{fd}: records {d['ckpt_path']} (step {d['ckpt_step']}) and {d['probe_path']}")


def summarize(runs: Path):
    rows, files = [], {}
    for seed in (0, 1):
        for probe in PROBES:
            parent = None          # freq_parent and n_tokens of the first file of this seed and probe
            for step in STEPS:
                row = dict(seed=seed, probe=probe, step=step)
                for b in BRANCHES:
                    z, f = load(runs, seed, b, step, probe)
                    files[str(f)] = hashlib.sha256(f.read_bytes()).hexdigest()
                    if parent is None:
                        parent = z["freq_parent"], int(z["n_tokens"]), f
                    elif not (np.array_equal(z["freq_parent"], parent[0]) and int(z["n_tokens"]) == parent[1]):
                        raise ValueError(f"{f}: freq_parent or n_tokens differs from {parent[2]}")
                    keep = z["freq_parent"] >= MIN_FREQ
                    r1 = z["rho_1"][keep]
                    if b in ("center", "center_rep"):
                        r2 = z["rho_2"][keep]
                        row[b] = float(np.nanmedian(np.concatenate([r1, r2])))
                        row[b + "_max"] = float(np.nanmedian(np.fmax(r1, r2)))
                        d, fd = load_divergence(runs, seed, b, step, probe)
                        files[str(fd)] = hashlib.sha256(fd.read_bytes()).hexdigest()
                        check_same_source(z, d, f, fd, b, step, probe, seed)
                        s = sum_corr(r1, r2, d["std_a"][keep], d["std_b"][keep], z["c_12"][keep])
                        row[b + "_sum"] = float(np.nanmedian(s))
                        row["n_" + b] = int(np.isfinite(r1).sum() + np.isfinite(r2).sum())    # both copies
                        row["n_" + b + "_max"] = int(np.isfinite(np.fmax(r1, r2)).sum())
                        row["n_" + b + "_sum"] = int(np.isfinite(s).sum())
                    else:
                        row[b] = float(np.nanmedian(r1))
                        row["n_" + b] = int(np.isfinite(r1).sum())
                rows.append(row)
    return rows, files


def render(rows, out_json: Path) -> str:
    lines = ["# Phase 0b 扩容对照中旧单元的漂移（R6 试算项，描述）", "",
             "表中为某步单元与扩容时（第 4,578 步）母体的激活相关的中位数，只取母体在探针上激活频率 ≥1% 的单元。",
             "B 为同一神经元；E、E′ 为旧单元 j（新单元没有母体）；center、center_rep 为两个副本合并取中位数，“较高副本”为每对中相关较高的那一个。",
             "数据来自 `scripts/p0b_drift.py` 的输出，由 `scripts/report_p0b_drift_expand.py` 生成，结果 JSON：`" + str(out_json) + "`。",
             "“副本和”为两副本激活之和 a₁+a₂ 与母体的相关，逐对精确计算：(ρ₁σ₁+ρ₂σ₂)/√(σ₁²+σ₂²+2c₁₂σ₁σ₂)。"
             "ρ₁、ρ₂ 为两副本各自与母体的相关，c₁₂ 为两副本间的相关，均取自漂移文件；σ₁、σ₂ 为两副本激活的标准差，"
             "取自同一步、同一探针的分化文件（`runs/p0b/seed*/divergence`，`scripts/p0b_divergence.py`）。"
             f"两种文件的词元数须相同，漂移文件的 c₁₂ 与分化文件的 1−D 之差须 ≤ {C12_TOL:g}，否则停止。", ""]
    for probe in PROBES:
        for seed in (0, 1):
            lines += [f"## {probe}，种子 {seed}", "",
                      "| 步 | B | E 旧单元 | E′ 旧单元 | center 副本 | center 较高副本 | center_rep 副本 | center_rep 较高副本 "
                      "| center 副本和 | center_rep 副本和 |",
                      "|---|---|---|---|---|---|---|---|---|---|"]
            for r in rows:
                if r["seed"] == seed and r["probe"] == probe:
                    lines.append(f"| {r['step']:,} | {r['B']:.3f} | {r['E']:.3f} | {r['E_prime']:.3f} | "
                                 f"{r['center']:.3f} | {r['center_max']:.3f} | {r['center_rep']:.3f} | {r['center_rep_max']:.3f} | "
                                 f"{r['center_sum']:.3f} | {r['center_rep_sum']:.3f} |")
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
    plan = hashlib.sha256((REPO / "docs/PLAN.md").read_bytes()).hexdigest()
    head = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True,
                          check=True).stdout.strip()
    modified = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--untracked-files=no"],
                              capture_output=True, text=True, check=True).stdout.splitlines()
    a.json.write_text(json.dumps(dict(script_sha256=script, plan_sha256=plan, git_head=head, git_modified=modified,
                                      min_freq=MIN_FREQ,
                                      c12_tol=C12_TOL, inputs=files, rows=rows), indent=1))
    a.md.write_text(render(rows, a.json) + "\n")


if __name__ == "__main__":
    main()
