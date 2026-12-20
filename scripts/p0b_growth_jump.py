#!/usr/bin/env python
"""Phase 0b: the jump at the growth step (PLAN v2.4 2b-2c: "记录扩容即刻的损失、logits 与 D_i 跳变").

For every branch of one seed that has <runs>/seed<s>/<branch>/grown_step004578.pt, the grown model is
compared with the trunk checkpoint it was made from (<runs>/seed<s>/trunk/step004578.pt):
  - eval loss on the fixed eval subset (the first --eval-batches batches of the FineWeb-Edu eval stream,
    bf16 autocast on CUDA as in training), trunk and grown;
  - fp32 logits (no autocast, no TF32) on the first --logit-batches eval batches: max |dz|, mean |dz| and
    ||dz|| / ||z|| over all positions and vocabulary entries (z: trunk logits; dz: grown minus trunk).
Function-preserving growth (split with the perturbation on the output side; expand) should give dz at
fp32 round-off. The delta branches perturb the input side and are not function-preserving (PLAN 2c);
for them this records the jump. Copy-pair D at the growth step comes from scripts/p0b_divergence.py on
the same grown checkpoints. Writes <runs>/seed<s>/growth_jump.json and refuses to overwrite it.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.train import ChunkData, evaluate, token_files  # noqa: E402

S = Path("/global/scratch/users/cubhe/emergence")
GROW = 4578


def load_model(path: Path, device: torch.device) -> tuple[Transformer, int]:
    ck = torch.load(path, map_location="cpu", weights_only=False)
    model = Transformer(ModelConfig(**ck["model_cfg"]))
    model.load_state_dict(ck["model"])
    return model.to(device).eval(), int(ck["step"])


@torch.no_grad()
def logit_jump(trunk: Transformer, grown: Transformer, data: ChunkData, n_batches: int, micro: int,
               device: torch.device) -> dict:
    """fp32 logit differences grown - trunk on the first n_batches batches, micro sequences at a time."""
    max_abs, sum_abs, sq_diff, sq_ref, n = 0.0, 0.0, 0.0, 0.0, 0
    for k in range(n_batches):
        for chunk in data.get(k).to(device).split(micro):
            z = trunk(chunk[:, :-1]).double()
            dz = grown(chunk[:, :-1]).double() - z
            max_abs = max(max_abs, float(dz.abs().max()))
            sum_abs += float(dz.abs().sum())
            sq_diff += float((dz * dz).sum())
            sq_ref += float((z * z).sum())
            n += dz.numel()
    return {"max_abs": max_abs, "mean_abs": sum_abs / n, "rel_norm": (sq_diff / sq_ref) ** 0.5, "n_values": n}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=S / "runs/p0b")
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--eval-data", type=Path, default=S / "data/fineweb_edu_neox/eval")
    ap.add_argument("--batch", type=int, default=64, help="sequences per eval batch (training: 64)")
    ap.add_argument("--eval-batches", type=int, default=64, help="training's fixed eval subset: 64")
    ap.add_argument("--logit-batches", type=int, default=2)
    ap.add_argument("--micro-batch", type=int, default=16)
    ap.add_argument("--out", type=Path, default=None, help="default: <runs>/seed<s>/growth_jump.json")
    ap.add_argument("--device", default=None)
    a = ap.parse_args()
    root = a.runs / f"seed{a.seed}"
    out = a.out or root / "growth_jump.json"
    if out.exists():
        raise SystemExit(f"{out} exists; not overwriting")
    dev = torch.device(a.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    trunk_ck = root / "trunk" / f"step{GROW:06d}.pt"
    trunk, step = load_model(trunk_ck, dev)
    if step != GROW:
        raise SystemExit(f"{trunk_ck} is at step {step}, expected {GROW}")
    data = ChunkData(token_files(a.eval_data), trunk.cfg.ctx, a.batch, 0)
    t0 = time.time()
    res = {"trunk": str(trunk_ck), "eval_batches": a.eval_batches, "batch": a.batch, "logit_batches": a.logit_batches,
           "eval_loss_trunk": evaluate(trunk, data, a.eval_batches, dev, a.micro_batch), "branches": {}}
    for d in sorted(p for p in root.iterdir() if (p / f"grown_step{GROW:06d}.pt").exists()):
        grown, gstep = load_model(d / f"grown_step{GROW:06d}.pt", dev)
        if gstep != GROW:
            raise SystemExit(f"{d} grown checkpoint is at step {gstep}")
        r = {"ffn_blocks": grown.cfg.ffn_blocks[0],
             "eval_loss_grown": evaluate(grown, data, a.eval_batches, dev, a.micro_batch),
             "logits_fp32": logit_jump(trunk, grown, data, a.logit_batches, a.micro_batch, dev)}
        r["d_eval_loss"] = r["eval_loss_grown"] - res["eval_loss_trunk"]
        res["branches"][d.name] = r
        print(json.dumps({d.name: r}), flush=True)
        del grown
    res["seconds"] = round(time.time() - t0, 1)
    out.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
