"""AdamW parameter groups with width scaling, per-group warm-up and width-weighted gradient clipping.

One parameter group per parameter, keyed by its name, so that growth (src/emergence/grow.py) can
change the settings of single tensors. Custom keys stored in each group (and so in checkpoints):
  name         parameter name
  lr_mult      multiplier of the peak learning rate (1/m for FFN down-projections of an m-times-wide layer)
  clip_weight  weight of this group's squared gradient norm in the clipping norm: m for the up-projection
               weights and biases of blocks made by splitting (group A), 1/m for their down-projections,
               1 for every other tensor (including group E/E' and models trained wide from scratch)
  warmup_start, warmup_len   per-group linear ramp of the learning rate from warmup_start (new neurons)
Width rule (PLAN v2.4, 2b): an FFN m times the base width uses learning rate eta/m and weight decay
m*lambda on its down-projection, so the effective decay eta*lambda is unchanged; up-projections are not
scaled. The clipping norm sum_g clip_weight_g |grad_g|^2 equals the plain norm of the base-width model
for a function-preserving split (each copy's up-gradient is halved, each down-gradient is duplicated);
unsplit tensors keep their gradient scale and so weight 1.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass

import torch


@dataclass
class OptimConfig:
    lr: float = 1e-3
    weight_decay: float = 0.1
    beta1: float = 0.9
    beta2: float = 0.95
    eps: float = 1e-8
    clip: float = 1.0
    warmup_steps: int = 300
    decay_frac: float = 0.2      # warmup-stable-decay: linear decay over the last decay_frac of total steps, 0 at the last step
    total_steps: int = 15259

    def to_dict(self) -> dict:
        return asdict(self)


def role(name: str) -> str:
    if ".ffn.up_w." in name:
        return "ffn_up_w"
    if ".ffn.up_b." in name:
        return "ffn_up_b"
    if ".ffn.down_w." in name:
        return "ffn_down_w"
    if name.endswith("embed.weight") or name.endswith("attn.qkv.weight") or name.endswith("attn.out.weight"):
        return "matrix"
    return "vector"      # biases and LayerNorm parameters: no weight decay


def default_group(name: str, oc: OptimConfig, m: float = 1.0) -> dict:
    r = role(name)
    g = {"name": name, "lr_mult": 1.0, "weight_decay": oc.weight_decay, "eps": oc.eps, "clip_weight": 1.0,
         "warmup_start": 0, "warmup_len": 0}
    if r == "vector" or r == "ffn_up_b":
        g["weight_decay"] = 0.0
    if r == "ffn_down_w":
        g |= {"lr_mult": 1.0 / m, "weight_decay": m * oc.weight_decay}
    return g


def build_optimizer(model: torch.nn.Module, oc: OptimConfig, settings: dict[str, dict] | None = None,
                    width_mult: float = 1.0) -> torch.optim.AdamW:
    """settings[name] overrides the default group of that parameter (all keys of default_group)."""
    groups = []
    for name, p in model.named_parameters():
        g = (settings or {}).get(name) or default_group(name, oc, width_mult)
        groups.append({"params": [p], "lr": oc.lr * g["lr_mult"], "betas": (oc.beta1, oc.beta2)} | g)
    return torch.optim.AdamW(groups, lr=oc.lr, betas=(oc.beta1, oc.beta2), eps=oc.eps, weight_decay=oc.weight_decay)


def group_settings(opt: torch.optim.Optimizer) -> dict[str, dict]:
    keys = ("name", "lr_mult", "weight_decay", "eps", "clip_weight", "warmup_start", "warmup_len")
    return {g["name"]: {k: g[k] for k in keys} for g in opt.param_groups}


def schedule(step: int, oc: OptimConfig) -> float:
    """Warmup-stable-decay multiplier for the update made at step (0-based)."""
    if step < oc.warmup_steps:
        return (step + 1) / oc.warmup_steps
    decay_start = oc.total_steps - round(oc.decay_frac * oc.total_steps)
    if step >= decay_start:
        return max(0.0, (oc.total_steps - 1 - step) / max(1, oc.total_steps - 1 - decay_start))
    return 1.0


def set_lr(opt: torch.optim.Optimizer, step: int, oc: OptimConfig) -> float:
    s = schedule(step, oc)
    for g in opt.param_groups:
        ramp = 1.0
        if g["warmup_len"] > 0:
            ramp = min(1.0, max(0.0, (step - g["warmup_start"] + 1) / g["warmup_len"]))
        g["lr"] = oc.lr * g["lr_mult"] * s * ramp
    return oc.lr * s


def clip_grad_weighted(opt: torch.optim.Optimizer, max_norm: float) -> tuple[float, float]:
    """Scale all gradients by min(1, max_norm / (norm + 1e-6)), norm^2 = sum_g clip_weight_g |grad_g|^2.

    Returns (weighted norm, plain norm), both before clipping.
    """
    sq = plain = None
    for g in opt.param_groups:
        for p in g["params"]:
            if p.grad is not None:
                t = p.grad.float().square().sum()
                sq = g["clip_weight"] * t if sq is None else sq + g["clip_weight"] * t
                plain = t if plain is None else plain + t
    if sq is None:
        return 0.0, 0.0
    norm = sq.sqrt()
    coef = torch.clamp(max_norm / (norm + 1e-6), max=1.0)
    for g in opt.param_groups:
        for p in g["params"]:
            if p.grad is not None:
                p.grad.mul_(coef.to(p.grad.dtype))
    return float(norm), float(plain.sqrt())
