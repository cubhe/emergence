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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    r = json.loads((a.analysis / "result.json").read_text())
    L = ["# 2l：扩容后单神经元的可读性（Phase 0b，描述）\n",
         f"由 `scripts/report_p0b_probes.py` 从 `{a.analysis}/result.json` 生成。登记与读法限制见 PLAN 2l。\n",
         f"**判定句：{r['statement']['text']}。** 保留任务：{', '.join(r['retained']) or '无'}"
         + (f"；各类计数 {r['counts']}" if "counts" in r else "") + "。\n",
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
