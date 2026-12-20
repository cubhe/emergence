#!/usr/bin/env python3
"""Verify the Phase 0b gain decomposition and render a Chinese report and PLAN entry."""
import argparse
import json
import math
from itertools import product
from pathlib import Path

SEEDS = ("0", "1")
STEPS = (4578, 5341, 10682, 15259)
BRANCHES = ("B", "center", "center_rep", "E", "E_prime")
PAIRS = ("B-center", "E_prime-center", "B-center_rep", "E_prime-center_rep",
         "B-E", "E-center", "E-center_rep", "B-E_prime", "E-E_prime", "center_rep-center")
PRIMARY = PAIRS[:4]
ANALYZED = PRIMARY + ("B-E_prime", "center_rep-center")
LABEL = dict(zip(BRANCHES, ("B", "A", "R", "E", "E′")))
DIST = {"never": "未见", "near": "近", "far": "远"}
FREQ = {"0-10": "[0,10)", "10-100": "[10,100)", "100-1000": "[100,1000)", "1000+": "≥1000"}
DECISION_GAPS = ("far-never", "far-near")
GAPS = {"far-never": "远−未见", "far-near": "远−近", "near-never": "近−未见"}
JUMP_TOL, MIN_COVERAGE, MIN_GAP = 1e-4, .5, .01
LAST = str(STEPS[-1])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def equal(actual, expected, name):
    require(math.isclose(actual, expected, abs_tol=1e-9), f"{name}: {actual} != {expected}")


def check_ci(ci):
    require(isinstance(ci, list) and len(ci) == 2 and math.isfinite(ci[0]) and math.isfinite(ci[1]) and ci[0] <= ci[1],
            f"invalid interval {ci}")


def check_matched(m, mode, triple, ref):
    """Check common support and recompute the coverage gate and matched contrasts."""
    for field in ("eligible", "retained", "coverage", "evaluable", "n_kept", "n_strata"):
        require(m[field] == ref[field], f"matched support differs: {field}")
    distances = DIST if mode == "triple" else mode.split("-")
    require(0 <= m["n_kept"] <= m["n_strata"], "invalid strata counts")
    supported = m["n_kept"] > 0
    for d in distances:
        n, k = m["eligible"][d], m["retained"][d]
        require(n == triple["eligible"][d] and 0 <= triple["retained"][d] <= k <= n and
                (k > 0) == supported, "retained counts")
        if n:
            equal(m["coverage"][d], k / n, "coverage")
        else:
            require(m["coverage"][d] is None, "coverage with no eligible target")
        if supported:
            require(math.isfinite(m["gain"][d]), "matched gain")
            check_ci(m["ci"][d])
        else:
            require(m["gain"][d] is m["ci"][d] is None, "estimate without support")
    evaluable = all(m["eligible"][d] and m["retained"][d] / m["eligible"][d] >= MIN_COVERAGE for d in distances)
    require(m["evaluable"] is evaluable, "inconsistent coverage gate")
    for key in (GAPS if mode == "triple" else (mode,)):
        row = m[key if mode == "triple" else "gap"]
        if supported:
            first, second = key.split("-")
            equal(row["gain"], m["gain"][first] - m["gain"][second], key)
            check_ci(row["ci"])
        else:
            require(row["gain"] is row["ci"] is None, f"{key} without support")


def check_groups(c, n, left, right):
    """Recover each marginal from cells, and the two top-1 accuracies from transitions."""
    overall = c["all"]
    equal(overall["gain"], left["loss"] - right["loss"], "mean loss difference")
    require(overall["n"] == n, "wrong total targets")

    def check_total(row, parts):
        require(row["n"] == sum(p["n"] for p in parts), "inconsistent counts")
        for field in ("improvement", "regression", "contribution"):
            equal(row[field], math.fsum(p[field] for p in parts), field)

    cells = c["cells"]
    require(len(cells) == len(DIST) * len(FREQ) and
            {(r["distance"], r["frequency"]) for r in cells} == set(product(DIST, FREQ)), "invalid cells")
    for group, key, keys in (("distances", "distance", DIST), ("frequencies", "frequency", FREQ),
                             ("transitions", "transition", ("00", "01", "10", "11"))):
        rows = c[group]
        require(len(rows) == len(keys) and {r[key] for r in rows} == set(keys), f"missing or duplicate {group}")
        check_total(overall, rows)
        for r in rows:
            if key != "transition":
                check_total(r, [x for x in cells if x[key] == r[key]])
            else:
                require(-1 <= r["delta_p"] <= 1 if r["n"] else r["delta_p"] is None, "invalid probability change")
    for i, branch in enumerate((left, right)):
        correct = sum(r["n"] for r in c["transitions"] if r["transition"][i] == "1")
        equal(correct / n, branch["accuracy"], "top-1 accuracy")
    for r in [overall, *cells, *c["distances"], *c["frequencies"], *c["transitions"]]:
        require(0 <= r["n"] <= n and r["improvement"] >= 0 and r["regression"] >= 0, "invalid support or sign")
        equal(r["share"], r["n"] / n, "share")
        equal(r["contribution"], r["improvement"] - r["regression"], "net contribution")
        if r["n"]:
            equal(r["contribution"], r["gain"] * r["share"], "weighted gain")
        else:
            require(r["gain"] is None and r["improvement"] == r["regression"] == 0, "nonempty estimate for empty bin")


def validate(result):
    require(result["steps"] == list(STEPS) and set(result["seeds"]) == set(SEEDS), "wrong steps or seeds")
    require(sorted(result["contrasts"]) == sorted(PAIRS), "wrong contrasts")
    n = result["n_targets"]
    require((result["n_docs"], result["length"], n) == (2048, 512, 2048 * 511), "wrong sample size")
    settings = result["settings"]
    require(settings["jump_tol"] == JUMP_TOL and settings["alpha"] == .05 and settings["matched_alpha"] == .0125 and
            settings["min_docs"] == 10 and settings["min_coverage"] == MIN_COVERAGE and
            settings["bootstrap_reps"] == 5000 and settings["bootstrap_seed"] == 0, "unexpected analysis settings")
    for seed, step in product(SEEDS, STEPS):
        block = result["seeds"][seed][str(step)]
        branches, comparisons = block["branches"], block["contrasts"]
        require(set(branches) == set(BRANCHES) and set(comparisons) == set(PAIRS), "incomplete comparison")
        if step == STEPS[0]:
            jump = block["jump"]
            require(set(jump) == set(BRANCHES) - {"B"} and all(math.isfinite(v) and v >= 0 for v in jump.values()),
                    "bad growth check")
        for key in PAIRS:
            c = comparisons[key]
            left, right = key.split("-")
            check_groups(c, n, branches[left], branches[right])
            if step == STEPS[0] and left == "B":
                equal(jump[right], c["all"]["improvement"] + c["all"]["regression"], "mean absolute jump")
            if step == STEPS[-1] and key in ANALYZED:
                for row in [c["all"], *c["distances"], *c["frequencies"]]:
                    if row["n"]:
                        check_ci(row["ci"])
                m = c["matched"]
                require(sum(m["triple"]["eligible"].values()) == result["n_docs"] * (512 - 128),
                        "number of eligible targets")
                ref = comparisons[PRIMARY[0]]["matched"]
                for mode in (*GAPS, "triple"):
                    check_matched(m[mode], mode, m["triple"], ref[mode])
            else:
                require(c["matched"] is None and c["all"]["ci"] is None, "unexpected inference")


def checks_passed(result):
    return all(max(result["seeds"][seed][str(STEPS[0])]["jump"].values()) <= JUMP_TOL for seed in SEEDS)


def decisions(result):
    """Conjunction across the two seeds and both perturbations, using unrounded estimates."""
    verdicts = {}
    for baseline in ("B", "E_prime"):
        rows = [result["seeds"][s][LAST]["contrasts"][f"{baseline}-{a}"]["matched"]
                for s, a in product(SEEDS, ("center", "center_rep"))]
        signs = {}
        for key in DECISION_GAPS:
            if not checks_passed(result) or not all(r[key]["evaluable"] for r in rows):
                signs[key] = "不可评"
                continue
            values = [r[key]["gap"] for r in rows]
            if all(v["gain"] >= MIN_GAP and v["ci"][0] > 0 for v in values):
                signs[key] = "稳定为正"
            elif all(v["gain"] <= -MIN_GAP and v["ci"][1] < 0 for v in values):
                signs[key] = "稳定为负"
            else:
                signs[key] = "未定"
        prominent = None
        if "不可评" not in signs.values():
            prominent = all(s == "稳定为正" for s in signs.values()) and all(
                r[key]["ci"]["far"][0] > 0 for r, key in product(rows, DECISION_GAPS))
        verdicts[baseline] = signs, prominent
    return verdicts


def pair(key):
    return "−".join(LABEL[x] for x in key.split("-"))


def fmt(x):
    if x is None:
        return "—"
    return f"{x:.5f}" if not x or abs(x) >= .00001 else f"{x:.2e}"


def pct(x):
    return "—" if x is None else f"{x:.3%}"


def estimate(row):
    ci = row["ci"]
    return fmt(row["gain"]) + (f" [{fmt(ci[0])}, {fmt(ci[1])}]" if ci else "")


def table(header, rows):
    def line(values):
        return "| " + " | ".join(map(str, values)) + " |"
    return [line(header), line(["---"] * len(header)), *map(line, rows)]


def _point(result, seed, step):
    return result["seeds"][seed][str(step)]


def _lines(title, header, rows, note=None):
    out = [title, ""] + table(header, rows) + [""]
    return out + [note, ""] if note else out


def _final(result):
    for p in PAIRS:
        for seed in SEEDS:
            yield p, seed, _point(result, seed, STEPS[-1])["contrasts"][p]


def overall_tables(result):
    head = ["种子", "步数"]
    loss_rows, gain_rows = [], []
    for seed in SEEDS:
        for step in STEPS:
            pt = _point(result, seed, step)
            gains = [fmt(pt["contrasts"][p]["all"]["gain"]) for p in PAIRS]
            loss_rows.append([seed, step, *(fmt(pt["branches"][b]["loss"]) for b in BRANCHES), *gains[:2]])
            gain_rows.append([seed, step, *gains])
    grown = [b for b in BRANCHES if b != "B"]
    jump_rows = []
    for seed in SEEDS:
        jump = _point(result, seed, STEPS[0])["jump"]
        jump_rows.append([seed, *(f"{jump[b]:.3e}" for b in grown)])
    return (_lines("## 各分支的平均损失",
                   head + [LABEL[b] for b in BRANCHES] + [pair("B-center"), pair("E_prime-center")],
                   loss_rows)
            + _lines("## 各分支的预测收益", head + [pair(p) for p in PAIRS], gain_rows)
            + _lines("## 扩容即刻的保函数核验", ["种子"] + [LABEL[b] for b in grown], jump_rows))


def matched_tables(result):
    def con(s, p):
        return result["seeds"][s][LAST]["contrasts"][p]

    def est(m, d):
        return estimate({"gain": m["gain"][d], "ci": m["ci"][d]})

    out = []

    def add(title, header, rows):
        out.extend(_lines(title, header, rows))

    add("## 末步的总体收益与文档区间", ["比较", "种子", "全部位置"],
        [[pair(p), s, estimate(con(s, p)["all"])] for s in SEEDS for p in ANALYZED])

    support = []
    for s in SEEDS:
        matched = con(s, ANALYZED[0])["matched"]
        for key in (*GAPS, "triple"):
            m = matched[key]
            cells = [f"{m['retained'][d]}/{m['eligible'][d]} ({pct(m['coverage'][d])})"
                     if d in m["eligible"] else "—" for d in DIST]
            support.append([s, GAPS.get(key, "三组交集"), f"{m['n_kept']}/{m['n_strata']}",
                            *cells, "是" if m["evaluable"] is True else "否"])
    add("## 标准化保留的位置", ["种子", "匹配方式", "保留层/有样本层", *DIST.values(), "覆盖达标"], support)

    for key, label in GAPS.items():
        a, b = key.split("-")
        rows = []
        for p in ANALYZED:
            for s in SEEDS:
                m = con(s, p)["matched"][key]
                rows.append([pair(p), s, est(m, a), est(m, b), estimate(m["gap"])])
        add(f"## {label}的匹配比较", ["比较", "种子", DIST[a], DIST[b], label], rows)

    rows = []
    for p in ANALYZED:
        for s in SEEDS:
            t = con(s, p)["matched"]["triple"]
            rows.append([pair(p), s, *[est(t, d) for d in DIST], *[estimate(t[g]) for g in GAPS]])
    add("## 三组共同覆盖的补充比较", ["比较", "种子", *DIST.values(), *GAPS.values()], rows)
    return out


def _group_table(result, title, kind, field, labels, name):
    rows = []
    for p, seed, c in _final(result):
        by = {r[field]: r for r in c[kind]}
        for key, label in labels.items():
            r = by[key]
            rows.append([pair(p), seed, label, pct(r["share"]), estimate(r),
                         *(fmt(r[f]) for f in ("contribution", "improvement", "regression"))])
    header = ["比较", "种子", name, "位置占比", "组均值", "净贡献", "改善贡献", "退步贡献"]
    return _lines(title, header, rows)


def breakdown_tables(result):
    trans = {"01": "错→对", "10": "对→错", "11": "对→对", "00": "错→错"}
    rows = []
    for p, seed, c in _final(result):
        by = {r["transition"]: r for r in c["transitions"]}
        net = by["01"]["share"] - by["10"]["share"]
        rows.append([pair(p), seed,
                     *(f"{pct(by[t]['share'])} / {fmt(by[t]['delta_p'])}" for t in trans),
                     f"{100 * net:.3f}"])
    note = ("四种转换均从左侧模型到右侧模型。每格为位置占比 / 该组内真实续词的平均概率变化（右减左）。"
            "首选正确率净变化为错→对占比减对→错占比。")
    return (_group_table(result, "## 按重复距离分组", "distances", "distance", DIST, "重复距离")
            + _group_table(result, "## 按训练频率分组", "frequencies", "frequency", FREQ, "训练频率")
            + _lines("## 首选预测对错的变化",
                     ["比较", "种子", *trans.values(), "正确率变化（百分点）"], rows, note))


def conclusion(result):
    if not checks_passed(result):
        return "扩容即刻的保函数核验失败，停止判读。"
    sections = []
    for base, (signs, prominent) in decisions(result).items():
        key = base + "-center"
        values = [_point(result, s, LAST)["contrasts"][key]["all"]["gain"] for s in SEEDS]
        phrase = "、".join(fmt(v) for v in values)
        trend = "、".join(GAPS[k] + signs[k] for k in DECISION_GAPS)
        if prominent is None:
            trend += "，覆盖不足，远组是否突出不可评"
        elif prominent:
            trend += "，远组突出"
        elif all(s == "稳定为正" for s in signs.values()):
            trend += "，远组自身收益区间未全部高于零，未达到远组突出判据"
        else:
            trend += "，未达到远组突出判据"
        sections.append(f"{pair(key)} 为 {phrase}，{trend}。")
    return (f"第 {result['steps'][-1]:,} 步克隆扩容的平均收益按训练种子 {'、'.join(SEEDS)} 依次列出，单位为 nat/词元。"
            + "".join(sections) + "距离判定要求换扰动分支复现。自然重复的位置差异不能单独证明远距检索。")


def marginal_reading(result):
    """Show net contribution and per-position means side by side, without selecting a winning bin."""
    rows = []
    for p, seed in product(PRIMARY[:2], SEEDS):
        c = _point(result, seed, LAST)["contrasts"][p]
        dist = {r["distance"]: r for r in c["distances"]}
        rows.append([pair(p), seed, *(f"{fmt(dist[d]['contribution'])} / {fmt(dist[d]['gain'])}" for d in DIST)])
    return ["下面每格依次为该组对总体的净贡献和组内平均收益。位置越多，较小的组内均值也能形成较大的净贡献。", "",
            *table(["比较", "种子", *DIST.values()], rows), ""]


def gross_table(result):
    rows = []
    for p, s in product(ANALYZED, SEEDS):
        c = _point(result, s, LAST)["contrasts"][p]
        flips = {x["transition"]: x["share"] for x in c["transitions"]}
        rows.append([pair(p), s, *(fmt(c["all"][k]) for k in ("improvement", "regression", "gain")),
                     pct(flips["01"]), pct(flips["10"])])
    return _lines("## 末步改善和退步的规模",
                  ["比较", "种子", "改善", "退步", "净收益", "错→对", "对→错"], rows,
                  "R−A 两侧仅更换分裂扰动，可作毛贡献和首选翻转的参照。改善和退步抵消时，净收益会很小。")


def render(result, source):
    validate(result)
    summary = conclusion(result)
    lines = ["# Phase 0b 扩容后哪些预测变好了", "", summary, "",
             "B 保持原宽度。A 克隆扩容，R 只更换分裂扰动，两者共享主干和数据顺序。E 随机扩容，E′ 另保留旧列的原学习率和衰减。",
             "收益为左侧模型的负对数似然减去右侧模型的负对数似然，正值表示右侧模型预测更好。"
             "计算使用相同前缀和真实续词，单位为 nat/词元。", "",
             f"结果来自 `{source}`。方法和判据见 [PLAN](../PLAN.md)。", ""]
    if not checks_passed(result):
        return "\n".join(lines + overall_tables(result)), summary
    settings = result["settings"]
    lines += marginal_reading(result)
    lines += ["## 样本和解释范围", "",
              f"- 取 FineWeb-Edu 探针按现有行序、达到长度要求并按前缀去重后的前 {result['n_docs']:,} 篇。"
              f"每篇只取开头 {result['length']} 个词元，首词元仅作上下文，共 {result['n_targets']:,} 个预测位置。"
              "结论限于这些文档的开头，不能外推至短文或更长上下文。",
              "- 按真实续词的词元 ID 在可见前缀中最近一次出现的位置分类。未见指前缀中没有该 ID，"
              "近指相距 1–32 个位置，远指至少 33 个位置。最初的 32 个预测没有远组。分组仍可能反映位置、主题、词类与预测难度。",
              "- 训练频率为该种子截至该步实际读过的训练目标中每百万词元的出现次数。同一词元可能随训练跨档。",
              "- 宽窄模型读到的训练词元量相同，计算量不同。B−A 可分解为 B−E′ 与 E′−A。"
              "B−E′ 包含随机扩容的训练路径差异，同宽分支也涉及初始化与优化规则，"
              "不能把差值单独归因于宽度、克隆或某类神经元。", "",
              *overall_tables(result),
              f"表中为各分支相对 B 主干的逐位置损失差绝对值的均值。所有值均不超过 {settings['jump_tol']:g}，核验通过。", "",
              "## 末步如何判定", "",
              f"- 第 {result['steps'][-1]:,} 步为主时点。只对下标 128–511 的目标做标准化。位置每 64 一档，"
              "探针记录长度分为 512–767、768–1023 和 1024 封顶。训练频率按每百万次分组，从 [0,1) 起边界逐次翻倍，末档为 ≥1024。",
              f"- 三种属性交叉分层。每对距离组单独匹配，双方各有至少 {settings['min_docs']} 篇不同文档才保留该层。"
              "取该层双方较小的位置数作为权重，归一化后共同使用。"
              f"任一侧保留的位置不足该组合格位置的 {settings['min_coverage']:.0%}，该匹配不可评。"
              "两种匹配的远组可能不同。近−未见和三组交集只作补充。",
              "- 给文档独立赋予 Exp(1) 权重，跨分支和种子配对使用。保持筛选结果与层权重固定，"
              "每轮将加权损失差总和除以加权位置数，分别求总体、边际和层内各组均值。"
              f"用随机种子 {settings['bootstrap_seed']} 重复 {settings['bootstrap_reps']:,} 次，取双侧百分位区间。"
              "区间只量化给定模型下文档间的波动，同源文本仍可能相关，也未估计重新训练的波动。",
              f"- B−A、E′−A 及其换扰动重复的远−未见和远−近，按四项 Bonferroni 校正，差值区间为 {1-settings['matched_alpha']:.2%}。"
              f"其余区间（含各侧自身、三组共同匹配和对照）均为 {1-settings['alpha']:.0%}。"
              f"每项主对比要求所有训练种子的 A 与 R 均同向、点差绝对值至少 {MIN_GAP:g} 且区间沿同一方向排除零。"
              "远−未见、远−近都稳定为正，且两种匹配中所有远组自身收益的区间下界均为正，才判为远组突出。"
              "未定不代表效果相同，判定使用未舍入值。", "",
              *matched_tables(result),
              "## 末步收益的构成", "",
              "以下各表只作描述。组均值按该组位置数计算。改善和退步分别累加正差和负差的绝对值，"
              "都除以全部位置数，相减得到净贡献。按任一属性加总净贡献都恢复总体收益，两个属性不能重复加总。"
              "各交叉格及其余时点保留在结果 JSON 中。", "",
              *gross_table(result), *breakdown_tables(result)]
    return "\n".join(lines), summary


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("docs/results/p0b_gains.md"))
    ap.add_argument("--summary", type=Path, required=True)
    args = ap.parse_args()
    result = json.loads(args.result.read_text(encoding="utf-8"))
    md, summary = render(result, args.result)
    args.out.write_text(md, encoding="utf-8")
    args.summary.write_text(summary + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
