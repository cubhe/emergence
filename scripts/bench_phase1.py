#!/usr/bin/env python
"""Phase 1 throughput measurement (G0 engineering item; PLAN section 3 model, plan S groups): timing only.

No training run, no verdict. For each FFN configuration of plan S it builds the Phase 1 model (16 layers, d 1024,
16 heads, ctx 1024, vocab 50,304; exact GELU, tied embeddings) with src/emergence/model.py, the optimizer of
src/emergence/optim.py (default groups) and times src/emergence/train.train_steps, i.e. the code path of training
(bf16 autocast, fp32 weights and AdamW, micro-batch gradient accumulation, weighted clipping), on one GPU:
  narrow   FFN 4096, one block       (groups A, B, E before growth; B after growth)
  wide     FFN 8192, one block       (group A after the clone split; group C)
  wide2    FFN 4096 + 4096, two blocks (groups E and E' after growth: new neurons are a second block)
Data: synthetic uniform tokens (--data synthetic) or the training token files through train.ChunkData
(--data real), to check that reading does not limit the step time. Each configuration runs --warmup untimed
steps, then --steps timed steps (CUDA synchronised per step). Output: OUT/result.json (per configuration and
micro-batch: parameter count, seconds per step, targets per second, peak memory) and, with --report, a
Markdown report generated from the JSON, including the H100 hours of plan S that the measured rates imply.
Usage: bench_phase1.py --out OUT_DIR [--report REPORT.md] [--micro-batches 16 32 64] [--data synthetic|real]
       bench_phase1.py --render OUT_DIR/result.json --report REPORT.md
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import statistics
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402
from emergence.train import ChunkData, token_files, train_steps  # noqa: E402
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402

TRAIN = Path("/global/scratch/users/cubhe/emergence/data/fineweb_edu_neox/train")
PHASE1 = dict(vocab_size=50304, d_model=1024, n_layers=16, n_heads=16, ctx=1024)   # PLAN section 3
CONFIGS = {"narrow": [4096], "wide": [8192], "wide2": [4096, 4096]}
VOCAB_REAL = 50277                          # GPT-NeoX tokenizer size; synthetic tokens are drawn below it
SEEDS = 3
# plan S token counts per seed and configuration (PLAN section 3; budget_v25.py): growth at TRUNK, TOTAL per group
PLANS = {"10B (registered)": (10e9, 3e9), "9.8B, growth at 3B": (9.8e9, 3e9),
         "9.8B, growth proportional": (9.8e9, 2.94e9)}
PLAN_ZH = {"10B (registered)": "10B（登记）", "9.8B, growth at 3B": "9.8B，扩容点仍在 3B",
           "9.8B, growth proportional": "9.8B，扩容点按比例"}


class SyntheticData:
    """Stands in for train.ChunkData: batch k is uniform random tokens from a generator seeded with k."""

    def __init__(self, batch: int, ctx: int):
        self.batch, self.ctx = batch, ctx

    def get(self, k: int) -> torch.Tensor:
        g = torch.Generator().manual_seed(k)
        return torch.randint(0, VOCAB_REAL, (self.batch, self.ctx + 1), generator=g)


def measure(name: str, blocks: list, batch: int, micro: int, steps: int, warmup: int, data, device) -> dict:
    cfg = ModelConfig(**PHASE1, d_ff=blocks[0], ffn_blocks=[list(blocks) for _ in range(PHASE1["n_layers"])])
    model = Transformer(cfg)
    model.init_weights(torch.Generator().manual_seed(0))
    model.to(device)
    n_params = sum(p.numel() for p in model.parameters())
    oc = OptimConfig(total_steps=warmup + steps)
    opt = build_optimizer(model, oc)
    torch.cuda.reset_peak_memory_stats(device)
    times, losses = [], []

    def on_step(_, met):
        torch.cuda.synchronize(device)
        times.append(time.perf_counter())
        losses.append(met["loss"])

    torch.cuda.synchronize(device)
    t0 = time.perf_counter()
    try:
        train_steps(model, opt, oc, data, 0, warmup + steps, device, on_step, micro)
    except torch.cuda.OutOfMemoryError as e:
        del model, opt
        torch.cuda.empty_cache()
        return dict(config=name, blocks=blocks, micro_batch=micro, oom=True, error=str(e)[:200])
    dt = np.diff([t0] + times)[warmup:]
    targets = batch * PHASE1["ctx"]
    out = dict(config=name, blocks=blocks, micro_batch=micro, oom=False, n_params=int(n_params),
               batch=batch, targets_per_step=targets, steps_timed=len(dt),
               sec_per_step_median=float(statistics.median(dt)), sec_per_step_mean=float(np.mean(dt)),
               sec_per_step_min=float(np.min(dt)), sec_per_step_max=float(np.max(dt)),
               targets_per_sec=float(targets / statistics.median(dt)),
               peak_mem_gib=torch.cuda.max_memory_allocated(device) / 2**30,
               loss_first=float(losses[0]), loss_last=float(losses[-1]), all_finite=bool(np.all(np.isfinite(losses))))
    del model, opt
    torch.cuda.empty_cache()
    return out


def plan_hours(rates: dict) -> dict:
    """H100 hours of plan S implied by the measured targets per second (best micro-batch per configuration).
    Per seed: narrow = TOTAL (trunk shared by A, B, E, plus B after growth); A after growth on wide; E (and E')
    after growth on wide2; C from scratch on wide for TOTAL."""
    out = {}
    for label, (total, trunk) in PLANS.items():
        post = total - trunk
        sec = total / rates["narrow"] + post / rates["wide"] + post / rates["wide2"] + total / rates["wide"]
        sec_e2 = sec + post / rates["wide2"]
        out[label] = dict(total=total, trunk=trunk, hours=SEEDS * sec / 3600, hours_with_Eprime=SEEDS * sec_e2 / 3600,
                          Eprime_increment=SEEDS * (sec_e2 - sec) / 3600)
    return out


def render(r: dict, checks: list | None = None) -> str:
    rows = r["runs"]
    L = ["# Phase 1 吞吐实测（计时，不训练、不判定）", "",
         f"由 `scripts/bench_phase1.py` 从 `{r['out']}/result.json` 生成。GPU：{r['device_name']}（{r['host']}）；"
         f"数据：{r['data']}；{'确定性算子（train.py --deterministic）' if r.get('deterministic') else '未开确定性算子'}；每步 {r['batch']} 个序列 × {PHASE1['ctx']} 个预测目标；每个配置先跑 {r['warmup']} 步不计时，"
         f"再计时 {r['steps']} 步，取每步时间的中位数。git {r['provenance']['git_head'][:12]}"
         f"{'（工作树有改动）' if r['provenance']['git_modified'] else ''}，计时脚本 sha256 {r['provenance']['script_sha256'][:12]}。", "",
         "| 配置 | FFN 块 | 参数量 | 微批 | 每步秒数（中位数） | 每秒预测目标 | 峰值显存 GiB |", "|---|---|---:|---:|---:|---:|---:|"]
    for x in rows:
        if x["oom"]:
            L.append(f"| {x['config']} | {'+'.join(map(str, x['blocks']))} | – | {x['micro_batch']} | 显存不足 | – | – |")
        else:
            L.append(f"| {x['config']} | {'+'.join(map(str, x['blocks']))} | {x['n_params'] / 1e6:.2f}M | {x['micro_batch']} | "
                     f"{x['sec_per_step_median']:.4f} | {x['targets_per_sec']:,.0f} | {x['peak_mem_gib']:.1f} |")
    L += ["", "各配置取最快的微批：" + "；".join(f"{k} {v:,.0f} 目标/秒（微批 {r['best_micro'][k]}）" for k, v in r["best_rates"].items()) + "。", ""]
    if r.get("plan_hours"):
        L += ["按实测速率折算的方案 S 训练卡时（3 个种子；单卡、现有代码、无 torch.compile；不含评估、检查点与分析）：", "",
              "| 方案 | 每组总长 | 扩容点 | 卡时 | 加 E′ 后 | E′ 增量 |", "|---|---:|---:|---:|---:|---:|"]
        for k, v in r["plan_hours"].items():
            L.append(f"| {PLAN_ZH.get(k, k)} | {v['total'] / 1e9:.2f}B | {v['trunk'] / 1e9:.2f}B | {v['hours']:,.0f} | {v['hours_with_Eprime']:,.0f} | {v['Eprime_increment']:,.0f} |")
        L += ["", f"这些卡时是在 {r['device_name']} 上测得；不是 H100 时不能直接当作 H100 卡时。"]
    for c in checks or []:
        for x in c["runs"]:
            if x["oom"]:
                L += ["", f"对照（{c['data']} 数据，{'确定性算子' if c.get('deterministic') else '未开确定性算子'}，{c['device_name']}，"
                          f"{c['out']}/result.json）：{x['config']} 微批 {x['micro_batch']} 显存不足。"]
                continue
            syn = next((y for y in rows if y["config"] == x["config"] and y["micro_batch"] == x["micro_batch"] and not y["oom"]), None)
            L += ["", f"对照（{c['data']} 数据，{'确定性算子' if c.get('deterministic') else '未开确定性算子'}，{c['device_name']}，"
                      f"{c['out']}/result.json）：{x['config']} 微批 {x['micro_batch']} 每步 {x['sec_per_step_median']:.4f} 秒、"
                      f"{x['targets_per_sec']:,.0f} 目标/秒"
                      + (f"；本报告主表为 {syn['sec_per_step_median']:.4f} 秒、{syn['targets_per_sec']:,.0f} 目标/秒。" if syn else "。")]
    L += ["", "计时只覆盖训练步本身；所有配置的损失都为有限值：" + ("是" if all(x.get("all_finite", True) for x in rows) else "否") + "。"]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--report", type=Path)
    ap.add_argument("--render", type=Path, nargs="+", help="re-render the report from an existing result.json; further "
                    "result.json files (other runs, e.g. --data real) are added as comparisons")
    ap.add_argument("--configs", nargs="+", default=list(CONFIGS), choices=list(CONFIGS))
    ap.add_argument("--micro-batches", type=int, nargs="+", default=[16, 32, 64])
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--steps", type=int, default=20)
    ap.add_argument("--warmup", type=int, default=5)
    ap.add_argument("--data", choices=("synthetic", "real"), default="synthetic")
    ap.add_argument("--deterministic", action="store_true", help="torch.use_deterministic_algorithms(True), as train.py "
                    "--deterministic (used by every 0b run)")
    a = ap.parse_args()
    if a.render:
        r = json.loads(a.render[0].read_text())
        if a.report.exists():
            raise SystemExit(f"{a.report} exists; refusing to overwrite")
        a.report.write_text(render(r, [json.loads(p.read_text()) for p in a.render[1:]]))
        return
    if a.out is None or a.out.exists():
        raise SystemExit("--out missing or exists; refusing to overwrite")
    if a.report is not None and a.report.exists():
        raise SystemExit(f"{a.report} exists; refusing to overwrite")
    if not torch.cuda.is_available():
        raise SystemExit("needs a GPU")
    if a.deterministic:                              # as train.py --deterministic
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
        torch.use_deterministic_algorithms(True)
    device = torch.device("cuda")                    # TF32 left at the PyTorch default, as in train.py
    head, modified = pd.git_state()
    data = (SyntheticData(a.batch, PHASE1["ctx"]) if a.data == "synthetic"
            else ChunkData(token_files(TRAIN), PHASE1["ctx"], a.batch, seed=0))
    runs = []
    for name in a.configs:
        for micro in a.micro_batches:
            x = measure(name, CONFIGS[name], a.batch, micro, a.steps, a.warmup, data, device)
            print(json.dumps(x), flush=True)
            runs.append(x)
    ok = [x for x in runs if not x["oom"]]
    best = {}
    for x in ok:
        if x["config"] not in best or x["targets_per_sec"] > best[x["config"]]["targets_per_sec"]:
            best[x["config"]] = x
    r = dict(version=1, out=str(a.out), host=socket.gethostname(), device_name=torch.cuda.get_device_name(device),
             torch=torch.__version__, data=a.data, deterministic=a.deterministic, batch=a.batch, steps=a.steps, warmup=a.warmup, runs=runs,
             best_micro={k: v["micro_batch"] for k, v in best.items()},
             best_rates={k: v["targets_per_sec"] for k, v in best.items()},
             plan_hours=plan_hours({k: v["targets_per_sec"] for k, v in best.items()}) if set(best) == set(CONFIGS) else None,
             provenance=dict(script_sha256=gs.sha256(Path(__file__)), git_head=head, git_modified=modified,
                             finished_utc=pd._now()))
    a.out.mkdir(parents=True)
    (a.out / "result.json").write_text(json.dumps(r, indent=1))
    if a.report is not None:
        a.report.write_text(render(r))


if __name__ == "__main__":
    main()
