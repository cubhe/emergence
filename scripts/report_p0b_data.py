#!/usr/bin/env python
"""Write docs/results/p0b_data.md from data/fineweb_edu_neox/totals.json (PLAN v2.4 step 2a)."""
import argparse
import json
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--totals", type=Path, default=Path("/global/scratch/users/cubhe/emergence/data/fineweb_edu_neox/totals.json"))
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "docs/results/p0b_data.md")
    args = ap.parse_args()
    t = json.loads(args.totals.read_text())
    tot = t["totals"]
    L = ["# FineWeb-Edu sample/10BT 的 GPT-NeoX 分词结果（2a）", "",
         "由 scripts/report_p0b_data.py 从 totals.json 生成。按文档 id 的 blake2b 哈希分组：千分位 < 5 为评价集，"
         "5–6 为探针集，其余为训练集。训练集与评价集的每个文档后加 end-of-text（id 0），token 数含之；探针集不加。", "",
         "| 集合 | 文档数 | NeoX token 数 | GPT-2 token 数（数据卡） | NeoX / GPT-2（去掉 end-of-text） |", "|---|---:|---:|---:|---:|"]
    for s in ("train", "eval", "probe"):
        c = tot[s]
        content = c["tokens"] - (c["docs"] if s != "probe" else 0)
        L.append(f"| {s} | {c['docs']:,} | {c['tokens']:,} | {c['gpt2_token_count']:,} | {content / c['gpt2_token_count']:.4f} |")
    L += ["", f"FineWeb-Edu 探针：{t['n_seq']:,} 行，{t['num_tokens']:,} 个 token（探针集文档按第二个哈希排序，"
          f"每个取前 {t['seq_len']} 个 token，短文档保留）。",
          f"训练集共 {tot['train']['tokens'] / 1e9:.3f}B token；方案 S 的 C 组需 10B token 单遍，差 "
          f"{(10e9 - tot['train']['tokens']) / 1e9:.3f}B。"]
    args.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
