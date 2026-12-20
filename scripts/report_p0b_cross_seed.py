#!/usr/bin/env python
"""Report of scripts/p0b_cross_seed.py (PLAN 2c, descriptive): cross-seed Rosetta counts of 0b checkpoints with
twin copies merged at D < delta. Reads <dir>/*.json, writes <dir>/p0b_cross_seed.json and .md.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0b/cross_seed"))
    args = ap.parse_args()
    rows = []
    for f in sorted(args.dir.glob("seed*__seed*__*.json")):
        s = json.loads(f.read_text())
        a, b = (re.match(r"(seed\d+)-(.+)-(?:grown_)?step(\d+)", x).groups() for x in f.name.split("__")[:2])
        rows.append({"seed_a": a[0], "seed_b": b[0], "branch": a[1], "step": int(a[2]), "self": a == b,
                     "n_tokens": s["n_tokens"], "split": s["split_a"] and s["split_b"],
                     "by_delta": {str(r["delta"]): r for r in s["results"]}})
    rows.sort(key=lambda r: (not r["self"], r["branch"], r["step"]))
    (args.dir / "p0b_cross_seed.json").write_text(json.dumps(rows, indent=1))
    deltas = list(rows[0]["by_delta"]) if rows else []
    dn = lambda d: "不合并" if d == "0.0" else "全部合并" if d == "inf" else f"δ={d}"
    L = ["# Phase 0b：跨种子 Rosetta 匹配（孪生副本先合并）", "",
         "由 scripts/report_p0b_cross_seed.py 从 p0b_cross_seed.json 生成（描述，不是判据；实现约定见 PLAN 2c）。"
         "单元：$D<\\delta$ 的副本对以两副本激活的均值为一个单元；Rosetta 对为全局互为第一近邻且相关 ≥ 0。", "",
         "| 比较 | 分支 | step | " + " | ".join(f"Rosetta 数（{dn(d)}）" for d in deltas)
         + " | 合并的对（δ=0.05，a / b） | 不合并时副本对被匹配 0 / 1 / 2 个 | 重复计数 |",
         "|---|---|---:|" + "---:|" * len(deltas) + "---|---|---:|"]
    for r in rows:
        bd = r["by_delta"]
        m = bd.get("0.05", {})
        z = bd.get("0.0", {})
        tw = z.get("twins_a_matched_copies")
        L.append(f"| {r['seed_a']} 对 {r['seed_b']}{'（自比对）' if r['self'] else ''} | {r['branch']} | {r['step']} | "
                 + " | ".join(f"{bd[d]['n_rosetta']:,}" for d in deltas)
                 + f" | {m.get('n_merged_a') if m.get('n_merged_a') is not None else '—'} / "
                   f"{m.get('n_merged_b') if m.get('n_merged_b') is not None else '—'} | "
                 + ("—" if tw is None else " / ".join(f"{x:,}" for x in tw))
                 + f" | {z.get('twins_a_double_counted', '—') if z.get('twins_a_double_counted') is not None else '—'} |")
    L += ["", "自比对的预期：不合并时每个存活神经元与自身匹配，全部合并时每个母体与自身匹配。"]
    (args.dir / "p0b_cross_seed.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
