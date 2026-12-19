"""Function-preserving FFN growth for Phase 0b / Phase 1 (PLAN v2.4 step 2b, PLAN section 4).

split()   group A: every neuron of the chosen layers is cloned. Input weights (row w, bias b) are copied,
          optionally perturbed to w +/- delta (delta orthogonal to w, |delta| = delta_rel |w|; not
          function-preserving); output columns v become v/2 + eps and v/2 - eps, with eps orthogonal to v
          ("perp") or eps = eps_rel v/2 ("parallel"), |eps| = eps_rel |v/2|. The random directions depend
          only on noise_seed, so different eps_rel use the same direction. Neuron j and j + n are the
          two copies (n = old width). Optimizer state: up-projection weight and bias first moments x 1/2,
          second moments x 1/4, Adam eps / 2 (exact equivalence with group B at eps = delta = 0);
          down-projection columns copy their moments; 'step' is copied; down bias unchanged.
          reset_moments zeroes the moments and steps of the split tensors instead.
          Down-projection learning rate eta/m and weight decay m*lambda (m = 2).
expand()  group E: n_new neurons per layer in a new block with its own Parameters: input weights
          ~ N(0, init_std^2) (default d^-1/2), zero bias, zero output weights. Their optimizer state starts
          empty (step 0) and their learning rate ramps linearly from 0 over warmup_len steps.
          New down-projection columns use eta/m, m*lambda; old columns too (mup_old=True, group E) or
          keep eta, lambda (mup_old=False, group E').
Both return a new AdamW optimizer holding the same settings and state for untouched parameters.
"""
from __future__ import annotations

import math

import torch
from torch import nn

from .model import Transformer
from .optim import OptimConfig, build_optimizer, group_settings


def _state_by_name(model: nn.Module, opt: torch.optim.Optimizer) -> dict[str, dict]:
    names = {id(p): n for n, p in model.named_parameters()}
    return {names[id(p)]: s for p, s in opt.state.items()}


def _orthogonal_noise(v: torch.Tensor, gen: torch.Generator, dim: int) -> torch.Tensor:
    """Unit vectors orthogonal to each slice of v along dim (columns for dim=0, rows for dim=1)."""
    r = torch.randn(v.shape, generator=gen, dtype=torch.float64)
    v64 = v.detach().double().cpu()
    vn = v64 / v64.norm(dim=dim, keepdim=True).clamp_min(1e-30)
    r = r - (r * vn).sum(dim, keepdim=True) * vn
    return r / r.norm(dim=dim, keepdim=True).clamp_min(1e-30)


def _rebuild(model: Transformer, settings: dict[str, dict], states: dict[str, dict],
             oc: OptimConfig) -> torch.optim.AdamW:
    opt = build_optimizer(model, oc, settings)
    for name, p in model.named_parameters():
        if name in states and states[name]:
            opt.state[p] = states[name]
    return opt


@torch.no_grad()
def split(model: Transformer, opt: torch.optim.Optimizer, oc: OptimConfig, layers: list[int], eps_rel: float,
          noise_seed: int, mode: str = "perp", delta_rel: float = 0.0, reset_moments: bool = False,
          m: float = 2.0) -> torch.optim.AdamW:
    settings, states = group_settings(opt), _state_by_name(model, opt)
    gen_eps = torch.Generator().manual_seed(noise_seed)
    gen_delta = torch.Generator().manual_seed(noise_seed + 1_000_003)
    for layer in layers:
        ffn = model.blocks[layer].ffn
        if len(ffn.up_w) != 1:
            raise ValueError("split expects a single FFN block per layer")
        pre = f"blocks.{layer}.ffn."
        w, b, v = ffn.up_w[0], ffn.up_b[0], ffn.down_w[0]          # (n, d), (n,), (d, n)
        dev, dt = w.device, w.dtype
        eps_dir = _orthogonal_noise(v, gen_eps, dim=0)              # per column, orthogonal to v
        delta_dir = _orthogonal_noise(w, gen_delta, dim=1)          # per row, orthogonal to w
        half = v.detach().double().cpu() / 2
        if mode == "perp":
            eps = eps_dir * (eps_rel * half.norm(dim=0, keepdim=True))
        elif mode == "parallel":
            eps = eps_rel * half
        else:
            raise ValueError(mode)
        delta = delta_dir * (delta_rel * w.detach().double().cpu().norm(dim=1, keepdim=True))
        w64 = w.detach().double().cpu()
        new_w = torch.cat([w64 + delta, w64 - delta], 0).to(dev, dt)
        new_b = torch.cat([b.detach(), b.detach()], 0)
        new_v = torch.cat([half + eps, half - eps], 1).to(dev, dt)
        ffn.up_w[0], ffn.up_b[0], ffn.down_w[0] = nn.Parameter(new_w), nn.Parameter(new_b), nn.Parameter(new_v)
        model.cfg.ffn_blocks[layer] = [new_w.shape[0]]

        for key, cat_dim, m1, m2 in ((pre + "up_w.0", 0, 0.5, 0.25), (pre + "up_b.0", 0, 0.5, 0.25),
                                     (pre + "down_w.0", 1, 1.0, 1.0)):
            st = states.get(key)
            if st:
                if reset_moments:
                    st = {"step": torch.zeros_like(st["step"]),
                          "exp_avg": torch.cat([torch.zeros_like(st["exp_avg"])] * 2, cat_dim),
                          "exp_avg_sq": torch.cat([torch.zeros_like(st["exp_avg_sq"])] * 2, cat_dim)}
                else:
                    st = {"step": st["step"].clone(),
                          "exp_avg": torch.cat([st["exp_avg"] * m1] * 2, cat_dim),
                          "exp_avg_sq": torch.cat([st["exp_avg_sq"] * m2] * 2, cat_dim)}
                states[key] = st
        base_eps = settings[pre + "up_w.0"]["eps"]
        settings[pre + "up_w.0"] |= {"eps": base_eps / 2, "clip_weight": m}
        settings[pre + "up_b.0"] |= {"eps": settings[pre + "up_b.0"]["eps"] / 2, "clip_weight": m}
        settings[pre + "down_w.0"] |= {"lr_mult": 1.0 / m, "weight_decay": m * oc.weight_decay, "clip_weight": 1.0 / m}
    return _rebuild(model, settings, states, oc)


@torch.no_grad()
def expand(model: Transformer, opt: torch.optim.Optimizer, oc: OptimConfig, layers: list[int], n_new: int,
           seed: int, step: int, warmup_len: int, mup_old: bool = True, m: float = 2.0,
           init_std: float | None = None) -> torch.optim.AdamW:
    settings, states = group_settings(opt), _state_by_name(model, opt)
    d = model.cfg.d_model
    std = 1.0 / math.sqrt(d) if init_std is None else init_std
    gen = torch.Generator().manual_seed(seed)
    for layer in layers:
        ffn = model.blocks[layer].ffn
        dev, dt = ffn.up_w[0].device, ffn.up_w[0].dtype
        k = len(ffn.up_w)
        ffn.up_w.append(nn.Parameter((torch.randn(n_new, d, generator=gen) * std).to(dev, dt)))
        ffn.up_b.append(nn.Parameter(torch.zeros(n_new, device=dev, dtype=dt)))
        ffn.down_w.append(nn.Parameter(torch.zeros(d, n_new, device=dev, dtype=dt)))
        model.cfg.ffn_blocks[layer] = model.cfg.ffn_blocks[layer] + [n_new]
        pre = f"blocks.{layer}.ffn."
        ramp = {"warmup_start": step, "warmup_len": warmup_len}
        settings[pre + f"up_w.{k}"] = {"name": pre + f"up_w.{k}", "lr_mult": 1.0, "weight_decay": oc.weight_decay,
                                        "eps": oc.eps, "clip_weight": m} | ramp
        settings[pre + f"up_b.{k}"] = {"name": pre + f"up_b.{k}", "lr_mult": 1.0, "weight_decay": 0.0,
                                        "eps": oc.eps, "clip_weight": m} | ramp
        settings[pre + f"down_w.{k}"] = {"name": pre + f"down_w.{k}", "lr_mult": 1.0 / m,
                                          "weight_decay": m * oc.weight_decay, "eps": oc.eps,
                                          "clip_weight": 1.0 / m} | ramp
        for j in range(k):
            settings[pre + f"up_w.{j}"]["clip_weight"] = m
            settings[pre + f"up_b.{j}"]["clip_weight"] = m
            settings[pre + f"down_w.{j}"]["clip_weight"] = 1.0 / m
            if mup_old:
                settings[pre + f"down_w.{j}"] |= {"lr_mult": 1.0 / m, "weight_decay": m * oc.weight_decay}
    return _rebuild(model, settings, states, oc)
