#!/usr/bin/env python3
"""Render docs/results/p0b_diffdep.md (PLAN 2h) from result.json files of scripts/p0b_diffdep.py.

Every number in the report is read from the JSON. Several files (one per seed) are merged; they must come
from the same script, PLAN and settings. Refuses to overwrite an existing report.
"""
import argparse
import json
import math
from pathlib import Path

KIND = {"a": "(a) 差分移除", "b": "(b) 输入侧合并", "c": "(c) 重抽样对照", "d": "(d) 同范数随机方向"}
CONTRAST = {"a-c": "(a)−(c)", "a-d": "(a)−(d)"}
BRANCH = {"center": "A", "center_rep": "R"}
DIST = {"never": "未见", "near": "近（1–32）", "far": "远（≥33）"}
FREQ = {"0-10": "[0,10)", "10-100": "[10,100)", "100-1000": "[100,1000)", "1000+": "≥1000"}
SAME = ("version", "steps", "branches", "grown_step", "kinds", "contrasts", "settings", "script_sha256",
        "plan_sha256", "git_head", "dependency_sha256", "gains")
# PLAN 2h (first_target, zero_tol, bootstrap: 5,000 Exp(1) replicates, default_rng(0), 95% intervals; probe; growth
# check on all pairs) and the implementation constants that p0b_diffdep.py records with them (2e tolerance, batch
# and head chunk of p0b_gain_scores.score, resampling and direction seeds)
SETTINGS = dict(first_target=128, zero_tol=1e-6, repro_tol=1e-4, batch=32, head_rows=2048, resample_seed=0,
                direction_seed=1, bootstrap_reps=5000, bootstrap_seed=0, alpha=0.05, probe="probe_fineweb_edu_10M",
                grown_pairs="all")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b, name, tol=1e-9):
    require(math.isclose(a, b, rel_tol=1e-9, abs_tol=tol), f"{name}: {a} != {b}")


def check_ci(ci):
    require(isinstance(ci, list) and len(ci) == 2 and all(map(math.isfinite, ci)) and ci[0] <= ci[1],
            f"invalid interval {ci}")


def layer_sets(n_layers):
    return [f"L{l}" for l in range(n_layers)] + ["all"]


def set_layers(s, n_layers):
    return list(range(n_layers)) if s == "all" else [int(s[1:])]


def check_summary(s, n_total, name):
    """Groups partition the targets: counts, contributions and damage shares add up."""
    overall = s["all"]
    require(overall["n"] == n_total, f"{name}: {overall['n']} targets, expected {n_total}")
    check_ci(overall["ci"])
    for field, labels in (("distances", DIST), ("frequencies", FREQ)):
        rows = s[field]
        require([r["group"] for r in rows] == list(labels), f"{name}: groups {field}")
        require(sum(r["n"] for r in rows) == n_total, f"{name}: {field} counts")
        close(math.fsum(r["contribution"] for r in rows), overall["mean"], f"{name}: {field} contributions")
        if overall["damage_share"] is not None:
            close(math.fsum(r["damage_share"] for r in rows), 1.0, f"{name}: {field} shares", 1e-6)
        for r in rows:
            close(r["share"], r["n"] / n_total, f"{name}: position share")
            if r["n"]:
                close(r["contribution"], r["mean"] * r["share"], f"{name}: contribution")
                check_ci(r["ci"])
            else:
                require(r["mean"] is None and r["ci"] is None, f"{name}: estimate for an empty group")


def validate(r):
    require(r["complete"] is True and r["status"] == "complete", f"run not complete: {r['status']}")
    require(r["settings"] == SETTINGS, f"settings {r['settings']} differ from the registered {SETTINGS}")
    tol = r["settings"]["zero_tol"]
    for seed in r["seeds"]:
        for branch in r["branches"]:
            g = r["grown"][seed][branch]
            ok = all(max(c["mean_abs"], c["mean_abs_targets"]) <= tol for c in g["checks"].values())
            require(g["passed"] is ok is True, f"seed {seed} {branch}: growth-step check")
            for step in r["steps"]:
                b = r["results"][seed][str(step)][branch]
                n_layers = len(b["n_effective"])
                sets = layer_sets(n_layers)
                names = {f"{k}_{s}" for k in r["kinds"] for s in sets}
                require(set(b["conditions"]) == names and set(g["checks"]) == names, "conditions")
                n_total = b["conditions"]["a_all"]["damage"]["all"]["n"]
                for name, c in b["conditions"].items():
                    check_summary(c["damage"], n_total, f"{seed}/{step}/{branch}/{name}")
                    close(c["damage"]["all"]["mean"], c["loss"] - b["clean_loss"], f"{name}: damage", 1e-7)
                    layers = set_layers(name.split("_", 1)[1], n_layers)
                    require(sorted(c["rms"]) == sorted(map(str, layers)), f"{name}: rms layers")
                for contrast in r["contrasts"]:
                    left, right = contrast.split("-")
                    for s in sets:
                        x = b["contrasts"][contrast][s]
                        check_summary(x, n_total, f"{seed}/{step}/{branch}/{contrast}/{s}")
                        close(x["all"]["mean"], b["conditions"][f"{left}_{s}"]["loss"]
                              - b["conditions"][f"{right}_{s}"]["loss"], f"{contrast}: difference", 1e-7)


def merge(results):
    first = results[0]
    seeds = [s for r in results for s in r["seeds"]]
    require(len(set(seeds)) == len(seeds), f"duplicate seeds {seeds}")
    for r in results[1:]:
        for k in SAME:
            require(r[k] == first[k], f"results differ in {k}")
    out = {k: first[k] for k in SAME}
    out["seeds"] = sorted(seeds)
    for k in ("grown", "results", "sources"):
        out[k] = {s: r[k][s] for r in results for s in r["seeds"]}
    out["runs"] = [dict(device=r["device"], elapsed_seconds=r["elapsed_seconds"],
                        max_memory_bytes=r["max_memory_bytes"], seeds=r["seeds"], git_status=r["git_status"])
                   for r in results]
    return out


def fmt(x):
    if x is None:
        return "—"
    return f"{x:.5f}" if not x or abs(x) >= .00001 else f"{x:.2e}"


def est(row):
    ci = row["ci"]
    return fmt(row["mean"]) + (f" [{fmt(ci[0])}, {fmt(ci[1])}]" if ci else "")


def pct(x):
    return "—" if x is None else f"{x:.1%}"


def table(header, rows):
    def line(values):
        return "| " + " | ".join(map(str, values)) + " |"
    return [line(header), line(["---"] * len(header)), *map(line, rows), ""]


def set_label(s):
    return "四层同时" if s == "all" else f"第 {int(s[1:])} 层"


def blocks(r, step):
    for seed in r["seeds"]:
        for branch in r["branches"]:
            yield seed, branch, r["results"][seed][str(step)][branch]


def summary(r):
    main = max(r["steps"])
    parts = []
    for seed, branch, b in blocks(r, main):
        c = b["conditions"]["a_all"]["damage"]["all"]
        ac, ad = (b["contrasts"][k]["all"]["all"] for k in r["contrasts"])
        parts.append(f"种子 {seed} 的 {BRANCH[branch]} 为 {est(c)}，(a)−(c) 为 {est(ac)}，(a)−(d) 为 {est(ad)}")
    return (f"第 {main:,} 步四层同时做差分移除 (a) 的绝对损伤（nat/词元，方括号为文档自助 95% 区间）："
            + "；".join(parts) + "。只描述当前网络在多大程度上依赖副本差异化的输出。")


def grown_table(r):
    rows = []
    for seed in r["seeds"]:
        for branch in r["branches"]:
            g = r["grown"][seed][branch]
            checks = g["checks"].values()
            rows.append([seed, BRANCH[branch], f"{sum(g['n_pairs']):,}",
                         f"{max(c['mean_abs'] for c in checks):.3e}",
                         f"{max(c['mean_abs_targets'] for c in checks):.3e}",
                         f"{max(c['max_abs'] for c in checks):.3e}", f"{g['repro_2e']['mean_abs']:.3e}",
                         "通过" if g["passed"] else "未通过"])
    s = r["settings"]
    return (["## 扩容即刻的零效应核验", "",
             f"扩容即刻（第 {r['grown_step']:,} 步）两副本的输入权重相同，对全部副本对施加四种干预，每层单独与四层同时各一次。"
             f"登记要求每个条件逐位置 NLL 差的绝对值均值 ≤ {s['zero_tol']:g}"
             f"（全部目标与目标下标 {s['first_target']}–511 两种口径都检查）。"
             "末列为本脚本的未干预前向与 2e 存档的逐位置 NLL 差的绝对值均值。", ""]
            + table(["种子", "分支", "副本对数（四层合计）", "最大均值（全部目标）", "最大均值（统计目标）",
                     "逐位置最大差", "与 2e 的差", "核验"], rows))


def damage_table(r, step):
    rows = []
    for seed, branch, b in blocks(r, step):
        n_layers = len(b["n_effective"])
        for s in layer_sets(n_layers):
            k = sum(b["n_effective"]) if s == "all" else b["n_effective"][int(s[1:])]
            total = b["n_pairs"] * len(set_layers(s, n_layers))
            rows.append([seed, BRANCH[branch], set_label(s), f"{k:,} / {total:,}",
                         *(est(b["conditions"][f"{kind}_{s}"]["damage"]["all"]) for kind in r["kinds"]),
                         *(est(b["contrasts"][c][s]["all"]) for c in r["contrasts"])])
    loss = [[seed, BRANCH[branch], fmt(b["clean_loss"]), f"{b['repro_2e']['mean_abs']:.3e}"]
            for seed, branch, b in blocks(r, step)]
    return ([f"## 第 {step:,} 步：绝对损伤", "",
             f"ΔL = L_干预 − L_未干预，单位 nat/词元，目标下标 {r['settings']['first_target']}–511 逐位置等权。"
             "方括号为文档自助 95% 区间。有效对为该层（或四层合计）的有效对数与全部副本对数。", ""]
            + table(["种子", "分支", "干预层", "有效对", *(KIND[k] for k in r["kinds"]),
                     *(CONTRAST[c] for c in r["contrasts"])], rows)
            + table(["种子", "分支", "L（未干预）", "与 2e 的逐位置差（绝对值均值）"], loss))


def rms_table(r, step):
    rows = []
    for seed, branch, b in blocks(r, step):
        for layer in range(len(b["n_effective"])):
            one = {k: b["conditions"][f"{k}_L{layer}"]["rms"][str(layer)] for k in r["kinds"]}
            joint = b["conditions"]["a_all"]["rms"][str(layer)]
            rows.append([seed, BRANCH[branch], layer, f"{one['a']['diff']:.4f}", f"{joint['diff']:.4f}",
                         *(f"{one[k]['change']:.4f}" for k in r["kinds"])])
    return ([f"## 第 {step:,} 步：被移除向量与 FFN 输出的均方根之比", "",
             "被移除向量为有效对的差分项 ½(a₁−a₂)(v₁−v₂) 之和；比值为其均方根除以同一前向中该层 FFN 输出（含下投影偏置）的均方根，"
             f"取预测目标下标 {r['settings']['first_target']}–511 的输入位置。“单层”取该层单独干预的前向，"
             "“四层同时”取 (a) 四层同时干预的前向（上游已被干预）。右侧各列为该层单独干预时 FFN 输出实际改变量的均方根之比。", ""]
            + table(["种子", "分支", "层", "(a) 被移除向量（单层）", "(a) 被移除向量（四层同时）",
                     *(f"{KIND[k]} 输出改变量" for k in r["kinds"])], rows))


def group_tables(r, step):
    out = []
    for field, labels, name in (("distances", DIST, "重复距离"), ("frequencies", FREQ, "训练频率（每百万）")):
        rows = []
        for seed, branch, b in blocks(r, step):
            for g, label in enumerate(labels.values()):
                cond = [b["conditions"][f"{k}_all"]["damage"][field][g] for k in r["kinds"]]
                con = [b["contrasts"][c]["all"][field][g] for c in r["contrasts"]]
                rows.append([seed, BRANCH[branch], label, pct(cond[0]["share"]),
                             *(f"{est(x)} / {pct(x['damage_share'])}" for x in cond), *(est(x) for x in con)])
        out += [f"## 第 {step:,} 步：按{name}分组（四层同时）", "",
                "每格为组内平均 ΔL [文档自助 95% 区间] / 该组在总损伤中的份额（组内 ΔL 之和除以全部 ΔL 之和）。"
                "距离组沿用 2e：真实续词在可见前缀中最近一次出现的距离。频率为该种子截至该步读过的训练目标中的每百万次数。", ""]
        out += table(["种子", "分支", name, "位置占比", *(KIND[k] for k in r["kinds"]),
                      *(CONTRAST[c] for c in r["contrasts"])], rows)
    return out


def git_status_line(r):
    """The uncommitted changes recorded at run time (result.json git_status), once if all runs agree."""
    def files(status):
        return "、".join(f"`{s}`" for s in status) if status else "无"
    statuses = [x["git_status"] for x in r["runs"]]
    if all(s == statuses[0] for s in statuses):
        text = files(statuses[0])
    else:
        text = "；".join(f"种子 {', '.join(x['seeds'])}：{files(x['git_status'])}" for x in r["runs"])
    return f"运行时工作区的未提交改动（结果 JSON 的 git_status，`git status --porcelain`）：{text}。"


def layer_group_tables(r, step):
    """Groups of the single-layer interventions: group mean and share of each condition, per layer."""
    out = []
    for field, labels, name in (("distances", DIST, "重复距离"), ("frequencies", FREQ, "训练频率（每百万）")):
        rows = []
        for seed, branch, b in blocks(r, step):
            for s in layer_sets(len(b["n_effective"]))[:-1]:
                for g, label in enumerate(labels.values()):
                    cond = [b["conditions"][f"{k}_{s}"]["damage"][field][g] for k in r["kinds"]]
                    rows.append([seed, BRANCH[branch], set_label(s), label, pct(cond[0]["share"]),
                                 *(f"{est(x)} / {pct(x['damage_share'])}" for x in cond)])
        out += [f"## 第 {step:,} 步：按{name}分组（单层干预）", "",
                "只在所列一层做干预，下游各层在同一前向中重算。每格为组内平均 ΔL [文档自助 95% 区间] / 该组在该条件总损伤中的份额"
                "（组内 ΔL 之和除以全部 ΔL 之和）。分组与上表相同。", ""]
        out += table(["种子", "分支", "干预层", name, "位置占比", *(KIND[k] for k in r["kinds"])], rows)
    return out


def render(r, sources):
    s = r["settings"]
    src = "、".join(f"`{p}`" for p in sources)
    lines = ["# Phase 0b：副本差异化输出的依赖（PLAN 2h，描述）", "", summary(r), "",
             f"由 scripts/report_p0b_diffdep.py 从 {src} 生成；"
             f"计算脚本 sha256 `{r['script_sha256']}`，运行时 PLAN sha256 `{r['plan_sha256']}`，"
             f"git HEAD `{r['git_head']}`。方法见 [PLAN](../PLAN.md) 2h。", "",
             git_status_line(r), "",
             "## 做法", "",
             "- 模型为 A（center）与 R（center_rep），文档为 2e 的同一批前缀；前向为 fp32、禁 TF32、无 autocast，与 2e 打分口径相同。",
             "- 只作用于该步该分支的有效副本对（2c 的分化统计），萎缩对不动。干预写成 FFN 内的减法形式，保留下投影偏置；"
             "每层单独一次、四层同时一次，干预后的下游各层在同一前向中重算。",
             "- (a) 从 FFN 输出中减去 ½(a₁−a₂)(v₁−v₂)。(b) 两个单元换成一个：输入权重与偏置取均值，输出权重为 v₁+v₂，不重拟合。"
             "(c) 减去本文档的差分项，换成同一对在另一篇文档同一位置的差分项（取自该文档的未干预前向）；"
             f"另一篇文档取自 2e 顺序中同一批（每批 {s['batch']} 篇）之内按固定种子 {s['resample_seed']} 排成的循环，无不动点。"
             f"(d) 减去差分项后，加入范数与之逐位置相同、方向在残差空间单位球面上均匀的随机向量（种子 {s['direction_seed']}，"
             "单层与四层同时共用同一批方向）。",
             f"- 区间：文档 Exp(1) 权重自助 {s['bootstrap_reps']:,} 次（default_rng({s['bootstrap_seed']})），"
             f"双侧 {1 - s['alpha']:.0%} 百分位，只反映给定模型下文档间的波动。", "",
             *grown_table(r)]
    for step in sorted(r["steps"], reverse=True):
        lines += damage_table(r, step) + rms_table(r, step)
        if step == max(r["steps"]):
            lines += group_tables(r, step) + layer_group_tables(r, step)
    runs = []
    for x in r["runs"]:
        text = f"种子 {', '.join(x['seeds'])}：{x['device']}，用时 {x['elapsed_seconds'] / 60:.1f} 分钟"
        if x["max_memory_bytes"]:
            text += f"，显存峰值 {x['max_memory_bytes'] / 2 ** 30:.2f} GiB"
        runs.append(text)
    lines += ["## 读法限制", "",
              "- ΔL 是绝对损伤，不换算为扩容收益的比例，也不称“扩容收益的来源比例”。",
              "- (a) 保留的共同项里仍有两个不同的非线性响应，不能据此判定两副本冗余。",
              "- 不扩容的模型不是损伤的下限：干预使下游离开训练分布。",
              "- (d) 只是弱对照：已学到的 FFN 子空间信号自然比各向同性的随机方向更重要。",
              "- 只描述当前网络在多大程度上依赖副本差异化的输出，不解释扩容收益的来源。", "",
              "运行记录：" + "；".join(runs) + "。", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--results", type=Path, nargs="+", required=True, help="result.json of p0b_diffdep.py")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "docs/results/p0b_diffdep.md")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"{args.out} exists; refusing to overwrite")
    results = [json.loads(p.read_text(encoding="utf-8")) for p in args.results]
    for r in results:
        validate(r)
    args.out.write_text(render(merge(results), [str(p) for p in args.results]), encoding="utf-8")


if __name__ == "__main__":
    main()
