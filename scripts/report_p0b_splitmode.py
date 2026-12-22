#!/usr/bin/env python
"""Report of Phase 0b 2j (docs/PLAN.md) from the analyze result.json of scripts/p0b_splitmode.py.

Every number is read from the JSON; the first paragraph is the registered statement.
Usage: report_p0b_splitmode.py --result <analyze dir>/result.json --out docs/results/p0b_splitmode.md
"""
import argparse
import json
from pathlib import Path

SEEDS, BRANCHES, STEPS, FINAL = ("0", "1"), ("center", "center_rep"), ("5341", "10682", "15259"), "15259"
NAMES = {"center": "A", "center_rep": "R", "center_data": "D"}
MAIN = ("S_m_perp", "S_m_y")
DESC = ("S_m", "abs_c_w", "abs_c_v", "abs_c_w_perp", "abs_c_v_perp", "abs_c_wy", "abs_c_vy", "abs_c_w_nobias",
        "abs_liu_w", "rand_abs_c_w", "rand_abs_c_v", "rand_S_m")
LABEL = {"S_m_perp": "S_m⊥", "S_m_y": "S_m,y（白化）", "S_m": "S_m", "abs_c_w": "\\|c_w\\|", "abs_c_v": "\\|c_v\\|",
         "abs_c_w_perp": "\\|c_w⊥\\|", "abs_c_v_perp": "\\|c_v⊥\\|", "abs_c_wy": "\\|c_wy\\|", "abs_c_vy": "\\|c_vy\\|",
         "abs_c_w_nobias": "\\|c_w\\|（无偏置）", "abs_liu_w": "Liu \\|cos(Δw, s)\\|", "rand_abs_c_w": "基线 \\|c_w\\|",
         "rand_abs_c_v": "基线 \\|c_v\\|", "rand_S_m": "基线 S_m"}


def f(x, nd=4):
    if x is None:
        return "—"
    return f"{x:.2e}" if 0 < abs(x) < 10 ** -(nd - 1) else f"{x:.{nd}f}"


def p(c):
    if c["p"] is None:
        return "—"
    return f"< 0.001（{c['n_perm']} 次置换中 0 次）" if c["n_ge"] == 0 else f"{c['p']:.3f}"


def cell(c, k):
    return "—" if c is None else f"{f(c[k]['observed'])}（底噪 {f(c[k]['null_median'])}，p {p(c[k])}）"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--result", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    r = json.loads(a.result.read_text())
    L = []
    dec = r.get("decision", {})
    parts = []
    for s in SEEDS:
        if s not in r["seeds"]:
            continue
        for br in BRANCHES:
            c = r["seeds"][s]["steps"][FINAL][br]
            parts.append(f"种子 {s} 的 {NAMES[br]}：S_m⊥ 为 {cell(c, 'S_m_perp')}，S_m,y 为 {cell(c, 'S_m_y')}")
    seeds = [s for s in SEEDS if s in r["seeds"]]
    L.append("# Phase 0b 2j：分化方向与分裂时反对称曲率的最不稳定模态\n")
    L.append("第 15,259 步，" + "；".join(parts) + f"。按登记判据记“{dec.get('statement', '（缺少两个种子，未判定）')}”。"
             "预测只用分裂时的主干与 2e 文档；线性化只在分裂附近成立，读法限制见 PLAN 2j。\n")
    L.append(f"结果来自 `{a.result}`。方法与判据见 [PLAN](../PLAN.md) 2j。S_m⊥ 与 S_m,y 为带符号的耦合积（主判定）；"
             "无符号量会被母体特异的 Adam 预条件抬高，只作描述，并列与曲率无关的基线 Kξ。\n")
    L.append("## 收敛与样本\n")
    L.append("| 种子 | 层 | 收敛比例 | 最大相对残差 | A 负特征值比例 | S 负特征值比例 | λ_min(A) 中位数 | 预测偏置能量中位数 |")
    L.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for s in seeds:
        sr = r["seeds"][s]
        for l, info in enumerate(sr["layers"]):
            dsc = sr["describe"]
            L.append(f"| {s} | {l} | {info['converged_share']:.4f} | {info['resid_rel_max']:.2e} | {dsc['neg_share'][l]:.4f} | "
                     f"{dsc['liu_neg_share'][l]:.4f} | {dsc['lambda_min_quantiles'][l][1]:.3e} | {f(dsc['pred_bias_energy_median'][l])} |")
    L.append("")
    L.append("## 线性化时间尺度（描述）\n")
    L.append("e 折步数 = 1 / (η |λ_min(A)| 的层内中位数)，η 为分裂时的峰值学习率（恒定段）；相对间隙 = (λ₂ − λ₁) / |λ₁| 的中位数。\n")
    L.append("| 种子 | 层 | η | λ_min(A) 中位数 | e 折步数 | 相对间隙 | λ_min(S) 中位数 |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for s in seeds:
        sr = r["seeds"][s]
        lr = json.loads((Path(sr["modes"]) / "result.json").read_text())["optim_cfg"]["lr"]
        for l in range(len(sr["layers"])):
            lam = sr["describe"]["lambda_min_quantiles"][l][1]
            L.append(f"| {s} | {l} | {lr:g} | {lam:.2f} | {1 / (lr * abs(lam)):.1f} | "
                     f"{f(sr['describe']['eigengap_rel_median'][l])} | {sr['describe']['liu_lambda_min_quantiles'][l][1]:.2e} |")
    L.append("")
    for step in STEPS:
        L.append(f"## 第 {int(step):,} 步\n")
        L.append("| 种子 | 分支 | 对数 | " + " | ".join(LABEL[k] for k in MAIN) + " |")
        L.append("| --- | --- | --- | " + " | ".join("---" for _ in MAIN) + " |")
        for s in seeds:
            st = r["seeds"][s]["steps"][step]
            for br in (*BRANCHES, "center_data"):
                n = st["n_used_D"] if br == "center_data" else st["n_used"]
                L.append(f"| {s} | {NAMES[br]} | {n} | " + " | ".join(cell(st[br], k) for k in MAIN) + " |")
        L.append("\n描述量（全层合并中位数 / 底噪中位数）：\n")
        L.append("| 种子 | 分支 | " + " | ".join(LABEL[k] for k in DESC) + " |")
        L.append("| --- | --- | " + " | ".join("---" for _ in DESC) + " |")
        for s in seeds:
            st = r["seeds"][s]["steps"][step]
            for br in (*BRANCHES, "center_data"):
                c = st[br]
                vals = ["—" if c is None else f"{f(c[k]['observed'])} / {f(c[k]['null_median'])}" for k in DESC]
                L.append(f"| {s} | {NAMES[br]} | " + " | ".join(vals) + " |")
        L.append("\n逐层（层 0–3 的中位数）与线性响应：\n")
        L.append("| 种子 | 分支 | S_m⊥ 逐层 | S_m,y 逐层 | cos(Δw, r_own) | cos(Δw, r_other) |")
        L.append("| --- | --- | --- | --- | --- | --- |")
        for s in seeds:
            st = r["seeds"][s]["steps"][step]
            for br in BRANCHES:
                c, d = st[br], st["describe"][br]
                L.append(f"| {s} | {NAMES[br]} | {', '.join(f(x) for x in c['S_m_perp']['layers'])} | "
                         f"{', '.join(f(x) for x in c['S_m_y']['layers'])} | {f(d['linear_response_own_median'])} | "
                         f"{f(d['linear_response_other_median'])} |")
        L.append("")
        L.append("| 种子 | 层 | 两半 \\|cos(m_w)\\| | 两半 \\|cos(m_v)\\| | 两半 S_m | Spearman(λ_min(A), D_i)，A / R | Spearman(归一化 λ_min(S), D_i)，A / R |")
        L.append("| --- | --- | --- | --- | --- | --- | --- |")
        for s in seeds:
            st = r["seeds"][s]["steps"][step]
            for l, h in enumerate(st["half_reliability"]):
                sp = " / ".join(f(st["describe"][br]["spearman_lambda_D"][l], 3) for br in BRANCHES)
                sl = " / ".join(f(st["describe"][br]["spearman_liu_norm_D"][l], 3) for br in BRANCHES)
                L.append(f"| {s} | {l} | {f(h['abs_cos_m_w'])} | {f(h['abs_cos_m_v'])} | {f(h['S_m'])} | {sp} | {sl} |")
        L.append("")
    a.out.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
