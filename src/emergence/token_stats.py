"""Token-identity statistics for Phase 0a (PLAN v2.4, items 1a(3) and 1c).

TokenConditionalSums accumulates, for a fixed set of neurons and for each of two document halves,
the per-token-ID sums of activations (shifted by the first batch's mean) and token counts.

token_share() turns two such accumulators (side a and side b) into the cross-fitted token share
tau of each neuron pair: the part of cov(a, b) carried by token-ID conditional means,
    cov_tok = 1/2 sum_v w_v [d^0_a(v) d^1_b(v) + d^1_a(v) d^0_b(v)],
with d^h_x(v) = m^h_x(v) - mu^h_x the conditional mean of neuron x on half h minus its half mean,
m^h_x(v) = (sum_x,h(v) + k mu^h_x) / (n_h(v) + k), and w_v the pooled token frequency. A token ID
absent from a half contributes zero. Using means from different halves for a and b removes the
positive bias that the same tokens' noise would add, so tau uses k = 0: shrinkage (k > 0) would
attenuate each token's term by about (n/(n+k))^2 and bias tau low. k > 0 is for prediction (R^2_tok).
tau = cov_tok / cov(a, b), cov over all tokens; tau can exceed 1 or be negative.
"""
from __future__ import annotations

import torch


class TokenConditionalSums:
    """Per-half, per-token-ID activation sums of n_neurons neurons; ids in [0, vocab)."""

    def __init__(self, vocab: int, n_neurons: int, device: torch.device | str):
        self.sums = torch.zeros(2, vocab, n_neurons, dtype=torch.float32, device=device)
        self.counts = torch.zeros(2, vocab, dtype=torch.float64, device=device)
        self.sq = torch.zeros(2, n_neurons, dtype=torch.float64, device=device)   # sum of (x - shift)^2
        self.shift: torch.Tensor | None = None
        self._half_means: torch.Tensor | None = None

    def update(self, token_ids: torch.Tensor, half: torch.Tensor, x: torch.Tensor) -> None:
        """token_ids, half: (N_tok,) int64; x: (N_tok, n_neurons) float32 activations."""
        if self.shift is None:
            self.shift = x.mean(0)
        self._half_means = None
        d = x - self.shift
        for h in (0, 1):
            rows = half == h
            if rows.any():
                ids = token_ids[rows]
                self.sums[h].index_add_(0, ids, d[rows])
                self.counts[h].index_add_(0, ids, torch.ones_like(ids, dtype=torch.float64))
                self.sq[h] += d[rows].square().sum(0).double()

    def half_means(self) -> torch.Tensor:
        """(2, n_neurons) float64 mean activation on each half (cached; computed in column chunks)."""
        if self._half_means is None:
            n = self.counts.sum(1, keepdim=True)  # (2, 1)
            tot = torch.empty(2, self.sums.shape[2], dtype=torch.float64, device=self.sums.device)
            for start in range(0, self.sums.shape[2], 1024):
                tot[:, start:start + 1024] = self.sums[:, :, start:start + 1024].double().sum(1)
            self._half_means = tot / n + self.shift.double()
        return self._half_means

    def centred_conditional_means(self, k: float, cols: torch.Tensor) -> torch.Tensor:
        """(2, vocab, len(cols)) float64 d^h(v) for the neuron columns cols."""
        mu = self.half_means()[:, cols]                                   # (2, C)
        s = self.sums[:, :, cols].double() + self.shift.double()[cols] * self.counts[:, :, None]
        denom = self.counts[:, :, None] + k
        m = (s + k * mu[:, None, :]) / denom.clamp_min(1e-12)
        return torch.where(denom > 0, m - mu[:, None, :], torch.zeros_like(m))

    def crossfit_r2(self, k: float = 20.0, chunk: int = 2048) -> torch.Tensor:
        """(n_neurons,) out-of-half R^2 of predicting x by its shrunk token-ID mean from the other half.

        For each direction h -> h' (means fitted on half h, evaluated on half h'):
        MSE = [sum y'^2 - 2 sum_v S_h'(v) m'_h(v) + sum_v n_h'(v) m'_h(v)^2] / n_h', with y' = y - shift and
        m'_h(v) = (S_h(v) + k mu'_h) / (n_h(v) + k); R^2 = 1 - MSE / Var_h'(y). The two directions are averaged.
        """
        n_h = self.counts.sum(1)                                            # (2,)
        out = torch.empty(self.sums.shape[2], dtype=torch.float64, device=self.sums.device)
        for start in range(0, self.sums.shape[2], chunk):
            sl = slice(start, start + chunk)
            s = self.sums[:, :, sl].double()                                # (2, V, C)
            mu = s.sum(1) / n_h[:, None]                                    # (2, C) shifted half means
            m = (s + k * mu[:, None, :]) / (self.counts[:, :, None] + k)
            r2 = []
            for h, h2 in ((0, 1), (1, 0)):
                mse = (self.sq[h2, sl] - 2 * (s[h2] * m[h]).sum(0)
                       + (self.counts[h2][:, None] * m[h].square()).sum(0)) / n_h[h2]
                var = self.sq[h2, sl] / n_h[h2] - mu[h2].square()
                r2.append(1 - mse / var.clamp_min(1e-30))
            out[sl] = 0.5 * (r2[0] + r2[1])
        return out


def token_share(acc_a: TokenConditionalSums, acc_b: TokenConditionalSums, cols_a: torch.Tensor,
                cols_b: torch.Tensor, cov_ab: torch.Tensor, k: float = 0.0, chunk: int = 2048) -> torch.Tensor:
    """tau for pairs (cols_a[j], cols_b[j]) given their covariance over all tokens, cov_ab (P,)."""
    w = (acc_a.counts.sum(0) / acc_a.counts.sum())                         # (vocab,)
    out = torch.empty(len(cols_a), dtype=torch.float64, device=cov_ab.device)
    for start in range(0, len(cols_a), chunk):
        sl = slice(start, start + chunk)
        da = acc_a.centred_conditional_means(k, cols_a[sl])               # (2, V, C)
        db = acc_b.centred_conditional_means(k, cols_b[sl])
        cov_tok = 0.5 * (w[:, None] * (da[0] * db[1] + da[1] * db[0])).sum(0)
        out[sl] = cov_tok / cov_ab[sl].double()
    return out
