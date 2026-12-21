#!/usr/bin/env python3
"""Render docs/results/p0b_direction.md (PLAN 2g) from the result.json of p0b_direction.py analyze.

Every number in the report comes from the result JSON; the registered statement is recomputed from the
unrounded values (p0b_direction.decide) and must equal the stored one.
"""
import argparse
import json
from pathlib import Path

import p0b_direction as pd

LABEL = {
    "abs_cos_v_perp": "|cos(Δv⊥_A, Δv⊥_R)|",
    "abs_cos_w_perp": "|cos(Δw⊥_A, Δw⊥_R)|",
    "S_w": "S_w",
    "abs_cos_v": "|cos(Δv_A, Δv_R)|（原始）",
    "abs_cos_w": "|cos(Δw_A, Δw_R)|（原始）",
    "S_w_raw": "原始量的耦合积（补充）",
    "corr_p": "Corr(r_A, r_R)",
    "abs_corr_p": "|Corr(r_A, r_R)|",
    "S_a": "S_a",
    "corr_s": "Corr，对 s 回归（敏感性）",
    "abs_corr_s": "|Corr|，对 s 回归（敏感性）",
    "S_a_s": "S_a，对 s 回归（敏感性）",
}
BRANCH = {"center": "A", "center_rep": "R"}
STATUS = {"reproduced", "not_reproduced", "not_evaluable", "check_failed"}


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def f(x, p=4):
    return "—" if x is None else f"{x:.{p}f}"


def e(x):
    return "—" if x is None else f"{x:.2e}"


def pval(r):
    """p = n_ge / n_perm; with n_ge = 0 the bound and the count (Neon, T2 review)."""
    if r is None or r["p"] is None:
        return "—"
    if r["n_ge"] == 0:
        return f"< {1 / r['n_perm']:g}（{r['n_perm']} 次置换中 0 次）"
    return f"{r['p']:.3f}"


def code(x):
    return "`" + str(x) + "`"


def table(header, rows):
    line = lambda v: "| " + " | ".join(str(x).replace("|", "\|") for x in v) + " |"
    return [line(header), line(["---"] * len(header)), *map(line, rows), ""]


def validate(res):
    require(res.get("kind") == "analyze", "not an analyze result")
    require(res["steps"] == list(pd.STEPS) and res["final"] == pd.FINAL, "unexpected steps")
    require(sorted(res["seeds"]) == sorted(map(str, pd.SEEDS)), "unexpected seeds")
    require(res["decision"]["status"] in STATUS, "unknown status")
    require(pd.decide(res) == res["decision"], "stored statement differs from the registered rule")
    s = res["settings"]
    require((s["n_perm"], s["rng_seed"], s["alpha"]) == (pd.N_PERM, pd.RNG_SEED, pd.ALPHA), "unexpected settings")
    for seed, sres in res["seeds"].items():
        for step in map(str, pd.STEPS):
            for name, r in sres["steps"][step]["null"].items():
                require(name in pd.STATS, f"unknown statistic {name}")
                if r is None:
                    continue
                require(r["n_perm"] == s["n_perm"], "permutation count")
                if r["p"] is not None:
                    require(r["p"] == r["n_ge"] / r["n_perm"], f"seed {seed} step {step} {name}: p")


def summary(res):
    d = res["decision"]
    step = f"{res['final']:,}"
    if d["status"] == "check_failed":
        return f"扩容即刻核验未通过（Δw ≠ 0），第 {step} 步不判读。"
    parts = []
    for stat in pd.DECISION_STATS:
        rows = [res["seeds"][s]["steps"][str(res["final"])]["null"].get(stat) for s in map(str, pd.SEEDS)]
        obs = "、".join(f(r["observed"] if r else None) for r in rows)
        ps = "、".join(pval(r) for r in rows)
        parts.append(f"{stat} 的实测中位数为 {obs}（单侧置换 p 为 {ps}）")
    seeds = "、".join(map(str, pd.SEEDS))
    return (f"第 {step} 步，种子 {seeds} 依次为：" + "；".join(parts) + f"。按登记判据记“{d['statement']}”。"
            "center 与 center_rep 共享主干和数据顺序，本节不能区分两者。")


def header_lines(res, source):
    L = [f"结果来自 {code(source)}。方法和判据见 [PLAN](../PLAN.md) 2g。"
         f"分析脚本 SHA-256 {code(res['script_sha256'])}，运行时 PLAN SHA-256 {code(res['plan_sha256'])}，"
         f"git HEAD {code(res['git_head'])}"
         + (f"（工作区另有 {len(res['git_modified'])} 个已跟踪文件未提交：{'、'.join(code(x.strip()) for x in res['git_modified'])}）"
            if res["git_modified"] else "") + "。", ""]
    if res["acts"]:
        rows = [[s, code(a["path"]), a["device"], code(a["script_sha256"][:16]), code(a["plan_sha256"][:16]),
                 code(a["git_head"]), f"{a['n_docs']:,} × {a['n_positions'] // a['n_docs']} = {a['n_positions']:,}",
                 f"{a['positions'][0]}–{a['positions'][1]}"] for s, a in sorted(res["acts"].items())]
        L += table(["种子", "激活结果", "设备", "脚本 SHA-256（前 16 位）", "运行时 PLAN SHA-256（前 16 位）", "git HEAD",
                    "文档 × 位置", "输入位置"], rows)
    else:
        L += ["未提供激活结果，只有权重部分。", ""]
    return L


def decision_table(res):
    rows = []
    for s in map(str, pd.SEEDS):
        for stat in pd.DECISION_STATS:
            r = res["seeds"][s]["steps"][str(res["final"])]["null"].get(stat)
            ok = res["decision"]["criteria"][f"{s}_{stat}"]
            if r is None:
                rows.append([s, stat, "—", "—", "—", "—", "—", "不可评"])
                continue
            rows.append([s, stat, f(r["observed"]), f"{r['n']:,}",
                         f"{f(r['null_median'])} / {f(r['null_q95'])} / {f(r['null_q99'])}",
                         "—" if r["n_ge"] is None else f"{r['n_ge']} / {r['n_perm']}", pval(r),
                         "不可评" if ok is None else ("是" if ok else "否")])
    return table(["种子", "统计量", "实测中位数", "对数", "置换中位数的中位数 / 95% / 99% 分位", "置换中 ≥ 实测",
                  "单侧 p", f"p < {res['decision']['alpha']:g} 且实测 > 0"], rows)


def grown_tables(res):
    rows, between = [], []
    for s in map(str, pd.SEEDS):
        g = res["seeds"][s]["grown"]
        for br in pd.BRANCHES:
            x = g[br]
            rows.append([s, BRANCH[br], " / ".join(e(v) for v in x["dw_max_abs"]),
                         " / ".join("是" if v else "否" for v in x["inputs_equal_trunk"]),
                         " / ".join(e(v) for v in x["eps_cos_parent_max_abs"]),
                         " / ".join(f(v) for v in x["eps_rel_median"]),
                         " / ".join(e(v) for v in x["copy_sum_max_abs_err"])])
        between.append([s, " / ".join(f(v) for v in g["eps_between_abs_cos_median"]),
                        "通过" if g["passed"] else "未通过"])
    return (table(["种子", "分支", "max |Δw|", "两副本输入权重与偏置均与主干逐位相同", "max |cos(ε, v)|",
                   "|ε| / |v/2| 中位数", "max |v₁ + v₂ − v|"], rows)
            + table(["种子", "|cos(ε_A, ε_R)| 中位数", "核验（Δw = 0）"], between))


def forward_table(res):
    rows = [[s, name, c["docs"], e(c["max_abs"]), e(c["mean_abs"])]
            for s, a in sorted(res["acts"].items()) for name, c in a["forward_check"].items()]
    return table(["种子", "模型", "文档数", "最大绝对差", "平均绝对差"], rows)


def acts_check_table(res):
    rows = [[s, t, e(c["diag_max_abs"]), e(c["residual_mean_rel_max"])]
            for s in map(str, pd.SEEDS) for t in map(str, pd.STEPS)
            if (c := res["seeds"][s]["steps"][t].get("acts_check"))]
    return table(["种子", "步", "两种算法的同母体相关最大差", "残差均值的相对最大值"], rows)


def sample_table(res):
    rows = []
    for s in map(str, pd.SEEDS):
        for t in map(str, pd.STEPS):
            c = res["seeds"][s]["steps"][t]["counts"]
            rows.append([s, t, *(" / ".join(f"{v:,}" for v in c[k]) + f"（{sum(c[k]):,}）"
                                 for k in ("common", "atrophy_one", "atrophy_both"))])
    return table(["种子", "步", "两分支都有效（逐层，合计）", "仅一个分支有效", "两分支都无效"], rows)


def step_tables(res):
    L = []
    names = [k for k in pd.STATS if any(res["seeds"][s]["steps"][str(t)]["null"].get(k)
                                        for s in map(str, pd.SEEDS) for t in pd.STEPS)]
    for s in map(str, pd.SEEDS):
        rows = []
        for name in names:
            cells = []
            for t in map(str, pd.STEPS):
                r = res["seeds"][s]["steps"][t]["null"].get(name)
                cells.append("—" if r is None else f"{f(r['observed'])} / {f(r['null_median'])}（{pval(r)}）")
            rows.append([LABEL[name], *cells])
        L += [f"**种子 {s}**（每格：实测中位数 / 置换中位数的中位数（单侧 p））", ""]
        L += table(["统计量", *(f"{t:,} 步" for t in pd.STEPS)], rows)
    return L


def layer_tables(res):
    final = str(res["final"])
    L = []
    for s in map(str, pd.SEEDS):
        st = res["seeds"][s]["steps"][final]
        rows = [[LABEL[name], *("—" if x is None else f"{f(x['observed'])}（{pval(x)}）" for x in r["layers"])]
                for name, r in st["null"].items() if r is not None]
        L += [f"**种子 {s}，第 {res['final']:,} 步**（每格：该层实测中位数（单侧 p））", ""]
        L += table(["统计量", *(f"层 {i}" for i in range(len(st["counts"]["common"])))], rows)
    return L


def fraction_table(res):
    rows = []
    for s in map(str, pd.SEEDS):
        for t in map(str, pd.STEPS):
            fr = res["seeds"][s]["steps"][t]["perp_fraction"]
            rows.append([s, t, f"{f(fr['v_A']['median'], 3)} / {f(fr['v_R']['median'], 3)}",
                         f"{f(fr['w_A']['median'], 3)} / {f(fr['w_R']['median'], 3)}"])
    return table(["种子", "步", "|Δv⊥| / |Δv|（A / R）", "|Δw⊥| / |Δw|（A / R）"], rows)


def imprint_table(res):
    keys = ("own", "own_abs", "other", "other_abs")
    rows = []
    for s in map(str, pd.SEEDS):
        sres = res["seeds"][s]
        for br in pd.BRANCHES:
            g = sres["grown_imprint"][br]
            rows.append([s, BRANCH[br], f"{res['grown_step']:,}（扩容即刻）", "全部母体", f"{g['own']['n']:,}",
                         *(f(g[k]["median"], 3) for k in keys)])
            for t in map(str, pd.STEPS):
                for key, label in (("common", "两分支都有效"), ("atrophy", "萎缩")):
                    x = sres["steps"][t]["imprint"][br][key]
                    rows.append([s, BRANCH[br], t, label, f"{x['own']['n']:,}", *(f(x[k]["median"], 3) for k in keys)])
    return table(["种子", "分支", "步", "母体", "对数", "cos(Δv, ε_own) 中位数", "|cos(Δv, ε_own)| 中位数",
                  "cos(Δv, ε_other) 中位数", "|cos(Δv, ε_other)| 中位数"], rows)


def atrophy_table(res):
    names = ("abs_cos_v_perp", "abs_cos_w_perp", "S_w", "abs_corr_p", "S_a")
    rows = []
    for s in map(str, pd.SEEDS):
        for t in map(str, pd.STEPS):
            st = res["seeds"][s]["steps"][t]
            c = st["counts"]
            rows.append([s, t, f"{sum(c['atrophy_one']):,} / {sum(c['atrophy_both']):,}",
                         *("—" if k not in st["atrophy"] else f(st["atrophy"][k]["median"]) for k in names)])
    return table(["种子", "步", "对数（仅一个分支有效 / 两分支都无效）", *(LABEL[k] for k in names)], rows)


def raw_table(res):
    rows = [[s, t, f(r["common"]["median"]), f(r["atrophy"]["median"])]
            for s in map(str, pd.SEEDS) for t in map(str, pd.STEPS)
            if (r := res["seeds"][s]["steps"][t].get("raw_corr_d"))]
    return table(["种子", "步", "两分支都有效", "萎缩"], rows)


def render(res, source):
    validate(res)
    st = res["settings"]
    head = summary(res)
    L = ["# Phase 0b：分化方向是否在换噪声后重现（2g）", "", head, "",
         f"A 为 center，R 为 center_rep。两者共享主干（第 {res['grown_step']:,} 步）和数据顺序，只更换分裂噪声方向。"
         "本节最多说明“由共同主干与共同数据顺序决定”，无法把两者拆开。本节是描述，不改 2c 的否决、2d 与 2e 的结论或 Phase 1 关口。", ""]
    L += header_lines(res, source)
    L += [f"## 判定（第 {res['final']:,} 步）", ""] + decision_table(res)
    L += [f"判定：{res['decision']['statement']}。只用第 {res['final']:,} 步；其他步与各层只作描述。", ""]
    L += ["## 扩容即刻核验", "",
          "输入权重未加扰动，Δw 应恰为 0（登记的核验项）。斜杠分隔各层。ε = (v₁ − v₂)/2 取自扩容即刻检查点。", ""]
    L += grown_tables(res)
    if res["acts"]:
        L += ["## 前向口径核验", "",
              "用 p0b_gain_scores.py 的 score 对每个模型的前若干篇文档重新打分，与 2e 存档的逐位置 NLL 比较（nat）。", ""]
        L += forward_table(res)
        L += ["两遍流式累积的自洽：同母体残差相关分别由第二遍的交叉积和第一遍的矩算出，两者之差；残差均值应为 0。"
              f"超过 {st['diag_tol']:g} 即中止。", ""]
        L += acts_check_table(res)
    L += ["## 样本", "",
          "有效对按 2c 的定义（两副本激活频率都 ≥ 1%、次副本输出贡献 ≥ 20%、D 有定义），取 FineWeb-Edu 分化统计。"
          "主样本为同一步两分支都有效的母体；其余为萎缩对，单列。", ""]
    L += sample_table(res)
    L += ["## 各步的主样本统计（描述）", "",
          "零分布：同层、主样本内，把 A 的母体 j 与 R 的母体 π(j) 配对（π 为无不动点的随机置换），"
          f"{st['n_perm']:,} 次，default_rng({st['rng_seed']})，每个种子与步重新建生成器，层按顺序抽取，各统计量共用。"
          "统计量为全部层合并后的中位数；单侧 p 为置换中位数 ≥ 实测中位数的比例。", ""]
    L += step_tables(res)
    L += ["## 各层（描述）", ""] + layer_tables(res)
    L += ["## 差异中与主干母体方向正交的部分", "", "主样本的中位数。比值低说明副本差异主要沿母体自身方向（强弱失衡）。", ""]
    L += fraction_table(res)
    L += ["## 噪声印记", "",
          "ε_own 为本分支扩容即刻的 (v₁ − v₂)/2，ε_other 为另一分支同一母体的。Δv 未投影。"
          "扩容即刻 Δv = 2ε_own，该行 cos(Δv, ε_own) = 1；ε_other 与之独立，可作参照。", ""]
    L += imprint_table(res)
    L += ["## 萎缩对（单列，描述）", "", "各量为合并各层后的中位数；不做置换检验。", ""]
    L += atrophy_table(res)
    if res["acts"]:
        L += ["## 未回归的激活差相关（补充）", "", "Corr(d_A, d_R)，同一母体，中位数。", ""]
        L += raw_table(res)
    L += ["## 解释范围", "",
          "- 只用现有检查点与 2e 的同一批文档，属描述。",
          "- 权重的 ⊥ 分量去掉的是主干（扩容时）母体方向；激活残差对主干母体激活回归（主分析）或对本分支 a₁ + a₂ 回归（敏感性）。",
          "- |cos| 与 |Corr| 在零假设下也为正，只能与同样处理的随机配对比较；S_w、S_a 对交换副本标号不变，"
          "输入与输出差异不同步复现时以 0 为中心。带符号的 Corr(r_A, r_R) 随副本标号变号，其中位数与 p 只作参照。",
          "- 共享数据顺序：即使判为重现，也不能区分主干与数据顺序的作用。", ""]
    return "\n".join(L), head


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("docs/results/p0b_direction.md"))
    ap.add_argument("--summary", type=Path, default=None, help="also write the summary sentence here")
    args = ap.parse_args()
    res = json.loads(args.result.read_text(encoding="utf-8"))
    md, head = render(res, args.result)
    args.out.write_text(md, encoding="utf-8")
    if args.summary:
        args.summary.write_text(head + "\n", encoding="utf-8")
    print(head)


if __name__ == "__main__":
    main()
