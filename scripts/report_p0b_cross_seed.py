#!/usr/bin/env python
"""Report of scripts/p0b_cross_seed.py (PLAN 2c, descriptive): cross-seed Rosetta counts of 0b checkpoints with
twin copies merged at D < delta. Reads <dir>/seed*__seed*__*.json and, where model a is split, the delta = 0
Rosetta pairs in the .npz next to each; writes <out>/p0b_cross_seed.json and .md (<out> must not exist; the
.json records the sha256 of this script and of docs/PLAN.md at run time and the git HEAD, the .md is rendered
from the .json).

Random baseline of the unmerged (delta = 0) twin counts of a split model a (R6; Codex review 2026-12-20): the
Rosetta pairs stay fixed and the sibling relation of a is redrawn uniformly and independently within each
layer, as a random perfect matching of the layer's n neurons into k = n / 2 twin pairs (n counts every neuron
of the layer, dead ones included). With m matched neurons in a layer and p_j = C(m, j) / C(n, j):
  both copies matched: mean k p_2, variance k p_2 (1 - p_2) + k (k - 1) (p_4 - p_2^2); layers add.
  same-parent double pairs (the two copies of a twin pair of a matched to the two copies of one twin pair of
      b; formerly "double counted"), b split: of the h_l twin pairs of b whose two copies are both matched from
      a-layer l, each is made one by the redraw with probability 1 / (n - 1), so the mean is
      sum_l h_l / (n - 1) (about the both-matched mean / (n - 1)).
  different parents: both matched minus same parent; mean the difference of the two means.
The observed counts are recounted from the .npz and must equal those in the .json.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_p0b import provenance  # noqa: E402


def both_matched_null(n: int, matched: list[int]) -> tuple[float, float]:
    """Mean and variance (exact fractions, returned as floats) of the number of twin pairs with both copies
    matched when each layer has n neurons, matched[l] of them matched, and the sibling relation is random."""
    if n % 2 or n < 2 or any(not 0 <= m <= n for m in matched):
        raise ValueError("need an even layer width n >= 2 and 0 <= matched <= n")
    k = n // 2
    mean = var = Fraction(0)
    for m in matched:
        p2 = Fraction(math.comb(m, 2), math.comb(n, 2))
        p4 = Fraction(math.comb(m, 4), math.comb(n, 4)) if n >= 4 else Fraction(0)
        mean += k * p2
        var += k * p2 * (1 - p2) + k * (k - 1) * (p4 - p2 ** 2)
    return float(mean), float(var)


def parent_ids(x: np.ndarray, width: int) -> np.ndarray:
    """Twin-pair (parent) ids of neuron ids x of a split model whose layers have width neurons, copies j and
    j + width / 2 of a layer forming one pair."""
    half = width // 2
    return (x // width) * half + x % half


def _twice(ids: np.ndarray) -> int:
    """Number of distinct rows (or values) of ids occurring exactly twice."""
    if len(ids) == 0:
        return 0
    return int((np.unique(ids, axis=0, return_counts=True)[1] == 2).sum())


def twin_counts(pairs: np.ndarray, width_a: int, width_b: int | None, n_layers: int) -> dict:
    """From the delta = 0 Rosetta pairs (P, 2) (neuron ids of a, b; a split, b split unless width_b is None):
    matched neurons of a per layer; twin pairs of a with both copies matched; same-parent double pairs; per
    a-layer l, h_l = twin pairs of b whose two copies are both matched from a-layer l."""
    a, b = pairs[:, 0].astype(np.int64), pairs[:, 1].astype(np.int64)
    if len(np.unique(a)) != len(a) or len(np.unique(b)) != len(b):
        raise ValueError("Rosetta pairs must be one-to-one")
    pa, layer = parent_ids(a, width_a), a // width_a
    out = {"matched_per_layer": np.bincount(layer, minlength=n_layers).tolist(), "both": _twice(pa),
           "same_parent": None, "h_per_layer": None}
    if width_b is not None:
        pb = parent_ids(b, width_b)
        out["same_parent"] = _twice(np.stack([pa, pb], 1))
        out["h_per_layer"] = [_twice(pb[layer == l]) for l in range(n_layers)]
    return out


def baseline(r0: dict, pairs: np.ndarray, split_b: bool) -> dict:
    """Observed twin counts of a at delta = 0 (r0: that result of p0b_cross_seed.py, pairs: its Rosetta pairs)
    and their random baseline."""
    nl = len(r0["rosetta_per_layer_a"])
    n, rem = divmod(r0["n_units_a"], nl)
    nb, rem_b = divmod(r0["n_units_b"], nl)
    if rem or rem_b or n % 2 or (split_b and nb % 2):
        raise ValueError("delta = 0 unit counts are not layers of even width")
    tc = twin_counts(pairs, n, nb if split_b else None, nl)
    same_json = r0.get("twins_a_same_parent_double", r0.get("twins_a_double_counted"))
    if (tc["matched_per_layer"] != r0["rosetta_per_layer_a"] or tc["both"] != r0["twins_a_matched_copies"][2]
            or (split_b and tc["same_parent"] != same_json)):
        raise ValueError("counts recomputed from the .npz differ from the .json")
    mean, var = both_matched_null(n, r0["rosetta_per_layer_a"])
    sd = math.sqrt(var)
    out = {"n_per_layer": n, "matched_per_layer": tc["matched_per_layer"], "both_matched": tc["both"],
           "both_matched_mean": mean, "both_matched_sd": sd,
           "both_matched_z": (tc["both"] - mean) / sd if sd > 0 else None,
           "same_parent": tc["same_parent"], "same_parent_mean": None, "b_pairs_both_matched_per_a_layer": None,
           "other_parent": None, "other_parent_mean": None}
    if split_b:
        e_same = sum(Fraction(h, n - 1) for h in tc["h_per_layer"])
        out.update(same_parent_mean=float(e_same), b_pairs_both_matched_per_a_layer=tc["h_per_layer"],
                   other_parent=tc["both"] - tc["same_parent"], other_parent_mean=mean - float(e_same))
    return out


def render(res: dict) -> str:
    rows, pv = res["rows"], res["provenance"]
    deltas = list(rows[0]["by_delta"]) if rows else []
    dn = lambda d: "不合并" if d == "0.0" else "全部合并" if d == "inf" else f"δ={d}"
    num = lambda x, p=None: "—" if x is None else f"{x:,}" if p is None else f"{x:,.{p}f}"
    comp = lambda r: f"{r['seed_a']} 对 {r['seed_b']}{'（自比对）' if r['self'] else ''}"
    L = ["# Phase 0b：跨种子 Rosetta 匹配（孪生副本先合并）", "",
         "由 scripts/report_p0b_cross_seed.py 从 p0b_cross_seed.json 生成（描述，不是判据；实现约定见 PLAN 2c）。"
         "单元：$D<\\delta$ 的副本对以两副本激活的均值为一个单元；Rosetta 对为全局互为第一近邻且相关 ≥ 0。"
         "同母体双配对：不合并时，a 的一个副本对的两个副本分别匹配到 b 同一副本对的两个副本（原称“重复计数”）。", "",
         f"- 脚本 SHA-256 `{pv['script_sha256']}`；运行时 PLAN SHA-256 `{pv['plan_sha256']}`；git HEAD `{pv['git_head']}`"
         f"（与 HEAD 不同的已跟踪文件：{', '.join(pv['git_modified']) or '无'}）", "",
         "| 比较 | 分支 | step | " + " | ".join(f"Rosetta 数（{dn(d)}）" for d in deltas)
         + " | 合并的对（δ=0.05，a / b） | 不合并时副本对被匹配 0 / 1 / 2 个 | 同母体双配对 |",
         "|---|---|---:|" + "---:|" * len(deltas) + "---|---|---:|"]
    for r in rows:
        bd = r["by_delta"]
        m = bd.get("0.05", {})
        z = bd.get("0.0", {})
        tw = z.get("twins_a_matched_copies")
        same = z.get("twins_a_same_parent_double", z.get("twins_a_double_counted"))
        L.append(f"| {comp(r)} | {r['branch']} | {r['step']} | "
                 + " | ".join(f"{bd[d]['n_rosetta']:,}" for d in deltas)
                 + f" | {num(m.get('n_merged_a'))} / {num(m.get('n_merged_b'))} | "
                 + ("—" if tw is None else " / ".join(f"{x:,}" for x in tw)) + f" | {num(same)} |")
    L += ["", "自比对的预期：不合并时每个存活神经元与自身匹配，全部合并时每个母体与自身匹配。", "",
          "## 不合并时两副本都被匹配：层内随机基线", "",
          "固定已有的 Rosetta 配对，在 a 的每层内独立、均匀地重配兄弟关系（n 个神经元随机两两配成 k = n/2 对，"
          "n 含死神经元）。每层 m 个神经元被匹配，$p_j=C(m,j)/C(n,j)$：两副本都被匹配的对数期望 $k p_2$，"
          "方差 $k p_2(1-p_2)+k(k-1)(p_4-p_2^2)$，各层相加。同母体双配对：b 中两个副本都由 a 的第 l 层匹配到的"
          "副本对共 $h_l$ 个，每个在重配后成为同母体双配对的概率为 $1/(n-1)$，期望 $\\sum_l h_l/(n-1)$"
          "（约为两副本都被匹配的期望 /(n−1)）。不同母体 = 两副本都被匹配 − 同母体双配对。"
          "实测值由 .npz 中的配对重算，与 .json 一致。", "",
          "| 比较 | 分支 | step | 每层神经元数 n | 每层被匹配数 m（a） | 两副本都被匹配：实测 | 随机期望 | 标准差 | "
          "（实测 − 期望）/ 标准差 | 同母体双配对：实测 | 随机期望 | 不同母体：实测 | 随机期望 |",
          "|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        x = r.get("delta0_baseline")
        if x is None:
            continue
        L.append(f"| {comp(r)} | {r['branch']} | {r['step']} | {x['n_per_layer']:,} | "
                 + " / ".join(f"{v:,}" for v in x["matched_per_layer"])
                 + f" | {x['both_matched']:,} | {num(x['both_matched_mean'], 1)} | {num(x['both_matched_sd'], 1)} | "
                   f"{num(x['both_matched_z'], 2)} | {num(x['same_parent'])} | {num(x['same_parent_mean'], 3)} | "
                   f"{num(x['other_parent'])} | {num(x['other_parent_mean'], 1)} |")
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b/cross_seed"))
    ap.add_argument("--out", type=Path, required=True, help="new directory for p0b_cross_seed.json / .md")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"{args.out} exists; refusing to overwrite")
    rows = []
    for f in sorted(args.dir.glob("seed*__seed*__*.json")):
        s = json.loads(f.read_text())
        a, b = (re.match(r"(seed\d+)-(.+)-(?:grown_)?step(\d+)", x).groups() for x in f.name.split("__")[:2])
        row = {"seed_a": a[0], "seed_b": b[0], "branch": a[1], "step": int(a[2]), "self": a == b,
               "n_tokens": s["n_tokens"], "split": s["split_a"] and s["split_b"],
               "by_delta": {str(r["delta"]): r for r in s["results"]}}
        r0 = row["by_delta"].get("0.0")
        if r0 is not None and r0.get("twins_a_matched_copies") is not None:
            with np.load(f.with_suffix(".npz")) as z:
                row["delta0_baseline"] = baseline(r0, z["pairs_delta0.0"], s["split_b"])
        rows.append(row)
    rows.sort(key=lambda r: (not r["self"], r["branch"], r["step"]))
    res = {"provenance": provenance(__file__) | {"dir": str(args.dir.resolve())}, "rows": rows}
    text = json.dumps(res, indent=1)
    md = render(json.loads(text))
    args.out.mkdir(parents=True)
    (args.out / "p0b_cross_seed.json").write_text(text)
    (args.out / "p0b_cross_seed.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
