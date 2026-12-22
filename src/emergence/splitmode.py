"""Antisymmetric curvature of a function-preserving FFN split (PLAN 2j).

A parent neuron (input row w, bias b, output column v) is split into copies (w + dw, b + db, v/2 + e) and
(w - dw, b - db, v/2 - e). With delta = [dw, db] (d + 1) and e (d), the FFN output at one token changes by
    2 s'(z) (x~ . delta) e + 1/2 s''(z) (x~ . delta)^2 v + O(3),     x~ = [x, 1], z = w . x + b,
with no first-order term, so the loss changes by 1/2 theta^T H theta + O(3) with theta = (delta, e) and
    H = [[S, 2 J^T], [2 J, 0]],
    S = sum_t (g_t . v) s''(z_t) x~_t x~_t^T     (the splitting matrix of Liu, Wu & Wang 2019),
    J = sum_t s'(z_t) g_t x~_t^T,
g_t the gradient of the (mean) training loss with respect to the FFN output at token t. This Hessian is exact
(the Gauss-Newton term vanishes because the first-order change of the output is zero). The lower-right block is
zero, so H is indefinite whenever J != 0.

Linearised AdamW flow after the split (moments copied as in grow.split; Adam's normalisation frozen at the
trunk's second moments; momentum, clipping and the schedule ignored):
    d theta / d(eta t) = -(P H + Lam) theta,   P = diag(P_up, P_down / 4),  P_* = 1 / (sqrt(v_hat) + eps),
    Lam = diag(lambda on dw, 0 on db, lambda on e).
P H + Lam is similar to the symmetric A = K H K + Lam with K = P^(1/2); a mode u of A is the direction K u in
theta space and grows when its eigenvalue is negative.

Everything here works on all neurons of a layer at once: vectors are (N, dim) tensors.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import torch

SQRT2, INV_SQRT_2PI = math.sqrt(2.0), 1.0 / math.sqrt(2.0 * math.pi)


def gelu_d1(z: torch.Tensor) -> torch.Tensor:
    """First derivative of the exact GELU z Phi(z)."""
    return 0.5 * (1.0 + torch.erf(z / SQRT2)) + z * torch.exp(-0.5 * z * z) * INV_SQRT_2PI


def gelu_d2(z: torch.Tensor) -> torch.Tensor:
    """Second derivative of the exact GELU: phi(z) (2 - z^2)."""
    return torch.exp(-0.5 * z * z) * INV_SQRT_2PI * (2.0 - z * z)


@dataclass
class LayerData:
    """Per-token quantities of one layer. X: (T, d + 1) FFN inputs with a ones column; G: (T, d) loss
    gradients w.r.t. the FFN output, already scaled so that sums over tokens give the Hessian; D1: (T, N)
    s'(z); C: (T, N) (g . v_i) s''(z_i)."""
    X: torch.Tensor
    G: torch.Tensor
    D1: torch.Tensor
    C: torch.Tensor

    def rows(self, sl: slice) -> "LayerData":
        return LayerData(self.X[sl], self.G[sl], self.D1[sl], self.C[sl])


def layer_terms(x: torch.Tensor, g: torch.Tensor, w: torch.Tensor, b: torch.Tensor, v: torch.Tensor):
    """x: (T, d) FFN inputs; g: (T, d) gradients; w: (N, d), b: (N,), v: (d, N) down-projection.
    Returns X~, G, D1, C (see LayerData)."""
    z = x @ w.T + b
    X = torch.cat([x, torch.ones_like(x[:, :1])], 1)
    return X, g, gelu_d1(z), (g @ v) * gelu_d2(z)


def hess_mv(data: LayerData, dl: torch.Tensor, de: torch.Tensor, chunk: int = 65536):
    """H theta for every neuron: dl (N, d + 1) input part, de (N, d) output part. Returns (S dl + 2 J^T de,
    2 J dl)."""
    out_l, out_e = torch.zeros_like(dl), torch.zeros_like(de)
    for s in range(0, data.X.shape[0], chunk):
        X, G, D1, C = data.X[s:s + chunk], data.G[s:s + chunk], data.D1[s:s + chunk], data.C[s:s + chunk]
        P = X @ dl.T                         # (t, N)  x~ . delta_i
        Q = G @ de.T                         # (t, N)  g . e_i
        out_l += (X.T @ (C * P + 2.0 * D1 * Q)).T
        out_e += (G.T @ (2.0 * D1 * P)).T
    return out_l, out_e


def s_mv(data: LayerData, dl: torch.Tensor, chunk: int = 65536) -> torch.Tensor:
    """S delta for every neuron (the input-only splitting matrix)."""
    out = torch.zeros_like(dl)
    for s in range(0, data.X.shape[0], chunk):
        X, C = data.X[s:s + chunk], data.C[s:s + chunk]
        out += (X.T @ (C * (X @ dl.T))).T
    return out


def j_t_mv(data: LayerData, de: torch.Tensor, chunk: int = 65536) -> torch.Tensor:
    """J^T e for every neuron, (N, d + 1)."""
    out = torch.zeros(de.shape[0], data.X.shape[1], dtype=de.dtype, device=de.device)
    for s in range(0, data.X.shape[0], chunk):
        X, G, D1 = data.X[s:s + chunk], data.G[s:s + chunk], data.D1[s:s + chunk]
        out += (X.T @ (D1 * (G @ de.T))).T
    return out


def adam_operator(data: LayerData, k_l: torch.Tensor, k_e: torch.Tensor, lam_l: torch.Tensor,
                  lam_e: torch.Tensor, chunk: int = 65536, h_scale: float = 1.0):
    """y -> h_scale K H K y + Lam y on y = [y_l, y_e] of shape (N, 2d + 1). k_*: (N, dim) square roots of the
    preconditioner; lam_*: (dim,) or (N, dim) decay rates; h_scale rescales the Hessian of a row subset to the
    mean over that subset (data.G carries the scale of the full sample)."""
    dl = k_l.shape[1]

    def mv(y: torch.Tensor) -> torch.Tensor:
        yl, ye = y[:, :dl], y[:, dl:]
        hl, he = hess_mv(data, k_l * yl, k_e * ye, chunk)
        return torch.cat([h_scale * k_l * hl + lam_l * yl, h_scale * k_e * he + lam_e * ye], 1)
    return mv


def ffn_input_and_grad(model, ids: torch.Tensor, layer: int):
    """One batch: FFN input u (B, T, d) of the layer and the gradient of the summed next-token loss with
    respect to that layer's FFN output (B, T, d). ids: (B, L) token IDs; predictions for ids[:, 1:]."""
    import torch.nn.functional as F
    flags = [p.requires_grad for p in model.parameters()]
    for p in model.parameters():
        p.requires_grad_(False)
    try:
        with torch.no_grad():
            x = model.embed(ids[:, :-1])
            for blk in model.blocks[:layer]:
                x = blk(x, model.rope_cos, model.rope_sin)
            blk = model.blocks[layer]
            h = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
            u = blk.ln2(h)
            f = blk.ffn(u)
        f = f.clone().requires_grad_(True)
        with torch.enable_grad():
            x = h + f
            for blk in model.blocks[layer + 1:]:
                x = blk(x, model.rope_cos, model.rope_sin)
            logits = F.linear(model.ln_f(x), model.embed.weight)
            if logits.dtype != torch.float64:
                logits = logits.float()
            loss = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), ids[:, 1:].reshape(-1), reduction="sum")
            loss.backward()
        return u, f.grad.to(u.dtype), float(loss.detach())
    finally:
        for p, fl in zip(model.parameters(), flags):
            p.requires_grad_(fl)


def collect_layer(model, tokens, layer: int, batch: int, n_scale: int | None = None) -> tuple:
    """LayerData of one layer over all documents in tokens ((n, L) array or tensor; every position is used)
    with G scaled by 1 / n_scale (default: the number of predicted tokens), so that sums over tokens give the
    Hessian of the mean next-token loss. Returns (data, summed loss)."""
    dev = model.embed.weight.device
    tokens = torch.as_tensor(tokens, dtype=torch.long)
    n_pred = tokens.shape[0] * (tokens.shape[1] - 1)
    scale = 1.0 / (n_scale or n_pred)
    blk = model.blocks[layer]
    w, b, v = (t.detach() for t in blk.ffn.weights())
    d, n, dt = w.shape[1], w.shape[0], w.dtype
    out = [torch.empty(n_pred, k, dtype=dt, device=dev) for k in (d + 1, d, n, n)]   # preallocated
    total, row = 0.0, 0
    for s in range(0, len(tokens), batch):
        u, g, loss = ffn_input_and_grad(model, tokens[s:s + batch].to(dev), layer)
        total += loss
        x, g = u.reshape(-1, u.shape[-1]), g.reshape(-1, g.shape[-1]) * scale
        for dst, src in zip(out, layer_terms(x, g, w, b, v)):
            dst[row:row + len(x)] = src
        row += len(x)
        del u, g, x
    return LayerData(*out), total


def adam_preconditioner(exp_avg_sq_up_w, exp_avg_sq_up_b, exp_avg_sq_down_w, step: int, beta2: float,
                        eps: float, weight_decay: float, down_factor: float = 0.25):
    """Trunk (unsplit) Adam second moments of one layer -> (k_l (N, d + 1), k_e (N, d), lam_l (d + 1,),
    lam_e (d,)). k = sqrt(P), P = 1 / (sqrt(v / (1 - beta2^step)) + eps); the output part carries
    down_factor = 1/4 (lr multiplier 1/2 after the split times the 1/2 of e = (v1 - v2) / 2 against the
    gradient g_v1 - g_v2). Decay: lambda on the input weights and on e, 0 on the input bias."""
    c2 = 1.0 - beta2 ** step
    p = lambda m: 1.0 / ((m / c2).sqrt() + eps)
    p_l = torch.cat([p(exp_avg_sq_up_w), p(exp_avg_sq_up_b)[:, None]], 1)
    p_e = down_factor * p(exp_avg_sq_down_w).T
    d = exp_avg_sq_up_w.shape[1]
    lam_l = torch.full((d + 1,), weight_decay, dtype=p_l.dtype, device=p_l.device)
    lam_l[d] = 0.0
    lam_e = torch.full((d,), weight_decay, dtype=p_l.dtype, device=p_l.device)
    return p_l.sqrt(), p_e.sqrt(), lam_l, lam_e


def lanczos(mv, n: int, dim: int, k: int, device, dtype=torch.float32, seed: int = 0, n_low: int = 4):
    """Batched Lanczos with full reorthogonalisation for n symmetric (dim x dim) operators applied at once by
    mv((n, dim)) -> (n, dim). Returns dict: low (n, n_low) smallest Ritz values ascending, vec_low
    (n_low, n, dim) their unit Ritz vectors, high (n,) largest Ritz value, resid (n,) |A u - theta u| of the
    smallest pair, steps (number of Lanczos steps actually taken)."""
    k = min(k, dim)
    gen = torch.Generator(device="cpu").manual_seed(seed)
    q = torch.randn(n, dim, generator=gen, dtype=torch.float64).to(device=device, dtype=dtype)
    q = q / q.norm(dim=1, keepdim=True)
    Q = torch.zeros(k, n, dim, device=device, dtype=dtype)
    alpha = torch.zeros(n, k, dtype=torch.float64, device=device)
    beta = torch.zeros(n, k, dtype=torch.float64, device=device)
    steps = k
    for j in range(k):
        Q[j] = q
        w = mv(q)
        a = (w * q).sum(1)
        alpha[:, j] = a.double()
        w = w - a[:, None] * q
        if j > 0:
            w = w - beta[:, j - 1, None].to(dtype) * Q[j - 1]
        for _ in range(2):                                      # full reorthogonalisation
            c = torch.einsum("jnd,nd->jn", Q[:j + 1], w)
            w = w - torch.einsum("jn,jnd->nd", c, Q[:j + 1])
        bnorm = w.norm(dim=1)
        if j == k - 1:
            break
        # breakdown (an invariant subspace, e.g. a dead neuron whose operator is the decay alone): beta = 0
        # and a fresh random unit vector orthogonal to the basis, so that Q stays orthonormal and the
        # tridiagonal is exact (no spurious zero Ritz values from zero basis vectors)
        scale = alpha[:, :j + 1].abs().amax(1).to(dtype) + beta[:, :j + 1].abs().amax(1).to(dtype)
        bad = bnorm <= 1e-7 * scale.clamp_min(1e-30)
        if bad.any():
            r = torch.randn(int(bad.sum()), dim, generator=gen, dtype=torch.float64).to(device=device, dtype=dtype)
            for _ in range(2):
                c = torch.einsum("jnd,nd->jn", Q[:j + 1, bad], r)
                r = r - torch.einsum("jn,jnd->nd", c, Q[:j + 1, bad])
            w[bad] = r / r.norm(dim=1, keepdim=True)
            bnorm = torch.where(bad, torch.zeros_like(bnorm), bnorm)
        beta[:, j] = bnorm.double()
        q = torch.where(bad[:, None], w, w / bnorm.clamp_min(1e-30)[:, None])
    T = torch.diag_embed(alpha) + torch.diag_embed(beta[:, :-1], 1) + torch.diag_embed(beta[:, :-1], -1)
    evals, evecs = torch.linalg.eigh(T)                         # ascending, float64
    n_low = min(n_low, k)
    vec_low = torch.einsum("jnd,nji->ind", Q, evecs[:, :, :n_low].to(dtype))
    vec_low = vec_low / vec_low.norm(dim=2, keepdim=True)
    u = vec_low[0]
    resid = (mv(u) - evals[:, 0, None].to(dtype) * u).norm(dim=1)   # beta = 0 entries keep T block-diagonal
    return dict(low=evals[:, :n_low], vec_low=vec_low, high=evals[:, -1], resid=resid.double(), steps=steps)
