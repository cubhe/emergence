#!/usr/bin/env python3
"""Render docs/results/p0b_datastream.md (PLAN 2i) from the result.json of p0b_datastream.py analyze.

Every number in the report comes from the result JSON; the registered statement is recomputed from the unrounded
values (p0b_datastream.decide) and must equal the stored one. A dry run (A in the role of D) is rendered only with
--allow-dry-run, under a banner.
"""
import argparse
import json
from pathlib import Path

import p0b_datastream as ds
import p0b_direction as pd
import report_p0b_direction as r2g

f, e, pval, code, table, require = r2g.f, r2g.e, r2g.pval, r2g.code, r2g.table, r2g.require
PAIR = {"AR": "(A,R)", "RD": "(R,D)", "AD": "(A,D)"}
SAMPLE = {"main": "主样本：A、R、D 都有效", "RD_only": "敏感性：R、D 都有效",
          "loose": "敏感性：A、R、D 两副本激活频率都 ≥ 1%，不筛次副本贡献"}
LABEL = {
    "abs_cos_v_perp": "|cos(Δv⊥)|", "abs_cos_w_perp": "|cos(Δw⊥)|", "S_w": "S_w",
    "abs_cos_v": "|cos(Δv)|（原始）", "abs_cos_w": "|cos(Δw)|（原始）", "S_w_raw": "原始量的耦合积（补充）",
    "corr_p": "Corr(r)", "abs_corr_p": "|Corr(r)|", "S_a": "S_a",
    "corr_s": "Corr，对 s 回归", "abs_corr_s": "|Corr|，对 s 回归", "S_a_s": "S_a，对 s 回归",
    "cos_v": "cos(Δv)（带符号，原始）", "cos_v_perp": "cos(Δv⊥)（带符号）",
    "abs_cos_v_pp": "|cos(Δv⊥⊥)|（双重正交）", "abs_cos_w_pp": "|cos(Δw⊥⊥)|（双重正交）",
    "S_w_pp": "S_w⊥⊥（双重正交）", "S_a_s_pp": "S_a⊥⊥（对 s 回归，双重正交）",
    "abs_cos_m_v_perp": "|cos(m_v⊥)|（共同漂移）", "abs_cos_m_w_perp": "|cos(m_w⊥)|（共同漂移）",
}
RHO_LABEL = {"abs_cos_v_perp": "ρ(|cos(Δv⊥)|)", "abs_cos_w_perp": "ρ(|cos(Δw⊥)|)", "abs_corr_p": "ρ(|Corr(r)|)",
             "abs_cos_m_v_perp": "ρ_m,v", "abs_cos_m_w_perp": "ρ_m,w", "S_w": "S_w 比值", "S_a": "S_a 比值"}
STATUS = {"consistent", "not_consistent", "undetermined", "not_evaluable", "check_failed"}
SEEDS = tuple(map(str, pd.SEEDS))


def validate(res, allow_dry_run=False):
    require(res.get("kind") == ds.ANALYZE_KIND, "not a p0b_datastream analyze result")
    require(not res["dry_run"] or allow_dry_run, "dry run (A in the role of D): pass --allow-dry-run")
    require(res["steps"] == list(pd.STEPS) and res["final"] == pd.FINAL, "unexpected steps")
    require(res["decision"]["status"] in STATUS, "unknown status")
    require(ds.decide(res) == res["decision"], "stored statement differs from the registered rule")
    s = res["settings"]
    require((s["n_perm"], s["rng_seed"], s["alpha"]) == (pd.N_PERM, pd.RNG_SEED, pd.ALPHA), "unexpected settings")
    if res["decision"]["status"] == "check_failed":
        return
    require(sorted(res["seeds"]) == sorted(SEEDS), "unexpected seeds")
    for seed, sres in res["seeds"].items():
        for step in map(str, pd.STEPS):
            for sample, pairs in sres["steps"][step]["samples"].items():
                for pair, summ in pairs.items():
                    for name, r in summ["null"].items():
                        require(name in ds.STATS, f"unknown statistic {name}")
                        if r is not None and r["p"] is not None:
                            require(r["n_perm"] == s["n_perm"], "permutation count")
                            require(r["p"] == r["n_ge"] / r["n_perm"], f"seed {seed} step {step} {sample} {pair} {name}: p")


def null_of(res, seed, step, sample, pair, name):
    return (res["seeds"][seed]["steps"][str(step)]["samples"].get(sample, {}).get(pair, {}).get("null", {}).get(name))


def cell(r):
    return "—" if r is None else f"{f(r['observed'])} / {f(r['null_median'])}（{pval(r)}）"


def summary(res):
    d = res["decision"]
    step = f"{res['final']:,}"
    if d["status"] == "check_failed":
        return f"{d['statement']}。按登记，核验任一不通过即停，方向结果未计算，第 {step} 步不判读。"
    if d["status"] == "not_evaluable":
        return f"第 {step} 步：{d['statement']}。"
    parts = []
    for stat in ds.S_STATS:
        rows = [null_of(res, s, res["final"], "main", ds.DECISION_PAIR, stat) for s in SEEDS]
        parts.append(f"{stat} 的实测中位数为 {'、'.join(f(r['observed']) for r in rows)}"
                     f"（单侧置换 p 为 {'、'.join(pval(r) for r in rows)}）")
    text = (f"第 {step} 步，主对 (R,D)（两者只共享主干）在种子 {'、'.join(SEEDS)} 依次为：" + "；".join(parts)
            + f"。按登记判据记“{d['statement']}”")
    if d["status"] != "consistent":
        return text + "。"
    return text + addendum_text(res)


def addendum_text(res):
    """The addendum (or why there is none), the common-drift reference and the note of a consistent statement."""
    d = res["decision"]
    text = ""
    rhos = "；".join(f"种子 {s}：" + "、".join(f"{RHO_LABEL[x]} = {f(d['rho'][f'{s}_{x}'], 3)}" for x in ds.RHO_STATS)
                    for s in SEEDS)
    if d["addendum"] is None:
        text += f"；六个 ρ_x（{rhos}）中有无定义者，不追加。"
    else:
        text += f"；按六个 ρ_x（{rhos}）追加“{d['addendum']}”。"
    text += "并列共同漂移参照：" + "；".join(
        f"种子 {s} ρ_m,v = {f(d['rho_m'][f'{s}_v'], 3)}、ρ_m,w = {f(d['rho_m'][f'{s}_w'], 3)}" for s in SEEDS) + "。"
    if d["note"]:
        text += f"各 ρ_x 与同种子、同侧 ρ_m 之差的绝对值都 < {d['rho_m_tol']:g}，注明“{ds.NOTE}”。"
    return text


def measured_offset(x):
    """The data offset that every checkpoint of D records in args and identity alike (no record counts as 0, as in
    the check), else None."""
    vals = {str(0 if v[k] is None else v[k]) for v in x["d_checkpoints"].values() for k in ("args", "identity")}
    return int(vals.pop()) if len(vals) == 1 and next(iter(vals)).isdigit() else None


def header_lines(res, source):
    L = [f"结果来自 {code(source)}。方法和判据见 [PLAN](../PLAN.md) 2i。"
         f"分析脚本 SHA-256 {code(res['script_sha256'])}，运行时 PLAN SHA-256 {code(res['plan_sha256'])}，"
         f"git HEAD {code(res['git_head'])}"
         + (f"（工作区另有 {len(res['git_modified'])} 个已跟踪文件未提交：{'、'.join(code(x.strip()) for x in res['git_modified'])}）"
            if res["git_modified"] else "") + f"，分析作业 {res['slurm_job_id'] or '—'}。", ""]
    ref = res["ref_2g"]
    L += [f"2g 参照：{code(ref['path'])}（SHA-256 {code(ref['sha256'])}；其分析脚本 SHA-256 {code(ref['script_sha256'])}）。", ""]
    jobs = res.get("train_jobs") or {}
    L += ["D 的训练作业（取自 D 第 " + f"{res['final']:,} 步检查点的启动记录）："
          + "；".join(f"种子 {s} " + ("、".join(map(str, jobs.get(s) or [])) or "—") for s in SEEDS) + "。", ""]
    rows = [[s, code(a["path"]), a["device"], a["slurm_job_id"] or "—", code(a["script_sha256"][:16]),
             code(a["plan_sha256"][:16]), code(a["git_head"]),
             f"{a['n_docs']:,} × {a['n_positions'] // a['n_docs']} = {a['n_positions']:,}",
             f"{a['positions'][0]}–{a['positions'][1]}"] for s, a in sorted(res["acts"].items())]
    L += table(["种子", "激活结果", "设备", "作业", "脚本 SHA-256（前 16 位）", "运行时 PLAN SHA-256（前 16 位）", "git HEAD",
                "文档 × 位置", "输入位置"], rows)
    return L


def check_rows(res):
    c = res["checks"]
    yes = lambda x: "通过" if x else "未通过"
    rows = [["(i)", "—", code("--data-offset 0") + " 与原代码逐位相同",
             "由单元测试覆盖（tests/test_train_resume.py），本脚本不运行", "—"]]
    for s in SEEDS:
        x = c.get("ii", {}).get(s)
        if x is None:
            rows.append(["(ii)", s, "D 与 A 的扩容即刻检查点", "未进行", "—"])
        else:
            opt = ("未比较" if not x["opt_compared"] else "逐位相同" if x["opt_identical"]
                   else f"{x['n_opt_differs']:,} 处不同")
            rows.append(["(ii)", s, "D 与 A 的扩容即刻检查点：模型张量逐位相同",
                         f"{x['n_model_tensors'] - x['n_model_differs']:,} / {x['n_model_tensors']:,} 个张量相同；"
                         f"优化器状态（只报告）：{opt}", yes(x["passed"])])
    for s in SEEDS:
        x = c.get("iii", {}).get(s)
        if x is None:
            rows.append(["(iii)", s, "D 的数据偏移", "未进行", "—"])
            continue
        rec = lambda v: " / ".join("无记录" if v[k] is None else str(v[k]) for k in ("args", "identity"))
        offs = sorted({rec(v) for v in x["d_checkpoints"].values()})
        ex = sorted({rec(v) for v in x["existing_checkpoints"].values()})
        off = measured_offset(x)
        read = ("D 的各检查点偏移记录不一致，不给读批范围" if off is None
                else f"D 读第 {res['grown_step'] + off:,}–{res['final'] - 1 + off:,} 批")
        rows.append(["(iii)", s, "D 读的最小批号大于已有运行读过的最大批号",
                     f"D 的 {len(x['d_checkpoints'])} 个检查点 data_offset（args / identity）：{'；'.join(offs)}；"
                     f"主干、A、R 的 {len(x['existing_checkpoints'])} 个检查点：{'；'.join(ex)}（无记录者写于该选项之前，按 0 计）；"
                     f"{read}，已有运行最大批号 {x['existing_max_batch']:,}",
                     yes(x["passed"]) + ("" if x["enforced"] else "（干跑：不强制）")])
    for s in SEEDS:
        x = c.get("iv", {}).get(s)
        if x is None or "passed" not in x:
            rows.append(["(iv)", s, "在 2g 原样本上重算 (A,R)", "未进行", "—"])
            continue
        same = "、".join(k for k, v in x["same_inputs"].items() if v)
        rows.append(["(iv)", s, "在 2g 原样本上重算 (A,R)，复现 2g 的 result.json",
                     f"不一致 {x['n_mismatch']} 处；权重量最大绝对差 {e(x['max_weight_diff'])}"
                     f"（容差 {res['settings']['weight_tol']:g}），激活量最大绝对差 {e(x['max_act_diff'])}"
                     f"（容差 {res['settings']['act_tol']:g}）；整数与 p 要求相等；与 2g 相同的输入：{same or '无'}",
                     yes(x["passed"])])
    for s in SEEDS:
        x = c.get("v", {}).get(s)
        if x is None:
            rows.append(["(v)", s, "共同样本上 (A,R) 的 S_w、S_a 中位数 > 0", "未进行", "—"])
            continue
        rows.append(["(v)", s, f"共同样本上 (A,R) 的 S_w、S_a 中位数 > 0（第 {x['step']:,} 步）",
                     f"S_w {f(x['observed']['S_w'])}，S_a {f(x['observed']['S_a'])}（{x['n']:,} 对）", yes(x["passed"])])
    return table(["核验", "种子", "内容", "结果", "判定"], rows)


def decision_table(res):
    rows = []
    for s in SEEDS:
        for stat in ds.S_STATS:
            r = null_of(res, s, res["final"], "main", ds.DECISION_PAIR, stat)
            ok = res["decision"]["criteria"].get(f"{s}_{stat}")
            if r is None:
                rows.append([s, stat, "—", "—", "—", "—", "—", "不可评"])
                continue
            rows.append([s, stat, f(r["observed"]), f"{r['n']:,}",
                         f"{f(r['null_median'])} / {f(r['null_q95'])} / {f(r['null_q99'])}",
                         "—" if r["n_ge"] is None else f"{r['n_ge']} / {r['n_perm']}", pval(r),
                         "不可评" if ok is None else ("是" if ok else "否")])
    return table(["种子", "(R,D) 统计量", "实测中位数", "对数", "置换中位数的中位数 / 95% / 99% 分位", "置换中 ≥ 实测",
                  "单侧 p", f"p < {res['decision']['alpha']:g} 且实测 > 0"], rows)


def rho_tables(res):
    names = (*ds.RHO_STATS, *ds.M_STATS.values(), *ds.S_STATS)
    L = []
    for sample in ("main", "loose"):
        for pair in ("RD", "AD"):
            rows = []
            for s in SEEDS:
                for t in map(str, pd.STEPS):
                    tab = res["seeds"][s]["steps"][t]["rho"].get(sample, {}).get(pair)
                    if tab is None:
                        continue
                    diffs = ["—" if tab[x] is None or tab[ds.M_STATS[side]] is None
                             else f(abs(tab[x] - tab[ds.M_STATS[side]]), 3) for x, side in ds.RHO_STATS.items()]
                    rows.append([s, t, *(f(tab[x], 3) for x in names), " / ".join(diffs)])
            L += [f"**{PAIR[pair]} 对 (A,R)，{SAMPLE[sample]}**" + ("（登记的 ρ_x）" if sample == "main" and pair == "RD"
                                                                 else "（描述）"), ""]
            L += table(["种子", "步", *(RHO_LABEL[x] for x in names), "|ρ_x − ρ_m|（v / w / Corr）"], rows)
    return L


def sample_table(res):
    rows = []
    for s in SEEDS:
        for t in map(str, pd.STEPS):
            c = res["seeds"][s]["steps"][t]["counts"]
            tot = lambda k: f"{sum(c[k]):,}"
            rows.append([s, t, *(tot(f"eff_{k}") for k in ds.NAMES), *(tot(f"eff_{p}") for p in ds.PAIRS),
                         " / ".join(f"{v:,}" for v in c["main"]) + f"（{sum(c['main']):,}）",
                         " / ".join(tot(f"excluded_{p}") for p in ds.PAIRS), tot("loose")])
    return table(["种子", "步", "A 有效", "R 有效", "D 有效", "A∩R", "R∩D", "A∩D", "主样本 A∩R∩D（逐层，合计）",
                  "因要求三分支都有效而排除：(A,R) / (R,D) / (A,D) 各自样本中的对数", "激活频率样本"], rows)


def step_tables(res, sample):
    L = []
    pairs = ds.SAMPLES[sample]
    for s in SEEDS:
        for t in pd.STEPS:
            rows = []
            for name in ds.STATS:
                cells = [null_of(res, s, t, sample, p, name) for p in pairs]
                if any(c is not None for c in cells):
                    rows.append([LABEL[name], *map(cell, cells)])
            L += [f"**种子 {s}，第 {t:,} 步**（每格：实测中位数 / 置换中位数的中位数（单侧 p））", ""]
            L += table(["统计量", *(PAIR[p] for p in pairs)], rows)
    return L


def ad_table(res):
    rows = []
    for s in SEEDS:
        for t in pd.STEPS:
            c = res["seeds"][s]["steps"][str(t)]["contrast"]["main"]
            rows.append([s, f"{t:,}", cell(null_of(res, s, t, "main", "AD", "cos_v")),
                         cell(null_of(res, s, t, "main", "AD", "cos_v_perp")), f(c["S_w"]), f(c["S_a"])])
    return table(["种子", "步", "cos(Δv_A, Δv_D)（带符号，原始；实测 / 置换（p））", "cos(Δv⊥_A, Δv⊥_D)（补充）",
                  "S_w(A,D) − S_w(R,D)", "S_a(A,D) − S_a(R,D)"], rows)


def sensitivity_table(res, names):
    rows = []
    for s in SEEDS:
        for t in pd.STEPS:
            for p in ds.PAIRS:
                rows.append([s, f"{t:,}", PAIR[p], *map(cell, (null_of(res, s, t, "main", p, x) for x in names))])
    return table(["种子", "步", "对", *(LABEL[x] for x in names)], rows)


def enrichment_table(res):
    rows = []
    for s in SEEDS:
        for t in map(str, pd.STEPS):
            a = res["seeds"][s]["steps"][t]["atrophy_enrichment"]
            rows.append([s, t, *(f"{f(a[p]['median'], 1)}（{a[p]['n_atrophied'][0]:,} / {a[p]['n_atrophied'][1]:,}）"
                                 for p in ds.PAIRS)])
    return table(["种子", "步", *(f"{PAIR[p]} 富集倍数（两分支萎缩数）" for p in ds.PAIRS)], rows)


def imprint_table(res):
    keys = ("own", "own_abs", "other", "other_abs")
    rows = []
    for s in SEEDS:
        sres = res["seeds"][s]
        g = sres["grown_imprint_D"]
        rows.append([s, f"{res['grown_step']:,}（扩容即刻）", "全部母体", f"{g['own']['n']:,}",
                     *(f(g[k]["median"], 3) for k in keys)])
        for t in map(str, pd.STEPS):
            for key, label in (("main", "主样本"), ("not_main", "主样本以外")):
                x = sres["steps"][t]["imprint_D"][key]
                rows.append([s, t, label, f"{x['own']['n']:,}", *(f(x[k]["median"], 3) for k in keys)])
    return table(["种子", "步", "母体", "对数", "cos(Δv_D, ε_A) 中位数", "|cos(Δv_D, ε_A)| 中位数",
                  "cos(Δv_D, ε_R) 中位数", "|cos(Δv_D, ε_R)| 中位数"], rows)


def eval_table(res):
    ev = res["eval_loss"]
    steps = sorted({int(t) for s in SEEDS for v in (ev.get(s) or {}).values() if v for t in v})
    rows = []
    for t in steps:
        cells = [f(((ev.get(s) or {}).get(name) or {}).get(str(t))) for s in SEEDS for name in ds.NAMES]
        rows.append([f"{t:,}", *cells])
    return table(["步", *(f"种子 {s} {name}" for s in SEEDS for name in ds.NAMES)], rows)


def forward_tables(res):
    rows = [[s, name, c["docs"], e(c["max_abs"]), e(c["mean_abs"])]
            for s, a in sorted(res["acts"].items()) for name, c in a["forward_check"].items()]
    L = table(["种子", "模型", "文档数", "最大绝对差", "平均绝对差"], rows)
    rows = [[s, t, PAIR[p], e(c["diag_max_abs"]), e(c["residual_mean_rel_max"])]
            for s in SEEDS for t in map(str, pd.STEPS)
            for p, c in res["seeds"][s]["steps"][t]["acts_check"].items()]
    return L + ["两遍流式累积的自洽：同母体残差相关分别由第二遍的交叉积和第一遍的矩算出，两者之差；残差均值应为 0。"
                f"超过 {res['settings']['diag_tol']:g} 即中止。", ""] + table(
        ["种子", "步", "对", "两种算法的同母体相关最大差", "残差均值的相对最大值"], rows)


def layer_tables(res):
    final = res["final"]
    names = ("S_w", "S_a", "abs_cos_v_perp", "abs_cos_w_perp", "abs_corr_p")
    L = []
    for s in SEEDS:
        rows = []
        for p in ds.PAIRS:
            for name in names:
                r = null_of(res, s, final, "main", p, name)
                if r is not None:
                    rows.append([PAIR[p], LABEL[name], *("—" if x is None else f"{f(x['observed'])}（{pval(x)}）"
                                                        for x in r["layers"])])
        n_layers = len(res["seeds"][s]["steps"][str(final)]["counts"]["main"])
        L += [f"**种子 {s}，第 {final:,} 步，主样本**（每格：该层实测中位数（单侧 p））", ""]
        L += table(["对", "统计量", *(f"层 {i}" for i in range(n_layers))], rows)
    return L


def render(res, source, allow_dry_run=False):
    validate(res, allow_dry_run)
    st = res["settings"]
    head = summary(res)
    L = ["# Phase 0b：分化方向由共同主干还是共同数据流决定（2i）", ""]
    if res["dry_run"]:
        L += ["> **干跑**：D 的位置用 A（center）的检查点冒充，只用于确认流程，不是 2i 的结果。", ""]
    L += [head, "",
          f"A 为 center，R 为 center_rep，D 为 {res['branches']['D']}。三者从同一主干（第 {res['grown_step']:,} 步）按同一方式分裂。"
          f"D 与 A 的分裂噪声相同，只是第 t 步读同一数据置换中的第 t + {res['data_offset']:,} 批；D 与 R 只共享主干。"
          "主对为 (R,D)；(A,D)、敏感性、其他步与分层只作描述。本节能区分“分裂时的主干状态”与“分裂后读到的具体批次”，"
          "不能区分母体单元自身与主干其余参数，一致性下降时也不能区分批次内容与顺序。", ""]
    L += header_lines(res, source)
    L += ["## 核验", "", "登记的核验，任一不通过即停，不读方向结果。", ""] + check_rows(res)
    if res["decision"]["status"] == "check_failed":
        return "\n".join(L), head
    L += [f"## 判定（第 {res['final']:,} 步，主对 (R,D)，主样本）", ""] + decision_table(res)
    L += [f"判定：{res['decision']['statement']}"
          + (addendum_text(res) if res["decision"]["status"] == "consistent" else "。"), ""]
    L += ["## 扣底噪的线性比值 ρ", "",
          "ρ = (x(P) − x₀(P)) / (x(A,R) − x₀(A,R))，x 为实测中位数，x₀ 为置换中位数的中位数；同一样本、同一步。"
          "ρ_x 取 |cos(Δv⊥)|、|cos(Δw⊥)|、|Corr(r)|；ρ_m,v、ρ_m,w 为共同漂移 m 的同样比值（参照，不是上限）；"
          "S_w、S_a 是两个相似度的乘积，其比值只并列描述。分母不为正时记 —。"
          f"判定只用主样本、(R,D)、第 {res['final']:,} 步：都 ≥ {st['rho_hi']:g} 记主干，都 ≤ {st['rho_lo']:g} 记数据流，"
          f"否则两者都有贡献；与同种子、同侧 ρ_m 之差都 < {st['rho_m_tol']:g} 时注明。不把 ρ 读作因果分解或方差分解。", ""]
    L += rho_tables(res)
    L += ["## 样本", "",
          "有效对按 2c 的定义（两副本激活频率都 ≥ 1%、次副本输出贡献 ≥ 20%、D 有定义），取各分支自己的 FineWeb-Edu 分化统计。", ""]
    L += sample_table(res)
    L += ["## 各步主样本统计（描述）", "",
          "零分布：同层、同一样本内，把 X 的母体 j 与 Y 的母体 π(j) 配对（π 为无不动点的随机置换），"
          f"{st['n_perm']:,} 次，default_rng({st['rng_seed']})，每个种子、步与样本重新建生成器，层按顺序抽取，"
          "同一样本的三对与各统计量共用。统计量为全部层合并后的中位数；单侧 p 为置换中位数 ≥ 实测中位数的比例。"
          "Δv⊥、Δw⊥ 去掉主干母体方向；⊥⊥ 另去掉本步本分支两副本均值方向；m 为共同漂移 (v₁+v₂)/2 − v/2、"
          "[(w₁+w₂)/2 − w, (b₁+b₂)/2 − b]，去掉主干母体方向。", ""]
    L += step_tables(res, "main")
    L += ["## (A,D)：同噪声、不同数据流（描述）", "",
          "两者噪声相同；cos(Δv_A, Δv_D) 显著为正说明噪声决定哪个副本走向哪一侧。", ""] + ad_table(res)
    L += ["## 共同漂移泄漏的敏感性与共同漂移参照（描述）", "", "主样本；每格：实测中位数 / 置换中位数的中位数（单侧 p）。", ""]
    L += sensitivity_table(res, ("S_w", "S_w_pp", "abs_cos_v_pp", "abs_cos_w_pp", "S_a_s", "S_a_s_pp"))
    L += sensitivity_table(res, ("abs_cos_m_v_perp", "abs_cos_m_w_perp"))
    L += ["## 敏感性样本（描述）", "", f"### {SAMPLE['RD_only']}", ""] + step_tables(res, "RD_only")
    L += [f"### {SAMPLE['loose']}", ""] + step_tables(res, "loose")
    L += ["## 萎缩对的跨分支重叠富集倍数（描述）", "",
          "同 2c：萎缩 = 母体在该分支不是有效对；逐层 |A_X ∩ A_Y| / (|A_X||A_Y| / N)，N 为该层全部母体，取层间中位数。", ""]
    L += enrichment_table(res)
    L += ["## D 的噪声印记（描述）", "",
          "ε_A、ε_R 为 A、R 扩容即刻的 (v₁ − v₂)/2；D 的分裂噪声即 A 的（核验 (ii)）。Δv_D 未投影。", ""]
    L += imprint_table(res)
    L += ["## 训练日志的 eval_loss（描述）", "", "取各分支 log.jsonl 中记录的 eval_loss。", ""] + eval_table(res)
    L += ["## 前向口径核验", "",
          "用 p0b_gain_scores.py 的 score 对主干、A、R 的前若干篇文档重新打分，与 2e 存档的逐位置 NLL 比较（nat）。"
          "D 没有 2e 的逐位置 NLL，跳过该项。", ""]
    L += forward_tables(res)
    L += ["## 各层（描述）", ""] + layer_tables(res)
    L += ["## 解释范围", "",
          "- 只用现有检查点、新分支 D 与 2e 的同一批文档，属描述。",
          "- 主对 (R,D) 只共享主干；(A,R) 共享主干与数据流；(A,D) 共享主干与噪声。",
          "- |cos| 与 |Corr| 在零假设下也为正，只能与同样处理的随机配对比较；S_w、S_a 对交换副本标号不变。",
          "- 不把 ρ 读作因果分解或方差分解；不把“由主干决定”读作“由母体单元自身决定”。", ""]
    return "\n".join(L), head


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("docs/results/p0b_datastream.md"))
    ap.add_argument("--summary", type=Path, default=None, help="also write the summary sentence here")
    ap.add_argument("--allow-dry-run", action="store_true")
    args = ap.parse_args()
    res = json.loads(args.result.read_text(encoding="utf-8"))
    md, head = render(res, args.result, args.allow_dry_run)
    args.out.write_text(md, encoding="utf-8")
    if args.summary:
        args.summary.write_text(head + "\n", encoding="utf-8")
    print(head)


if __name__ == "__main__":
    main()
