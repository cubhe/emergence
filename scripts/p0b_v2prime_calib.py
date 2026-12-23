#!/usr/bin/env python
"""PLAN 2m: inputs for the V2' thresholds of the v2.5 draft (section 2) from existing seed 0/1 outputs; CPU only.

Descriptive; it sets nothing and decides nothing (V2' is judged on seed 2 only).

甲 (direction) is read from the 2g analysis JSON (runs/p0b_direction_20261220/an/result.json), not recomputed: (A,R) at
5341 / 10682 / 15259, S_w and S_a (observed, one-sided permutation p), and |cos(dv_perp)|, |cos(dw_perp)|, |Corr(r)|
(observed, null median, null q99, p; pooled over layers and per layer). Magnitude M = observed - null median; the null
median is the location of a folded random cosine / correlation, so M >= k x floor means observed >= (k + 1) x floor.

乙 (ranking) is computed here: U_i = 1 - r_i (analyze_p0b.drift_partial) in center vs center_rep, on pairs effective in
both branches at that step (analyze_p0b.effective on each step's divergence files) with finite drift quantities and
covariates, within-layer partial Spearman with the ranks of (1 - rho_B^2, parent activation frequency, parent output
norm) regressed out jointly (least squares with intercept on an SVD basis with rank truncation), median over layers; a
second version adds E's old-unit drift 1 - rho_E1^2 (drift_expand). Steps 4731, 5341, 6104, 7630, 10682, 12207, 15259.
Verification: with one covariate at a time, the same code must reproduce analyze_p0b.confound (computed now) and the
archived 2c report (runs/p0b/report_20261220_u/p0b_report.json) within TOL at every step, else stop; input files must
agree on the token count and the parent frequency, and the drift c_12 must equal 1 - D of the divergence file.
Permutation null (Freedman-Lane): residualise both ranks on the covariates, permute center_rep's residuals over the pairs,
residualise again, correlate; N_PERM times, default_rng([0, seed, step, version index]); statistic = median over layers.

Threshold inputs (draft rule theta = max(0.5 x the smaller seed value, theta_floor), theta_floor = k x the permutation
floor, k open): for each statistic 0.5 x min over seeds at 15259, and theta for k in K_FLOOR, with floor = the larger
seed's null median for the 甲 magnitudes (also listed: the null's own spread q99 - median) and the larger seed's null q99
for 乙; also one shared theta_dir over the three 甲 magnitudes. Counts at or above each theta are given separately for
15259 (seed-level pooled values and layer cells) and for the earlier steps. Degeneracy inputs: per layer and step, the
common effective pairs, the pairs used, and the within-layer variance and median of U in each branch.
Usage: p0b_v2prime_calib.py --out OUT_DIR --report REPORT.md [--check-only]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_p0b as ab  # noqa: E402
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402

RUNS = Path("/global/scratch/users/cubhe/emergence/runs/p0b")
DIRECTION = Path("/global/scratch/users/cubhe/emergence/runs/p0b_direction_20261220/an/result.json")
ARCHIVE_2C = RUNS / "report_20261220_u" / "p0b_report.json"
PROBE = "probe_fineweb_edu_10M"
STEPS = (4731, 5341, 6104, 7630, 10682, 12207, 15259)
FINAL = 15259
SEEDS = (0, 1)
N_PERM = 1000
K_FLOOR = (2, 3, 5)
TOL = 1e-12
JIA = ("abs_cos_v_perp", "abs_cos_w_perp", "abs_corr_p")
SIGN = ("S_w", "S_a")
VERSIONS = ("joint", "joint_plus_E")


def basis(Z, n):
    """Orthonormal basis of the column space of [1, ranks of Z] (SVD, numerical rank)."""
    A = np.c_[np.ones(n), np.stack([rankdata(z) for z in Z], 1)] if len(Z) else np.ones((n, 1))
    u, s, _ = np.linalg.svd(A, full_matrices=False)
    return u[:, s > s[0] * max(A.shape) * np.finfo(float).eps]


def _resid(v, q):
    return v - q @ (q.T @ v)


def multi_partial(x, y, Z):
    """Spearman of x and y with the ranks of the columns of Z regressed out of both (OLS with intercept).
    NaN when a residual has zero variance."""
    q = basis(Z, len(x))
    ex, ey = _resid(rankdata(x), q), _resid(rankdata(y), q)
    den = np.sqrt((ex @ ex) * (ey @ ey))
    return float(ex @ ey / den) if den > 0 else float("nan")


def perm_null(x, y, Z, rng, n_perm):
    """Freedman-Lane null of multi_partial: y's rank residuals permuted over the rows, residualised again."""
    q = basis(Z, len(x))
    ex, ey = _resid(rankdata(x), q), _resid(rankdata(y), q)
    idx = np.stack([rng.permutation(len(y)) for _ in range(n_perm)], 1)
    E = _resid(ey[idx], q)
    den = np.sqrt((ex @ ex) * (E * E).sum(0))
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 0, (ex @ E) / den, np.nan)


def load(kind, seed, branch, step):
    sub = {"div": "divergence", "drift": "drift", "expand": "drift_expand"}[kind]
    stem = f"grown_step{step:06d}" if kind == "div" and step == ab.GROW else f"step{step:06d}"
    f = RUNS / f"seed{seed}" / sub / f"{branch}__{stem}__{PROBE}.npz"
    with np.load(f) as z:
        return {k: z[k] for k in z.files}, f


def consistency(seed, step, zc, zr, dc, dr, db, de):
    n = {int(d["n_tokens"]) for d in (dc, dr, db, de)} | {int(z["n_tokens"]) for z in (zc, zr) if "n_tokens" in z}
    if len(n) != 1:
        raise SystemExit(f"seed {seed} step {step}: token counts differ {n}")
    for d in (dr, db, de):
        if not np.array_equal(dc["freq_parent"], d["freq_parent"], equal_nan=True):
            raise SystemExit(f"seed {seed} step {step}: parent frequency differs between drift files")
    for d, z, name in ((dc, zc, "center"), (dr, zr, "center_rep")):
        c, one_minus_d = d["c_12"], 1 - z["D"]
        m = np.isfinite(c) & np.isfinite(one_minus_d)
        if m.any() and np.abs(c[m] - one_minus_d[m]).max() > TOL:
            raise SystemExit(f"seed {seed} step {step} {name}: drift c_12 differs from 1 - D")


def yi(seed, step, check_only, sha, archive):
    zc, fc = load("div", seed, "center", step)
    zr, fr = load("div", seed, "center_rep", step)
    dc, f1 = load("drift", seed, "center", step)
    dr, f2 = load("drift", seed, "center_rep", step)
    db, f3 = load("drift", seed, "B", step)
    de, f4 = load("expand", seed, "E", step)
    zg, f5 = load("div", seed, "center", ab.GROW)
    for f in (fc, fr, f1, f2, f3, f4, f5):
        sha[str(f)] = gs.sha256(f)
    consistency(seed, step, zc, zr, dc, dr, db, de)
    ref = ab.confound(zc, zr, dc, dr, db, zg)
    arch = archive["seeds"][f"seed{seed}"]["confound"][PROBE][str(step)]
    ec, er = ab.effective(zc), ab.effective(zr)
    uc, ur = (1 - ab.drift_partial(d["rho_1"], d["rho_2"], d["c_12"]) for d in (dc, dr))
    bdrift = 1 - np.clip(db["rho_1"], -1, 1) ** 2
    edrift = 1 - np.clip(de["rho_1"], -1, 1) ** 2
    freq, vnorm = dc["freq_parent"], zg["vnorm_a"] + zg["vnorm_b"]
    base = ec & er & np.isfinite(bdrift) & np.isfinite(uc) & np.isfinite(ur)
    single = {"U_given_B": bdrift, "U_given_freq_parent": freq, "U_given_vnorm_parent": vnorm}
    for name, z in single.items():
        vals = []
        for l in range(base.shape[0]):
            k = base[l] & np.isfinite(z[l]) if name != "U_given_B" else base[l]
            if k.sum() > 2:
                vals.append(multi_partial(uc[l][k], ur[l][k], [z[l][k]]))
        mine = float(np.median(vals)) if vals else None
        key = f"spearman_{name}_layer_median"
        for label, want in (("confound", ref[key]), ("archived 2c report", arch[key])):
            if mine is None or want is None or not abs(mine - want) <= TOL:
                raise SystemExit(f"seed {seed} step {step}: {name} {mine} vs {label} {want}")
    if check_only:
        return None
    out = dict(U_given_B_confound=ref["spearman_U_given_B_layer_median"], U_confound=ref["spearman_U_layer_median"])
    for vi, version in enumerate(VERSIONS):
        covs = [bdrift, freq, vnorm] + ([edrift] if version == "joint_plus_E" else [])
        m = base & np.all([np.isfinite(c) for c in covs], 0)
        rng = np.random.default_rng([0, seed, step, vi])
        layers, nulls, cells = [], [], []
        for l in range(m.shape[0]):
            k = m[l]
            cell = dict(layer=l, n_common=int((ec & er)[l].sum()), n_used=int(k.sum()),
                        var_U_A=None, var_U_R=None, median_U_A=None, median_U_R=None)
            if k.sum() > 2 + len(covs):
                Z = [c[l][k] for c in covs]
                v = multi_partial(uc[l][k], ur[l][k], Z)
                layers.append(v if np.isfinite(v) else None)
                nulls.append(perm_null(uc[l][k], ur[l][k], Z, rng, N_PERM))
                cell.update(var_U_A=float(np.var(uc[l][k])), var_U_R=float(np.var(ur[l][k])),
                            median_U_A=float(np.median(uc[l][k])), median_U_R=float(np.median(ur[l][k])))
            else:
                layers.append(None)
            cells.append(cell)
        obs = [v for v in layers if v is not None]
        med = float(np.median(obs)) if obs else None
        null_med = np.nanmedian(np.stack(nulls), 0) if nulls else None
        out[version] = dict(
            median=med, layers=layers, cells=cells,
            null_median=None if null_med is None else float(np.median(null_med)),
            null_q95=None if null_med is None else float(np.quantile(null_med, 0.95)),
            null_q99=None if null_med is None else float(np.quantile(null_med, 0.99)),
            p=None if null_med is None or med is None else float(np.mean(null_med >= med)))
    return out


def _m(x):
    return None if x["observed"] is None or x["null_median"] is None else x["observed"] - x["null_median"]


def jia(seed):
    r = json.loads(DIRECTION.read_text())
    out = {}
    for step, st in r["seeds"][str(seed)]["steps"].items():
        out[step] = {}
        for k in JIA + SIGN:
            x = st["null"][k]
            out[step][k] = dict(observed=x["observed"], null_median=x["null_median"], null_q99=x["null_q99"], p=x["p"],
                                n=x["n"], M=_m(x),
                                layers=[dict(observed=y["observed"], null_median=y["null_median"], null_q99=y.get("null_q99"),
                                             p=y.get("p"), n=y.get("n"), M=_m(y))
                                        for y in x["layers"]])
    return out


def _counts(theta, pooled_by_step, layers_by_step):
    fin = str(FINAL)
    early = [s for s in pooled_by_step if s != fin]
    def ge(vals):
        vals = [v for v in vals if v is not None and np.isfinite(v)]
        return [int(sum(v >= theta for v in vals)), len(vals)]
    return dict(final_pooled=ge(pooled_by_step[fin]), final_layers=ge(layers_by_step[fin]),
                early_pooled=ge([v for s in early for v in pooled_by_step[s]]),
                early_layers=ge([v for s in early for v in layers_by_step[s]]))


def thresholds(res):
    th = {}
    S = res["seeds"]
    fin = str(FINAL)
    steps_j = sorted(S[str(SEEDS[0])]["jia"], key=int)
    for k in JIA:
        half = 0.5 * min(S[str(s)]["jia"][fin][k]["M"] for s in SEEDS)
        floor = max(S[str(s)]["jia"][fin][k]["null_median"] for s in SEEDS)
        spread = max(S[str(s)]["jia"][fin][k]["null_q99"] - S[str(s)]["jia"][fin][k]["null_median"] for s in SEEDS)
        pooled = {st: [S[str(s)]["jia"][st][k]["M"] for s in SEEDS] for st in steps_j}
        lay = {st: [y["M"] for s in SEEDS for y in S[str(s)]["jia"][st][k]["layers"]] for st in steps_j}
        th[k] = dict(half_min=half, floor=floor, null_spread=spread, candidates={
            str(kk): dict(theta=max(half, kk * floor), floor_term=kk * floor, **_counts(max(half, kk * floor), pooled, lay))
            for kk in K_FLOOR})
    half_all = min(th[k]["half_min"] for k in JIA)
    floor_all = max(th[k]["floor"] for k in JIA)
    th["shared_theta_dir"] = dict(half_min=half_all, floor=floor_all, candidates={
        str(kk): dict(theta=max(half_all, kk * floor_all), floor_term=kk * floor_all) for kk in K_FLOOR})
    for v in VERSIONS:
        half = 0.5 * min(S[str(s)]["yi"][fin][v]["median"] for s in SEEDS)
        floor = max(S[str(s)]["yi"][fin][v]["null_q99"] for s in SEEDS)
        pooled = {str(st): [S[str(s)]["yi"][str(st)][v]["median"] for s in SEEDS] for st in STEPS}
        lay = {str(st): [x for s in SEEDS for x in S[str(s)]["yi"][str(st)][v]["layers"]] for st in STEPS}
        th[f"U_{v}"] = dict(half_min=half, floor=floor, candidates={
            str(kk): dict(theta=max(half, kk * floor), floor_term=kk * floor, **_counts(max(half, kk * floor), pooled, lay))
            for kk in K_FLOOR})
    return th


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--report", type=Path)
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--rerender", action="store_true", help="rewrite the report from OUT/result.json; computes nothing")
    a = ap.parse_args()
    if a.rerender:
        report(json.loads((a.out / "result.json").read_text()), a)
        return
    if not a.check_only and (a.out.exists() or (a.report is not None and a.report.exists())):
        raise SystemExit("output exists; refusing to overwrite")
    sha = {str(ARCHIVE_2C): gs.sha256(ARCHIVE_2C), str(DIRECTION): gs.sha256(DIRECTION)}
    head, modified = pd.git_state()
    archive = json.loads(ARCHIVE_2C.read_text())
    res = dict(version=1, settings=dict(steps=list(STEPS), n_perm=N_PERM, k_floor=list(K_FLOOR), probe=PROBE, tol=TOL,
                                        permutation="Freedman-Lane on rank residuals"),
               provenance=dict(script_sha256=gs.sha256(Path(__file__)),
                               plan_sha256=gs.sha256(Path(__file__).resolve().parents[1] / "docs/PLAN.md"),
                               started_utc=pd._now(), inputs=sha, git_head=head, git_modified=modified), seeds={})
    for seed in SEEDS:
        blk = dict(yi={})
        for step in STEPS:
            blk["yi"][str(step)] = yi(seed, step, a.check_only, sha, archive)
        if not a.check_only:
            blk["jia"] = jia(seed)
        res["seeds"][str(seed)] = blk
    if a.check_only:
        print("verification passed: single-control U correlations reproduce confound and the archived 2c report; inputs consistent")
        return
    res["thresholds"] = thresholds(res)
    a.out.mkdir(parents=True)
    (a.out / "result.json").write_text(json.dumps(res, indent=1, allow_nan=False))
    if a.report:
        report(res, a)


def f(x, d=4):
    return "—" if x is None else f"{x:.{d}f}"


def fp(p):
    return "—" if p is None else ("< 0.001" if p == 0 else f"{p:.3f}")


NAMES = {"abs_cos_v_perp": "|cos(Δv⊥)|", "abs_cos_w_perp": "|cos(Δw⊥)|", "abs_corr_p": "|Corr(r)|", "S_w": "S_w", "S_a": "S_a",
         "shared_theta_dir": "甲三项共用 θ_dir",
         "U_joint": "乙：U（联合控制 B 漂移、母体频率、母体输出范数）", "U_joint_plus_E": "乙：U（再加 E 旧单元漂移）"}


def tn(k):
    return NAMES[k].replace("|", "\\|")


def e(x):
    return "—" if x is None else f"{x:.2e}"


def summary(res):
    S, th = res["seeds"], res["thresholds"]
    s01 = [str(s) for s in SEEDS]
    out = []
    binds = [k for k, x in th.items() if any(c["floor_term"] > x["half_min"] for c in x["candidates"].values())]
    out.append("在 k = " + "、".join(map(str, K_FLOOR)) + " 下，" + ("底噪项不起作用的量：全部；θ 都等于 0.5 × 较小值。" if not binds else
               "底噪项起作用的量：" + "、".join(NAMES[k] for k in binds) + "。"))
    for k in JIA:
        theta = th[k]["candidates"][str(K_FLOOR[0])]["theta"]
        steps = sorted(S[s01[0]]["jia"], key=int)
        ok = [st for st in steps if all((S[s]["jia"][st][k]["M"] or -1) >= theta for s in s01)]
        out.append(f"{NAMES[k]}：θ = {f(theta)}；两种子合并值都达到 θ 的步：{'、'.join(ok) or '无'}（共 {len(steps)} 步）。")
    for v in VERSIONS:
        theta = th[f"U_{v}"]["candidates"][str(K_FLOOR[0])]["theta"]
        ok = [str(st) for st in STEPS if all((S[s]["yi"][str(st)][v]["median"] or -1) >= theta for s in s01)]
        out.append(f"{NAMES['U_' + v]}：θ = {f(theta)}；两种子都达到 θ 的步：{'、'.join(ok) or '无'}（共 {len(STEPS)} 步）。")
    st0 = str(STEPS[0])
    meds = [c["median_U_A"] for s in s01 for c in S[s]["yi"][st0]["joint"]["cells"] if c["median_U_A"] is not None]
    out.append(f"第 {st0} 步（扩容后 {STEPS[0] - ab.GROW} 步）乙的联合控制值为 {two_vals(S, lambda b: f(b['yi'][st0]['joint']['median']))}，"
               f"而 center 的 U 层内中位数只有 {f(min(meds))}–{f(max(meds))}。")
    return out


def two_vals(S, g):
    return " / ".join(g(S[str(s)]) for s in SEEDS)


def report(res, a):
    S = res["seeds"]
    s01 = [str(s) for s in SEEDS]
    two = lambda g: " / ".join(g(S[s]) for s in s01)
    L = ["# 2m：V2′ 的定阈输入（seed 0/1，描述，不冻结）\n",
         f"由 `scripts/p0b_v2prime_calib.py` 从 `{a.out}/result.json` 生成。甲读自 2g 的分析 JSON，乙由本脚本从 2c 的分化与漂移文件计算。"
         "数值依次为种子 0 / 1。seed 0/1 是定阈数据，不是检验；V2′ 的裁决只看 seed 2。\n",
         f"运行溯源：git {(res['provenance']['git_head'] or '')[:12]}，工作树改动 {len(res['provenance']['git_modified'] or [])} 个文件，"
         f"脚本 sha256 {res['provenance']['script_sha256'][:12]}，PLAN sha256 {res['provenance']['plan_sha256'][:12]}。\n",
         f"核验：只控制单个协变量（B 漂移、母体频率、母体输出范数）时，乙的代码在全部 7 步、两个种子上与 2c 的 confound 及其归档报告的差都在 {res['settings']['tol']:g} 以内；"
         "各输入文件的词元数与母体频率一致，漂移文件的 c_12 与分化文件的 1 − D 一致。\n",
         "可达范围：甲的 M 在 [−零分布中位数, 1 − 零分布中位数] 之内；乙在两个分支的秩相同时可达 1。"
         "甲的零分布中位数是折叠后随机夹角或相关的位置基线，M ≥ k × 底噪即观测 ≥ (k + 1) × 底噪。"
         "草案中甲的双重正交敏感性不设幅度阈值，不在本项定阈（2i 已在 (A,R) 上报告其为正且显著）。\n",
         "## 摘要\n", *[f"- {x}" for x in summary(res)], "",
         "## 甲：方向（读自 2g；合并层；M = 观测 − 零分布中位数）\n",
         "| 量 | 步 | 观测 | 零分布中位数 | 零分布 99% 分位数 | M | 置换 p |", "|---|---|---|---|---|---|---|"]
    steps_j = sorted(S[s01[0]]["jia"], key=int)
    for k in SIGN + JIA:
        for st in steps_j:
            L.append(f"| {tn(k)} | {st} | {two(lambda b: f(b['jia'][st][k]['observed']))} | {two(lambda b: f(b['jia'][st][k]['null_median']))} | "
                     f"{two(lambda b: f(b['jia'][st][k]['null_q99']))} | {two(lambda b: f(b['jia'][st][k]['M']))} | {two(lambda b: fp(b['jia'][st][k]['p']))} |")
    L.append("")
    L.append("甲的逐层 M（第 0–3 层）：\n")
    L.append("| 量 | 步 | 种子 0 | 种子 1 |")
    L.append("|---|---|---|---|")
    for k in JIA:
        for st in steps_j:
            L.append(f"| {tn(k)} | {st} | " + " | ".join("、".join(f(y['M']) for y in S[s]['jia'][st][k]['layers']) for s in s01) + " |")
    L.append("")
    L.append("## 乙：解耦排序（U 的跨分支层内偏 Spearman，层间中位数）\n")
    L.append("| 步 | 只控制 B 漂移（2c） | 联合控制 | 零分布中位数、95%、99% 分位数 | p | 再加 E 旧单元漂移 | 其零分布 99% 分位数 | p |")
    L.append("|---|---|---|---|---|---|---|---|")
    for st in map(str, STEPS):
        y = lambda b: b["yi"][st]
        L.append(f"| {st} | {two(lambda b: f(y(b)['U_given_B_confound']))} | {two(lambda b: f(y(b)['joint']['median']))} | "
                 f"{two(lambda b: f(y(b)['joint']['null_median']) + '、' + f(y(b)['joint']['null_q95']) + '、' + f(y(b)['joint']['null_q99']))} | "
                 f"{two(lambda b: fp(y(b)['joint']['p']))} | {two(lambda b: f(y(b)['joint_plus_E']['median']))} | "
                 f"{two(lambda b: f(y(b)['joint_plus_E']['null_q99']))} | {two(lambda b: fp(y(b)['joint_plus_E']['p']))} |")
    L.append("")
    L.append("乙的逐层值（第 0–3 层；联合控制 / 再加 E）：\n")
    L.append("| 步 | 种子 0 | 种子 1 |")
    L.append("|---|---|---|")
    for st in map(str, STEPS):
        L.append(f"| {st} | " + " | ".join(
            "、".join(f(x) for x in S[s]['yi'][st]['joint']['layers']) + " / " + "、".join(f(x) for x in S[s]['yi'][st]['joint_plus_E']['layers'])
            for s in s01) + " |")
    L.append("")
    L.append("## 定阈规则的输入（θ = max(0.5 × 两种子较小值, k × 底噪)）\n")
    L.append("甲的底噪取两种子第 15,259 步零分布中位数的较大者，另列零分布自身的离散（99% 分位数减中位数）；乙的底噪取零分布 99% 分位数的较大者。"
             "达到 θ 的计数分开给出：第 15,259 步的种子级合并值（共 2 个）与层格（共 8 个），以及更早各步的合并值与层格。\n")
    L.append("| 量 | 0.5 × 较小值 | 底噪 | " + " | ".join(f"k = {k}：θ；15259 合并 / 层格；更早 合并 / 层格" for k in K_FLOOR) + " |")
    L.append("|---|---|---|" + "---|" * len(K_FLOOR))
    for k, x in res["thresholds"].items():
        extra = f"（离散 {f(x['null_spread'])}）" if "null_spread" in x else ""
        cells = []
        for c in x["candidates"].values():
            if "final_pooled" in c:
                cells.append(f"{f(c['theta'])}；{c['final_pooled'][0]}/{c['final_pooled'][1]}、{c['final_layers'][0]}/{c['final_layers'][1]}；"
                             f"{c['early_pooled'][0]}/{c['early_pooled'][1]}、{c['early_layers'][0]}/{c['early_layers'][1]}")
            else:
                cells.append(f(c["theta"]))
        L.append(f"| {tn(k)} | {f(x['half_min'])} | {f(x['floor'])}{extra} | " + " | ".join(cells) + " |")
    L.append("")
    L.append("## 防退化条款的输入（乙，联合控制）\n")
    L.append("各步汇总（两个种子 × 4 层 × 两个分支；缺失层不计）：\n")
    L.append("| 步 | 共同有效对数 | U 的层内中位数 | U 的层内方差 |")
    L.append("|---|---|---|---|")
    for st in map(str, STEPS):
        cs = [c for s in s01 for c in S[s]["yi"][st]["joint"]["cells"]]
        med = [c[k] for c in cs for k in ("median_U_A", "median_U_R") if c[k] is not None]
        var = [c[k] for c in cs for k in ("var_U_A", "var_U_R") if c[k] is not None]
        nc = [c["n_common"] for c in cs]
        L.append(f"| {st} | {min(nc)}–{max(nc)} | {f(min(med))}–{f(max(med))} | {e(min(var))}–{e(max(var))} |")
    mono = all(all(a <= b for a, b in zip(seq, seq[1:]))
               for s in s01 for l in range(4) for k in ("median_U_A", "median_U_R")
               for seq in [[S[s]["yi"][str(st)]["joint"]["cells"][l][k] for st in STEPS]] if None not in seq)
    L.append("")
    L.append(f"U 的层内中位数在每个种子、每层、每个分支上随步单调不降：{'是' if mono else '否'}。\n")
    L.append("每格为“共同有效对数 / 用到的对数 / U 的层内方差（A、R）/ U 的层内中位数（A、R）”。\n")
    L.append("| 步 | 层 | 种子 0 | 种子 1 |")
    L.append("|---|---|---|---|")
    for st in map(str, STEPS):
        for l in range(4):
            cs = [S[s]["yi"][st]["joint"]["cells"][l] for s in s01]
            L.append(f"| {st} | {l} | " + " | ".join(
                f"{c['n_common']} / {c['n_used']} / {e(c['var_U_A'])}、{e(c['var_U_R'])} / {f(c['median_U_A'])}、{f(c['median_U_R'])}" for c in cs) + " |")
    a.report.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
