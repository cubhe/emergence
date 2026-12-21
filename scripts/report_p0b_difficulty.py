#!/usr/bin/env python3
"""Verify the Phase 0b 2f result JSON and render docs/results/p0b_difficulty.md (Chinese).

Every number in the report comes from result.json. The two decision sentences are recomputed
from the stored estimates with the rules in p0b_difficulty.py and must match the stored ones.
"""
import argparse
import json
import math
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_difficulty as dif  # noqa: E402
from report_p0b_gains import DIST, FREQ, GAPS, LABEL, check_ci, equal, fmt, pct, require, table  # noqa: E402

SEEDS = dif.SEEDS
MARGIN_NAME = {"distance": "距离", "frequency": "训练频率", "difficulty": "难度"}
MARGIN_LABEL = {"distance": DIST, "frequency": FREQ, "difficulty": {q: q for q in dif.QUINTILES}}
VARIABLE = {"other_seed": "另一种子第 {main:,} 步五个分支的平均 NLL",
            "trunk": "本种子主干（第 {trunk:,} 步）的 NLL"}
STATUS = {"negative": "均为负且区间排除 0", "positive": "均为正且区间排除 0", "undecided": "未定",
          "not_evaluable": "覆盖不足，不可评"}


def level(alpha):
    return f"{100 * (1 - alpha):.4g}%"


def pair(key):
    return "−".join(LABEL[x] for x in key.split("-"))


def estimate(row, value="gain", scale=1.0, digits=None):
    """Point and interval; digits=None keeps the nat format of the 2e report."""
    def f(x):
        if x is None:
            return "—"
        return fmt(x * scale) if digits is None else f"{x * scale:.{digits}f}"
    ci = row["ci"]
    return f(row[value]) + (f" [{f(ci[0])}, {f(ci[1])}]" if ci else "")


def item_label(result, name):
    it = result["settings"]["items"][name]
    (lb, ls), (rb, rs) = it["left"], it["right"]
    if ls == rs:
        return f"{LABEL[lb]}−{LABEL[rb]}@{ls}"
    return f"{LABEL[lb]}({ls})−{LABEL[rb]}({rs})"


def group_label(row):
    return f"{MARGIN_NAME[row['margin']]} {MARGIN_LABEL[row['margin']][row['label']]}"


def _groups():
    return [(m, label) for m, labels in dif.MARGINS for label in labels]


def _lines(title, header, rows, note=None):
    out = [title, ""] + table(header, rows) + [""]
    return out + [note, ""] if note else out


def check_match(m, gap):
    a, b = gap.split("-")
    require(0 <= m["n_kept"] <= m["n_strata"], "invalid strata counts")
    supported = m["n_kept"] > 0
    for d in (a, b):
        n, k = m["eligible"][d], m["retained"][d]
        require(0 <= k <= n and (k > 0) == supported, "retained counts")
        if n:
            equal(m["coverage"][d], k / n, "coverage")
        else:
            require(m["coverage"][d] is None, "coverage without eligible targets")
        if supported:
            require(math.isfinite(m["gain"][d]), "matched gain")
            check_ci(m["ci"][d])
        else:
            require(m["gain"][d] is m["ci"][d] is None, "estimate without support")
    evaluable = all(m["eligible"][d] and m["retained"][d] / m["eligible"][d] >= dif.gs.MIN_COVERAGE
                    for d in (a, b))
    require(m["evaluable"] is evaluable, "inconsistent coverage gate")
    if supported:
        equal(m["gap"]["gain"], m["gain"][a] - m["gain"][b], gap)
        check_ci(m["gap"]["ci"])
    else:
        require(m["gap"]["gain"] is m["gap"]["ci"] is None, f"{gap} without support")


def check_relative(rel, n_targets):
    cells = rel["cells"]
    require([(r["distance"], r["difficulty"]) for r in cells] ==
            list(product(dif.gs.DISTANCES, dif.QUINTILES)), "relative-gain cells")
    require(sum(r["n"] + r["n_excluded"] for r in cells) == n_targets, "relative-gain counts")
    for field, key, labels in (("distances", "distance", dif.gs.DISTANCES),
                               ("difficulties", "difficulty", dif.QUINTILES)):
        rows = rel[field]
        require([r[key] for r in rows] == list(labels), f"relative-gain {field}")
        for r in rows:
            parts = [c for c in cells if c[key] == r[key]]
            require(r["n"] == sum(c["n"] for c in parts) and
                    r["n_excluded"] == sum(c["n_excluded"] for c in parts), f"{field} counts")
    for r in [*cells, *rel["distances"], *rel["difficulties"]]:
        if r["n"]:
            require(math.isfinite(r["mean"]), "relative-gain mean")
            check_ci(r["ci"])
        else:
            require(r["mean"] is r["ci"] is None, "relative gain without positions")


def check_shares(sh, settings, n_targets):
    groups = _groups()
    require(list(sh["items"]) == list(settings["items"]), "share items")
    for name, it in sh["items"].items():
        require([it["left"], it["right"], it["frequency_step"]] ==
                [settings["items"][name][k] for k in ("left", "right", "frequency_step")], "item definition")
        rows = it["groups"]
        require([(r["margin"], r["label"]) for r in rows] == groups, "share groups")
        check_ci(it["mean_ci"])
        for margin, _ in dif.MARGINS:
            part = [r for r in rows if r["margin"] == margin]
            require(sum(r["n"] for r in part) == n_targets, "share counts")
            equal(math.fsum(r["contribution"] for r in part), it["mean"], "contributions")
            if it["mean"]:
                equal(math.fsum(r["share"] for r in part), 1.0, "shares")
        for r in rows:
            if it["mean"]:
                equal(r["share"], r["contribution"] / it["mean"], "share definition")
            if r["ci"] is not None:
                check_ci(r["ci"])
    for pert, name in settings["share_tests"].items():
        rows = sh["reference"][pert]
        require([(r["margin"], r["label"]) for r in rows] == groups, "reference groups")
        for r, a, b in zip(rows, sh["items"][name]["groups"], sh["items"][settings["reference"]]["groups"]):
            if r["diff"] is not None:
                equal(r["diff"], a["share"] - b["share"], "share difference")
                check_ci(r["ci"])


def validate(result):
    s, gs = result["settings"], dif.gs
    require(result["version"] == 1 and result["section"] == "2f", "not a 2f result")
    expected = dict(first_target=dif.FIRST, main_step=dif.LAST, trunk_step=dif.TRUNK,
                    quantiles=len(dif.QUINTILES), difficulties=list(dif.DIFFICULTIES),
                    main_pairs=list(dif.MAIN_PAIRS), main_gaps=list(dif.MAIN_GAPS),
                    main_alpha=dif.MAIN_ALPHA, desc_alpha=dif.DESC_ALPHA, share_alpha=dif.SHARE_ALPHA,
                    n_groups=dif.N_GROUPS, reference=dif.REFERENCE, share_tests=dif.SHARE_TESTS,
                    bootstrap_reps=gs.REPLICATES, bootstrap_seed=gs.RNG_SEED, min_docs=gs.MIN_DOCS,
                    min_coverage=gs.MIN_COVERAGE)
    bad = [k for k, v in expected.items() if s.get(k) != v]
    require(not bad, f"unexpected settings {bad}")
    n = result["n_targets"]
    require(n == result["n_docs"] * (s["last_target"] + 1 - s["first_target"]), "number of targets")
    require(set(result["seeds"]) == set(SEEDS), "seeds")
    for seed in SEEDS:
        block = result["seeds"][seed]
        for var in dif.DIFFICULTIES:
            d = block["difficulty"][var]
            require(len(d["edges"]) == len(dif.QUINTILES) - 1 and d["edges"] == sorted(d["edges"]) and
                    len(d["counts"]) == len(dif.QUINTILES) and sum(d["counts"]) == n, "difficulty bins")
            main = block["main"][var]
            for gap, p in product(dif.MAIN_GAPS, dif.MAIN_PAIRS):
                check_match(main[p][gap], gap)
                for field in ("n_strata", "n_kept", "eligible", "retained", "coverage", "evaluable"):
                    require(main[p][gap][field] == main[dif.MAIN_PAIRS[0]][gap][field], "shared support")
            p0 = main[dif.MAIN_PAIRS[0]]
            require(p0["far-never"]["eligible"]["never"] == p0["near-never"]["eligible"]["never"],
                    "never group differs between pairs")
            for p in dif.MAIN_PAIRS:
                check_relative(block["relative"][var][p], n)
            check_shares(block["shares"][var], s, n)
    require(dif.main_verdict(result["seeds"]) == result["verdicts"]["main"], "main verdict")
    require(dif.share_verdict(result["seeds"]) == result["verdicts"]["shares"], "share verdict")


def _steps(result):
    it = result["settings"]["items"][result["settings"]["reference"]]
    return it["left"][1], it["right"][1]


def _variable(result, var):
    s = result["settings"]
    return VARIABLE[var].format(main=s["main_step"], trunk=s["trunk_step"])


def conclusion(result):
    s, v, seeds = result["settings"], result["verdicts"], result["seeds"]
    pieces = []
    for gap in dif.MAIN_GAPS:
        values = []
        for seed, p in product(SEEDS, dif.MAIN_PAIRS):
            m = seeds[seed]["main"]["other_seed"][p][gap]
            values.append(f"种子 {seed} 的 {pair(p)} 为 {estimate(m['gap'])}"
                          + ("" if m["evaluable"] else "（覆盖不足，不可评）"))
        pieces.append(f"{GAPS[gap]}：" + "，".join(values))
    main = (f"第 {s['main_step']:,} 步，按位置、长度、训练频率和难度五分位（{_variable(result, 'other_seed')}）"
            f"分层匹配后，{v['main']['sentence']}。" + "；".join(pieces)
            + f"（nat/词元，双侧 {level(s['main_alpha'])} 区间）。")
    start, end = _steps(result)
    share = v["shares"]
    groups = "、".join(f"{group_label(g)}（B−A 中份额{'更高' if g['sign'] > 0 else '更低'}）"
                       for g in share["groups"])
    spectrum = (f"收益份额谱形（描述）：第 {end:,} 步的 B−A、B−R 对 B 自身第 {start:,}→{end:,} 步续训，"
                f"{share['sentence']}" + (f"，满足条件的组为 {groups}" if groups else "") + "。")
    return main + spectrum


def provenance_lines(result, source):
    modified = "、".join(f"`{x.strip()}`" for x in result["git_modified"]) or "无"
    out = [f"结果来自 `{source}`。方法和判据见 [PLAN](../PLAN.md) 第 2f 节。", "",
           f"- 分析脚本 SHA-256 `{result['script_sha256']}`；运行时 PLAN SHA-256 `{result['plan_sha256']}`；"
           f"git HEAD `{result['git_head']}`。",
           f"- 运行时已修改的受控文件：{modified}。"]
    for seed in SEEDS:
        for key, name in (("gains", "2e 打分"), ("extra", "补打分")):
            src = result["inputs"]["sources"][seed][key]
            out.append(f"- 种子 {seed} {name}：`{src['path']}`，步 {', '.join(map(str, src['steps']))}，"
                       f"作业 {src['slurm_job_id']}，打分脚本 `{src['script_sha256']}`。")
    return out + [""]


def difficulty_table(result):
    s = result["settings"]
    rows = []
    for seed, var in product(SEEDS, dif.DIFFICULTIES):
        d = result["seeds"][seed]["difficulty"][var]
        rows.append([seed, _variable(result, var), ", ".join(fmt(x) for x in d["edges"]),
                     ", ".join(f"{c:,}" for c in d["counts"])])
    return _lines("## 难度变量", ["种子", "变量", "五分位边界（nat）", "Q1–Q5 位置数"], rows,
                  f"Q1 为损失最低（最容易）的五分之一。边界在下标 {s['first_target']}–{s['last_target']} "
                  "的全部位置上按种子各自确定，落在边界上的值归入较高一档。")


def main_table(result, var, title, note):
    s = result["settings"]
    rows = []
    for gap in dif.MAIN_GAPS:
        a, b = gap.split("-")
        for p, seed in product(dif.MAIN_PAIRS, SEEDS):
            m = result["seeds"][seed]["main"][var][p][gap]
            cover = " / ".join(f"{m['retained'][d]:,}/{m['eligible'][d]:,} ({pct(m['coverage'][d])})"
                               for d in (a, b))
            rows.append([GAPS[gap], pair(p), seed,
                         estimate(dict(gain=m["gain"][a], ci=m["ci"][a])),
                         estimate(dict(gain=m["gain"][b], ci=m["ci"][b])), estimate(m["gap"]),
                         f"{m['n_kept']}/{m['n_strata']}", cover, "是" if m["evaluable"] else "否"])
    header = ["项", "比较", "种子", f"远或近 ({level(s['desc_alpha'])})", f"未见 ({level(s['desc_alpha'])})",
              f"差 ({level(s['main_alpha'])})", "保留层/有样本层", "保留/合格位置（两侧）", "覆盖达标"]
    return _lines(title, header, rows, note)


def relative_tables(result, var, title):
    s = result["settings"]
    rows = []
    for p, seed in product(dif.MAIN_PAIRS, SEEDS):
        rel = result["seeds"][seed]["relative"][var][p]
        by = {(c["distance"], c["difficulty"]): c for c in rel["cells"]}
        dist = {r["distance"]: r for r in rel["distances"]}
        for d in dif.gs.DISTANCES:
            rows.append([pair(p), seed, DIST[d], *(estimate(by[d, q], "mean", 100, 2) for q in dif.QUINTILES),
                         estimate(dist[d], "mean", 100, 2)])
        rows.append([pair(p), seed, "全部", *(estimate(r, "mean", 100, 2) for r in rel["difficulties"]), ""])
    excluded = "、".join(f"种子 {seed} 为 {result['seeds'][seed]['checks']['zero_B_loss']:,}" for seed in SEEDS)
    note = (f"每格为第 {s['main_step']:,} 步 (L_B−L_X)/L_B 的位置均值（%）及双侧 {level(s['desc_alpha'])} 区间，"
            f"X 为 A 或 R。L_B 为 0 的位置无法计算比值，已排除（{excluded} 个）。"
            "若收益与基线损失成比例，各格应大致相同。")
    return _lines(title, ["比较", "种子", "距离", *dif.QUINTILES, "全部难度"], rows, note)


def share_tables(result, var, margins=None):
    s = result["settings"]
    names = list(s["items"])
    groups = [(g, m, label) for g, (m, label) in enumerate(_groups()) if margins is None or m in margins]
    out = []
    if margins is None:
        totals = []
        for seed, name in product(SEEDS, names):
            it = result["seeds"][seed]["shares"][var]["items"][name]
            totals.append([item_label(result, name), seed,
                           estimate(dict(gain=it["mean"], ci=it["mean_ci"])), it["frequency_step"]])
        out += _lines("### 各项的平均净收益",
                      ["项", "种子", f"平均净收益 ({level(s['desc_alpha'])})", "训练频率所用步"], totals)
    for seed in SEEDS:
        items = result["seeds"][seed]["shares"][var]["items"]
        rows = [[group_label(dict(margin=m, label=label)),
                 *(estimate(items[n]["groups"][g], "share", 100, 1) for n in names)] for g, m, label in groups]
        out += _lines(f"### 种子 {seed} 的份额（%，双侧 {level(s['desc_alpha'])} 区间）",
                      ["组", *(item_label(result, n) for n in names)], rows)
    cols = list(product(SEEDS, s["share_tests"]))
    head = [f"种子 {seed} {item_label(result, s['share_tests'][pert])}" for seed, pert in cols]
    rows = []
    for g, m, label in groups:
        cells = [result["seeds"][seed]["shares"][var]["reference"][pert][g] for seed, pert in cols]
        same = all(c["diff"] is not None and c["ci"] is not None for c in cells) and (
            all(c["diff"] > 0 and c["ci"][0] > 0 for c in cells) or all(c["diff"] < 0 and c["ci"][1] < 0 for c in cells))
        rows.append([group_label(dict(margin=m, label=label)),
                     *(estimate(c, "diff", 100, 2) for c in cells), "是" if same else "否"])
    out += _lines(f"### 份额差：减去 {item_label(result, s['reference'])} 的份额（百分点）",
                  ["组", *head, "四项同号且排除 0"], rows,
                  f"区间为双侧 {level(s['share_alpha'])}（{s['n_groups']} 个边际组的 Bonferroni）。")
    return out


def checks_table(result):
    s = result["settings"]
    grown = [b for b in dif.gs.BRANCHES if b != "B"]
    rows = [[seed, *(f"{result['seeds'][seed]['checks']['jump'][b]:.3e}" for b in grown),
             f"{result['seeds'][seed]['checks']['zero_B_loss']:,}"] for seed in SEEDS]
    return _lines("## 核验", ["种子", *(LABEL[b] for b in grown), f"第 {s['main_step']:,} 步 L_B=0 的位置"], rows,
                  f"前几列为第 {s['trunk_step']:,} 步各扩容分支与主干逐位置损失差绝对值的均值"
                  "（2e 的保函数核验，全部预测位置），只作记录。")


def render(result, source):
    validate(result)
    s = result["settings"]
    summary = conclusion(result)
    start, end = _steps(result)
    trunk = _variable(result, "trunk")
    lines = ["# Phase 0b 预测收益的难度控制与普通续训参照（2f）", "", summary, "",
             "收益为左侧模型的 NLL 减右侧模型的 NLL，正值表示右侧模型更好，单位为 nat/词元。"
             "B 为原宽度续训，A 为克隆扩容（center），R 只更换分裂扰动（center_rep），E′ 为随机扩容并保留旧列学习率。"
             f"只用目标下标 {s['first_target']}–{s['last_target']}，共 {result['n_targets']:,} 个位置"
             f"（{result['n_docs']:,} 篇）。", "",
             *provenance_lines(result, source),
             "## 方法", "",
             f"- 主比较：第 {s['main_step']:,} 步 B−A 与 B−R 的远−未见、近−未见。分层为位置每 {s['position_width']} 一档"
             f" × 探针记录长度（边界 {', '.join(map(str, s['length_edges']))}）× 训练频率 4 档"
             f"（每百万 {', '.join(map(str, s['frequency_edges']))} 为界）× 难度五分位。"
             f"每对距离组单独匹配，两侧各有至少 {s['min_docs']} 篇不同文档才保留该层，层权重取两侧较小的位置数；"
             f"任一侧覆盖率低于 {s['min_coverage']:.0%} 记为不可评。",
             f"- 区间：文档 Exp(1) 权重自助法 {s['bootstrap_reps']:,} 次（default_rng({s['bootstrap_seed']})），"
             f"两个种子与全部比较共用同一组权重。主比较的差值取双侧 {level(s['main_alpha'])}（两项 Bonferroni），"
             f"份额差取双侧 {level(s['share_alpha'])}，其余为 {level(s['desc_alpha'])}。",
             f"- 判定：两项在两个种子、A 与 R 中点估计均为负且区间上界均低于 0，记“{dif.MAIN_SENTENCES['negative']}”；"
             f"均为正且区间下界均高于 0，记“{dif.MAIN_SENTENCES['positive']}”；其他情况（含覆盖不足）"
             f"记“{dif.MAIN_SENTENCES['undecided']}”。",
             f"- 描述 2 在距离、训练频率、难度三个边际（共 {s['n_groups']} 组）上计算各组净贡献占总净收益的份额。"
             f"两个时点之差的训练频率取较晚时点（第 {start:,}→{end:,} 步用第 {end:,} 步）。"
             f"主对照为第 {end:,} 步 B−A（及 B−R）对 B({start})−B({end})。"
             f"某组在两个种子、A 与 R 中区间都排除 0 且与点估计同号，记“{dif.SHARE_SENTENCES['different']}”，"
             f"否则记“{dif.SHARE_SENTENCES['compatible']}”。", "",
             *difficulty_table(result),
             *main_table(result, "other_seed", "## 主比较（判定依据）",
                         "各项状态：" + "；".join(f"{GAPS[g]}{STATUS[x]}"
                                              for g, x in result["verdicts"]["main"]["gaps"].items())
                         + "。远或近、未见两列为同一匹配下两组各自的标准化收益。"),
             *main_table(result, "trunk", f"## 敏感性：难度改用{trunk}",
                         "主干与 B 共享更多逐位置成分，本表不作判定依据。"),
             *relative_tables(result, "other_seed", "## 描述 1：相对收益"),
             *relative_tables(result, "trunk", f"### 敏感性：难度改用{trunk}"),
             "## 描述 2：收益份额谱形", "",
             *share_tables(result, "other_seed"),
             f"## 描述 2 的敏感性：难度改用{trunk}", "",
             "距离与训练频率边际与上表相同，这里只列难度边际。", "",
             *share_tables(result, "trunk", margins=("difficulty",)),
             *checks_table(result),
             "## 解释范围", "",
             "- 本节是 2e 同一样本上的协变量拆解，不改 2e 的判定和 Phase 1 关口。",
             "- 难度变量本身也随未见、低频等属性变化，分层后各格内仍可能有残余混淆；判定句只描述控制这些分层后的方向。",
             "- 区间只反映给定模型和固定分层下的文档变动，不含重新训练的波动。",
             "- B 自身续训的两段读到了更多训练数据，而同一步 B−A 两侧读到的训练词元相同；份额谱形只作描述。", ""]
    return "\n".join(lines), summary


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("docs/results/p0b_difficulty.md"))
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
