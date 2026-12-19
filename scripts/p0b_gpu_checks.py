#!/usr/bin/env python
"""Phase 0b GPU checks (PLAN v2.4 step 2b): determinism of resume/branching under bf16 autocast on CUDA,
the bf16 size of the split's function-preservation error, and seconds per step of the 0b configuration.

Writes <out>/gpu_checks.json. Uses train.main with the given token files.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence import train as T  # noqa: E402
from emergence.grow import expand, split  # noqa: E402


def same(c1: dict, c2: dict) -> bool:
    if c1["step"] != c2["step"]:
        return False
    if any(not torch.equal(c1["model"][k], c2["model"][k]) for k in c1["model"]):
        return False
    s1, s2 = c1["opt"]["state"], c2["opt"]["state"]
    return all(torch.equal(s1[i][k], s2[i][k]) for i in s1 for k in s1[i])


def ck(d: Path) -> dict:
    return torch.load(d / "ckpt_latest.pt", map_location="cpu", weights_only=False)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--train-data", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--timing-steps", type=int, default=60)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rep = {"gpu": torch.cuda.get_device_name(0)}
    if any(args.out.iterdir()):
        raise SystemExit(f"{args.out} is not empty")
    base = ["--train-data", str(args.train_data), "--device", "cuda", "--total-steps", "15259",
            "--ckpt-every", "100000", "--log-every", "10", "--deterministic"]
    small = base + ["--batch", "8"]          # determinism checks: 0b model, smaller batch

    # 1. B branch from a trunk checkpoint vs uninterrupted trunk; resume right after a split
    o = args.out
    T.main(small + ["--out", str(o / "full"), "--stop-step", "20"])
    T.main(small + ["--out", str(o / "trunk"), "--stop-step", "10", "--save-steps", "10"])
    T.main(small + ["--out", str(o / "B"), "--init-from", str(o / "trunk/step000010.pt"), "--stop-step", "20"])
    rep["B_equals_uninterrupted_bitwise"] = same(ck(o / "full"), ck(o / "B"))
    sp = ["--init-from", str(o / "trunk/step000010.pt"), "--grow", "split", "--split-eps", "0.05"]
    T.main(small + ["--out", str(o / "A1")] + sp + ["--stop-step", "14"])
    T.main(small + ["--out", str(o / "A2")] + sp + ["--stop-step", "10"])
    T.main(small + ["--out", str(o / "A2")] + sp + ["--stop-step", "14"])
    rep["split_resume_bitwise"] = same(ck(o / "A1"), ck(o / "A2"))
    T.main(small + ["--out", str(o / "A3")] + sp + ["--stop-step", "14"])
    rep["split_rerun_bitwise"] = same(ck(o / "A1"), ck(o / "A3"))
    (o / "gpu_checks.json").write_text(json.dumps(rep, indent=1))

    # 2. bf16 function-preservation error of split / expand at the trunk checkpoint
    model, opt, step, oc, _ = T.load(o / "trunk/step000010.pt", torch.device("cuda"))
    data = T.ChunkData(T.token_files(args.train_data), model.cfg.ctx, 8, 123)
    x = data.get(0)[:, :-1].cuda()
    model.eval()

    def logits(m, amp):
        with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16, enabled=amp):
            return m(x).float()

    before = {amp: logits(model, amp) for amp in (False, True)}
    errs = {}
    for kind in ("split_perp_0.05", "split_eps0", "expand"):
        m2, o2, *_ = T.load(o / "trunk/step000010.pt", torch.device("cuda"))
        if kind == "expand":
            expand(m2, o2, oc, list(range(m2.cfg.n_layers)), n_new=m2.blocks[0].ffn.width, seed=1, step=10, warmup_len=1)
        else:
            split(m2, o2, oc, list(range(m2.cfg.n_layers)), eps_rel=0.05 if "perp" in kind else 0.0, noise_seed=1)
        m2.eval()
        for amp in (False, True):
            d = (logits(m2, amp) - before[amp]).abs()
            errs[f"{kind}_{'bf16' if amp else 'fp32'}"] = {
                "max_abs": float(d.max()), "max_rel": float((d / before[amp].abs().clamp_min(1e-3)).max()),
                "mean_abs": float(d.mean())}
    rep["function_preservation"] = errs
    (o / "gpu_checks.json").write_text(json.dumps(rep, indent=1))

    # 3. seconds per step at the 0b configuration (batch 64 x 1024), base width and after split
    for name, extra in (("base", []), ("split", sp)):
        d = o / f"timing_{name}"
        t0 = time.time()
        if name == "base":
            T.main(base + ["--out", str(d), "--batch", "64", "--stop-step", str(args.timing_steps)])
        else:
            T.main(base + ["--out", str(o / "trunk64"), "--batch", "64", "--stop-step", "10", "--save-steps", "10"])
            T.main(base + ["--out", str(d), "--batch", "64", "--init-from", str(o / "trunk64/step000010.pt"),
                           "--grow", "split", "--stop-step", str(10 + args.timing_steps)])
        recs = [json.loads(line) for line in open(d / "log.jsonl")]
        rep[f"sec_per_step_{name}"] = sorted(r["sec_per_step"] for r in recs[2:])[len(recs[2:]) // 2]
        rep[f"loss_last_{name}"] = recs[-1]["loss"]
        rep[f"wall_{name}"] = round(time.time() - t0, 1)
    rep["max_memory_GB"] = torch.cuda.max_memory_allocated() / 1e9
    (o / "gpu_checks.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
