#!/usr/bin/env python
"""Phase 0b report: copy-pair differentiation, veto conditions V1 / V2 (docs/PLAN.md, plan v2.4 2b-2c).

Reads <runs>/seed*/divergence/<branch>__<ckpt>__<probe>.npz from scripts/p0b_divergence.py.
Effective pair: both copies active (activation > 0) on >= 1% of probe tokens, secondary output
contribution min_c s_c / sum_c s_c >= 0.2 with s_c = |v_c| std(a_c), and D finite.
  V1 (per seed): in the center branch at +0.7B, fewer than 1% of effective pairs have D > 0.2.
  V2 (per seed): center and center replicate at +0.7B; mother set = pairs effective in both; per layer,
      S_c, S_r = mother pairs with D > 0.2; enrichment = |S_c & S_r| / (|S_c||S_r| / N_layer); layers with
      |S_c||S_r| = 0 are skipped; V2 holds if the median enrichment over layers is < 2 (no layer: not evaluable).
  Seed rule: a condition vetoes if it holds for both seeds; for one seed only, a third seed is needed and
      the majority over the three decides.
  V2 degeneracy flag (R5, does not change the decision): per layer the enrichment cannot exceed
      N_layer / max(|S_c|, |S_r|); if the median of that ceiling over layers is < 2, V2 holds whatever the data.
Decided on the FineWeb-Edu probe; the Pile probe is reported alongside. Descriptive sections (not part of
V1 / V2): branch comparisons, drift control (scripts/p0b_drift.py) and its confound check. Correlations
across pairs are computed within each layer and summarized by the median over layers (R5: pooling over
layers inflates them). Writes <out>/p0b_report.json/.md (<out> must not exist); the JSON records the sha256
of this script and of docs/PLAN.md at run time and the git HEAD, and the .md is rendered from the JSON.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from scipy.stats import rankdata, spearmanr

REPO = Path(__file__).resolve().parents[1]
GROW = 4578
FINAL = 15259
D_HI = 0.2
# floor on (1 - rho_1^2)(1 - rho_2^2) in drift_partial: below it (e.g. one copy with |rho| > 1 - 5e-9, or both
# with |rho| > 1 - 5e-5) the numerator c_12 - rho_1 rho_2 is of the size of the correlations' rounding error,
# and dividing by sqrt(den) < 1e-4 would amplify that error into the partial correlation
PARTIAL_DEN_MIN = 1e-8


def provenance(script: str | Path) -> dict:
    """sha256 of the running script and of docs/PLAN.md at run time, the git HEAD of the repo and the tracked
    files that differ from it (git status --porcelain)."""
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True).stdout
    return {"script": str(Path(script).resolve()), "script_sha256": sha(script),
            "plan_sha256": sha(REPO / "docs/PLAN.md"), "git_head": git("rev-parse", "HEAD").strip() or None,
            "git_modified": [s.strip() for s in git("status", "--porcelain", "--untracked-files=no").splitlines()]}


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


def seed_rule(holds: list[bool | None]) -> str:
    """Registered seed rule (2c): two seeds, veto if both hold and a third seed if one holds; three or more
    seeds, majority. One entry per seed with inputs (the caller leaves out seeds whose inputs are missing);
    None = the condition is not evaluable on that seed (V2: no layer with both D > 0.2 sets non-empty; V1: no
    effective pair). Such a seed makes the decision "不可评" (2c: V2 不可评时由 V1 决定) rather than "inputs
    missing", because running more seeds would not make it evaluable."""
    if any(h is None for h in holds):
        return "不可评"
    if len(holds) < 2:
        return "inputs missing"
    if len(holds) == 2:
        return "veto" if all(holds) else "third seed needed" if any(holds) else "no veto"
    k = sum(holds)
    return "veto" if 2 * k > len(holds) else "tie" if 2 * k == len(holds) else "no veto"


def layer_median_spearman(x: np.ndarray, y: np.ndarray, mask: np.ndarray) -> float | None:
    """x, y, mask: (n_layers, n). Spearman correlation of x and y over the masked pairs of each layer with
    more than 2 pairs; median over those layers."""
    rho = [spearmanr(x[l][mask[l]], y[l][mask[l]]).statistic for l in range(mask.shape[0]) if mask[l].sum() > 2]
    return float(np.median(rho)) if rho else None


def partial_spearman(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> float:
    """Spearman correlation of x and y with the rank of z regressed out of both (1-D arrays)."""
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    A = np.c_[np.ones_like(rz), rz]
    ex = rx - A @ np.linalg.lstsq(A, rx, rcond=None)[0]
    ey = ry - A @ np.linalg.lstsq(A, ry, rcond=None)[0]
    return float(np.corrcoef(ex, ey)[0, 1])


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
    ok = eff & np.isfinite(z["D_half0"]) & np.isfinite(z["D_half1"])
    return {"n_pairs": int(eff.size), "n_effective": int(eff.sum()),
            "frac_D_gt_0.2": float((d > D_HI).mean()) if len(d) else None,
            "median_D": float(np.median(d)) if len(d) else None,
            "split_half_spearman": None if rel is None else float(rel),
            "split_half_spearman_layer_median": layer_median_spearman(z["D_half0"], z["D_half1"], ok)}


def drift_partial(r1: np.ndarray, r2: np.ndarray, c: np.ndarray) -> np.ndarray:
    """Partial correlation of the two copies' drift given the parent, (c - r1 r2) / sqrt((1 - r1^2)(1 - r2^2)),
    clipped to [-1, 1]; NaN where a copy has (almost) not drifted, (1 - r1^2)(1 - r2^2) < PARTIAL_DEN_MIN, or
    an input is NaN."""
    r1, r2, c = (np.clip(v, -1, 1) for v in (r1, r2, c))
    den = (1 - r1 ** 2) * (1 - r2 ** 2)
    ok = den >= PARTIAL_DEN_MIN                    # False for NaN too
    with np.errstate(invalid="ignore", divide="ignore"):
        p = np.where(ok, (c - r1 * r2) / np.sqrt(np.where(ok, den, 1)), np.nan)
    return np.clip(p, -1, 1)


def confound(zc, zr, dc, dr, db, zg=None) -> dict:
    """Descriptive confound check (R5), center vs center_rep at one step, on pairs effective in both whose
    drift quantities are finite. Per layer: Spearman correlation of D across the two branches, and the same
    with the rank of 1 - rho_B^2 (the parent's own drift in B) regressed out; Spearman of D_center with
    1 - rho_B^2; the same two cross-branch correlations for decoupling U = 1 - partial correlation. Medians
    over layers. Atrophy: parents not effective in a branch; per layer the overlap enrichment
    |A_c & A_r| / (|A_c||A_r| / n), median over layers with both sets non-empty.
    R6 / T1 additions (appended fields; the fields above are unchanged): the cross-branch Spearman of D with
    the rank of a parent property regressed out instead of B drift, on the same pairs (those with the
    property finite), median over layers:
      freq_parent: the parent's activation frequency on the probe at the growth step (dc["freq_parent"] from
          scripts/p0b_drift.py; the same parent and probe in all three drift files);
      vnorm_parent: the parent's output-weight norm |v|, read as |v_1| + |v_2| of center right after growth
          (zg, its grown-step divergence file): copies v/2 +- eps with eps orthogonal to v and
          |eps| = eps_rel |v/2| per column, so the sum is |v| sqrt(1 + eps_rel^2), the same ranks as |v|.
          None without zg.
    T2 addition (appended after those): the same two controls for the cross-branch Spearman of U."""
    ec, er = effective(zc), effective(zr)
    uc, ur = (1 - drift_partial(d["rho_1"], d["rho_2"], d["c_12"]) for d in (dc, dr))
    bdrift = 1 - np.clip(db["rho_1"], -1, 1) ** 2
    m = ec & er & np.isfinite(bdrift) & np.isfinite(uc) & np.isfinite(ur)
    out = {k: [] for k in ("D", "D_given_B", "Dc_vs_B", "U", "U_given_B", "atrophy_enrichment")}
    parent = {"D_given_freq_parent": dc["freq_parent"],
              "D_given_vnorm_parent": None if zg is None else zg["vnorm_a"] + zg["vnorm_b"]}
    extra = {k: [] for k in parent} | {k.replace("D_", "U_", 1): [] for k in parent}
    for l in range(m.shape[0]):
        k = m[l]
        if k.sum() > 2:
            Dc, Dr, B, Uc, Ur = zc["D"][l][k], zr["D"][l][k], bdrift[l][k], uc[l][k], ur[l][k]
            out["D"].append(spearmanr(Dc, Dr).statistic)
            out["D_given_B"].append(partial_spearman(Dc, Dr, B))
            out["Dc_vs_B"].append(spearmanr(Dc, B).statistic)
            out["U"].append(spearmanr(Uc, Ur).statistic)
            out["U_given_B"].append(partial_spearman(Uc, Ur, B))
            for name, z in parent.items():
                if z is not None and (kz := k & np.isfinite(z[l])).sum() > 2:
                    extra[name].append(partial_spearman(zc["D"][l][kz], zr["D"][l][kz], z[l][kz]))
                    extra[name.replace("D_", "U_", 1)].append(partial_spearman(uc[l][kz], ur[l][kz], z[l][kz]))
        ac, ar = ~ec[l], ~er[l]
        if ac.sum() * ar.sum() > 0:
            out["atrophy_enrichment"].append(float((ac & ar).sum() / (ac.sum() * ar.sum() / ac.size)))
    res = {f"spearman_{k}_layer_median": (float(np.median(v)) if v else None) for k, v in out.items()
           if k != "atrophy_enrichment"}
    res.update({"n": int(m.sum()), "n_atrophied": [int((~ec).sum()), int((~er).sum())],
                "atrophy_enrichment_layer_median": float(np.median(out["atrophy_enrichment"]))
                if out["atrophy_enrichment"] else None})
    res.update({f"spearman_{k}_layer_median": (float(np.median(v)) if v else None) for k, v in extra.items()})
    return res


def drift_summary(dz, eff: np.ndarray, dz_b) -> dict:
    """Descriptive drift control (scripts/p0b_drift.py), not part of V1 / V2. On the effective pairs of a
    split branch (eff, from its divergence file at the same step): medians of rho_1, rho_2 (each copy vs the
    parent at the growth step), c_12 (copy vs copy; D = 1 - c_12), rho_1 rho_2 (c_12 under independent drift)
    and the partial correlation of the two copies' drift; the D > 0.2 share observed and predicted by
    independent drift (1 - rho_1 rho_2 > 0.2). B (dz_b): the same parents' own drift rho_B, and the share
    predicted if both copies drifted independently as much as an unsplit neuron (1 - rho_B^2 > 0.2)."""
    m = eff & np.isfinite(dz["rho_1"]) & np.isfinite(dz["rho_2"]) & np.isfinite(dz["c_12"])
    r1, r2, c = (np.clip(dz[k][m], -1, 1) for k in ("rho_1", "rho_2", "c_12"))
    prod = r1 * r2
    partial = drift_partial(r1, r2, c)
    out = {"n": int(m.sum()), "n_partial": int(np.isfinite(partial).sum()),
           "median_rho_1": float(np.median(r1)), "median_rho_2": float(np.median(r2)),
           "median_c_12": float(np.median(c)), "median_rho1_rho2": float(np.median(prod)),
           "median_partial": float(np.nanmedian(partial)) if np.isfinite(partial).any() else None,
           "frac_D_gt_0.2": float(np.mean(1 - c > D_HI)),
           "frac_indep_pred_gt_0.2": float(np.mean(1 - prod > D_HI)), "median_rho_B": None, "frac_B_pred_gt_0.2": None}
    if dz_b is not None:
        rb = dz_b["rho_1"][m]
        rb = np.clip(rb[np.isfinite(rb)], -1, 1)
        out["median_rho_B"] = float(np.median(rb))
        out["frac_B_pred_gt_0.2"] = float(np.mean(1 - rb ** 2 > D_HI))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b"))
    ap.add_argument("--probes", nargs="+", default=["probe_fineweb_edu_10M", "probe_pile_val_10M"])
    ap.add_argument("--out", type=Path, required=True, help="new directory for p0b_report.json / .md")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"{args.out} exists; refusing to overwrite")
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
                ceil = compare(zc, zr)["enrichment_ceiling_median"]
                seed["V2"][probe] = {"median_enrichment": med, "per_layer": per_layer,
                                     "holds": None if med is None else bool(med < 2), "ceiling_median": ceil,
                                     "degenerate": None if ceil is None else bool(ceil < 2)}
        drift = sd / "drift"
        if drift.exists():
            seed["drift"], seed["confound"] = {}, {}
            for probe in args.probes:
                seed["drift"][probe] = {}
                for b in ("center", "center_rep"):
                    per = {}
                    for s in steps:
                        dz, zd = load(drift, b, s, probe), load(div, b, s, probe)
                        if dz is not None and zd is not None:
                            per[s] = drift_summary(dz, effective(zd), load(drift, "B", s, probe))
                    seed["drift"][probe][b] = per
                conf = {}
                zg = div / f"center__grown_step{GROW:06d}__{probe}.npz"     # parent output norms
                zg = np.load(zg) if zg.exists() else None
                for s in steps:
                    zs = [load(div, "center", s, probe), load(div, "center_rep", s, probe)]
                    ds = [load(drift, b, s, probe) for b in ("center", "center_rep", "B")]
                    if all(x is not None for x in zs + ds):
                        conf[s] = confound(*zs, *ds, zg)
                seed["confound"][probe] = conf
        rep["seeds"][sd.name] = seed
    dp = args.probes[0]
    for cond in ("V1", "V2"):
        # a seed without an entry for the decision probe has missing inputs and is left out; an entry with
        # holds None (not evaluable) is kept, so seed_rule can report it as such
        h = [s[cond][dp]["holds"] for s in rep["seeds"].values() if dp in s[cond]]
        rep[f"{cond}_decision"] = seed_rule(h)
    rep["V2_degenerate_seeds"] = [n for n, s in rep["seeds"].items() if s["V2"].get(dp, {}).get("degenerate")]
    rep["provenance"] = provenance(__file__) | {"runs": str(args.runs.resolve())}
    text = json.dumps(rep, indent=1)
    md = render(json.loads(text))
    args.out.mkdir(parents=True)
    (args.out / "p0b_report.json").write_text(text)
    (args.out / "p0b_report.md").write_text(md)
    print(md)


def render(r: dict) -> str:
    f = lambda x, p=3: "—" if x is None else (f"{x:.{p}f}" if isinstance(x, float) else str(x))
    pv = r.get("provenance") or {}
    L = ["# Phase 0b：副本对分化与否决条件", "", "由 scripts/analyze_p0b.py 从 p0b_report.json 生成。判定探针："
         + r["decision_probe"] + "。", ""]
    if pv:
        L += [f"- 脚本 SHA-256 `{pv['script_sha256']}`；运行时 PLAN SHA-256 `{pv['plan_sha256']}`；"
              f"git HEAD `{pv['git_head']}`（与 HEAD 不同的已跟踪文件：{', '.join(pv['git_modified']) or '无'}）", ""]
    L += [f"- V1 判定：{r['V1_decision']}", f"- V2 判定：{r['V2_decision']}",
         f"- V2 退化（富集倍数上限的层间中位数 < 2，V2 必然成立；不改判定）的种子：{', '.join(r.get('V2_degenerate_seeds', [])) or '无'}",
         "", "以下跨对相关均为层内计算、取层间中位数。", ""]
    for name, s in r["seeds"].items():
        L.append(f"## {name}")
        for probe, v in s["V1"].items():
            L.append(f"- V1（{probe}）：D>0.2 的有效对比例 {f(v['frac_D_gt_0.2'], 4)}，成立：{v['holds']}")
        for probe, v in s["V2"].items():
            L.append(f"- V2（{probe}）：富集倍数层间中位数 {f(v['median_enrichment'], 2)}，成立：{v['holds']}；"
                     f"该比值可能的上限（层间中位数）{f(v.get('ceiling_median'), 2)}；退化：{v.get('degenerate')}")
        for probe, d in s.get("compare_with_center", {}).items():
            L += ["", f"**描述（不改判定）：各分支与 center 的比较，{probe}**", "",
                  "| 分支 | step | 共同有效对 | D>0.2 比例（center / 分支） | 富集倍数中位数 | 其上限 | 层内 Spearman 中位数 |",
                  "|---|---:|---:|---|---:|---:|---:|"]
            for b, per in d.items():
                for st, x in per.items():
                    fr = x["frac_D_gt_0.2"]
                    L.append(f"| {b} | {st} | {x['n_mother']:,} | {f(fr[0], 4)} / {f(fr[1], 4)} | "
                             f"{f(x['enrichment_median'], 2)} | {f(x['enrichment_ceiling_median'], 2)} | "
                             f"{f(x['spearman_layer_median'])} |")
        for probe, dd in s.get("drift", {}).items():
            if not any(dd.values()):
                continue
            L += ["", f"**描述（不改判定）：漂移对照，{probe}，各分支自身的有效对**（ρ₁、ρ₂：两副本各自与扩容时母体的相关；"
                  "c₁₂：两副本之间的相关，D = 1 − c₁₂；独立漂移时 c₁₂ = ρ₁ρ₂；偏相关 = (c₁₂ − ρ₁ρ₂) / √((1 − ρ₁²)(1 − ρ₂²))，"
                  "解耦度 U = 1 − 偏相关；ρ_B：B 组同一母体神经元自身的漂移）", "",
                  "| 分支 | step | 对数 | ρ₁ / ρ₂ 中位数 | c₁₂ 中位数 | ρ₁ρ₂ 中位数 | 偏相关中位数 | D>0.2 比例：实测 / 独立漂移预测 / 按 B 漂移预测 | ρ_B 中位数 |",
                  "|---|---:|---:|---|---:|---:|---:|---|---:|"]
            for b, per in dd.items():
                for st, x in per.items():
                    L.append(f"| {b} | {st} | {x['n']:,} | {f(x['median_rho_1'])} / {f(x['median_rho_2'])} | "
                             f"{f(x['median_c_12'])} | {f(x['median_rho1_rho2'])} | {f(x['median_partial'])} | "
                             f"{f(x['frac_D_gt_0.2'], 4)} / {f(x['frac_indep_pred_gt_0.2'], 4)} / {f(x['frac_B_pred_gt_0.2'], 4)} | "
                             f"{f(x['median_rho_B'])} |")
        for probe, cc in s.get("confound", {}).items():
            if not cc:
                continue
            L += ["", f"**描述（不改判定）：混淆检验，{probe}，center 与 center_rep 的共同有效对**（B 漂移 = 1 − ρ_B²；"
                  "控制 = 两边的秩各自对 B 漂移的秩回归后取残差相关；萎缩 = 母体在该分支不是有效对；"
                  "控制母体激活频率、控制母体输出范数：同样的偏 Spearman，控制量换成母体在扩容步、同一探针上的激活频率"
                  "（漂移文件的 freq_parent），或母体输出权重范数（取 center 扩容即刻两副本输出范数之和 = ‖v‖√(1+ε²)，"
                  "秩与 ‖v‖ 相同；无扩容即刻文件时记 —）；这两列只对 D）", "",
                  "| step | 对数 | D 跨分支 Spearman | 控制 B 漂移后 | 控制母体激活频率后 | 控制母体输出范数后 | D_center 与 B 漂移的 Spearman | U 跨分支 Spearman | 控制 B 漂移后 | 萎缩数 center / rep | 萎缩重叠富集倍数 |",
                  "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|"]
            for st, x in cc.items():
                L.append(f"| {st} | {x['n']:,} | {f(x['spearman_D_layer_median'])} | {f(x['spearman_D_given_B_layer_median'])} | "
                         f"{f(x.get('spearman_D_given_freq_parent_layer_median'))} | "
                         f"{f(x.get('spearman_D_given_vnorm_parent_layer_median'))} | "
                         f"{f(x['spearman_Dc_vs_B_layer_median'])} | {f(x['spearman_U_layer_median'])} | "
                         f"{f(x['spearman_U_given_B_layer_median'])} | {x['n_atrophied'][0]:,} / {x['n_atrophied'][1]:,} | "
                         f"{f(x['atrophy_enrichment_layer_median'], 1)} |")
            if any("spearman_U_given_freq_parent_layer_median" in x for x in cc.values()):   # T2 addition
                L += ["", f"**描述（不改判定）：解耦度 U 的母体属性控制，{probe}**（上表的 D 只列了这两项控制，"
                      "此表对 U 做同样两项：同一批共同有效对、同样的偏 Spearman 与控制量）", "",
                      "| step | 对数 | U 跨分支 Spearman | 控制 B 漂移后 | 控制母体激活频率后 | 控制母体输出范数后 |",
                      "|---:|---:|---:|---:|---:|---:|"]
                for st, x in cc.items():
                    L.append(f"| {st} | {x['n']:,} | {f(x['spearman_U_layer_median'])} | "
                             f"{f(x['spearman_U_given_B_layer_median'])} | "
                             f"{f(x.get('spearman_U_given_freq_parent_layer_median'))} | "
                             f"{f(x.get('spearman_U_given_vnorm_parent_layer_median'))} |")
        for probe, d in s["describe"].items():
            L += ["", f"**{probe}**", "", "| 分支 | step | 有效对 / 全部 | D>0.2 比例 | D 中位数 | 分半 Spearman（层内中位数） |",
                  "|---|---:|---|---:|---:|---:|"]
            for b, per in d.items():
                for st, x in per.items():
                    L.append(f"| {b} | {st} | {x['n_effective']:,} / {x['n_pairs']:,} | {f(x['frac_D_gt_0.2'], 4)} | "
                             f"{f(x['median_D'], 4)} | {f(x.get('split_half_spearman_layer_median'))} |")
        L.append("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
