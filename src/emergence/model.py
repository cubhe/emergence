"""Decoder-only transformer for Phase 0b / Phase 1 (PLAN.md sections 3-4).

Pre-LayerNorm blocks with rotary position embeddings, biased linear layers (as in GPT-NeoX), exact GELU
FFN and tied input/output embeddings. The FFN of each layer is stored as a list of neuron blocks
(FFN.up_w[k] (n_k, d), FFN.up_b[k] (n_k,), FFN.down_w[k] (d, n_k)), concatenated in this order to form
the layer's neurons; growth by new neurons (group E) appends a block, so that new neurons have their
own Parameters and optimizer state. Neuron j of a layer is row j of the concatenated up-projection.
"""
from __future__ import annotations

import math
from dataclasses import asdict, dataclass, field

import torch
import torch.nn.functional as F
from torch import nn


@dataclass
class ModelConfig:
    vocab_size: int = 50304          # GPT-NeoX tokenizer (50,277) padded to a multiple of 64
    d_model: int = 512
    n_layers: int = 4
    n_heads: int = 8
    d_ff: int = 2048                 # initial FFN width of every layer
    ctx: int = 1024
    rope_base: float = 10000.0
    init_std: float = 0.02
    # FFN block widths per layer; filled from d_ff when empty, changed by growth
    ffn_blocks: list[list[int]] = field(default_factory=list)

    def __post_init__(self):
        if not self.ffn_blocks:
            self.ffn_blocks = [[self.d_ff] for _ in range(self.n_layers)]

    def to_dict(self) -> dict:
        return asdict(self)


def rope_cache(ctx: int, head_dim: int, base: float, device=None) -> tuple[torch.Tensor, torch.Tensor]:
    inv = 1.0 / base ** (torch.arange(0, head_dim, 2, device=device, dtype=torch.float32) / head_dim)
    ang = torch.outer(torch.arange(ctx, device=device, dtype=torch.float32), inv)   # (ctx, head_dim / 2)
    return ang.cos(), ang.sin()


def apply_rope(x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
    """x: (B, H, T, head_dim); rotates pairs (x[..., :h/2], x[..., h/2:])."""
    t = x.shape[-2]
    c, s = cos[:t].to(x.dtype), sin[:t].to(x.dtype)
    x1, x2 = x.chunk(2, dim=-1)
    return torch.cat([x1 * c - x2 * s, x1 * s + x2 * c], dim=-1)


class Attention(nn.Module):
    def __init__(self, cfg: ModelConfig):
        super().__init__()
        self.n_heads = cfg.n_heads
        self.qkv = nn.Linear(cfg.d_model, 3 * cfg.d_model)
        self.out = nn.Linear(cfg.d_model, cfg.d_model)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
        b, t, d = x.shape
        q, k, v = self.qkv(x).view(b, t, 3, self.n_heads, d // self.n_heads).permute(2, 0, 3, 1, 4)
        q, k = apply_rope(q, cos, sin), apply_rope(k, cos, sin)
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        return self.out(y.transpose(1, 2).reshape(b, t, d))


class FFN(nn.Module):
    def __init__(self, d_model: int, blocks: list[int]):
        super().__init__()
        self.up_w = nn.ParameterList([nn.Parameter(torch.empty(n, d_model)) for n in blocks])
        self.up_b = nn.ParameterList([nn.Parameter(torch.zeros(n)) for n in blocks])
        self.down_w = nn.ParameterList([nn.Parameter(torch.empty(d_model, n)) for n in blocks])
        self.down_b = nn.Parameter(torch.zeros(d_model))
        self.capture: list[torch.Tensor] | None = None    # post-GELU activations are appended when set

    @property
    def width(self) -> int:
        return sum(w.shape[0] for w in self.up_w)

    def weights(self) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        if len(self.up_w) == 1:
            return self.up_w[0], self.up_b[0], self.down_w[0]
        return (torch.cat(list(self.up_w), 0), torch.cat(list(self.up_b), 0), torch.cat(list(self.down_w), 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        w1, b1, w2 = self.weights()
        h = F.gelu(F.linear(x, w1, b1))
        if self.capture is not None:
            self.capture.append(h.detach())
        return F.linear(h, w2, self.down_b)


class Block(nn.Module):
    def __init__(self, cfg: ModelConfig, layer: int):
        super().__init__()
        self.ln1 = nn.LayerNorm(cfg.d_model)
        self.attn = Attention(cfg)
        self.ln2 = nn.LayerNorm(cfg.d_model)
        self.ffn = FFN(cfg.d_model, cfg.ffn_blocks[layer])

    def forward(self, x, cos, sin):
        x = x + self.attn(self.ln1(x), cos, sin)
        return x + self.ffn(self.ln2(x))


class Transformer(nn.Module):
    def __init__(self, cfg: ModelConfig):
        super().__init__()
        self.cfg = cfg
        self.embed = nn.Embedding(cfg.vocab_size, cfg.d_model)
        self.blocks = nn.ModuleList([Block(cfg, i) for i in range(cfg.n_layers)])
        self.ln_f = nn.LayerNorm(cfg.d_model)
        cos, sin = rope_cache(cfg.ctx, cfg.d_model // cfg.n_heads, cfg.rope_base)
        self.register_buffer("rope_cos", cos, persistent=False)
        self.register_buffer("rope_sin", sin, persistent=False)

    def init_weights(self, generator: torch.Generator) -> None:
        """GPT-2 style: N(0, init_std) weights, output projections scaled by 1/sqrt(2 n_layers), zero biases."""
        std, out_std = self.cfg.init_std, self.cfg.init_std / math.sqrt(2 * self.cfg.n_layers)
        with torch.no_grad():
            for name, p in self.named_parameters():
                if p.ndim < 2:              # biases; LayerNorm gains are set to 1 below
                    p.zero_()
                    continue
                s = out_std if (name.endswith("attn.out.weight") or ".down_w." in name) else std
                p.copy_(torch.randn(p.shape, generator=generator) * s)
            for m in self.modules():
                if isinstance(m, nn.LayerNorm):
                    m.weight.fill_(1.0)
                    m.bias.zero_()

    def forward(self, idx: torch.Tensor, targets: torch.Tensor | None = None):
        x = self.embed(idx)
        for blk in self.blocks:
            x = blk(x, self.rope_cos, self.rope_sin)
        logits = F.linear(self.ln_f(x), self.embed.weight)
        if targets is None:
            return logits
        loss = F.cross_entropy(logits.float().reshape(-1, logits.shape[-1]), targets.reshape(-1))
        return logits, loss
