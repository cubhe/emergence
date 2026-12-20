#!/usr/bin/env python3
"""Render the Phase 0b last-layer FFN domain double-dissociation report.

Reads result.json and writes a Chinese Markdown report plus a one-line PLAN summary.
Every number comes from the JSON. Malformed input raises ValueError or KeyError.
"""
import argparse
import json
import math
from pathlib import Path

SEEDS = (0, 1)
BRANCHES = ("center", "center_rep", "E")
CORPORA = ("PubMed Abstracts", "Github", "FineWeb-Edu")
AGG = (("gap", "E-A"), ("after", "E-目标干预后A"), ("target", "目标损伤"), ("control", "对照损伤"), ("extra", "差"))
KEYS = set("seed branch id xy score effects pvals p matrix parent p_adj passed stratified".split())
sci = "{:.2e}".format  # nats/token values
pfmt = "{:.3g}".format  # p-values


def check_finite(x, path="$"):
    """Recursively reject NaN or infinite floats."""
    if isinstance(x, float) and not math.isfinite(x):
        raise ValueError(f"non-finite value at {path}")
    items = x.items() if isinstance(x, dict) else enumerate(x) if isinstance(x, list) else ()
    for k, v in items:
        check_finite(v, f"{path}/{k}")


def load(path):
    """Load result.json and enforce group size, parent-set and pass-flag invariants."""
    res = json.loads(path.read_text(encoding="utf-8"))
    check_finite(res)
    alpha, groups = res["alpha"], {(s, b): [] for s in SEEDS for b in BRANCHES}
    if res["meta"]["intervention"] != "zero" or res["meta"]["domains"] != list(CORPORA[:2]):
        raise ValueError("unexpected intervention or domain order")
    for c in res["candidates"]:
        if missing := KEYS.difference(c):
            raise KeyError(f"candidate missing {sorted(missing)}")
        if c["p"] != max(c["pvals"].values()) or not 0 <= c["p"] <= c["p_adj"] <= 1:
            raise ValueError("inconsistent p-values")
        if c["passed"] is not (c["p_adj"] <= alpha):
            raise ValueError(f"passed != (p_adj <= alpha) at seed {c['seed']} {c['branch']} id {c['id']}")
        groups[c["seed"], c["branch"]].append(c)  # unknown seed or branch raises KeyError
    for (s, b), cs in groups.items():
        if len(cs) != 12 or len({c["id"] for c in cs}) != 12:
            raise ValueError(f"seed {s} {b} needs exactly 12 distinct parent ids")
    for s in SEEDS:
        if {c["id"] for c in groups[s, "center"]} != {c["id"] for c in groups[s, "center_rep"]}:
            raise ValueError(f"seed {s} center and center_rep parent ids differ")
        chosen = [c["id"] for c in groups[s, "center"] if c["passed"]]
        agg = res["aggregate"][str(s)]
        if (agg is None) != (not chosen) or (chosen and agg["ids"] != chosen):
            raise ValueError("inconsistent aggregation cohort")
    return res, groups


def pair(a, b):
    return f"{sci(a)} / {sci(b)}"


def ci(t):
    point, lo, hi = t
    return f"{sci(point)} [{sci(lo)}, {sci(hi)}]"


def table(head, rows):
    """Render a Markdown table as a list of lines."""
    lines = ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
    return lines + ["| " + " | ".join(map(str, r)) + " |" for r in rows]


def directional(c):
    """True if every mean-direction effect is > 0. Numerical direction only, not a test."""
    return all(v > 0 for v in c["effects"].values())


def replicated(groups, s):
    """Parents passing in both center and center_rep for one seed."""
    a, b = ({c["id"] for c in groups[s, br] if c["passed"]} for br in ("center", "center_rep"))
    return len(a & b)


def rank(c):
    """Smallest raw p, then highest calibration score, then smallest id."""
    return c["p"], -c["score"], c["id"]


def conclusion(res, groups):
    """Deterministic conclusion shared by the report and the PLAN summary."""
    parts, center_total = [], 0
    for s in SEEDS:
        n = {b: sum(c["passed"] for c in groups[s, b]) for b in BRANCHES}
        center_total += n["center"]
        agg = "未触发" if res["aggregate"][str(s)] is None else "已触发"
        parts.append(f"种子 {s} 的 center 候选有 {sum(map(directional, groups[s, 'center']))}/{len(groups[s, 'center'])} 对均值方向全部符合预期，"
                     f"经 Holm 校正后 center 通过 {n['center']} 对，center_rep 通过 {n['center_rep']} 对，"
                     f"同母体复现 {replicated(groups, s)} 对，E 通过 {n['E']} 对，聚合干预{agg}")
    if center_total == 0:
        parts.insert(0, "在该样本和联合判据下未确认领域双重分离，不能推出不存在分工")
    return "。".join(parts) + "。"


def reading(groups):
    """Describe the registered contrasts and rows already selected for display."""
    center = [c for s in SEEDS for c in groups[s, "center"]]
    cross = {"x0-2x1", "x0+2x1", "y1-2y0", "y1+2y0"}
    limiting = sum(max(c["pvals"], key=c["pvals"].get) in cross for c in center)
    reversal = sum(min(c["effects"][k] for k in ("x0-y0", "y1-x1")) > 0 for c in center)
    total = len(center)
    lines = [
        f"合并列示各个种子的 center 候选，{reversal}/{total} 对在两域中呈现相反的单消融损伤排序，"
        f"{sum(map(directional, center))}/{total} 对同时满足全部均值方向。"
        f"有 {limiting}/{total} 对的最大 p 来自跨域选择性检验。"
        f"center 最小的未校正联合 p 为 {pfmt(min(c['p'] for c in center))}。"
    ]
    for seed in SEEDS:
        first, repeat = (min(groups[seed, b], key=rank) for b in BRANCHES[:2])
        if first["id"] == repeat["id"] and first["xy"] == repeat["xy"]:
            lines += ["", f"种子 {seed} 的母体 {first['id']} 在 center 和 center_rep 中的原始联合 p 都是各自分支最低，"
                      f"校准选出的单元方向相同。两个分支的原始 p 分别为 {pfmt(first['p'])} 和 {pfmt(repeat['p'])}，"
                      f"校正后分别为 {pfmt(first['p_adj'])} 和 {pfmt(repeat['p_adj'])}。"
                      "这是按确认结果展示的例子，复现判定仍须两个分支都通过。"]
    return lines


def diagnostic_lines(candidates):
    """Build Markdown lines for a standalone diagnostic section.

    Input is the ``candidates`` array from result.json. Values are assumed
    valid. Groups are ordered by seed ascending, then by branch in the fixed
    order center, center_rep, E. Only groups present in the input are listed.
    All counts are descriptive and derived from the input.
    """
    categories = [
        ("母体双域", ("p0", "p1")),
        ("主效应", ("x0", "y1")),
        ("同域反转", ("x0-y0", "y1-x1")),
        ("跨域选择性", ("x0-2x1", "x0+2x1", "y1-2y0", "y1+2y0")),
        ("联合消融", ("b0", "b1")),
    ]
    key_order = [k for _, keys in categories for k in keys]
    branch_order = BRANCHES
    key_to_cat = {k: name for name, keys in categories for k in keys}
    cat_names = [name for name, _ in categories]

    # Group candidates by (seed, branch).
    groups = {}
    for cand in candidates:
        groups.setdefault((cand["seed"], cand["branch"]), []).append(cand)
    group_keys = sorted(
        groups, key=lambda sb: (sb[0], branch_order.index(sb[1]))
    )

    def row(cells):
        return "| " + " | ".join(str(c) for c in cells) + " |"

    def sep(n):
        return "|" + "|".join(["---"] * n) + "|"

    # Table 1: direction counts on the confirmation set.
    head1 = ["种子", "分支", "候选数", "校准分数为正"] + cat_names + ["同时满足"]
    lines = [
        "## 各项条件的表现",
        "",
        "### 确认集方向计数",
        "",
        row(head1),
        sep(len(head1)),
    ]
    for seed, branch in group_keys:
        members = groups[(seed, branch)]
        n_score = sum(1 for c in members if c["score"] > 0)
        cat_counts = [
            sum(1 for c in members if all(c["effects"][k] > 0 for k in keys))
            for _, keys in categories
        ]
        n_all = sum(
            1 for c in members if all(v > 0 for v in c["effects"].values())
        )
        lines.append(
            row([seed, branch, len(members), n_score] + cat_counts + [n_all])
        )
    lines += [
        "",
        "除校准分数外，各项统计确认集上均值方向满足对应条件的候选数。"
        "各列独立计数，不检验显著性。",
        "",
    ]

    # Table 2: which test category holds the largest p-value per candidate.
    head2 = ["种子", "分支", "候选数"] + cat_names
    lines += [
        "### 哪类条件的 p 值最大",
        "",
        row(head2),
        sep(len(head2)),
    ]
    for seed, branch in group_keys:
        members = groups[(seed, branch)]
        counts = {name: 0 for name in cat_names}
        for c in members:
            pvals = c["pvals"]
            best_key = max(key_order, key=pvals.get)
            counts[key_to_cat[best_key]] += 1
        lines.append(
            row([seed, branch, len(members)] + [counts[n] for n in cat_names])
        )
    lines += [
        "",
        "每个候选只记 p 最大的检验，并列时按登记顺序"
        "只记首项，按上表的类别合并计数。此表只用于解释合取检验，"
        "不能用于放松判据。",
    ]
    return lines


def render(res, groups, path, text):
    """Build the full Markdown report."""
    a, meta = res["alpha"], res["meta"]
    docs = {k: "、".join(f"{d} {len(v)} 篇" for d, v in meta["doc_ids"][k].items()) for k in ("cal", "confirm")}
    L = ["# Phase 0b 末层 FFN 领域双重分离", "", text, "", *reading(groups), "",
         "## 输入", "", f"- 结果文件 `{path}`",
         f"- 运行前 PLAN 的 SHA-256 `{meta['plan_sha256']}`", f"- 设备 `{res['device']}`，α 为 {a}",
         f"- 校准集每域文档数 {docs['cal']}", f"- 确认集每域文档数 {docs['confirm']}", "", "## 口径", "",
         f"- 只测末层 FFN。每篇读前 {meta['prefix_tokens']} 个词元，计算末尾 {meta['n_pred']} 个词元的平均负对数似然（NLL）。",
         "- 域 0 为 PubMed Abstracts，域 1 为 Github。损伤表中每格斜线左侧为 PubMed，右侧为 Github。",
         "- center 是克隆扩容，center_rep 换分裂噪声且跟踪同一母体。x 和 y 在校准时分别指定为偏好 PubMed 和 Github 的单元。",
         "- 校准集用梯度近似筛选候选，确认集重算完整词表上的损失。",
         "- 干预将相应激活置零。损伤为干预后 NLL 减去基线，正值表示预测变差。母体与双副本联合消融都须在两域产生正损伤。",
         "- 主效应要求 x 在 PubMed、y 在 Github 的单消融损伤为正。同域反转要求各域偏好单元的损伤高于另一单元。",
         "- 跨域选择性要求每个单元在偏好域的损伤大于另一域损伤绝对值的两倍。每篇等权，文档为统计单位。",
         f"- 每个候选取 {len(res['candidates'][0]['pvals'])} 项单侧检验中最大的 p，再对全部 {len(res['candidates'])} 个候选做 Holm 校正。",
         "- 随机扩容对照 E 将旧单元与同序号新单元配对。编号配对缺少谱系关系，比较只作描述。",
         "- 结果只代表选出的候选，不能据此估计全层比例或断言语义分化。文档按前缀去重，同源文本仍可能相关。",
         "- 损伤单位为 nats/token，用科学记数法表示。具体判据见 [PLAN](../PLAN.md) 的领域双重分离小节。", ""]
    rows1, rows2, rows3 = [], [], []
    for s in SEEDS:
        for b in BRANCHES:
            cs = groups[s, b]
            rows1.append([s, b, len(cs), sum(map(directional, cs)), sum(c["p"] <= a for c in cs),
                          sum(c["passed"] for c in cs), pfmt(min(c["p"] for c in cs)),
                          pfmt(min(c["p_adj"] for c in cs)), "—" if b == "E" else replicated(groups, s)])
            best = min(cs, key=rank)
            for c in sorted((c for c in cs if c is best or c["passed"]), key=rank):
                m, sm = c["matrix"], c["stratified"]["matrix"]
                name = max(c["pvals"], key=c["pvals"].__getitem__)  # most restrictive = largest p
                rows2.append([s, b, c["id"], f"{c['xy'][0]}, {c['xy'][1]}", "是" if c["passed"] else "否",
                              pair(*c["parent"]), *(pair(m[0][j], m[1][j]) for j in range(3)),
                              f"`{name}`", pfmt(c["pvals"][name]), pfmt(c["p_adj"])])
                strat = ["—", "—"] if sm is None else [pair(sm[0][j], sm[1][j]) for j in range(2)]
                rows3.append([s, b, c["id"], *strat])
    L += ["## 按种子和分支汇总", "",
          *table(["种子", "分支", "候选数", "方向全正", "原始 p≤α", "Holm 通过", "最小原始 p", "最小 Holm p",
                  "同母体复现"], rows1), "",
          "方向全正表示各项样本均值符合预期，统计证据以 Holm 校正结果为准。"
          "同母体复现为 center 和 center_rep 中同一母体均通过的数量。", "",
          "## 最小原始 p 候选与全部通过者", "",
          "每个种子和分支列出最小原始 p 的候选及全部通过者。打平时取校准分数最高者，再取最小编号。"
          "消融列为损伤增量。限制最强的检验为 p 最大的单侧检验。", "",
          *table(["种子", "分支", "编号", "单元 x, y", "通过", "母体损伤 域0 / 域1", "消融 x 域0 / 域1",
                  "消融 y 域0 / 域1", "联合消融 域0 / 域1", "限制最强的检验", "p", "Holm p"], rows2), "",
          "## 按母体响应强度分层后的损伤", "", "按母体在校准集上的响应强度四分位数分层，对各层等权平均。空层记为 —。本表只作描述。", "",
          *table(["种子", "分支", "编号", "消融 x 域0 / 域1", "消融 y 域0 / 域1"], rows3), "",
          "## 聚合干预", ""]
    for s in SEEDS:
        g = res["aggregate"][str(s)]
        if g is None:
            L += [f"种子 {s} 未触发聚合干预。", ""]
            continue
        rows = [[k, *(ci(g["corpora"][k][f]) for f, _ in AGG)] for k in CORPORA]
        L += [f"### 种子 {s}", "", "A 为 center。目标与匹配对照分别同时移除副本间差分贡献。方括号内是文档配对自助法区间。", "", *table(["语料", *(h for _, h in AGG)], rows), "",
              f"目标编号 {g['ids']} 的 RMS 为 [{', '.join(map(sci, g['target_rms']))}]。"
              f"对照编号 {g['controls']} 的 RMS 为 [{', '.join(map(sci, g['control_rms']))}]。", ""]
    L += diagnostic_lines(res["candidates"])
    return "\n".join(L).rstrip("\n") + "\n"


def main(argv=None):
    """CLI entry. Both outputs are rendered before either file is written."""
    ap = argparse.ArgumentParser(description="Render the Phase 0b domain double-dissociation report.")
    for flag in ("--result", "--out", "--summary"):
        ap.add_argument(flag, type=Path, required=True)
    args = ap.parse_args(argv)
    path = args.result.resolve()
    res, groups = load(path)
    text = conclusion(res, groups)
    report = render(res, groups, path, text)
    summary = f"- [领域双重分离结果](results/p0b_dd.md)　{text}\n"
    args.out.write_text(report, encoding="utf-8")
    args.summary.write_text(summary, encoding="utf-8")


if __name__ == "__main__":
    main()
