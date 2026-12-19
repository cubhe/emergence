"""Streaming statistics over MLP neurons of GPT-NeoX (Pythia) language models.

Conventions
-----------
* A neuron is one channel of the post-GELU MLP activation, i.e. the input to
  ``gpt_neox.layers[l].mlp.dense_4h_to_h``. Its global index is ``l * d_ff + j``.
* Statistics run over every non-padding token of a fixed probe set; arrays of
  activations have shape (N_tok, n_neurons).
* Correlation is the Pearson correlation over tokens. For two models that share a
  tokenizer this equals the canonical-span correlation of Dravid et al. (2026,
  arXiv:2606.03990), whose byte spans reduce to single tokens. Accumulation here is
  fp32 per batch and fp64 across batches; the reference code accumulates in bf16.
"""
from __future__ import annotations

from dataclasses import dataclass

import torch


class MLPActivationCapture:
    """Record post-GELU MLP activations of every layer during one forward pass.

    Use as a context manager around a call to ``model.gpt_neox(...)``. After the
    call, ``acts[l]`` holds a tensor of shape (B, T, d_ff) in the model dtype.
    """

    def __init__(self, layers: torch.nn.ModuleList):
        self.layers = list(layers)
        self.acts: list[torch.Tensor | None] = [None] * len(self.layers)
        self._handles: list = []

    def __enter__(self) -> "MLPActivationCapture":
        for idx, layer in enumerate(self.layers):
            def hook(_module, inputs, idx=idx):
                self.acts[idx] = inputs[0].detach()
            self._handles.append(layer.mlp.dense_4h_to_h.register_forward_pre_hook(hook))
        return self

    def __exit__(self, *exc) -> None:
        for handle in self._handles:
            handle.remove()
        self._handles.clear()

    def gather(self, token_mask: torch.Tensor, layer_ids: list[int] | None = None) -> torch.Tensor:
        """Activations at positions where token_mask (B, T) is True.

        Returns float32 of shape (N_tok, len(layer_ids) * d_ff), layers concatenated in order.
        """
        ids = range(len(self.layers)) if layer_ids is None else layer_ids
        return torch.cat([self.acts[l][token_mask].float() for l in ids], dim=1)


class NeuronMoments:
    """Per-neuron token count, mean, variance and fraction of positive activations.

    Sums are taken of x - shift, with shift the first batch's per-neuron mean, so that
    E[x^2] - E[x]^2 does not cancel catastrophically for neurons whose mean is large
    relative to their spread (a constant neuron gives variance ~0, not ~eps * mean^2).
    Batch partial sums are float32; running totals are float64.
    """

    def __init__(self, n_neurons: int, device: torch.device | str):
        self.n = 0
        self.shift: torch.Tensor | None = None
        self.s1 = torch.zeros(n_neurons, dtype=torch.float64, device=device)
        self.s2 = torch.zeros_like(self.s1)
        self.n_pos = torch.zeros_like(self.s1)

    def update(self, x: torch.Tensor) -> None:
        """x: (N_tok, n_neurons) float32."""
        if self.shift is None:
            self.shift = x.mean(0)
        self.n += x.shape[0]
        self.n_pos += (x > 0).sum(0).double()
        d = x - self.shift
        self.s1 += d.sum(0).double()
        self.s2 += d.square().sum(0).double()

    def finalize(self, dead_std: float = 1e-6) -> dict[str, torch.Tensor]:
        """Return mean, std, inv_std (0 for dead neurons), dead mask and positive fraction."""
        d_mean = self.s1 / self.n
        mean = self.shift.double() + d_mean
        var = (self.s2 / self.n - d_mean.square()).clamp_min(0.0)
        std = var.sqrt()
        dead = std < dead_std
        inv_std = torch.where(dead, torch.zeros_like(std), 1.0 / std.clamp_min(dead_std))
        return {"mean": mean, "std": std, "inv_std": inv_std, "dead": dead,
                "frac_pos": self.n_pos / self.n}


class PairedMoments:
    """Same-index correlation between several aligned activation sets (e.g. checkpoints of one run).

    update(xs) takes a list of C arrays, each (N_tok, n_neurons) float32, holding the same
    neurons on the same tokens. finalize() returns, for every pair (c, c') with c < c', the
    per-neuron Pearson correlation between xs[c][:, i] and xs[c'][:, i]: shape (P, n_neurons).
    Shifted sums are used, as in NeuronMoments. update() modifies xs in place.
    """

    def __init__(self, n_sets: int, n_neurons: int, device: torch.device | str):
        self.moments = [NeuronMoments(n_neurons, device) for _ in range(n_sets)]
        self.pairs = [(c, c2) for c in range(n_sets) for c2 in range(c + 1, n_sets)]
        self.cross = torch.zeros(len(self.pairs), n_neurons, dtype=torch.float64, device=device)

    def update(self, xs: list[torch.Tensor]) -> None:
        for mom, x in zip(self.moments, xs):
            mom.update(x)
        ds = [x.sub_(mom.shift) for x, mom in zip(xs, self.moments)]
        for k, (c, c2) in enumerate(self.pairs):
            self.cross[k] += (ds[c] * ds[c2]).sum(0).double()

    def finalize(self) -> tuple[list[dict[str, torch.Tensor]], torch.Tensor]:
        n = self.moments[0].n
        stats = [m.finalize() for m in self.moments]
        d_means = [m.s1 / n for m in self.moments]
        corr = torch.empty(len(self.pairs), self.cross.shape[1], dtype=torch.float32)
        for k, (c, c2) in enumerate(self.pairs):
            cov = self.cross[k] / n - d_means[c] * d_means[c2]
            corr[k] = (cov * stats[c]["inv_std"] * stats[c2]["inv_std"]).float().cpu()
        return stats, corr


@dataclass
class TopTwo:
    """Best and second-best correlation partner for each neuron on one side."""
    best_val: torch.Tensor     # (N,) float32, -inf if no candidate
    best_idx: torch.Tensor     # (N,) int64 global index on the other side, -1 if none
    second_val: torch.Tensor   # (N,) float32


def row_top_two(corr: torch.Tensor) -> TopTwo:
    """Top-2 over columns for each row of corr (rows, cols)."""
    vals, idx = torch.topk(corr, k=2, dim=1)
    # a dead row (all -inf) has no partner; topk would otherwise report column 0
    best_idx = torch.where(torch.isfinite(vals[:, 0]), idx[:, 0], torch.full_like(idx[:, 0], -1))
    return TopTwo(vals[:, 0].contiguous(), best_idx.contiguous(), vals[:, 1].contiguous())


class ColumnTopTwo:
    """Running top-2 over rows for each column, fed one row block at a time."""

    def __init__(self, n_cols: int, device: torch.device | str):
        self.vals = torch.full((2, n_cols), float("-inf"), device=device)
        self.idx = torch.full((2, n_cols), -1, dtype=torch.int64, device=device)

    def update(self, corr_block: torch.Tensor, row_offset: int) -> None:
        """corr_block: (rows_in_block, n_cols); row_offset: global index of its first row."""
        k = min(2, corr_block.shape[0])
        vals, idx = torch.topk(corr_block, k=k, dim=0)
        all_vals = torch.cat([self.vals, vals], dim=0)
        all_idx = torch.cat([self.idx, idx + row_offset], dim=0)
        top_vals, pos = torch.topk(all_vals, k=2, dim=0)
        self.vals = top_vals
        self.idx = torch.gather(all_idx, 0, pos)

    def result(self) -> TopTwo:
        best_idx = torch.where(torch.isfinite(self.vals[0]), self.idx[0], torch.full_like(self.idx[0], -1))
        return TopTwo(self.vals[0].clone(), best_idx, self.vals[1].clone())


def mutual_best(rows: TopTwo, cols: TopTwo, min_corr: float = 0.0) -> torch.Tensor:
    """Mutual nearest neighbours (global top-1 both ways).

    Returns int64 (n_pairs, 2) array of (row_index, col_index). A pair needs corr >= min_corr,
    matching the reference default min_correlation = 0.0.
    """
    row_ids = torch.arange(rows.best_idx.shape[0], device=rows.best_idx.device)
    has = (rows.best_idx >= 0) & (rows.best_val >= min_corr)
    partner = rows.best_idx.clamp_min(0)
    back = cols.best_idx[partner]
    mutual = has & (back == row_ids)
    return torch.stack([row_ids[mutual], rows.best_idx[mutual]], dim=1)


def standardize(x: torch.Tensor, stats: dict[str, torch.Tensor], cols: slice | None = None) -> torch.Tensor:
    """In-place z-score of x (N_tok, n) with float64 stats cast to float32; dead columns become 0."""
    sl = slice(None) if cols is None else cols
    x.sub_(stats["mean"][sl].float()).mul_(stats["inv_std"][sl].float())
    return x
