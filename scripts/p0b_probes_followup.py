#!/usr/bin/env python
"""Post-hoc CPU follow-up to PLAN 2l (Carbon R2l-T item 6; descriptive, not registered, does not change the 2l verdict).

Reads the saved per-neuron calibration / evaluation AUCs (probes.npz) and replicates of the two full runs and the 2l
analysis JSON, and writes a JSON plus a generated markdown report:
  1. lineage triplets: at B's calibration-best layer, B's picked neuron j against A's copies j and j + n
     (each copy signed by its own calibration AUC; "better" copy chosen on calibration, evaluated on evaluation);
     the same for the top-K parents by B's calibration strength;
  2. whether E / E' pick a new unit (index >= n) and whether A picks a copy of B's neuron;
  3. single-neuron contrasts when every model picks its layer on its own calibration set (max_j |AUC_cal - 1/2|),
     classified with the registered rule (sensitivity only).
Usage: p0b_probes_followup.py --runs SEED0 SEED1 --analysis ANALYSIS_DIR --out OUT_DIR --report REPORT.md
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_probes_analyze as pa  # noqa: E402

TRUNK = 2048
TOP_K = 20
MODELS = ("trunk", "B", "A", "E", "E_prime")
NAMES = {"trunk": "主干", "B": "B", "A": "A", "E": "E", "E_prime": "E′"}
CLS = {"clone": "A 特有", "capacity": "一般容量", "none": "未见增量", "other": "其他", "inconsistent": "种子不一致"}


def signed(auc_eval, auc_cal):
    """Evaluation AUC of each neuron with the sign fixed on calibration (as ro.pick does)."""
    return np.where(auc_cal >= 0.5, auc_eval, 1.0 - auc_eval)


def load(d):
    res = json.loads((d / "result.json").read_text())
    with np.load(d / "probes.npz") as z:
        cal = {k: z[k].astype(np.float64) for k in z.files if k.startswith("auc_cal|")}
        ev = {k: z[k].astype(np.float64) for k in z.files if k.startswith("auc_eval|")}
        reps = {k: z[k].astype(np.float64) for k in z.files if k.startswith("reps|") and k.endswith("|single")}
    return res, cal, ev, reps


def cal_layer(cal, model, task):
    return int(np.argmax([np.abs(cal[f"auc_cal|{model}|{task}|{l}"] - 0.5).max() for l in range(4)]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs=2, type=Path, required=True)
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    a = ap.parse_args()
    an = json.loads((a.analysis / "result.json").read_text())
    retained = an["retained"]
    tasks = list(an["tasks"])
    import p0b_gain_scores as gs
    out = dict(version=1, runs=[str(r) for r in a.runs], analysis=str(a.analysis), top_k=TOP_K, retained=retained, seeds={},
               provenance=dict(script_sha256=gs.sha256(Path(__file__)), analysis_sha256=gs.sha256(a.analysis / "result.json")))
    for d in a.runs:
        res, cal, ev, reps = load(d)
        seed = str(res["seed"])
        st = res["stats"]
        blk = dict(triplets={}, topk={}, winners={}, cal_layers={}, contrasts={}, classes={})
        for task in tasks:
            lb = an["seeds"][seed]["fixed_layer"][task]
            sB = signed(ev[f"auc_eval|B|{task}|{lb}"], cal[f"auc_cal|B|{task}|{lb}"])
            cA, eA = cal[f"auc_cal|A|{task}|{lb}"], ev[f"auc_eval|A|{task}|{lb}"]
            sA, dA = signed(eA, cA), np.abs(cA - 0.5)
            jB = int(st[f"B|{task}|{lb}|single"]["extra"])
            jA = int(st[f"A|{task}|{lb}|single"]["extra"])
            if abs(sB[jB] - st[f"B|{task}|{lb}|single"]["auc"]) > 1e-5:
                raise ValueError(f"seed {seed} {task}: npz and stats disagree for B")
            hi = jB if dA[jB] >= dA[jB + TRUNK] else jB + TRUNK
            lo = jB + TRUNK if hi == jB else jB
            blk["triplets"][task] = dict(layer=lb, j_B=jB, B=float(sB[jB]), A_better=float(sA[hi]), A_worse=float(sA[lo]),
                                         A_winner=jA, A_winner_auc=float(st[f"A|{task}|{lb}|single"]["auc"]),
                                         A_winner_is_copy=bool(jA % TRUNK == jB))
            top = np.argsort(-np.abs(cal[f"auc_cal|B|{task}|{lb}"] - 0.5))[:TOP_K]
            better = np.where(dA[top] >= dA[top + TRUNK], top, top + TRUNK)
            worse = np.where(better == top, top + TRUNK, top)
            blk["topk"][task] = dict(B_median=float(np.median(sB[top])),
                                     better_minus_B_median=float(np.median(sA[better] - sB[top])),
                                     worse_minus_B_median=float(np.median(sA[worse] - sB[top])),
                                     share_better_above_B=float(np.mean(sA[better] > sB[top])),
                                     share_both_below_B=float(np.mean((sA[better] < sB[top]) & (sA[worse] < sB[top]))))
            w = {}
            for m in ("E", "E_prime"):
                lbest = an["seeds"][seed]["best"][f"{m}|{task}|single"]["layer"]
                w[m] = dict(best_layer=lbest, new_at_best=bool(st[f"{m}|{task}|{lbest}|single"]["extra"] >= TRUNK),
                            new_at_fixed=bool(st[f"{m}|{task}|{lb}|single"]["extra"] >= TRUNK))
            blk["winners"][task] = w
            lc = {m: cal_layer(cal, m, task) for m in MODELS}
            blk["cal_layers"][task] = lc
            c = {}
            for x, y in pa.CONTRASTS:
                diff = st[f"{x}|{task}|{lc[x]}|single"]["auc"] - st[f"{y}|{task}|{lc[y]}|single"]["auc"]
                rr = reps[f"reps|{x}|{task}|{lc[x]}|single"] - reps[f"reps|{y}|{task}|{lc[y]}|single"]
                c[f"{x}-{y}"] = dict(diff=float(diff), ci=pa.ci(rr))
            blk["contrasts"][task] = c
            blk["classes"][task] = pa.classify({tuple(k.split("-")): v for k, v in c.items()})
        out["seeds"][seed] = blk
    counts = {k: 0 for k in CLS}
    for task in retained:
        cl = [out["seeds"][s]["classes"][task] for s in sorted(out["seeds"])]
        counts[cl[0] if len(set(cl)) == 1 else "inconsistent"] += 1
    out["cal_layer_counts"] = counts
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "result.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    report(out, a)


def f(x, d=3):
    return "—" if x is None else f"{x:.{d}f}"


def report(o, a):
    S = o["seeds"]
    seeds = sorted(S)
    ret = o["retained"]
    L = ["# 2l 事后描述：谱系三元组、新单元比例与校准选层（未登记，不改 2l 判定）\n",
         f"由 `scripts/p0b_probes_followup.py` 从 `{a.out}/result.json` 生成（输入：2l 两个种子的 probes.npz 与分析 JSON）。"
         "按 Carbon R2l-T 第 6 项补做，只用已存的逐神经元 AUC，零 GPU。读法限制同 PLAN 2l。"
         "比较基准是第 15,259 步 B 中同一谱系的神经元，不是分叉时的主干；前 20 母体按 B 的校准强度选出，"
         "会偏向在 B 中偶然漂高的单元，对“副本减 B”有向均值回归的负偏（control 上可见）。\n",
         "## 摘要（保留任务，种子 0 / 1）\n"]
    def cnt(fn):
        return " / ".join(str(sum(1 for t in ret if fn(S[s], t))) for s in seeds)
    n = len(ret)
    L.append(f"- 在 B 的校准最佳层，B 所选神经元 j 的两个 A 副本（按校准选出较好的一个，在评价集上比较）："
             f"较好副本高于 B 的任务 {cnt(lambda b, t: b['triplets'][t]['A_better'] > b['triplets'][t]['B'])}、"
             f"两个副本都低于 B 的任务 {cnt(lambda b, t: b['triplets'][t]['A_better'] < b['triplets'][t]['B'] and b['triplets'][t]['A_worse'] < b['triplets'][t]['B'])}（各 {n} 个）；"
             f"A 在该层所选神经元是 j 的副本的任务 {cnt(lambda b, t: b['triplets'][t]['A_winner_is_copy'])}。")
    med = lambda key: " / ".join(f(float(np.median([S[s]['topk'][t][key] for t in ret]))) for s in seeds)
    L.append(f"- B 校准强度前 {o['top_k']} 的母体（各任务中位数再取任务间中位数）：较好副本减 B {med('better_minus_B_median')}，"
             f"较差副本减 B {med('worse_minus_B_median')}；较好副本高于 B 的比例 {med('share_better_above_B')}，两个副本都低于 B 的比例 {med('share_both_below_B')}。")
    L.append(f"- E、E′ 在各自最佳层所选神经元为新单元（下标 ≥2,048）的任务：E {cnt(lambda b, t: b['winners'][t]['E']['new_at_best'])}，"
             f"E′ {cnt(lambda b, t: b['winners'][t]['E_prime']['new_at_best'])}（各 {n} 个）。")
    cc = o["cal_layer_counts"]
    L.append("- 各模型在自身校准集上选层（敏感性，不是登记口径）后按登记规则分类，保留任务计数：" +
             "、".join(f"{CLS[k]} {v}" for k, v in cc.items()) + "。\n")
    L.append("## 谱系三元组（B 的校准最佳层）\n")
    L.append("| 任务 | 保留 | " + " | ".join(f"种子 {s}：层 / B / A 较好副本 / A 较差副本 / A 所选为副本" for s in seeds) + " |")
    L.append("|---|---|" + "---|" * len(seeds))
    for t in S[seeds[0]]["triplets"]:
        cells = []
        for s in seeds:
            x = S[s]["triplets"][t]
            cells.append(f"{x['layer']} / {f(x['B'])} / {f(x['A_better'])} / {f(x['A_worse'])} / {'是' if x['A_winner_is_copy'] else '否'}")
        L.append(f"| {t} | {'是' if t in ret else '否'} | " + " | ".join(cells) + " |")
    L.append("")
    L.append(f"## B 校准强度前 {o['top_k']} 的母体\n")
    L.append("| 任务 | " + " | ".join(f"种子 {s}：B 中位数 / 较好减 B / 较差减 B / 较好高于 B 比例 / 都低于 B 比例" for s in seeds) + " |")
    L.append("|---|" + "---|" * len(seeds))
    for t in S[seeds[0]]["topk"]:
        L.append(f"| {t} | " + " | ".join(
            f"{f(S[s]['topk'][t]['B_median'])} / {f(S[s]['topk'][t]['better_minus_B_median'])} / {f(S[s]['topk'][t]['worse_minus_B_median'])} / "
            f"{f(S[s]['topk'][t]['share_better_above_B'], 2)} / {f(S[s]['topk'][t]['share_both_below_B'], 2)}" for s in seeds) + " |")
    L.append("")
    L.append("## 校准选层的单神经元比较（敏感性）\n")
    keys = [f"{x}-{y}" for x, y in pa.CONTRASTS]
    for s in seeds:
        L.append(f"### 种子 {s}\n")
        L.append("| 任务 | 各模型层（主干/B/A/E/E′） | " + " | ".join(k.replace("E_prime", "E′").replace("-", "−") for k in keys) + " | 分类 |")
        L.append("|---|---|" + "---|" * len(keys) + "---|")
        for t, c in S[s]["contrasts"].items():
            lc = S[s]["cal_layers"][t]
            L.append(f"| {t} | {'/'.join(str(lc[m]) for m in MODELS)} | " +
                     " | ".join(f"{f(c[k]['diff'])} [{f(c[k]['ci'][0])}, {f(c[k]['ci'][1])}]" for k in keys) +
                     f" | {CLS[S[s]['classes'][t]]} |")
        L.append("")
    a.report.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
