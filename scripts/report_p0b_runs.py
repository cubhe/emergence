#!/usr/bin/env python
"""Phase 0b run report (PLAN v2.4 step 2c): GPU checks and the registered peak-learning-rate choice.

Reads <runs>/gpu_checks/gpu_checks.json and <runs>/lr_select/lr*/log.jsonl; writes
<runs>/lr_select/lr_select.json and a markdown report (docs/results/p0b_runs.md by default).
Rule (PLAN 2b, registered before the runs): the learning rate with the lowest eval_loss at step 1,000
(first 64 batches of the FineWeb-Edu eval stream) is chosen; with any run missing step 1,000 no choice is made.
"""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

S = Path("/global/scratch/users/cubhe/emergence")
SELECT_STEP = 1000


def read_log(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=S / "runs/p0b")
    ap.add_argument("--out-md", type=Path, default=Path(__file__).resolve().parents[1] / "docs/results/p0b_runs.md")
    a = ap.parse_args()
    lines = ["# Phase 0b：GPU 检查与学习率选择", "",
             f"由 `scripts/report_p0b_runs.py` 从 `{a.runs}` 生成。", ""]

    gc_path = a.runs / "gpu_checks/gpu_checks.json"
    if gc_path.exists():
        gc = json.loads(gc_path.read_text())
        lines += ["## GPU 检查", "", f"GPU：{gc.get('gpu')}", "",
                  "| 检查 | 结果 |", "|---|---|"]
        for k in ("B_equals_uninterrupted_bitwise", "split_resume_bitwise", "split_rerun_bitwise"):
            lines.append(f"| {k} | {gc.get(k)} |")
        lines += ["", "函数保持误差（logits，分裂或扩容前后之差）：", "",
                  "| 情形 | max abs | mean abs |", "|---|---|---|"]
        for k, v in gc.get("function_preservation", {}).items():
            lines.append(f"| {k} | {v['max_abs']:.3g} | {v['mean_abs']:.3g} |")
        lines += ["", f"计时（修数据读取之前，批 64）：底座 {gc['sec_per_step_base']:.2f} s/step，"
                  f"分裂后 {gc['sec_per_step_split']:.2f} s/step（后者读的多为已缓存数据）。", ""]

    runs = {}
    for d in sorted((a.runs / "lr_select").glob("lr*")):
        if not (d / "log.jsonl").exists():
            continue
        recs = read_log(d / "log.jsonl")
        ev = {r["step"]: r["eval_loss"] for r in recs if "eval_loss" in r}
        sps = [r["sec_per_step"] for r in recs[2:] if "sec_per_step" in r]
        runs[d.name] = {"lr": float(d.name[2:]), "eval_loss": ev, "last_step": recs[-1]["step"] if recs else None,
                        "loss_last": recs[-1].get("loss") if recs else None,
                        "clipped_frac": (sum(bool(r.get("clipped")) for r in recs) / len(recs)) if recs else None,
                        "sec_per_step_median": statistics.median(sps) if sps else None}
    complete = len(runs) == 3 and all(SELECT_STEP in r["eval_loss"] for r in runs.values())
    choice = min(runs.values(), key=lambda r: r["eval_loss"][SELECT_STEP])["lr"] if complete else None
    out = {"select_step": SELECT_STEP, "runs": runs, "complete": complete, "chosen_lr": choice}
    (a.runs / "lr_select").mkdir(parents=True, exist_ok=True)
    (a.runs / "lr_select/lr_select.json").write_text(json.dumps(out, indent=1))

    lines += ["## 峰值学习率选择", "", f"规则：第 {SELECT_STEP} 步评价损失最低者（评价流前 64 批）。", "",
              "| 学习率 | eval 损失 @500 | eval 损失 @1000 | 末步训练损失 | 被裁剪的记录比例 | s/step（中位） |",
              "|---|---|---|---|---|---|"]
    for r in sorted(runs.values(), key=lambda r: r["lr"]):
        e = r["eval_loss"]
        f = lambda x, p=4: "—" if x is None else f"{x:.{p}f}"
        lines.append(f"| {r['lr']:g} | {f(e.get(500))} | {f(e.get(SELECT_STEP))} | {f(r['loss_last'])} | "
                     f"{f(r['clipped_frac'], 2)} | {f(r['sec_per_step_median'], 3)} |")
    lines += ["", f"选定：{choice:g}" if choice is not None else "尚未选定（运行未全部到第 1,000 步）。", ""]
    a.out_md.write_text("\n".join(lines))
    print(json.dumps({"complete": complete, "chosen_lr": choice}))


if __name__ == "__main__":
    main()
