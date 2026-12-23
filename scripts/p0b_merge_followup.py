#!/usr/bin/env python
"""Post-hoc CPU follow-up to PLAN 2k (Carbon R2k-T item 6; descriptive, not registered, does not change the 2k verdicts).

From the saved per-pair tables of the 12 parts:
  1. copy pairs against each control set at matched pair geometry: within a layer, each copy pair is compared with the
     control pairs whose (activation correlation, cos(v_p, v_q), secondary share) on the screen fold all lie within
     CALIPER pooled standard deviations (up to K nearest); reports the overlap, the median of R_sib - median R_ctrl(match)
     with a layer-stratified bootstrap over copy pairs, and the same for R - rho_svd_fit (the part of R beyond the
     rank-one bound set by that geometry);
  2. within-layer partial Spearman correlations given B's own drift from its trunk parent, 1 - rho_B^2
     (runs/p0b/seed*/drift/B__step015259__probe_fineweb_edu_10M.npz).
Activation decorrelation and output de-alignment are the channels through which differentiation raises the merge cost;
matching the secondary share controls the mechanical lowering of R by strength imbalance. Matching on these covariates
therefore removes the differentiation signal itself: it is a mechanism description, not a test of whether copies
differentiate. Matching is with replacement and the bootstrap resamples copy pairs only (the control medians are held
fixed), so the intervals are too narrow.
Usage: p0b_merge_followup.py --runs PART_DIR ... --out OUT_DIR --report REPORT.md
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
import scipy.stats as ss

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_merge_analyze as ma  # noqa: E402

COV = ("corr_screen", "cos_v", "secondary_screen")
CALIPER = 0.25
K = 5
N_BOOT = 2000
CONTROLS = ("nnA", "nnE")
NAMES = {"nnA": "A 中最相似非同胞对", "nnE": "E 中旧单元与最相似单元"}


def matched(sib, ctl, rng):
    out_r, out_x, lay = [], [], []
    used = set()
    n_sib = 0
    for l in np.unique(sib["layer"]):
        fin_s = np.isfinite(sib["R"]) & np.all([np.isfinite(sib[k]) for k in COV], 0)
        fin_c = np.isfinite(ctl["R"]) & np.all([np.isfinite(ctl[k]) for k in COV], 0)
        s = np.flatnonzero((sib["layer"] == l) & fin_s)
        c = np.flatnonzero((ctl["layer"] == l) & fin_c)
        n_sib += len(s)
        if len(s) == 0 or len(c) == 0:
            continue
        xs = np.stack([sib[k][s] for k in COV], 1)
        xc = np.stack([ctl[k][c] for k in COV], 1)
        sd = np.concatenate([xs, xc]).std(0)
        sd[sd == 0] = 1.0
        zs, zc = xs / sd, xc / sd
        for i in range(len(s)):
            d = np.abs(zc - zs[i]).max(1)
            ok = np.flatnonzero(d <= CALIPER)
            if len(ok) == 0:
                continue
            nn = ok[np.argsort(d[ok], kind="stable")[:K]]
            used.update(int(x) for x in c[nn])
            out_r.append(sib["R"][s[i]] - np.median(ctl["R"][c[nn]]))
            out_x.append((sib["R"][s[i]] - sib["rho_svd_fit"][s[i]]) - np.median(ctl["R"][c[nn]] - ctl["rho_svd_fit"][c[nn]]))
            lay.append(l)
    out_r, out_x, lay = np.array(out_r), np.array(out_x), np.array(lay)
    res = dict(n_sib=int(n_sib), n_matched=int(len(out_r)), share_matched=float(len(out_r) / n_sib) if n_sib else None,
               n_controls_used=len(used))
    if len(out_r) < 2:
        return res
    groups = [np.flatnonzero(lay == l) for l in np.unique(lay)]
    for name, v in (("R", out_r), ("R_minus_rho_svd", out_x)):
        boot = np.empty(N_BOOT)
        for b in range(N_BOOT):
            idx = np.concatenate([g[rng.integers(0, len(g), len(g))] for g in groups])
            boot[b] = np.median(v[idx])
        res[name] = dict(median_diff=float(np.median(v)), ci=[float(x) for x in np.percentile(boot, [2.5, 97.5])],
                         share_sib_lower=float(np.mean(v < 0)))
    res["per_layer_n"] = {str(int(l)): int(len(g)) for l, g in zip(np.unique(lay), groups)}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    a = ap.parse_args()
    grouped = {}
    for d in a.runs:
        res, arr = ma.load_run(d)
        grouped.setdefault(str(res["seed"]), []).append((res, arr))
    out = dict(version=1, runs=[str(r) for r in a.runs], caliper=CALIPER, k=K, covariates=list(COV),
               provenance=dict(script_sha256=gs.sha256(Path(__file__)), started_utc=pd._now(), drift_B_sha256={}), seeds={})
    for seed, parts in sorted(grouped.items()):
        res, arr = ma.merge_parts(parts)
        tabs = {s: ma.pair_table(arr, s) for s in sorted(set(arr["row_set"].tolist()))}
        sib = tabs["sib"]
        sib["D"] = arr["D_center_15259"][sib["layer"], sib["parent"]]
        blk = dict(matched={}, unmatched={}, partial={})
        rng = np.random.default_rng([5, int(seed)])
        for c in CONTROLS:
            blk["matched"][c] = matched(sib, tabs[c], rng)
            blk["unmatched"][c] = dict(
                R_minus_rho_svd_sib=float(np.nanmedian(sib["R"] - sib["rho_svd_fit"])),
                R_minus_rho_svd_ctrl=float(np.nanmedian(tabs[c]["R"] - tabs[c]["rho_svd_fit"])),
                rho_svd_sib=float(np.nanmedian(sib["rho_svd_fit"])), rho_svd_ctrl=float(np.nanmedian(tabs[c]["rho_svd_fit"])))
        blk["unmatched"]["randA_ratio"] = float(np.nanmedian(sib["R"]) / np.nanmedian(tabs["randA"]["R"]))
        dpath = pd.ROOT / "runs/p0b" / f"seed{seed}" / "drift" / f"B__step{15259:06d}__{pd.PROBE}.npz"
        with np.load(dpath) as z:
            rho_b = z["rho_1"]
        out["provenance"]["drift_B_sha256"][seed] = gs.sha256(dpath)
        cdpath = pd.ROOT / "runs/p0b" / f"seed{seed}" / "drift" / f"center__step{15259:06d}__{pd.PROBE}.npz"
        with np.load(cdpath) as z:
            U = 1 - ma.ap.drift_partial(z["rho_1"], z["rho_2"], z["c_12"])
        sib["U"] = U[sib["layer"], sib["parent"]]
        sib["Bdrift"] = 1 - rho_b[sib["layer"], sib["parent"]] ** 2
        blk["partial"]["D_R"] = ma.layer_spearman(sib, sib["D"], sib["R"])
        blk["partial"]["D_R_given_Bdrift"] = ma.layer_spearman(sib, sib["D"], sib["R"], sib["Bdrift"])
        blk["partial"]["U_R"] = ma.layer_spearman(sib, sib["U"], sib["R"])
        blk["partial"]["U_R_given_Bdrift"] = ma.layer_spearman(sib, sib["U"], sib["R"], sib["Bdrift"])
        blk["partial"]["Bdrift_R"] = ma.layer_spearman(sib, sib["Bdrift"], sib["R"])
        t = tabs["sibR"]
        idx = {(int(l), int(p)): i for i, (l, p) in enumerate(zip(t["layer"], t["parent"]))}
        pi = [(i, idx[(int(l), int(p))]) for i, (l, p) in enumerate(zip(sib["layer"], sib["parent"])) if (int(l), int(p)) in idx]
        fake = dict(layer=np.array([sib["layer"][i] for i, _ in pi]))
        ra = np.array([sib["R"][i] for i, _ in pi])
        rr = np.array([t["R"][k] for _, k in pi])
        bd = np.array([sib["Bdrift"][i] for i, _ in pi])
        blk["partial"]["A_R"] = ma.layer_spearman(fake, ra, rr)
        blk["partial"]["A_R_given_Bdrift"] = ma.layer_spearman(fake, ra, rr, bd)
        out["seeds"][seed] = blk
    a.out.mkdir(parents=True, exist_ok=True)
    out = ma.clean(out)
    (a.out / "result.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    report(out, a)


def f(x, d=3):
    if x is None:
        return "—"
    if isinstance(x, (list, tuple)):
        return "[" + ", ".join(f(v, d) for v in x) + "]"
    return f"{x:.{d}f}"


def report(o, a):
    S = o["seeds"]
    seeds = sorted(S)
    two = lambda g, d=3: " / ".join(f(g(S[s]), d) for s in seeds)
    L = ["# 2k 事后描述：匹配对的几何后的比较、扣除 B 漂移的偏相关（未登记，不改 2k 判定）\n",
         f"由 `scripts/p0b_merge_followup.py` 从 `{a.out}/result.json` 生成（输入：2k 的 12 个部分的逐对表与 2c 的漂移文件）。"
         "按 Carbon R2k-T 第 6 项补做，零 GPU。数值依次为种子 0 / 1。\n",
         f"匹配：同层内，对每个副本对，取初筛折上激活相关、cos(v_p, v_q)、次强份额三项都在合并标准差的 {o['caliper']} 倍以内的对照对"
         f"（至多 {o['k']} 个最近者），比较副本对的 R 与这些对照的 R 中位数；区间为按层分层、对副本对重抽样的 bootstrap 95% 区间。"
         "激活去相关与输出去对齐是分化提高合并代价的通道，匹配次强份额是控制强弱失衡对 R 的机械压低；所以匹配后的比较消掉了分化信号本身，只描述机制，不检验副本是否分化。"
         "对照对只按激活相关选出，没有在全层搜索高 cos(v) 的非同胞对。匹配有放回（多个副本对可能用到同几个对照对），bootstrap 只重抽副本对、把对照中位数当常数，区间偏窄。"
         "匹配子集小且集中在副本对 cos(v) 偏低、对照对 cos(v) 偏高的重叠尾部。\n",
         "## 匹配后的比较\n",
         "| 对照 | 有匹配的副本对比例 | 逐层匹配对数 | 用到的对照对数 | R 差中位数 [区间] | 副本对 R 更低的比例 | R − ρ_svd 差中位数 [区间] |",
         "|---|---|---|---|---|---|---|"]
    for c in CONTROLS:
        if any("R" not in S[s]["matched"][c] for s in seeds):
            L.append(f"| {NAMES[c]} | 匹配不足 | — | — | — | — | — |")
            continue
        L.append(f"| {NAMES[c]} | {two(lambda b: b['matched'][c]['share_matched'])} | "
                 + " / ".join("、".join(f"{l}: {n}" for l, n in S[s]["matched"][c]["per_layer_n"].items()) for s in seeds) + " | "
                 + " / ".join(str(S[s]["matched"][c]["n_controls_used"]) for s in seeds) + " | "
                 + " / ".join(f"{f(S[s]['matched'][c]['R']['median_diff'])} {f(S[s]['matched'][c]['R']['ci'])}" for s in seeds) + " | "
                 + two(lambda b: b['matched'][c]['R']['share_sib_lower']) + " | "
                 + " / ".join(f"{f(S[s]['matched'][c]['R_minus_rho_svd']['median_diff'])} {f(S[s]['matched'][c]['R_minus_rho_svd']['ci'])}" for s in seeds) + " |")
    L.append("")
    L.append("## 不匹配时的秩一下限\n")
    for c in CONTROLS:
        L.append(f"- 副本对与{NAMES[c]}：ρ_svd 中位数 {two(lambda b: b['unmatched'][c]['rho_svd_sib'])} 对 {two(lambda b: b['unmatched'][c]['rho_svd_ctrl'])}；"
                 f"R − ρ_svd 中位数 {two(lambda b: b['unmatched'][c]['R_minus_rho_svd_sib'])} 对 {two(lambda b: b['unmatched'][c]['R_minus_rho_svd_ctrl'])}。")
    L.append("- 未匹配时 R − ρ_svd 随 cos(v) 机械变化：cos(v) 约为 0 时秩一解近似只留一支神经元，cos(v) 较大而输入分离时秩一解是两支不同 GELU 之和，单个 GELU 拟合不了。所以未匹配的 R − ρ_svd 之差含 cos(v) 的差异。")
    L.append(f"- 副本对 R 中位数与随机非同胞对 R 中位数之比：{two(lambda b: b['unmatched']['randA_ratio'])}。\n")
    L.append("## 扣除 B 自身漂移（1 − ρ_B²）的层内偏 Spearman（层间中位数）\n")
    L.append("| 量 | 不扣除 | 扣除 B 漂移 |")
    L.append("|---|---|---|")
    for k, lab in (("D_R", "D–R"), ("U_R", "U–R"), ("A_R", "同一母体 A 与 R 的 R_i")):
        L.append(f"| {lab} | {two(lambda b: b['partial'][k]['median'])} | {two(lambda b: b['partial'][k + '_given_Bdrift']['median'])} |")
    L.append(f"| B 漂移–R（参照） | {two(lambda b: b['partial']['Bdrift_R']['median'])} | — |")
    a.report.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
