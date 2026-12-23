#!/usr/bin/env python
"""Budget and data arithmetic for the v2.5 draft (Carbon R25-F items 2-3): no GPU, no new measurement.

Inputs are the constants registered in docs/PLAN.md (cited next to each) and the sizes of the training token files.
Output: OUT/result.json and a report. Everything is arithmetic; throughput is PLAN's assumed 100-250 TFLOP/s per H100.
Usage: budget_v25.py --out OUT_DIR --report REPORT.md
"""
import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402

TRAIN = Path("/global/scratch/users/cubhe/emergence/data/fineweb_edu_neox/train")
CTX, BATCH = 1024, 64                      # 0b loader settings (PLAN 2b: 64 sequences x 1024 tokens per step)
# PLAN section 3 plan S: equivalent parameter counts of the narrow and the doubled model used in its FLOPs formula
# (parameters outside attention plus the causal-attention term L * ctx * d = 16.78M; Carbon R25-F2 item 6), before
# the vocabulary change, and the
# extra parameters from the vocabulary change (PLAN 2a "词表改动的代价")
P_NARROW, P_WIDE, P_VOCAB = 251.66e6, 385.88e6, 17.96e6
SEEDS = 3
TRUNK, TOTAL = 3e9, 10e9                   # plan S: growth after 3B tokens, 10B in total per group
TFLOPS = (250e12, 100e12)                  # PLAN section 3: 250-100 TFLOP/s per H100
FLOP_PER_PARAM_TOKEN = 6


def hours(flops):
    return [flops / t / 3600 for t in TFLOPS]


def plan_s(total, trunk, extra_wide_branches=0, seeds=SEEDS):
    """Groups A, B, E, C (+ extra wide branches of length total - trunk, e.g. E'), per seed:
    narrow tokens = trunk + B after growth = total; wide tokens = A + E after growth + C from scratch (+ extras)."""
    post = total - trunk
    narrow = total
    wide = 2 * post + total + extra_wide_branches * post
    flops = seeds * FLOP_PER_PARAM_TOKEN * ((P_NARROW + P_VOCAB) * narrow + (P_WIDE + P_VOCAB) * wide)
    return dict(total=total, trunk=trunk, post=post, narrow_tokens=narrow, wide_tokens=wide, seeds=seeds,
                extra_wide_branches=extra_wide_branches, flops=flops, h100_hours=hours(flops))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    a = ap.parse_args()
    if a.out.exists() or a.report.exists():
        raise SystemExit("output exists; refusing to overwrite")
    files = sorted(TRAIN.glob("*.bin"))
    sizes = [f.stat().st_size for f in files]
    chunks = sum(s // 2 // (CTX + 1) for s in sizes)
    batches = chunks // BATCH
    targets = batches * BATCH * CTX
    head, modified = pd.git_state()
    s10 = plan_s(TOTAL, TRUNK)
    r = dict(version=1, provenance=dict(script_sha256=gs.sha256(Path(__file__)), git_head=head, git_modified=modified,
                                        started_utc=pd._now(), train_dir=str(TRAIN), n_files=len(files)),
             data=dict(ctx=CTX, batch=BATCH, tokens_in_files=sum(sizes) // 2, chunks=chunks, batches=batches,
                       targets=targets, gap_to_10B=TOTAL - targets, max_total_steps=batches),
             plan_s_10B=s10,
             plan_s_10B_with_Eprime=plan_s(TOTAL, TRUNK, extra_wide_branches=1),
             plan_s_10B_5seeds=plan_s(TOTAL, TRUNK, seeds=5),
             plan_s_9p8B_trunk3B=plan_s(9.8e9, TRUNK),
             plan_s_9p8B_trunk_prop=plan_s(9.8e9, TRUNK * 9.8 / 10))
    r["Eprime_increment_hours"] = [x - y for x, y in zip(r["plan_s_10B_with_Eprime"]["h100_hours"], s10["h100_hours"])]
    r["margin_30pct_hours"] = [0.3 * x for x in s10["h100_hours"]]
    for k in ("plan_s_9p8B_trunk3B", "plan_s_9p8B_trunk_prop"):
        r[k]["steps"] = r[k]["total"] / (BATCH * CTX)
        r[k]["growth_step"] = r[k]["trunk"] / (BATCH * CTX)
        r[k]["fits_single_pass"] = r[k]["total"] <= targets
    a.out.mkdir(parents=True)
    (a.out / "result.json").write_text(json.dumps(r, indent=1, allow_nan=False))
    h = lambda x: f"{x[0]:,.0f}–{x[1]:,.0f}"
    L = ["# v2.5 草案的预算与数据核算（算术，不含新测量）\n",
         f"由 `scripts/budget_v25.py` 从 `{a.out}/result.json` 生成。常数取自 PLAN：方案 S 的 FLOPs 公式所用的等效参数量（第 3 节，含因果注意力项，窄 {P_NARROW / 1e6:.2f}M、加倍 {P_WIDE / 1e6:.2f}M，"
         f"词表改动各加 {P_VOCAB / 1e6:.2f}M，2a）、每参数每词元 {FLOP_PER_PARAM_TOKEN} FLOPs、每卡 {TFLOPS[0] / 1e12:.0f}–{TFLOPS[1] / 1e12:.0f} TFLOP/s（第 3 节的假设，未实测）。"
         f"数据按 0b 的读取方式（每块 ctx + 1 = {CTX + 1} 个词元，每批 {BATCH} 块，单遍不重复）。git {(head or '')[:12]}。\n",
         "## 数据\n",
         f"- 训练分片 {len(files)} 个，共 {r['data']['tokens_in_files']:,} 个词元，可切出 {chunks:,} 块、{batches:,} 批。",
         f"- 单遍可提供的预测目标：{targets:,} 个；距 10B 差 {r['data']['gap_to_10B']:,.0f}。单遍最多 {batches:,} 步。",
         "", "## 方案 S 的训练量（3 个种子，除非另注）\n",
         "| 方案 | 每组总长 | 扩容点 | 窄模型词元 / 种子 | 加倍模型词元 / 种子 | FLOPs | H100 卡时 |", "|---|---|---|---|---|---|---|"]
    rows = [("10B（登记）", s10), ("10B，加 E′", r["plan_s_10B_with_Eprime"]), ("10B，5 个种子", r["plan_s_10B_5seeds"]),
            ("9.8B，扩容点仍在 3B", r["plan_s_9p8B_trunk3B"]), ("9.8B，扩容点按比例", r["plan_s_9p8B_trunk_prop"])]
    for name, x in rows:
        L.append(f"| {name} | {x['total'] / 1e9:.2f}B | {x['trunk'] / 1e9:.2f}B | {x['narrow_tokens'] / 1e9:.2f}B | {x['wide_tokens'] / 1e9:.2f}B | "
                 f"{x['flops']:.3e} | {h(x['h100_hours'])} |")
    L += ["", f"- 加 E′ 增加 {h(r['Eprime_increment_hours'])} H100 卡时；30% 余量为 {h(r['margin_30pct_hours'])}。",
          "- 9.8B 时（按 0b 的批大小）：" + "；".join(
              f"{n} 共 {r[k]['steps']:,.1f} 步、扩容在第 {r[k]['growth_step']:,.1f} 步，{'单遍够用' if r[k]['fits_single_pass'] else '单遍不够'}"
              for n, k in (("扩容点在 3B", "plan_s_9p8B_trunk3B"), ("按比例", "plan_s_9p8B_trunk_prop"))) + "。",
          "- 这些是按假设吞吐的算术，不是实测；es2 上的吞吐实测属于 G0。Phase 1 的批大小未定，步数随之改变。"]
    a.report.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
