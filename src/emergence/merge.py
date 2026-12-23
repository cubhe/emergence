"""Merging two FFN neurons of one layer into a single GELU neuron (PLAN 2k).

A pair (p, q) of neurons of one FFN layer contributes f(x) = v_p a_p(x) + v_q a_q(x) to the layer output, with
a_k(x) = GELU(x~ . u_k), x~ = [LN2(x), 1] (d + 1) and v_k the down-projection column (d). The merged unit is one
GELU neuron u* with output weight v* plus a constant c added to the down-projection bias:
    g(x) = v* GELU(x~ . u*) + c.
For fixed u*, the least-squares v* and c over a token set are closed form,
    v* = Cov(f, a*) / Var(a*),  c = E f - v* E a*,
and the remaining squared error is
    resid(u*) = tr Cov(f) - |Cov(f, a*)|^2 / Var(a*).
Because f lies in span(v_p, v_q), Cov(f, a*) = v_p Cov(a_p, a*) + v_q Cov(a_q, a*), so only the per-token scalars
a_p, a_q, a* and the 2 x 2 Gram matrix of (v_p, v_q) are needed. The relative residual rho = resid / tr Cov(f) is
the screening statistic. Scale: rho = 0 when the pair is exactly one neuron. Keeping one neuron of the pair (u* = u_p)
is always a candidate, so for two neurons with uncorrelated activations rho <= s_w^2 / (s_p^2 + s_q^2) <= 0.5
(s = |v| std(a), s_w the weaker): 0.5 for two equally strong independent neurons, about 0.06 when the weaker one
has a quarter of the stronger one's s. Values near 1 need outputs that cancel. rho_svd = lambda_2 / tr of Cov(f)
(the rank of f is at most 2) is the floor of any rank-one approximation of f; rho - rho_svd is the part due to one
GELU unit.

Numerics (Carbon R2k item 2): moments are reduced in float64 from centred float32 activations (T is ~3.5e5); a
merged unit whose variance is below VAR_FLOOR times the pair's mean variance counts as constant (rho = 1, v* = 0,
c = E f), and a pair with tr Cov(f) <= 0 gets rho = 0.

u* is fitted by full-batch Adam on rho, started from the best of u_p, u_q and (u_p + u_q) / 2, keeping the best
iterate (so rho never exceeds the start). For a pair of identical copies (u_p = u_q) the start (u_p + u_q) / 2 is
exact and rho = 0. The fit is a local optimum of this procedure, so the merge cost it gives is an upper bound of
the best single-neuron merge.
"""
from __future__ import annotations

from dataclasses import dataclass

import torch
import torch.nn.functional as F

ITERS, LR, CHUNK = 400, 2e-3, 256
VAR_FLOOR = 1e-6
INIT_NAMES = ("p", "q", "mean")


@dataclass
class PairBatch:
    """P pairs of one layer: input weights with bias (P, d + 1) and output weights (P, d)."""
    up: torch.Tensor
    uq: torch.Tensor
    vp: torch.Tensor
    vq: torch.Tensor

    def __post_init__(self):
        p = self.up.shape[0]
        if not (self.up.shape == self.uq.shape and self.vp.shape == self.vq.shape and self.vp.shape[0] == p
                and self.up.shape[1] == self.vp.shape[1] + 1):
            raise ValueError("inconsistent pair shapes")

    def chunk(self, sl: slice) -> "PairBatch":
        return PairBatch(self.up[sl], self.uq[sl], self.vp[sl], self.vq[sl])


def with_bias(xn: torch.Tensor) -> torch.Tensor:
    """[x, 1] along the last dimension."""
    return torch.cat([xn, torch.ones_like(xn[..., :1])], dim=-1)


class PairTargets:
    """Fixed per-token quantities of a chunk of pairs on a token set X (T, d + 1)."""

    def __init__(self, x: torch.Tensor, pairs: PairBatch):
        self.x, self.pairs = x, pairs
        ap, aq = F.gelu(x @ pairs.up.T), F.gelu(x @ pairs.uq.T)            # (T, P)
        self.freq_p, self.freq_q = (ap > 0).double().mean(0), (aq > 0).double().mean(0)
        self.mean_p, self.mean_q = _mean(ap), _mean(aq)                     # float64
        self.cp, self.cq = ap - self.mean_p.to(ap.dtype), aq - self.mean_q.to(aq.dtype)    # centred
        self.var_p, self.var_q = _mean(self.cp.square()), _mean(self.cq.square())
        self.cov_pq = _mean(self.cp * self.cq)
        vp, vq = pairs.vp.double(), pairs.vq.double()
        self.g_pp, self.g_qq, self.g_pq = (vp * vp).sum(1), (vq * vq).sum(1), (vp * vq).sum(1)
        self.tr_cov = self.g_pp * self.var_p + 2 * self.g_pq * self.cov_pq + self.g_qq * self.var_q
        self.var_floor = VAR_FLOOR * 0.5 * (self.var_p + self.var_q)

    def describe(self) -> dict:
        """Per-pair descriptors on this token set (float64): activation correlation, activation rates, the
        weaker share min(s_p, s_q) / (s_p + s_q), cos(v_p, v_q), tr Cov(f) and rho_svd."""
        s_p, s_q = (self.g_pp * self.var_p).sqrt(), (self.g_qq * self.var_q).sqrt()
        corr = self.cov_pq / (self.var_p * self.var_q).sqrt()
        # Cov(f) = V C V^T with V = [v_p v_q]: nonzero eigenvalues are those of G C (2 x 2)
        det = (self.g_pp * self.g_qq - self.g_pq ** 2) * (self.var_p * self.var_q - self.cov_pq ** 2)
        disc = (self.tr_cov ** 2 - 4 * det).clamp_min(0).sqrt()
        lam2 = (0.5 * (self.tr_cov - disc)).clamp_min(0)
        return dict(corr=corr, freq_p=self.freq_p, freq_q=self.freq_q, secondary=torch.minimum(s_p, s_q) / (s_p + s_q),
                    cos_v=self.g_pq / (self.g_pp * self.g_qq).sqrt(), tr_cov=self.tr_cov,
                    rho_svd=torch.where(self.tr_cov > 0, lam2 / self.tr_cov, torch.zeros_like(lam2)))

    def stats(self, u: torch.Tensor):
        """Cov(a_p, a*), Cov(a_q, a*), Var(a*), E a* (float64) for merged input weights u (P, d + 1)."""
        a = F.gelu(self.x @ u.T)
        mean = _mean(a)
        ca = a - mean.to(a.dtype)
        return _mean(self.cp * ca), _mean(self.cq * ca), _mean(ca.square()), mean

    def rho(self, u: torch.Tensor) -> torch.Tensor:
        c_p, c_q, var, _ = self.stats(u)
        num = c_p.square() * self.g_pp + 2 * c_p * c_q * self.g_pq + c_q.square() * self.g_qq
        ok = var > self.var_floor
        resid = self.tr_cov - num / torch.where(ok, var, torch.ones_like(var))
        pos = self.tr_cov > 0
        rel = resid / torch.where(pos, self.tr_cov, torch.ones_like(resid))
        return torch.where(pos, torch.where(ok, rel, torch.ones_like(rel)), torch.zeros_like(rel))

    def output(self, u: torch.Tensor):
        """Closed-form v* (P, d) and c (P, d) for input weights u, in the dtype of the weights."""
        c_p, c_q, var, mean = self.stats(u)
        ok = var > self.var_floor
        w_p = torch.where(ok, c_p / torch.where(ok, var, torch.ones_like(var)), torch.zeros_like(var))
        w_q = torch.where(ok, c_q / torch.where(ok, var, torch.ones_like(var)), torch.zeros_like(var))
        vp, vq = self.pairs.vp.double(), self.pairs.vq.double()
        vs = vp * w_p[:, None] + vq * w_q[:, None]
        ef = vp * self.mean_p[:, None] + vq * self.mean_q[:, None]
        dt = self.pairs.vp.dtype
        return vs.to(dt), (ef - vs * mean[:, None]).to(dt)


def _mean(t: torch.Tensor) -> torch.Tensor:
    """Mean over tokens (dim 0), accumulated in float64."""
    return t.mean(0, dtype=torch.float64)


def fit_chunk(x: torch.Tensor, pairs: PairBatch, iters: int = ITERS, lr: float = LR) -> dict:
    """Fit u* for one chunk of pairs; see the module docstring."""
    t = PairTargets(x, pairs)
    with torch.no_grad():
        starts = torch.stack([pairs.up, pairs.uq, 0.5 * (pairs.up + pairs.uq)])     # (3, P, d + 1)
        rho0 = torch.stack([t.rho(s) for s in starts])                              # (3, P)
        rho0 = torch.where(torch.isfinite(rho0), rho0, torch.full_like(rho0, float("inf")))
        choice = rho0.argmin(0)
        u0 = starts[choice, torch.arange(len(choice), device=x.device)]
    best_u, best_rho = u0.clone(), rho0.min(0).values.clone()
    u = u0.clone().requires_grad_(True)
    opt = torch.optim.Adam([u], lr=lr)
    for it in range(iters):
        for group in opt.param_groups:
            group["lr"] = lr * (1 - it / iters)
        opt.zero_grad(set_to_none=True)
        rho = t.rho(u)
        with torch.no_grad():
            better = torch.isfinite(rho) & (rho < best_rho)
            best_rho = torch.where(better, rho, best_rho)
            best_u[better] = u.detach()[better]
        rho.sum().backward()
        opt.step()
    with torch.no_grad():
        rho = t.rho(u)
        better = torch.isfinite(rho) & (rho < best_rho)
        best_rho = torch.where(better, rho, best_rho)
        best_u[better] = u.detach()[better]
        vs, c = t.output(best_u)
        rho_check = t.rho(best_u)
    dt = pairs.up.dtype
    return dict(u=best_u, v=vs, c=c, rho=rho_check, rho_start=rho0.min(0).values, start=choice,
                mean_p=t.mean_p.to(dt), mean_q=t.mean_q.to(dt)) | t.describe()


def fit(x: torch.Tensor, pairs: PairBatch, iters: int = ITERS, lr: float = LR, chunk: int = CHUNK) -> dict:
    """fit_chunk over chunks of pairs; results concatenated along the pair axis."""
    parts = [fit_chunk(x, pairs.chunk(slice(i, i + chunk)), iters, lr) for i in range(0, pairs.up.shape[0], chunk)]
    return {k: torch.cat([p[k] for p in parts]) for k in parts[0]}


def relative_residual(x: torch.Tensor, pairs: PairBatch, u: torch.Tensor, chunk: int = CHUNK) -> torch.Tensor:
    """rho of given merged input weights u (P, d + 1) on the token set x (no fitting; v*, c refitted in closed
    form on x)."""
    out = []
    with torch.no_grad():
        for i in range(0, u.shape[0], chunk):
            sl = slice(i, i + chunk)
            out.append(PairTargets(x, pairs.chunk(sl)).rho(u[sl]))
    return torch.cat(out)


def merge_delta(xt: torch.Tensor, up, uq, vp, vq, us, vs, c) -> torch.Tensor:
    """Change of the FFN output when the pair is replaced by the merged unit; xt (..., d + 1), one pair."""
    return (vs * F.gelu(xt @ us)[..., None] + c
            - vp * F.gelu(xt @ up)[..., None] - vq * F.gelu(xt @ uq)[..., None])


def ablate_delta(xt: torch.Tensor, up, uq, vp, vq, mean_p, mean_q) -> torch.Tensor:
    """Change of the FFN output when both neurons are replaced by their mean activations (from the fit tokens)."""
    return (vp * (mean_p - F.gelu(xt @ up))[..., None] + vq * (mean_q - F.gelu(xt @ uq))[..., None])
