#!/usr/bin/env python3
"""Verify the Phase 0b 2f-supplement (proportional null) result JSON and render docs/results/p0b_propnull.md.

Every number in the report comes from result.json. The decision sentences are recomputed from the stored
estimates with the rule in p0b_propnull.py and must match the stored ones. The first paragraph of the
report is the decision sentence with the numbers it rests on.
"""
import argparse
import json
import math
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_propnull as pn  # noqa: E402
from report_p0b_gains import DIST, FREQ, LABEL, check_ci, require, table  # noqa: E402

SEEDS = pn.SEEDS
GS = pn.gs
MARGIN_NAME = {"distance": "距离", "frequency": "训练频率", "difficulty": "难度"}
MARGIN_LABEL = {"distance": DIST, "frequency": FREQ, "difficulty": {q: q for q in pn.dif.QUINTILES}}
CONTRAST = {"never-near": "R_未见−R_近", "never-far": "R_未见−R_远"}
STATUS = {"negative": "均为负且区间排除 0", "positive": "均为正且区间排除 0", "undecided": "未定"}


def close(actual, expected, name, rel=1e-9):
    require(actual is not None and math.isclose(actual, expected, rel_tol=rel, abs_tol=1e-12),
            f"{name}: {actual} != {expected}")


def level(alpha):
    return f"{100 * (1 - alpha):.4g}%"


def item_label(name):
    left, right = name.split("-")
    return f"{LABEL[left]}−{LABEL[right]}"


def per(x, digits=3):
    """A ratio as a percentage (or a difference of ratios in percentage points)."""
    return "—" if x is None else f"{100 * x:.{digits}f}"


def estimate(value, ci, digits=3):
    return per(value, digits) + (f" [{per(ci[0], digits)}, {per(ci[1], digits)}]" if ci else "")


def _groups():
    return [(m, label) for m, labels in pn.MARGINS for label in labels]


def _lines(title, header, rows, note=None):
    out = [title, ""] + table(header, rows) + [""]
    return out + [note, ""] if note else out


def check_row(r, name):
    require(r["n"] >= 0 and r["base_sum"] >= 0, f"{name}: counts")
    if r["base_sum"] > 0:
        close(r["ratio"], r["gain_sum"] / r["base_sum"], f"{name}: ratio")
        check_ci(r["ci"])
    else:
        require(r["ratio"] is r["ci"] is None, f"{name}: ratio without denominator")


def check_item(it, settings, name, n_targets):
    want = settings["items"][name]
    require([it["left"], it["right"], it["denominator"]] == [want[k] for k in ("left", "right", "denominator")],
            f"{name}: item definition")
    require(it["all"]["n"] == n_targets, f"{name}: target count")
    check_row(it["all"], name)
    rows = it["groups"]
    require([(r["margin"], r["label"]) for r in rows] == _groups(), f"{name}: groups")
    for margin, _ in pn.MARGINS:
        part = [r for r in rows if r["margin"] == margin]
        require(sum(r["n"] for r in part) == n_targets, f"{name}: {margin} counts")
        for field in ("gain_sum", "base_sum"):
            close(math.fsum(r[field] for r in part), it["all"][field], f"{name}: {margin} {field}", rel=1e-8)
    for r in rows:
        check_row(r, f"{name} {r['margin']} {r['label']}")
    dist = {r["label"]: r for r in rows if r["margin"] == "distance"}
    require(list(it["contrasts"]) == list(pn.CONTRASTS), f"{name}: contrasts")
    for c, (a, b) in settings["contrasts"].items():
        x = it["contrasts"][c]
        if dist[a]["ratio"] is None or dist[b]["ratio"] is None:
            require(x["ratio"] is x["ci"] is None, f"{name}: {c} without groups")
        else:
            close(x["ratio"], dist[a]["ratio"] - dist[b]["ratio"], f"{name}: {c}", rel=1e-7)
            check_ci(x["ci"])


def validate(result):
    s = result["settings"]
    require(result["version"] == 1 and result["section"] == "2f-propnull", "not a 2f-propnull result")
    expected = dict(first_target=pn.dif.FIRST, main_step=pn.MAIN_STEP, steps=list(pn.STEPS),
                    items={k: dict(left=v[0], right=v[1], denominator=v[2]) for k, v in pn.ITEMS.items()},
                    decision_items=list(pn.DECISION_ITEMS),
                    contrasts={k: [GS.DISTANCES[i] for i in v] for k, v in pn.CONTRASTS.items()},
                    margins={m: list(labels) for m, labels in pn.MARGINS}, difficulty="other_seed",
                    last_target=GS.LENGTH - 1, frequency_edges=list(pn.dif.FREQUENCY_EDGES),
                    main_alpha=pn.MAIN_ALPHA, desc_alpha=pn.DESC_ALPHA,
                    bootstrap_reps=GS.REPLICATES, bootstrap_seed=GS.RNG_SEED)
    bad = [k for k, v in expected.items() if s.get(k) != v]
    require(not bad, f"unexpected settings {bad}")
    n = result["n_targets"]
    require(result["n_docs"] == GS.N_DOCS, f"n_docs {result['n_docs']} != {GS.N_DOCS}")
    require(n == result["n_docs"] * (s["last_target"] + 1 - s["first_target"]), "number of targets")
    require(set(result["seeds"]) == set(SEEDS), "seeds")
    for seed in SEEDS:
        block = result["seeds"][seed]
        d = block["difficulty"]
        require(len(d["edges"]) == len(pn.dif.QUINTILES) - 1 and d["edges"] == sorted(d["edges"]) and
                len(d["counts"]) == len(pn.dif.QUINTILES) and sum(d["counts"]) == n, "difficulty bins")
        require(list(block["steps"]) == [str(x) for x in pn.STEPS], "steps")
        for step in pn.STEPS:
            st = block["steps"][str(step)]
            require(st["frequency_step"] == step and list(st["items"]) == list(pn.ITEMS), "step block")
            for name in pn.ITEMS:
                check_item(st["items"][name], s, name, n)
            counts = [[r["n"] for r in st["items"][name]["groups"]] for name in pn.ITEMS]
            require(all(c == counts[0] for c in counts), "group counts differ between items")
            diff = [r["n"] for r in st["items"][pn.DECISION_ITEMS[0]]["groups"] if r["margin"] == "difficulty"]
            require(diff == d["counts"], "difficulty counts")
    require(pn.verdict(result["seeds"], pn.MAIN_STEP) == result["verdicts"]["main"], "main verdict")
    require(pn.verdict(result["seeds"], pn.dif.CONSTANT_LR) == result["verdicts"]["parallel"], "parallel verdict")


def _contrast_text(result, step):
    pieces = []
    for c in pn.CONTRASTS:
        values = [f"种子 {seed} 的 {item_label(p)} 为 "
                  + estimate(*(result["seeds"][seed]["steps"][str(step)]["items"][p]["contrasts"][c][k]
                               for k in ("ratio", "ci")))
                  for seed, p in product(SEEDS, pn.DECISION_ITEMS)]
        pieces.append(f"{CONTRAST[c]}：" + "，".join(values))
    return "；".join(pieces)


def conclusion(result):
    s, v = result["settings"], result["verdicts"]
    main, par = v["main"], v["parallel"]
    dist = []
    for seed, p in product(SEEDS, pn.DECISION_ITEMS):
        rows = {r["label"]: r for r in result["seeds"][seed]["steps"][str(main["step"])]["items"][p]["groups"]
                if r["margin"] == "distance"}
        dist.append(f"种子 {seed} 的 {item_label(p)} 依次为 " + "、".join(per(rows[d]["ratio"]) for d in GS.DISTANCES))
    return (f"按登记判据，第 {main['step']:,} 步记“{main['sentence']}”。"
            f"R_g 为组内收益之和除以组内 B 自身损失之和（不做分层匹配）。"
            + _contrast_text(result, main["step"])
            + f"（百分点，双侧 {level(s['main_alpha'])} 区间）。"
            + "未见、近、远三组的 R_g：" + "；".join(dist) + "（%）。"
            + f"第 {par['step']:,} 步（并列，只作描述）按同一规则为“{par['sentence']}”。")


def provenance_lines(result, source):
    modified = "、".join(f"`{x.strip()}`" for x in result["git_modified"]) or "无"
    out = [f"结果来自 `{source}`。方法和判据见 [PLAN](../PLAN.md)“2f 补充：比例零模型”。", "",
           f"- 分析脚本 SHA-256 `{result['script_sha256']}`；运行时 PLAN SHA-256 `{result['plan_sha256']}`；"
           f"git HEAD `{result['git_head']}`。",
           f"- 复用的 `p0b_difficulty.py` SHA-256 `{result['difficulty_sha256']}`，"
           f"`p0b_gain_stats.py` SHA-256 `{result['gain_stats_sha256']}`。",
           f"- 运行时已修改的受控文件：{modified}。"]
    for seed in SEEDS:
        for key, name in (("gains", "2e 打分"), ("extra", "补打分")):
            src = result["inputs"]["sources"][seed][key]
            out.append(f"- 种子 {seed} {name}：`{src['path']}`，步 {', '.join(map(str, src['steps']))}，"
                       f"作业 {src['slurm_job_id']}，打分脚本 `{src['script_sha256']}`。")
    out.append(f"- 读入的 {len(result['inputs']['files'])} 个输入文件的 SHA-256 记录在 result.json 的 inputs.files。")
    return out + [""]


def group_label(m, label):
    return f"{MARGIN_NAME[m]} {MARGIN_LABEL[m][label]}"


def decision_table(result, step, title, note):
    s = result["settings"]
    rows = []
    for c in pn.CONTRASTS:
        for p, seed in product(pn.DECISION_ITEMS, SEEDS):
            x = result["seeds"][seed]["steps"][str(step)]["items"][p]["contrasts"][c]
            rows.append([CONTRAST[c], item_label(p), seed, estimate(x["ratio"], x["ci"])])
    return _lines(title, ["对比", "比较", "种子", f"差（百分点，{level(s['main_alpha'])}）"], rows, note)


def group_tables(result, step):
    s = result["settings"]
    names = list(s["items"])
    out = []
    for seed in SEEDS:
        items = result["seeds"][seed]["steps"][str(step)]["items"]
        rows = [["全部", f"{items[names[0]]['all']['n']:,}",
                 *(estimate(items[n]["all"]["ratio"], items[n]["all"]["ci"]) for n in names)]]
        for g, (m, label) in enumerate(_groups()):
            rows.append([group_label(m, label), f"{items[names[0]]['groups'][g]['n']:,}",
                         *(estimate(items[n]["groups"][g]["ratio"], items[n]["groups"][g]["ci"]) for n in names)])
        header = ["组", "位置数", *(f"{item_label(n)}（分母 L_{LABEL[s['items'][n]['denominator']]}）" for n in names)]
        out += _lines(f"### 种子 {seed}，第 {step:,} 步：R_g（%，双侧 {level(s['desc_alpha'])} 区间）", header, rows)
    rows = []
    for c, seed in product(pn.CONTRASTS, SEEDS):
        items = result["seeds"][seed]["steps"][str(step)]["items"]
        rows.append([CONTRAST[c], seed, *(estimate(items[n]["contrasts"][c]["ratio"], items[n]["contrasts"][c]["ci"])
                                          for n in names)])
    out += _lines(f"### 第 {step:,} 步各项的距离对比（百分点，双侧 {level(s['main_alpha'])} 区间）",
                  ["对比", "种子", *(item_label(n) for n in names)], rows,
                  f"只有 {'、'.join(item_label(p) for p in s['decision_items'])} 在第 {s['main_step']:,} 步的两项进入判定；"
                  "其余只作描述。")
    return out


def difficulty_table(result):
    s = result["settings"]
    rows = [[seed, ", ".join(f"{x:.5f}" for x in result["seeds"][seed]["difficulty"]["edges"]),
             ", ".join(f"{c:,}" for c in result["seeds"][seed]["difficulty"]["counts"])] for seed in SEEDS]
    return _lines("## 难度变量", ["种子", "五分位边界（nat）", "Q1–Q5 位置数"], rows,
                  f"同 2f 的判定用变量：另一种子第 {s['main_step']:,} 步五个分支在同一文档同一位置的平均 NLL，"
                  f"在下标 {s['first_target']}–{s['last_target']} 的全部位置上按种子各自定五分位，"
                  "落在边界上的值归入较高一档。2f 的主干难度敏感性未在本项计算。")


def render(result, source):
    validate(result)
    s = result["settings"]
    summary = conclusion(result)
    main, par = result["verdicts"]["main"], result["verdicts"]["parallel"]
    lines = ["# Phase 0b 预测收益的比例零模型（2f 补充）", "", summary, "",
             "收益为左侧模型的 NLL 减右侧模型的 NLL，正值表示右侧模型更好。"
             "B 为原宽度续训，A 为克隆扩容（center），R 只更换分裂扰动（center_rep），E′ 为随机扩容并保留旧列学习率。"
             f"只用目标下标 {s['first_target']}–{s['last_target']}，共 {result['n_targets']:,} 个位置"
             f"（{result['n_docs']:,} 篇）。", "",
             *provenance_lines(result, source),
             "## 方法", "",
             "- 量：对分组 g，R_g = Σ_{i∈g}(L_左,i − L_右,i) / Σ_{i∈g} L_分母,i。"
             "B−A、B−R、B−E′ 的分母为 L_B，E′−A 的分母为 L_E′。“收益与基线损失成比例”的零模型预测各组 R_g 相等。",
             f"- 分组：2f 的三个边际，距离 3 组、训练频率 4 档（每百万 {', '.join(map(str, s['frequency_edges']))} 为界，"
             "用同一步的训练计数）、难度五分位 5 档。不做分层匹配。"
             f"第 {s['main_step']:,} 步为主，第 {s['steps'][1]:,} 步并列。",
             f"- 区间：文档 Exp(1) 权重自助法 {s['bootstrap_reps']:,} 次（default_rng({s['bootstrap_seed']})），"
             "两个种子、两个步与全部项共用同一组权重。每次重抽样分别按文档权重重算组内分子之和与分母之和再相除"
             "（比率估计），不对逐位置比值求均值。"
             f"两项对比取双侧 {level(s['main_alpha'])}（两项 Bonferroni），各组 R_g 取 {level(s['desc_alpha'])}。",
             f"- 判定：两项对比在两个种子、A 与 R 共四组中点估计与区间都在 0 的同一侧，且两项同号："
             f"为负记“{pn.SENTENCES['negative']}”，为正记“{pn.SENTENCES['positive']}”；"
             f"否则记“{pn.SENTENCES['compatible']}”。只用第 {s['main_step']:,} 步；频率与难度边际只作描述。", "",
             *decision_table(result, main["step"], "## 判定依据",
                             "各项状态：" + "；".join(f"{CONTRAST[c]}{STATUS[x]}" for c, x in main["contrasts"].items())
                             + "。"),
             *decision_table(result, par["step"], f"## 并列：第 {par['step']:,} 步（只作描述）",
                             "按同一规则：" + "；".join(f"{CONTRAST[c]}{STATUS[x]}" for c, x in par["contrasts"].items())
                             + f"，记“{par['sentence']}”。"),
             f"## 各组 R_g：第 {main['step']:,} 步", "",
             *group_tables(result, main["step"]),
             f"## 各组 R_g：第 {par['step']:,} 步（并列）", "",
             *group_tables(result, par["step"]),
             *difficulty_table(result),
             "## 解释范围", "",
             "- 本项为描述，登记在 2f 之后，不改 2e、2f 的判定和 Phase 1 关口。"
             "Fable 在 T2 评审中已在同一批逐位置 NLL 上试算过这一量（见 T2 原文），正式数字以本报告为准。",
             "- R_g 的分母是 B（或 E′）自身的损失，组间相等只说明收益与该模型的损失成比例，不说明收益来源。",
             "- 区间只反映给定模型和固定分组下的文档变动，不含重新训练的波动。", ""]
    return "\n".join(lines), summary


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("docs/results/p0b_propnull.md"))
    ap.add_argument("--summary", type=Path, help="optional file for the first paragraph (PLAN write-back)")
    args = ap.parse_args()
    for path in (args.out, args.summary):
        if path is not None and path.exists():
            ap.error(f"{path} exists; refusing to overwrite")
    result = json.loads(args.result.read_text(encoding="utf-8"))
    md, summary = render(result, args.result)
    args.out.write_text(md, encoding="utf-8")
    if args.summary is not None:
        args.summary.write_text(summary + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
