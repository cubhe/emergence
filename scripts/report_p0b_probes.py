#!/usr/bin/env python
"""Report for PLAN 2l (single-neuron read-out) from the analyze result.json; every number comes from that file."""
import argparse
import json
from pathlib import Path

MODELS = ("trunk", "B", "A", "E", "E_prime")
CONTRASTS = ("A-B", "E-B", "A-E", "E_prime-B", "A-E_prime", "B-trunk")
CLS = {"clone": "A 特有", "capacity": "一般容量", "none": "未见增量", "other": "其他", "inconsistent": "种子不一致"}


def f(x, d=3):
    if x is None:
        return "—"
    if isinstance(x, (list, tuple)):
        return "[" + ", ".join(f(v, d) for v in x) + "]"
    return f"{x:.{d}f}"


def ceiling_line(r):
    """Retained tasks whose B linear probe is at ceiling (best-layer AUC >= 0.99 in both seeds): there the Q3 reading
    "single neuron up while linear unchanged" cannot be told from a linear ceiling."""
    ceil = [t for t in r["retained"] if all(r["tasks"][t]["screen"][s]["B_linear"] >= 0.99 for s in ("0", "1"))]
    return (f"保留任务中 B 的最佳层线性 AUC 在两个种子都 ≥0.99 的有 {len(ceil)} 个（{', '.join(ceil) or '无'}），"
            f"其余 {len(r['retained']) - len(ceil)} 个。\n")


def summary_lines(r):
    """Descriptive summary of the retained tasks (R2l-T): every number computed here from the analysis JSON."""
    import numpy as np
    ret = r["retained"]
    ceil = {t for t in ret if all(r["tasks"][t]["screen"][s]["B_linear"] >= 0.99 for s in ("0", "1"))}
    room = [t for t in ret if t not in ceil]
    out = ["## 摘要（描述，按保留任务汇总）\n"]
    seeds = sorted(r["seeds"])
    ab = {s: [r["seeds"][s]["contrasts"][f"{t}|single|A-B"]["diff"] for t in ret] for s in seeds}
    for s in seeds:
        b = r["seeds"][s]["contrasts"]
        ap = [b[f"{t}|single|A-E_prime"]["diff"] for t in ret]
        bt = [b[f"{t}|single|B-trunk"] for t in ret]
        out.append(f"- 种子 {s}：全宽单神经元 A−B 为 {f(min(ab[s]))} 至 {f(max(ab[s]))}（中位数 {f(float(np.median(ab[s])))}），"
                   f"A−E′ 中位数 {f(float(np.median(ap)))}；B−主干为 {f(min(x['diff'] for x in bt))} 至 {f(max(x['diff'] for x in bt))}"
                   f"（中位数 {f(float(np.median([x['diff'] for x in bt])))}，区间整段 <0 的 {sum(x['ci'][1] < 0 for x in bt)} 个、整段 >0 的 "
                   f"{sum(x['ci'][0] > 0 for x in bt)} 个）。")
    if len(seeds) == 2:
        d = [abs(a - b) for a, b in zip(ab[seeds[0]], ab[seeds[1]])]
        out.append(f"- 同一任务全宽 A−B 的种子间差 |种子 0 − 种子 1| 为 {f(min(d))} 至 {f(max(d))}。")
    lin, linm, gap = [], [], []
    for s in seeds:
        b = r["seeds"][s]["contrasts"]
        lin += [b[f"{t}|linear|A-B"] for t in room]
        linm += [b[f"{t}|linear_matched|A-B"] for t in room]
        gap += [b[f"{t}|gap|A-B"] for t in room]
    ctrl = [r["seeds"][s]["contrasts"]["control|linear|A-B"]["diff"] for s in seeds]
    ctrl_m = [r["seeds"][s]["contrasts"]["control|linear_matched|A-B"]["diff"] for s in seeds]
    if room:
        out.append(f"- 线性有余量的 {len(room)} 个保留任务（{', '.join(room)}）× {len(seeds)} 个种子：全宽线性 A−B 为 "
                   f"{f(min(x['diff'] for x in lin))} 至 {f(max(x['diff'] for x in lin))}，区间下界 >0 的 {sum(x['ci'][0] > 0 for x in lin)} 格；"
                   f"2,048 维等宽线性 A−B 为 {f(min(x['diff'] for x in linm))} 至 {f(max(x['diff'] for x in linm))}，区间下界 >0 的 "
                   f"{sum(x['ci'][0] > 0 for x in linm)} 格；单神经元减线性的 A−B 区间下界 >0 的 {sum(x['ci'][0] > 0 for x in gap)} 格、"
                   f"整段 <0 的 {sum(x['ci'][1] < 0 for x in gap)} 格（共 {len(gap)} 格）。")
    out.append(f"- 参照 control（随机词元位）：全宽线性 A−B 为 {'、'.join(f(x) for x in ctrl)}，等宽线性 A−B 为 {'、'.join(f(x) for x in ctrl_m)}（种子 {'、'.join(seeds)}）。")
    lg = [r["seeds"][s]["contrasts"][f"{t}|single_lineage|A-B"] for s in seeds for t in r["tasks"]
          if f"{t}|single_lineage|A-B" in r["seeds"][s]["contrasts"]]
    lgr = [r["seeds"][s]["contrasts"][f"{t}|single_lineage|A-B"] for s in seeds for t in ret]
    if lg:
        out.append(f"- A 的谱系等宽单神经元减 B：全部 {len(lg)} 格中点估计 <0 的 {sum(x['diff'] < 0 for x in lg)} 格、区间整段 <0 的 "
                   f"{sum(x['ci'][1] < 0 for x in lg)} 格、整段 >0 的 {sum(x['ci'][0] > 0 for x in lg)} 格（{f(min(x['diff'] for x in lg))} 至 "
                   f"{f(max(x['diff'] for x in lg))}）；其中保留任务 {len(lgr)} 格中点估计 <0 的 {sum(x['diff'] < 0 for x in lgr)} 格、区间整段 <0 的 "
                   f"{sum(x['ci'][1] < 0 for x in lgr)} 格。")
    n_low = n_zero = n_all = 0
    for s in seeds:
        b = r["seeds"][s]
        for t in ret:
            for m in ("B", "A", "E", "E_prime"):
                layer = b["best"][f"{m}|{t}|single"]["layer"]
                pr = b["pos_rate"][t][m][layer]
                n_all += 1
                n_low += pr < 0.01
                n_zero += pr == 0
    out.append(f"- 最佳层单神经元的活跃度：保留任务 × 种子 × （B、A、E、E′）共 {n_all} 格中，所选神经元在评价样本上的正激活率 <0.01 的 "
               f"{n_low} 格，恰为 0 的 {n_zero} 格（精确 GELU 的负尾仍是输入投影的单调函数，AUC 会选到近乎不激活的神经元）。")
    ee = {kind: [abs(r["seeds"][s]["best"][f"E|{t}|{kind}"]["auc"] - r["seeds"][s]["best"][f"E_prime|{t}|{kind}"]["auc"])
                 for s in seeds for t in r["tasks"]] for kind in ("linear", "single")}
    out.append(f"- E 与 E′ 的最佳层 AUC 之差的绝对值（全部 {len(ee['linear'])} 格）：全宽线性最大 {f(max(ee['linear']))}、"
               f"中位数 {f(float(np.median(ee['linear'])))}；全宽单神经元最大 {f(max(ee['single']))}、中位数 {f(float(np.median(ee['single'])))}。")
    return out + [""]


def provenance_line(r):
    prov = []
    for d in r["runs"]:
        p = json.loads((Path(d) / "result.json").read_text())
        prov.append((p["seed"], p["provenance"]))
    return ("运行溯源（来自各种子的 result.json）：" + "；".join(
        f"种子 {s}：作业 {p.get('slurm_job_id')}，git {p['git_head'][:12]}，工作树改动 {len(p.get('git_modified', []))} 个文件，"
        f"驱动脚本 sha256 {p['script_sha256'][:12]}，PLAN sha256 {p['plan_sha256'][:12]}" for s, p in sorted(prov))
        + f"；分析脚本 sha256 {r['provenance']['script_sha256'][:12]}。“摘要”与本行是跑完后加入的，同样只读结果 JSON。\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    r = json.loads((a.analysis / "result.json").read_text())
    L = ["# 2l：扩容后单神经元的可读性（Phase 0b，描述）\n",
         f"由 `scripts/report_p0b_probes.py` 从 `{a.analysis}/result.json` 生成。登记与读法限制见 PLAN 2l。\n",
         provenance_line(r),
         f"**判定句：{r['statement']['text']}。** 保留任务：{', '.join(r['retained']) or '无'}"
         + ("；各类计数：" + "、".join(f"{CLS[k]} {v}" for k, v in r["counts"].items()) if "counts" in r else "") + "。\n",
         ceiling_line(r), *summary_lines(r),
         "## 任务筛选与分类\n",
         "| 任务 | 保留 | 种子 0：B 线性 / 单神经元 | 种子 1：B 线性 / 单神经元 | 种子 0 分类 | 种子 1 分类 | 合并分类 |",
         "|---|---|---|---|---|---|---|"]
    for t, x in r["tasks"].items():
        s0, s1 = x["screen"]["0"], x["screen"]["1"]
        L.append(f"| {t} | {'是' if x['retained'] else '否'} | {f(s0['B_linear'])} / {f(s0['B_single'])} | "
                 f"{f(s1['B_linear'])} / {f(s1['B_single'])} | {CLS[x['class_per_seed']['0']]} | {CLS[x['class_per_seed']['1']]} | {CLS[x['cls']]} |")
    L.append("")
    for seed, b in sorted(r["seeds"].items()):
        L.append(f"## 种子 {seed}\n")
        L.append("最佳层评价 AUC（全宽单神经元 / 等宽单神经元 / 线性 / 等宽线性；括号内为全宽单神经元的最佳层）：\n")
        L.append("| 任务 | " + " | ".join(MODELS) + " |")
        L.append("|---|" + "---|" * len(MODELS))
        for t in r["tasks"]:
            cells = []
            for m in MODELS:
                sg = b["best"][f"{m}|{t}|single"]
                cells.append(f"{f(sg['auc'])}（{sg['layer']}） / {f(b['best'][f'{m}|{t}|single_matched']['auc'])} / "
                             f"{f(b['best'][f'{m}|{t}|linear']['auc'])} / {f(b['best'][f'{m}|{t}|linear_matched']['auc'])}")
            L.append(f"| {t} | " + " | ".join(cells) + " |")
        L.append("")
        for kind, title in (("single", "全宽单神经元（判定口径）"), ("single_matched", "随机等宽单神经元（敏感性）"),
                            ("single_fixed", "固定在 B 的校准最佳层的单神经元（描述）"), ("linear", "线性探针"),
                            ("gap", "单神经元减线性（最佳层各取；描述）")):
            L.append(f"{title}的差值与 95% 区间：\n")
            L.append("| 任务 | " + " | ".join(CONTRASTS) + " |")
            L.append("|---|" + "---|" * len(CONTRASTS))
            for t in r["tasks"]:
                L.append(f"| {t} | " + " | ".join(
                    f"{f(b['contrasts'][f'{t}|{kind}|{c}']['diff'])} {f(b['contrasts'][f'{t}|{kind}|{c}']['ci'])}" for c in CONTRASTS) + " |")
            L.append("")
        if any(f"{t}|single_lineage|A-B" in b["contrasts"] for t in r["tasks"]):
            L.append("A 的谱系等宽单神经元（每个母体随机取一个副本）减 B：" + "；".join(
                f"{t} {f(b['contrasts'][f'{t}|single_lineage|A-B']['diff'])} {f(b['contrasts'][f'{t}|single_lineage|A-B']['ci'])}"
                for t in r["tasks"] if f"{t}|single_lineage|A-B" in b["contrasts"]) + "。\n")
        if "fixed_layer" in b:
            L.append("B 的校准最佳层：" + "；".join(f"{t} {l}" for t, l in b["fixed_layer"].items()) + "。\n")
        if "pos_rate" in b:
            L.append("所选单神经元在评价样本上的正激活率（第 0–3 层）：\n")
            L.append("| 任务 | " + " | ".join(MODELS) + " |")
            L.append("|---|" + "---|" * len(MODELS))
            for t, x in b["pos_rate"].items():
                L.append(f"| {t} | " + " | ".join(f(x[m], 2) for m in MODELS) + " |")
            L.append("")
        L.append("各任务样本量（校准 / 评价，正例）：" + "；".join(
            f"{t} {x['n_cal']}/{x['n_eval']}（{x['pos_cal']}/{x['pos_eval']}）" for t, x in b["tasks"].items()) + "。\n")
    a.out.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
