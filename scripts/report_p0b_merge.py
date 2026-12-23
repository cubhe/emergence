#!/usr/bin/env python
"""Report for PLAN 2k (merge costs) from the analyze result.json; every number comes from that file."""
import argparse
import json
from pathlib import Path

SETS = ("sib", "nnA", "nnE", "randA", "sibR", "sib10682", "sib5341")
NAMES = {"sib": "副本对（A）", "nnA": "A 中最相似非同胞对", "nnE": "E 中旧单元与最相似单元", "randA": "A 中随机非同胞对",
         "sibR": "副本对（R）", "sib10682": "副本对（A，10682 步）", "sib5341": "副本对（A，5341 步）"}


def f(x, d=3):
    if x is None:
        return "—"
    if isinstance(x, (list, tuple)):
        return "[" + ", ".join(f(v, d) for v in x) + "]"
    if abs(x) != 0 and (abs(x) < 1e-3 or abs(x) >= 1e4):
        return f"{x:.2e}"
    return f"{x:.{d}f}"


def two(r, g, d=3):
    """'seed0 / seed1' of g(seed block)."""
    return " / ".join(f(g(r["seeds"][s]), d) for s in sorted(r["seeds"]))


def summary_lines(r):
    S = r["seeds"]
    seeds = sorted(S)
    L = ["## 摘要（脚本生成；数值依次为种子 0 / 1）\n"]
    cis = "；".join(f"种子 {s} 对 {NAMES[c]} {f(S[s]['compare'][c]['diff'])} {f(S[s]['compare'][c]['ci'])}"
                   for s in seeds for c in ("nnA", "nnE"))
    L.append(f"- 判定句 1 的四个区间（副本对减对照的 R 中位数之差，共同母体）：{cis}。"
             f"对随机非同胞对（描述）为 {two(r, lambda b: b['compare']['randA']['diff'])}。"
             f"副本对 R 更低的母体比例：对 nnA {two(r, lambda b: b['compare']['nnA']['share_sib_lower'])}，"
             f"对 nnE {two(r, lambda b: b['compare']['nnE']['share_sib_lower'])}。")
    meds = "；".join(f"{NAMES[k]} {two(r, lambda b, k=k: b['sets'][k]['R_median'])}" for k in ("sib", "nnA", "nnE", "randA"))
    L.append(f"- R 中位数：{meds}。两个独立等强神经元的刻度约 0.5。")
    raw = "；".join(f"{NAMES[k]} κ_m {two(r, lambda b, k=k: b['sets'][k]['kl_m_median'])}、κ_a {two(r, lambda b, k=k: b['sets'][k]['kl_a_median'])}"
                    for k in ("sib", "nnA", "nnE"))
    L.append(f"- 原始代价中位数（nat/词元）：{raw}。")
    sim = "；".join(f"{NAMES[k]} 初筛相关 {two(r, lambda b, k=k: b['sets'][k]['corr_screen_median'])}、cos(v) {two(r, lambda b, k=k: b['sets'][k]['cos_v_median'])}、"
                    f"次强份额 {two(r, lambda b, k=k: b['sets'][k]['secondary_screen_median'])}" for k in ("sib", "nnA", "nnE"))
    L.append(f"- 对的相似度（中位数）：{sim}。")
    for c in ("nnA", "nnE"):
        parts = []
        for s in seeds:
            bins = S[s]["corr_bins"][c]["bins"]
            lo, hi = bins[0], bins[-1]
            parts.append(f"种子 {s} 最低档 {f(lo['sib_R_median'])} 对 {f(lo['ctrl_R_median'])}、最高档 {f(hi['sib_R_median'])} 对 {f(hi['ctrl_R_median'])}")
        L.append(f"- 按初筛相关五分档，副本对与{NAMES[c]}的 R 中位数：" + "；".join(parts) + "。")
    for c in ("nnA", "nnE"):
        below = sum(1 for s in seeds for l, x in S[s]["compare_descriptive"][c]["layers"].items() if x["ci"] is not None and x["ci"][1] < 0)
        above = sum(1 for s in seeds for l, x in S[s]["compare_descriptive"][c]["layers"].items() if x["ci"] is not None and x["ci"][0] > 0)
        tot = sum(len(S[s]["compare_descriptive"][c]["layers"]) for s in seeds)
        L.append(f"- 逐层 R 差（对{NAMES[c]}）：{tot} 格中区间全在 0 以下 {below} 格、全在 0 以上 {above} 格；"
                 f"原始 κ_m 差 {two(r, lambda b, c=c: b['compare_descriptive'][c]['kl_m']['diff'])}，区间 "
                 + "，".join(f(S[s]['compare_descriptive'][c]['kl_m']['ci']) for s in seeds) + "。")
    sp = lambda k: two(r, lambda b: b["spearman"][k]["median"])
    L.append(f"- 层内 Spearman 的层间中位数：D–R {sp('D_R')}；1−初筛相关–R {sp('one_minus_corr_R')}；ρ_screen–R {sp('rho_screen_R')}；"
             f"控制次强份额后 D–R {sp('D_R_given_secondary')}；U–R {sp('U_R')}；D–U {sp('D_U')}；"
             f"D–κ_m {sp('D_kl_m')}；D–m {sp('D_m')}；R 的分半信度 {sp('split_half_R')}。")
    tl = []
    for k in ("sib5341", "sib10682"):
        tl.append(f"{NAMES[k]} {two(r, lambda b, k=k: b['series'][k]['R_median'])}（同一母体第 15,259 步 "
                  f"{two(r, lambda b, k=k: b['series'][k]['sib15259_same_parents_R_median'])}）")
    L.append("- 时间：" + "；".join(tl) + "。")
    L.append(f"- 换噪声：{NAMES['sibR']} R 中位数 {two(r, lambda b: b['series']['sibR']['R_median'])}；同一母体 A 与 R 的 R_i 层内 Spearman "
             f"{two(r, lambda b: b['series']['sibR']['spearman_A_R']['median'])}，κ_m {two(r, lambda b: b['series']['sibR']['spearman_A_R_kl_m']['median'])}，"
             f"m_i {two(r, lambda b: b['series']['sibR']['spearman_A_R_m']['median'])}。")
    L.append(f"- 原 P1 的“m_i > 0（BH）”：通过比例 副本对 {two(r, lambda b: b['sets']['sib']['bh_share'])}，"
             f"nnA {two(r, lambda b: b['sets']['nnA']['bh_share'])}，nnE {two(r, lambda b: b['sets']['nnE']['bh_share'])}；"
             f"副本对 R_nll 有定义的对数 {two(r, lambda b: b['sets']['sib']['n_R_nll'], 0)}（共 {two(r, lambda b: b['sets']['sib']['n'], 0)}）；"
             f"κ_m 的逐对相对标准误中位数 {two(r, lambda b: b['sets']['sib']['rel_se_kl_m_median'])}；"
             f"副本对 m 的中位数 {two(r, lambda b: b['sets']['sib']['m_median'])}，m 的文档标准误中位数 {two(r, lambda b: b['sets']['sib']['se_m_median'])}。")
    for c in ("nnA", "nnE"):
        parts = []
        for s in seeds:
            bn = S[s]["secondary_bins"][c]["bins"]
            parts.append(f"种子 {s}：最低档 [{f(bn[0]['lo'])}, {f(bn[0]['hi'])}] 副本 {bn[0]['sib_n']} 对、对照 {bn[0]['ctrl_n']} 对，"
                         f"R {f(bn[0]['sib_R_median'])} 对 {f(bn[0]['ctrl_R_median'])}；其余两档 R 副本 "
                         + "、".join(f(x['sib_R_median']) for x in bn[1:]) + " 对 对照 " + "、".join(f(x['ctrl_R_median']) for x in bn[1:]))
        L.append(f"- 按次强份额三分档，副本对与{NAMES[c]}：" + "；".join(parts) + "。")
    L.append("- 秩一下限 ρ_svd 与拟合残差 ρ_fit 的中位数：" + "；".join(
        f"{NAMES[k]} ρ_svd {two(r, lambda b, k=k: b['sets'][k]['rho_svd_fit_median'])}、ρ_fit {two(r, lambda b, k=k: b['sets'][k]['rho_fit_median'])}"
        for k in ("sib", "nnA", "nnE", "randA")) + "。")
    des = "；".join(f"{k} 对：分层均方根误差 {two(r, lambda b, k=k: b['simulation']['designs'][k]['stratified_rmse'])}，"
                   f"简单随机 {two(r, lambda b, k=k: b['simulation']['designs'][k]['random_rmse'])}"
                   for k in sorted(S[seeds[0]]["simulation"]["designs"], key=int))
    L.append(f"- 分层抽样模拟（估计副本对 R 中位数）：{des}。")
    L.append("")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    r = json.loads((a.analysis / "result.json").read_text())
    L = []
    L.append("# 2k：副本对的合并代价（Phase 0b，描述）\n")
    L.append(f"由 `scripts/report_p0b_merge.py` 从 `{a.analysis}/result.json` 生成。登记与读法限制见 PLAN 2k。\n")
    heads = sorted({p["git_head"] for b in r["seeds"].values() for p in b["run_provenance"].values()})
    plans = sorted({p["plan_sha256"] for b in r["seeds"].values() for p in b["run_provenance"].values()})
    drivers = sorted({p["script_sha256"] for b in r["seeds"].values() for p in b["run_provenance"].values()})
    dirty = sorted({m for b in r["seeds"].values() for p in b["run_provenance"].values() for m in p.get("git_modified", [])})
    jobs = "；".join(f"种子 {s}：" + "，".join(f"{part} {p.get('slurm_job_id')}" for part, p in sorted(b["run_provenance"].items()))
                    for s, b in sorted(r["seeds"].items()))
    L.append(f"运行溯源（来自各部分的 result.json）：git {', '.join(h[:12] for h in heads)}，工作树改动 {len(dirty)} 个文件；"
             f"PLAN sha256 {', '.join(x[:12] for x in plans)}；驱动脚本 sha256 {', '.join(x[:12] for x in drivers)}；"
             f"分析脚本 sha256 {r['provenance']['script_sha256'][:12]}。作业：{jobs}。下文“摘要”一节是跑完后加入的，同样只读本 JSON。\n")
    s1, s2 = r.get("statement1"), r.get("statement2")
    if s1:
        L.append(f"**判定句 1（第 15,259 步）：{s1['text']}。**\n")
    if s2:
        med = "，".join(f"种子 {k}：{f(v)}" for k, v in sorted(s2["medians"].items()))
        L.append(f"**判定句 2：{s2['text']}**（D_i 与 R_i 的层内 Spearman 的层间中位数，{med}）。\n")
    L.append("R = κ_m/κ_a（合并与消融引起的输出分布 KL 之比）；m、a 为真实下一个词元的 NLL 变化（nat/词元）。\n")
    L.extend(summary_lines(r))
    for seed, b in sorted(r["seeds"].items()):
        L.append(f"## 种子 {seed}\n")
        z = b["zero_check"]
        fc = max(v["mean_abs"] for v in b["forward_checks"].values())
        L.append(f"核验：扩容即刻 |ρ_fit| 最大 {f(z['rho_fit_abs_max'])}，|m| 最大 {f(z['merge_cost_abs_max'])}，"
                 f"|κ_m| 最大 {f(z.get('merge_kl_abs_max'))}，{'通过' if z['passed'] else '未通过'}；"
                 f"干净前向与 2e 的平均绝对差最大 {f(fc)}。\n")
        L.append("| 集合 | 对数 | R 中位数 [四分位] | κ_m 中位数 | κ_a 中位数 | m 中位数 | a 中位数 | R_nll 中位数（有定义对数） | ρ_fit 中位数 | 初筛相关中位数 | m>0 的 BH 通过比例 |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|")
        rows2 = []
        for s in SETS:
            if s not in b["sets"]:
                continue
            x = b["sets"][s]
            L.append(f"| {NAMES[s]} | {x['n']} | {f(x['R_median'])} [{f(x['R_q25'])}, {f(x['R_q75'])}] | {f(x['kl_m_median'])} | "
                     f"{f(x['kl_a_median'])} | {f(x['m_median'])} | {f(x['a_median'])} | {f(x['R_nll_median'])}（{x['n_R_nll']}） | "
                     f"{f(x['rho_fit_median'])} | {f(x['corr_screen_median'])} | {f(x['bh_share'])} |")
            rows2.append(f"| {NAMES[s]} | {f(x.get('secondary_screen_median'))} | {f(x.get('cos_v_median'))} | "
                         f"{f(x.get('rho_svd_fit_median'))} | {f(x.get('valid_screen_share'))} | "
                         f"{f(x.get('R_nll_cross_median'))}（{x.get('n_R_nll_cross')}） | "
                         f"{f(x.get('rel_se_kl_m_median'))} / {f(x.get('rel_se_kl_a_median'))} |")
        L.append("")
        L.append("对的描述量（初筛折：次强份额 min(s_p,s_q)/(s_p+s_q)、cos(v_p,v_q)；拟合折：秩一下限 ρ_svd；初筛折上满足有效规则的比例；"
                 "R_nll 的分半交叉版（一半文档筛 a>2se、另一半算 m/a，两个方向）；κ_m、κ_a 的相对标准误中位数）：\n")
        L.append("| 集合 | 次强份额中位数 | cos(v) 中位数 | ρ_svd 中位数 | 有效比例 | 交叉 R_nll 中位数（对数） | 相对标准误 κ_m / κ_a |")
        L.append("|---|---|---|---|---|---|---|")
        L.extend(rows2)
        L.append("")
        if b.get("nnE_partner_new_share") is not None:
            L.append(f"E 中最近邻落在新单元上的比例：{f(b['nnE_partner_new_share'])}。\n")
        L.append("逐层 R 中位数：\n")
        L.append("| 集合 | " + " | ".join(f"第 {l} 层" for l in range(4)) + " |")
        L.append("|---|" + "---|" * 4)
        for s in SETS:
            if s in b["sets"]:
                L.append(f"| {NAMES[s]} | " + " | ".join(f"{f(b['sets'][s]['layers'][str(l)]['R_median'])}（{b['sets'][s]['layers'][str(l)]['n']}）" for l in range(4)) + " |")
        L.append("")
        L.append("副本对减对照（共同母体上 R 中位数之差，按层分层的母体 bootstrap 95% 区间）：\n")
        L.append("| 对照 | 共同母体 | 差 | 区间 | 配对差的中位数 | 副本对 R 更低的比例 |")
        L.append("|---|---|---|---|---|---|")
        for c, x in b["compare"].items():
            L.append(f"| {NAMES[c]} | {x['n']} | {f(x['diff'])} | {f(x['ci'])} | {f(x.get('median_paired_diff'))} | {f(x.get('share_sib_lower'))} |")
        L.append("")
        if b.get("compare_descriptive"):
            L.append("描述性比较（同上的配对差与 95% 区间；κ_m 与 m 为未除以消融代价的原始合并代价；逐层为 R）：\n")
            L.append("| 对照 | κ_m 差 [区间] | m 差 [区间] | " + " | ".join(f"第 {l} 层 R 差 [区间]（对数）" for l in range(4)) + " |")
            L.append("|---|---|---|" + "---|" * 4)
            for c, x in b["compare_descriptive"].items():
                lay = " | ".join(f"{f(x['layers'][str(l)]['diff'])} {f(x['layers'][str(l)]['ci'])}（{x['layers'][str(l)]['n']}）"
                                 if str(l) in x["layers"] else "—" for l in range(4))
                L.append(f"| {NAMES[c]} | {f(x['kl_m']['diff'])} {f(x['kl_m']['ci'])} | {f(x['m']['diff'])} {f(x['m']['ci'])} | {lay} |")
            L.append("")
        L.append("层内 Spearman（层间中位数；括号内为逐层）：\n")
        L.append("| 量 | 中位数 | 逐层 |")
        L.append("|---|---|---|")
        for k, x in b["spearman"].items():
            L.append(f"| {k} | {f(x['median'])} | " + "，".join(f"{l}: {f(v)}" for l, v in x["layers"].items()) + " |")
        L.append("")
        L.append("按对内激活相关（初筛折）分档的 R 中位数（描述）：\n")
        for c, x in b["corr_bins"].items():
            if not x:
                continue
            L.append(f"- 副本对与{NAMES[c]}：" + "；".join(
                f"[{f(bn['lo'])}, {f(bn['hi'])}] 副本 {f(bn['sib_R_median'])}（{bn['sib_n']}）对照 {f(bn['ctrl_R_median'])}（{bn['ctrl_n']}）"
                for bn in x["bins"]))
        L.append("")
        if b.get("secondary_bins"):
            L.append("按次强份额（初筛折）分档的 R 中位数（描述；强弱失衡机械压低 R）：\n")
            for c, x in b["secondary_bins"].items():
                if not x:
                    continue
                L.append(f"- 副本对与{NAMES[c]}：" + "；".join(
                    f"[{f(bn['lo'])}, {f(bn['hi'])}] 副本 {f(bn['sib_R_median'])}（{bn['sib_n']}）对照 {f(bn['ctrl_R_median'])}（{bn['ctrl_n']}）"
                    for bn in x["bins"]))
            L.append("")
        L.append("同一批母体的时间与换噪声（描述）：\n")
        for name, x in b["series"].items():
            line = f"- {NAMES[name]}：R 中位数 {f(x['R_median'])}（{x['n']} 对）；同一母体在第 15,259 步的 A 中为 {f(x['sib15259_same_parents_R_median'])}"
            if "common_defined" in x:
                cd = x["common_defined"]
                line += f"（两边 R 都有定义的 {cd['n']} 个母体：{f(cd['R_median'])} 对 {f(cd['sib15259_R_median'])}）"
            if "spearman_A_R" in x:
                line += (f"；A 与 R 的 R_i 层内 Spearman 中位数 {f(x['spearman_A_R']['median'])}，κ_m 为 {f(x.get('spearman_A_R_kl_m', {}).get('median'))}，"
                         f"m_i 为 {f(x['spearman_A_R_m']['median'])}")
            L.append(line + "。")
        L.append("")
        sim = b["simulation"]
        L.append(f"分层抽样模拟（抽样框 {sim.get('frame_n')} 个副本对，其中 R 有定义 {sim['population_n']} 个，R 中位数 {f(sim['population_median'])}，{sim.get('n_strata')} 层）：\n")
        L.append("| 样本量 | 分层估计的均方根误差 | 分层 95% 范围 | 简单随机的均方根误差 | 简单随机 95% 范围 |")
        L.append("|---|---|---|---|---|")
        for size, x in sim["designs"].items():
            L.append(f"| {size} | {f(x['stratified_rmse'])} | {f(x['stratified_range95'])} | {f(x['random_rmse'])} | {f(x['random_range95'])} |")
        L.append("")
        fit = b["fit"]
        L.append(f"拟合诊断：起点（p / q / 均值）比例 {f(list(fit['start_share'].values()))}；Adam 相对起点的 ρ 改进中位数 {f(fit['rho_fit_gain_median'])}。\n")
    a.out.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
