#!/usr/bin/env python
"""Phase 0b run report (PLAN v2.4 step 2c): GPU checks and the registered peak-learning-rate choice.

Reads <runs>/gpu_checks/gpu_checks.json and <runs>/lr_select/lr*/log.jsonl; writes
<runs>/lr_select/lr_select.json and a markdown report (docs/results/p0b_runs.md by default).
Also summarizes the trunks and branches (<runs>/seed*/<run>/log.jsonl, seed*/growth_jump.json and the
copy-pair D of the grown checkpoints in seed*/divergence/) into <runs>/p0b_runs.json and the same report.
Logs are de-duplicated by step (a resumed run re-logs steps; the last record is kept), and the number of
dropped records is reported.
Rule (PLAN 2b, registered before the runs): the learning rate with the lowest eval_loss at step 1,000
(first 64 batches of the FineWeb-Edu eval stream) is chosen; with any run missing step 1,000 no choice is made.
"""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

import numpy as np

from analyze_p0b import effective

S = Path("/global/scratch/users/cubhe/emergence")
SELECT_STEP = 1000
GROW = 4578
MID_EVAL, LAST_EVAL = 10500, 15000          # eval steps mid-branch and at the end
PROBE_NAMES = ("probe_fineweb_edu_10M", "probe_pile_val_10M")


def read_log(path: Path) -> tuple[list[dict], int]:
    """Records of a training log, one per step in step order, and the number of duplicates dropped.

    train.py appends to log.jsonl, so a run resumed from a checkpoint before its last logged step logs
    those steps again; the last record of a step is the one from the run that went on, and is kept."""
    recs = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    by_step = {}
    for r in recs:
        by_step[r["step"]] = r
    return sorted(by_step.values(), key=lambda r: r["step"]), len(recs) - len(by_step)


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
        recs, n_dup = read_log(d / "log.jsonl")
        ev = {r["step"]: r["eval_loss"] for r in recs if "eval_loss" in r}
        sps = [r["sec_per_step"] for r in recs[2:] if "sec_per_step" in r]
        runs[d.name] = {"lr": float(d.name[2:]), "eval_loss": ev, "last_step": recs[-1]["step"] if recs else None,
                        "loss_last": recs[-1].get("loss") if recs else None,
                        "clipped_frac": (sum(bool(r.get("clipped")) for r in recs) / len(recs)) if recs else None,
                        "sec_per_step_median": statistics.median(sps) if sps else None, "n_dup_dropped": n_dup}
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
    lines += ["", f"选定：{choice:g}" if choice is not None else "尚未选定（运行未全部到第 1,000 步）。", "",
              dedup_line({k: r["n_dup_dropped"] for k, r in runs.items()}), ""]
    lines += branch_runs(a.runs)
    a.out_md.write_text("\n".join(lines))
    print(json.dumps({"complete": complete, "chosen_lr": choice}))


def dedup_line(n_dup: dict) -> str:
    """Report line for read_log's step de-duplication: total dropped and the runs it came from."""
    hit = ", ".join(f"{k} {v}" for k, v in n_dup.items() if v)
    return ("日志按步去重（续跑会重复写日志，同一步保留最后一条）："
            f"{len(n_dup)} 个日志共去掉 {sum(n_dup.values())} 条重复记录" + (f"（{hit}）。" if hit else "。"))


def run_summary(recs: list[dict]) -> dict:
    """Descriptive training-log summary. A record is one logged step (every 50 steps); its loss is that
    step's batch loss. Spike measure: loss minus the median of the preceding (up to) 20 records."""
    loss = [r["loss"] for r in recs]
    resid = [loss[i] - statistics.median(loss[max(0, i - 20):i]) for i in range(5, len(loss))]
    sps = [r["sec_per_step"] for r in recs[2:] if "sec_per_step" in r]
    return {"first_step": recs[0]["step"], "last_step": recs[-1]["step"],
            "eval_loss": {r["step"]: r["eval_loss"] for r in recs if "eval_loss" in r},
            "clipped_frac": sum(bool(r.get("clipped")) for r in recs) / len(recs),
            "grad_norm_plain_median": statistics.median(r["grad_norm_plain"] for r in recs),
            "grad_norm_plain_max": max(r["grad_norm_plain"] for r in recs),
            "resid_max": max(resid) if resid else None, "n_resid_gt_0.1": sum(x > 0.1 for x in resid),
            "sec_per_step_median": statistics.median(sps) if sps else None}


def grown_D(div: Path, branch: str, probe: str) -> dict | None:
    """Copy-pair D right after the split (scripts/p0b_divergence.py on grown_step004578.pt)."""
    f = div / f"{branch}__grown_step{GROW:06d}__{probe}.npz"
    if not f.exists():
        return None
    z = np.load(f)
    eff = effective(z)
    d = z["D"][eff]
    return {"n_effective": int(eff.sum()), "n_pairs": int(eff.size), "frac_D_gt_0.2": float((d > 0.2).mean()),
            "median_D": float(np.median(d)), "max_D": float(d.max())}


def branch_runs(runs: Path) -> list[str]:
    """Trunks and branches (PLAN 2b-2c): eval losses, clipping, gradient norms, loss spikes, growth jump."""
    out, L = {}, ["## 主干与分支（描述）", ""]
    for sd in sorted(runs.glob("seed*")):
        seed = {"runs": {}, "growth_jump": None, "grown_D": {}}
        for d in sorted(p for p in sd.iterdir() if (p / "log.jsonl").exists()):
            recs, n_dup = read_log(d / "log.jsonl")
            if recs:
                seed["runs"][d.name] = run_summary(recs) | {"n_dup_dropped": n_dup}
        gj = sd / "growth_jump.json"
        if gj.exists():
            seed["growth_jump"] = json.loads(gj.read_text())
        for b in ("center", "delta0.01", "delta0.05"):
            seed["grown_D"][b] = {p: grown_D(sd / "divergence", b, p) for p in PROBE_NAMES}
        out[sd.name] = seed
    (runs / "p0b_runs.json").write_text(json.dumps(out, indent=1))

    f = lambda x, p=4: "—" if x is None else f"{x:.{p}f}"
    L += ["训练损失每 50 步记录一次（该步的批损失）。尖峰量：记录的损失减去其前 20 条记录的中位数。"
          f"评价损失在评价流的前 64 批上计算，每 500 步一次（最后一次在 {LAST_EVAL} 步）。", "",
          f"| 种子 | 运行 | 步 | 分叉附近 eval（步） | eval @{MID_EVAL} | eval @{LAST_EVAL} | 被裁剪比例 | 梯度范数 中位 / 最大 | "
          "尖峰量最大 | 尖峰量 > 0.1 的记录数 | s/step |", "|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|"]
    for sname, seed in out.items():
        for rname, r in seed["runs"].items():
            e = r["eval_loss"]
            k = (max(e) if rname == "trunk" else min(e)) if e else None
            first = f"{e[k]:.4f}（{k}）" if e else "—"
            L.append(f"| {sname} | {rname} | {r['first_step']}–{r['last_step']} | {first} | "
                     f"{f(e.get(MID_EVAL))} | {f(e.get(LAST_EVAL))} | {r['clipped_frac']:.3f} | "
                     f"{r['grad_norm_plain_median']:.3f} / {r['grad_norm_plain_max']:.3f} | {f(r['resid_max'], 3)} | "
                     f"{r['n_resid_gt_0.1']} | {f(r['sec_per_step_median'], 3)} |")
    n_dup = {f"{s}/{k}": r["n_dup_dropped"] for s, seed in out.items() for k, r in seed["runs"].items()}
    L += ["", dedup_line(n_dup)]
    L += ["", "**扩容即刻的跳变**（`scripts/p0b_growth_jump.py`）：扩容前（主干 step 4,578）与扩容后（grown 检查点）的"
          "评价损失（bf16 autocast，与训练相同），以及 fp32 logits 之差（前 2 个评价批）。B 不扩容，作为零对照。", "",
          "| 种子 | 分支 | FFN 块 | Δ eval 损失 | logits max abs | logits mean abs | ‖Δz‖/‖z‖ |", "|---|---|---|---:|---:|---:|---:|"]
    for sname, seed in out.items():
        gj = seed["growth_jump"]
        if gj is None:
            L.append(f"| {sname} | （未测） | | | | | |")
            continue
        for b, r in gj["branches"].items():
            z = r["logits_fp32"]
            L.append(f"| {sname} | {b} | {r['ffn_blocks']} | {r['d_eval_loss']:.2e} | {z['max_abs']:.2e} | "
                     f"{z['mean_abs']:.2e} | {z['rel_norm']:.2e} |")
    L += ["", "**扩容即刻的副本对 D**（grown 检查点；ε 分裂只扰动下投影，两副本激活相同，center 作零对照）：", "",
          "| 种子 | 分支 | 探针 | 有效对 | D>0.2 比例 | D 中位数 | D 最大 |", "|---|---|---|---:|---:|---:|---:|"]
    for sname, seed in out.items():
        for b, per in seed["grown_D"].items():
            for p, r in per.items():
                if r is None:
                    L.append(f"| {sname} | {b} | {p} | （未测） | | | |")
                else:
                    L.append(f"| {sname} | {b} | {p} | {r['n_effective']:,} / {r['n_pairs']:,} | "
                             f"{r['frac_D_gt_0.2']:.4f} | {r['median_D']:.4f} | {r['max_D']:.4f} |")
    return L + [""]


if __name__ == "__main__":
    main()
