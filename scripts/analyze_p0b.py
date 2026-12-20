#!/usr/bin/env python
"""Phase 0b report: copy-pair differentiation, veto conditions V1 / V2 (docs/PLAN.md, plan v2.4 2b-2c).

Reads <runs>/seed*/divergence/<branch>__<ckpt>__<probe>.npz from scripts/p0b_divergence.py.
Effective pair: both copies active (activation > 0) on >= 1% of probe tokens, secondary output
contribution min_c s_c / sum_c s_c >= 0.2 with s_c = |v_c| std(a_c), and D finite.
  V1 (per seed): in the center branch at +0.7B, fewer than 1% of effective pairs have D > 0.2.
  V2 (per seed): center and center replicate at +0.7B; mother set = pairs effective in both; per layer,
      S_c, S_r = mother pairs with D > 0.2; enrichment = |S_c & S_r| / (|S_c||S_r| / N_layer); layers with
      |S_c||S_r| = 0 are skipped; V2 holds if the median enrichment over layers is < 2 (no layer: not evaluable).
  Seed rule: a condition vetoes if it holds for both seeds; for one seed only, a third seed is needed.
Decided on the FineWeb-Edu probe; the Pile probe is reported alongside. Writes <runs>/p0b_report.json/.md.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

FINAL = 15259
D_HI = 0.2


def effective(z) -> np.ndarray:
    s_a, s_b = z["vnorm_a"] * z["std_a"], z["vnorm_b"] * z["std_b"]
    with np.errstate(invalid="ignore", divide="ignore"):
        secondary = np.minimum(s_a, s_b) / (s_a + s_b)
    return (z["freq_a"] >= 0.01) & (z["freq_b"] >= 0.01) & (secondary >= 0.2) & np.isfinite(z["D"])


def load(div: Path, branch: str, step: int, probe: str):
    f = div / f"{branch}__step{step:06d}__{probe}.npz"
    return np.load(f) if f.exists() else None


def v2_enrichment(zc, zr) -> tuple[float | None, list]:
    mother = effective(zc) & effective(zr)
    per_layer = []
    for layer in range(mother.shape[0]):
        m = mother[layer]
        sc, sr = m & (zc["D"][layer] > D_HI), m & (zr["D"][layer] > D_HI)
        n = int(m.sum())
        if sc.sum() * sr.sum() == 0:
            per_layer.append(None)
            continue
        per_layer.append(float((sc & sr).sum() / (sc.sum() * sr.sum() / n)))
    vals = [v for v in per_layer if v is not None]
    return (float(np.median(vals)) if vals else None), per_layer


def compare(z1, z2) -> dict:
    """Descriptive (not part of V1 / V2): two branches of one seed at one step, on pairs effective in both.

    Per layer: enrichment |S1 & S2| / (|S1||S2| / N) of the D > 0.2 sets, its ceiling N / max(|S1|, |S2|)
    (the overlap cannot exceed the smaller set), and the Spearman correlation of D. Medians over layers;
    also the Spearman correlation pooled over layers.
    """
    mother = effective(z1) & effective(z2)
    enr, ceil, rho = [], [], []
    for layer in range(mother.shape[0]):
        m = mother[layer]
        n = int(m.sum())
        s1, s2 = m & (z1["D"][layer] > D_HI), m & (z2["D"][layer] > D_HI)
        if s1.sum() * s2.sum() > 0:
            enr.append(float((s1 & s2).sum() / (s1.sum() * s2.sum() / n)))
            ceil.append(n / max(int(s1.sum()), int(s2.sum())))
        if n > 2:
            rho.append(float(spearmanr(z1["D"][layer][m], z2["D"][layer][m]).statistic))
    d1, d2 = z1["D"][mother], z2["D"][mother]
    med = lambda v: float(np.median(v)) if v else None
    return {"n_mother": int(mother.sum()),
            "frac_D_gt_0.2": [float((d1 > D_HI).mean()), float((d2 > D_HI).mean())] if len(d1) else [None, None],
            "enrichment_median": med(enr), "enrichment_ceiling_median": med(ceil),
            "spearman_layer_median": med(rho),
            "spearman_pooled": float(spearmanr(d1, d2).statistic) if len(d1) > 2 else None}


def describe(z) -> dict:
    eff = effective(z)
    d = z["D"][eff]
    rel = spearmanr(z["D_half0"][eff], z["D_half1"][eff]).statistic if eff.sum() > 2 else None
    return {"n_pairs": int(eff.size), "n_effective": int(eff.sum()),
            "frac_D_gt_0.2": float((d > D_HI).mean()) if len(d) else None,
            "median_D": float(np.median(d)) if len(d) else None,
            "split_half_spearman": None if rel is None else float(rel)}


def drift_summary(dz, eff: np.ndarray, dz_b) -> dict:
    """Descriptive drift control (scripts/p0b_drift.py), not part of V1 / V2. On the effective pairs of a
    split branch (eff, from its divergence file at the same step): medians of rho_1, rho_2 (each copy vs the
    parent at the growth step), c_12 (copy vs copy; D = 1 - c_12), rho_1 rho_2 (c_12 under independent drift)
    and the partial correlation of the two copies' drift; the D > 0.2 share observed and predicted by
    independent drift (1 - rho_1 rho_2 > 0.2). B (dz_b): the same parents' own drift rho_B, and the share
    predicted if both copies drifted independently as much as an unsplit neuron (1 - rho_B^2 > 0.2)."""
    r1, r2, c = dz["rho_1"], dz["rho_2"], dz["c_12"]
    m = eff & np.isfinite(r1) & np.isfinite(r2) & np.isfinite(c)
    r1, r2, c = r1[m], r2[m], c[m]
    prod = r1 * r2
    with np.errstate(invalid="ignore", divide="ignore"):
        partial = (c - prod) / np.sqrt((1 - r1 ** 2) * (1 - r2 ** 2))
    out = {"n": int(m.sum()), "median_rho_1": float(np.median(r1)), "median_rho_2": float(np.median(r2)),
           "median_c_12": float(np.median(c)), "median_rho1_rho2": float(np.median(prod)),
           "median_partial": float(np.nanmedian(partial)), "frac_D_gt_0.2": float(np.mean(1 - c > D_HI)),
           "frac_indep_pred_gt_0.2": float(np.mean(1 - prod > D_HI)), "median_rho_B": None, "frac_B_pred_gt_0.2": None}
    if dz_b is not None:
        rb = dz_b["rho_1"][m]
        rb = rb[np.isfinite(rb)]
        out["median_rho_B"] = float(np.median(rb))
        out["frac_B_pred_gt_0.2"] = float(np.mean(1 - rb ** 2 > D_HI))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b"))
    ap.add_argument("--probes", nargs="+", default=["probe_fineweb_edu_10M", "probe_pile_val_10M"])
    args = ap.parse_args()
    rep = {"seeds": {}, "decision_probe": args.probes[0]}
    for sd in sorted(args.runs.glob("seed*")):
        div = sd / "divergence"
        if not div.exists():
            continue
        # checkpoint stems: step015259 (analysis checkpoints) or grown_step004578 (right after growth)
        steps = sorted({int(re.search(r"step(\d+)", f.name.split("__")[1]).group(1)) for f in div.glob("*.npz")
                        if f.name.split("__")[1].startswith("step")})
        branches = sorted({f.name.split("__")[0] for f in div.glob("*.npz")})
        seed = {"describe": {}, "V1": {}, "V2": {}, "compare_with_center": {}}
        for probe in args.probes:
            seed["describe"][probe] = {b: {s: describe(z) for s in steps if (z := load(div, b, s, probe)) is not None}
                                       for b in branches}
            seed["compare_with_center"][probe] = {
                b: {s: compare(zc_s, zb) for s in steps
                    if (zc_s := load(div, "center", s, probe)) is not None and (zb := load(div, b, s, probe)) is not None}
                for b in branches if b != "center"}
            zc, zr = load(div, "center", FINAL, probe), load(div, "center_rep", FINAL, probe)
            if zc is not None:
                frac = describe(zc)["frac_D_gt_0.2"]
                seed["V1"][probe] = {"frac_D_gt_0.2": frac, "holds": None if frac is None else bool(frac < 0.01)}
            if zc is not None and zr is not None:
                med, per_layer = v2_enrichment(zc, zr)
                seed["V2"][probe] = {"median_enrichment": med, "per_layer": per_layer,
                                     "holds": None if med is None else bool(med < 2),
                                     "ceiling_median": compare(zc, zr)["enrichment_ceiling_median"]}
        drift = sd / "drift"
        if drift.exists():
            probe = args.probes[0]
            seed["drift"] = {}
            for b in ("center", "center_rep"):
                per = {}
                for s in steps:
                    f, fb = (drift / f"{b}__step{s:06d}__{probe}.npz"), (drift / f"B__step{s:06d}__{probe}.npz")
                    zd = load(div, b, s, probe)
                    if f.exists() and zd is not None:
                        per[s] = drift_summary(np.load(f), effective(zd), np.load(fb) if fb.exists() else None)
                seed["drift"][b] = per
        rep["seeds"][sd.name] = seed
    dp = args.probes[0]
    for cond in ("V1", "V2"):
        h = [s[cond].get(dp, {}).get("holds") for s in rep["seeds"].values()]
        h = [x for x in h if x is not None]
        rep[f"{cond}_decision"] = ("inputs missing" if len(h) < 2 else
                                   "veto" if all(h) else "third seed needed" if any(h) else "no veto")
    (args.runs / "p0b_report.json").write_text(json.dumps(rep, indent=1))
    (args.runs / "p0b_report.md").write_text(render(rep))
    print(render(rep))


def render(r: dict) -> str:
    f = lambda x, p=3: "—" if x is None else (f"{x:.{p}f}" if isinstance(x, float) else str(x))
    L = ["# Phase 0b：副本对分化与否决条件", "", "由 scripts/analyze_p0b.py 从 p0b_report.json 生成。判定探针："
         + r["decision_probe"] + "。", "", f"- V1 判定：{r['V1_decision']}", f"- V2 判定：{r['V2_decision']}", ""]
    for name, s in r["seeds"].items():
        L.append(f"## {name}")
        for probe, v in s["V1"].items():
            L.append(f"- V1（{probe}）：D>0.2 的有效对比例 {f(v['frac_D_gt_0.2'], 4)}，成立：{v['holds']}")
        for probe, v in s["V2"].items():
            L.append(f"- V2（{probe}）：富集倍数层间中位数 {f(v['median_enrichment'], 2)}，成立：{v['holds']}；"
                     f"该比值可能的上限（层间中位数）{f(v.get('ceiling_median'), 2)}")
        for probe, d in s.get("compare_with_center", {}).items():
            L += ["", f"**描述（不改判定）：各分支与 center 的比较，{probe}**", "",
                  "| 分支 | step | 共同有效对 | D>0.2 比例（center / 分支） | 富集倍数中位数 | 其上限 | 层内 Spearman 中位数 | 合并 Spearman |",
                  "|---|---:|---:|---|---:|---:|---:|---:|"]
            for b, per in d.items():
                for st, x in per.items():
                    fr = x["frac_D_gt_0.2"]
                    L.append(f"| {b} | {st} | {x['n_mother']:,} | {f(fr[0], 4)} / {f(fr[1], 4)} | "
                             f"{f(x['enrichment_median'], 2)} | {f(x['enrichment_ceiling_median'], 2)} | "
                             f"{f(x['spearman_layer_median'])} | {f(x['spearman_pooled'])} |")
        if s.get("drift"):
            L += ["", f"**描述（不改判定）：漂移对照，{r['decision_probe']}，center 的有效对**（ρ₁、ρ₂：两副本各自与扩容时母体的相关；"
                  "c₁₂：两副本之间的相关，D = 1 − c₁₂；独立漂移时 c₁₂ = ρ₁ρ₂；ρ_B：B 组同一母体神经元自身的漂移）", "",
                  "| 分支 | step | 对数 | ρ₁ / ρ₂ 中位数 | c₁₂ 中位数 | ρ₁ρ₂ 中位数 | 偏相关中位数 | D>0.2 比例：实测 / 独立漂移预测 / 按 B 漂移预测 | ρ_B 中位数 |",
                  "|---|---:|---:|---|---:|---:|---:|---|---:|"]
            for b, per in s["drift"].items():
                for st, x in per.items():
                    L.append(f"| {b} | {st} | {x['n']:,} | {f(x['median_rho_1'])} / {f(x['median_rho_2'])} | "
                             f"{f(x['median_c_12'])} | {f(x['median_rho1_rho2'])} | {f(x['median_partial'])} | "
                             f"{f(x['frac_D_gt_0.2'], 4)} / {f(x['frac_indep_pred_gt_0.2'], 4)} / {f(x['frac_B_pred_gt_0.2'], 4)} | "
                             f"{f(x['median_rho_B'])} |")
        for probe, d in s["describe"].items():
            L += ["", f"**{probe}**", "", "| 分支 | step | 有效对 / 全部 | D>0.2 比例 | D 中位数 | 分半 Spearman |",
                  "|---|---:|---|---:|---:|---:|"]
            for b, per in d.items():
                for st, x in per.items():
                    L.append(f"| {b} | {st} | {x['n_effective']:,} / {x['n_pairs']:,} | {f(x['frac_D_gt_0.2'], 4)} | "
                             f"{f(x['median_D'], 4)} | {f(x['split_half_spearman'])} |")
        L.append("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
