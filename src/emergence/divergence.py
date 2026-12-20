"""Divergence of copy pairs after a split (PLAN section 5): D_i = 1 - Corr(a_i1, a_i2) on a fixed probe.

CopyPairMoments keeps, per pair, the token count and five sums of shifted activations
(sum a, sum b, sum a^2, sum b^2, sum a b), shift = the first batch's mean; partial sums are float32 per
batch and the totals float64. It also counts positive activations (activation frequency of each copy).
"""
from __future__ import annotations

import torch


class CopyPairMoments:
    def __init__(self, n_pairs: int, device):
        z = lambda: torch.zeros(n_pairs, dtype=torch.float64, device=device)
        self.n = 0
        self.sa, self.sb, self.saa, self.sbb, self.sab = z(), z(), z(), z(), z()
        self.pos_a, self.pos_b = z(), z()
        self.shift_a: torch.Tensor | None = None
        self.shift_b: torch.Tensor | None = None

    def update(self, a: torch.Tensor, b: torch.Tensor) -> None:
        """a, b: (N_tok, n_pairs) activations of copy 1 and copy 2 of each pair."""
        a, b = a.float(), b.float()
        if self.shift_a is None:
            self.shift_a, self.shift_b = a.mean(0), b.mean(0)
        self.n += a.shape[0]
        self.pos_a += (a > 0).sum(0).double()
        self.pos_b += (b > 0).sum(0).double()
        da, db = a - self.shift_a, b - self.shift_b
        self.sa += da.sum(0).double()
        self.sb += db.sum(0).double()
        self.saa += da.square().sum(0).double()
        self.sbb += db.square().sum(0).double()
        self.sab += (da * db).sum(0).double()

    def finalize(self) -> dict[str, torch.Tensor]:
        n = self.n
        ma, mb = self.sa / n, self.sb / n
        va = (self.saa / n - ma.square()).clamp_min(0)
        vb = (self.sbb / n - mb.square()).clamp_min(0)
        cov = self.sab / n - ma * mb
        corr = (cov / (va * vb).sqrt().clamp_min(1e-30)).clamp(-1.0, 1.0)   # float64 round-off can overshoot
        corr = torch.where((va > 0) & (vb > 0), corr, torch.full_like(corr, float("nan")))   # constant copy: undefined
        return {"n": torch.tensor(n), "mean_a": ma + self.shift_a.double(), "mean_b": mb + self.shift_b.double(),
                "var_a": va, "var_b": vb, "corr": corr, "D": 1 - corr,
                "freq_a": self.pos_a / n, "freq_b": self.pos_b / n}
