"""Synthetic checks of src/emergence/splitmode.py (PLAN 2j): exact antisymmetric Hessian, Lanczos, and the
linearised AdamW step after a split."""
import copy
import sys
from pathlib import Path

import numpy as np
import pytest
import torch
import torch.nn.functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence import splitmode as sm  # noqa: E402
from emergence.grow import split  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402

CFG = dict(vocab_size=37, d_model=16, n_layers=2, n_heads=2, d_ff=8, ctx=32)


def _model(seed=0, dtype=torch.float64):
    m = Transformer(ModelConfig(**CFG))
    m.init_weights(torch.Generator().manual_seed(seed))
    with torch.no_grad():                       # non-trivial biases and LayerNorm parameters
        g = torch.Generator().manual_seed(seed + 1)
        for name, p in m.named_parameters():
            if p.ndim == 1:
                p.add_(0.1 * torch.randn(p.shape, generator=g))
    return m.to(dtype)


def _tokens(n=6, length=12, seed=0):
    return torch.randint(0, CFG["vocab_size"], (n, length), generator=torch.Generator().manual_seed(seed))


def test_gelu_derivatives():
    z = torch.linspace(-6, 6, 101, dtype=torch.float64, requires_grad=True)
    d1, = torch.autograd.grad(F.gelu(z).sum(), z, create_graph=True)
    d2, = torch.autograd.grad(d1.sum(), z)
    torch.testing.assert_close(sm.gelu_d1(z.detach()), d1.detach())
    torch.testing.assert_close(sm.gelu_d2(z.detach()), d2)


def _split_loss(model, ids, layer, i, theta):
    """Mean next-token loss with parent i of the layer split into (w +- dw, b +- db, v/2 +- e)."""
    d = model.cfg.d_model
    dl, de = theta[:d + 1], theta[d + 1:]
    x = model.embed(ids[:, :-1])
    for l, blk in enumerate(model.blocks):
        if l != layer:
            x = blk(x, model.rope_cos, model.rope_sin)
            continue
        h = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
        u = blk.ln2(h)
        w, b, v = blk.ffn.weights()
        z = u @ w.T + b
        f = F.gelu(z) @ v.T + blk.ffn.down_b
        zi, dz, vi = z[..., i], u @ dl[:d] + dl[d], v[:, i]
        f = (f - F.gelu(zi)[..., None] * vi + F.gelu(zi + dz)[..., None] * (vi / 2 + de)
             + F.gelu(zi - dz)[..., None] * (vi / 2 - de))
        x = h + f
    logits = F.linear(model.ln_f(x), model.embed.weight)
    return F.cross_entropy(logits.reshape(-1, logits.shape[-1]), ids[:, 1:].reshape(-1))


def _fd_hessian(fn, dim, h=1e-5):
    """Central differences of the autograd gradient (double backward through SDPA is not available)."""
    def grad(th):
        th = th.clone().requires_grad_(True)
        g, = torch.autograd.grad(fn(th), th)
        return g
    cols = []
    for k in range(dim):
        e = torch.zeros(dim, dtype=torch.float64)
        e[k] = h
        cols.append((grad(e) - grad(-e)) / (2 * h))
    H = torch.stack(cols, 1)
    return (H + H.T) / 2


def _hessian_from_mv(data, n, d, i):
    cols = []
    for k in range(2 * d + 1):
        dl, de = torch.zeros(n, d + 1, dtype=torch.float64), torch.zeros(n, d, dtype=torch.float64)
        (dl if k <= d else de)[i, k if k <= d else k - d - 1] = 1.0
        hl, he = sm.hess_mv(data, dl, de, chunk=7)
        cols.append(torch.cat([hl[i], he[i]]))
    return torch.stack(cols, 1)


@pytest.mark.parametrize("layer,i", [(0, 3), (1, 0), (1, 7)])
def test_hessian_matches_autograd(layer, i):
    model, ids = _model(), _tokens()
    data, _ = sm.collect_layer(model, ids, layer, batch=4)
    d, n = CFG["d_model"], CFG["d_ff"]
    ref = _fd_hessian(lambda th: _split_loss(model, ids, layer, i, th), 2 * d + 1)
    ours = _hessian_from_mv(data, n, d, i)
    torch.testing.assert_close(ours, ref, rtol=1e-5, atol=1e-9)
    torch.testing.assert_close(ref[d + 1:, d + 1:], torch.zeros(d, d, dtype=torch.float64), atol=1e-12, rtol=0)
    # S block and J^T
    dl = torch.randn(n, d + 1, dtype=torch.float64)
    de = torch.randn(n, d, dtype=torch.float64)
    torch.testing.assert_close(sm.s_mv(data, dl, chunk=5)[i], ref[:d + 1, :d + 1] @ dl[i])
    torch.testing.assert_close(2 * sm.j_t_mv(data, de, chunk=5)[i], ref[:d + 1, d + 1:] @ de[i])


def test_lanczos_matches_eigh():
    g = torch.Generator().manual_seed(0)
    n, dim = 5, 40
    a = torch.randn(n, dim, dim, generator=g, dtype=torch.float64)
    a = a + a.transpose(1, 2)
    ev, evec = torch.linalg.eigh(a)
    out = sm.lanczos(lambda y: torch.einsum("nij,nj->ni", a, y), n, dim, k=dim, device="cpu",
                     dtype=torch.float64, n_low=3)
    torch.testing.assert_close(out["low"], ev[:, :3])
    torch.testing.assert_close(out["high"], ev[:, -1])
    cos = torch.einsum("nd,nd->n", out["vec_low"][0], evec[:, :, 0]).abs()
    torch.testing.assert_close(cos, torch.ones(n, dtype=torch.float64))
    assert out["resid"].max() < 1e-8
    # partial Krylov space: the extreme value still converges for a spread spectrum
    part = sm.lanczos(lambda y: torch.einsum("nij,nj->ni", a, y), n, dim, k=30, device="cpu", dtype=torch.float64)
    assert (part["low"][:, 0] - ev[:, 0]).abs().max() < 1e-6


def test_lanczos_breakdown_dead_neuron():
    """A zero Hessian (dead neuron): A = Lambda has two distinct eigenvalues; no NaN and no spurious values."""
    n, dim = 3, 20
    lam = torch.full((dim,), 0.1, dtype=torch.float64)
    lam[-1] = 0.0
    scale = torch.tensor([0.0, 1.0, 1.0], dtype=torch.float64)[:, None]
    g = torch.Generator().manual_seed(1)
    a = torch.randn(dim, dim, generator=g, dtype=torch.float64)
    a = a + a.T
    mv = lambda y: scale * (y @ a.T) + lam * y
    out = sm.lanczos(mv, n, dim, k=12, device="cpu", dtype=torch.float64, n_low=2)
    assert torch.isfinite(out["low"]).all() and torch.isfinite(out["vec_low"]).all()
    assert out["low"][0, 0] == pytest.approx(0.0, abs=1e-12) and out["high"][0] == pytest.approx(0.1)
    assert out["resid"][0] < 1e-10


def test_adam_operator_is_khk_plus_lambda():
    model, ids = _model(), _tokens()
    data, _ = sm.collect_layer(model, ids, 0, batch=3)
    d, n = CFG["d_model"], CFG["d_ff"]
    g = torch.Generator().manual_seed(3)
    k_l = torch.rand(n, d + 1, generator=g, dtype=torch.float64) + 0.5
    k_e = torch.rand(n, d, generator=g, dtype=torch.float64) + 0.5
    lam_l, lam_e = torch.full((d + 1,), 0.1, dtype=torch.float64), torch.full((d,), 0.1, dtype=torch.float64)
    lam_l[d] = 0
    mv = sm.adam_operator(data, k_l, k_e, lam_l, lam_e, chunk=4)
    i = 2
    H = _hessian_from_mv(data, n, d, i)
    K = torch.diag(torch.cat([k_l[i], k_e[i]]))
    A = K @ H @ K + torch.diag(torch.cat([lam_l, lam_e]))
    cols = []
    for k in range(2 * d + 1):
        y = torch.zeros(n, 2 * d + 1, dtype=torch.float64)
        y[i, k] = 1.0
        cols.append(mv(y)[i])
    torch.testing.assert_close(torch.stack(cols, 1), A)
    torch.testing.assert_close(A, A.T)


def test_first_adam_step_after_split_follows_linear_response():
    """After a few trunk steps, split with grow.split (perp noise on v, identical inputs) and take one exact
    AdamW step on a fixed batch: the change of delta = (w1 - w2) / 2 points along -P_up J^T e0 (the
    linearised flow at theta0 = (0, e0)). The deviation from 1 comes from Adam's normaliser: the copies'
    second moments differ to first order in theta once the trunk's first moment and the batch gradient are
    non-zero (Carbon R2j item 10); it is small when the trunk gradient's signal-to-noise ratio is small."""
    torch.manual_seed(0)
    model = _model(dtype=torch.float32)
    oc = OptimConfig(lr=1e-3, weight_decay=0.1, warmup_steps=0)
    opt = build_optimizer(model, oc)
    ids = _tokens(n=8, length=16, seed=1)
    for s in range(30):
        batch = _tokens(n=8, length=16, seed=100 + s)
        opt.zero_grad()
        _, loss = model(batch[:, :-1], batch[:, 1:])
        loss.backward()
        opt.step()
    trunk = copy.deepcopy(model)
    st = {g["name"]: opt.state[g["params"][0]] for g in opt.param_groups}
    layer, n, d = 1, CFG["d_ff"], CFG["d_model"]
    pre = f"blocks.{layer}.ffn."
    step = int(st[pre + "up_w.0"]["step"])
    k_l, _, _, _ = sm.adam_preconditioner(st[pre + "up_w.0"]["exp_avg_sq"], st[pre + "up_b.0"]["exp_avg_sq"],
                                          st[pre + "down_w.0"]["exp_avg_sq"], step, oc.beta2, oc.eps,
                                          oc.weight_decay)
    opt = split(model, opt, oc, [layer], eps_rel=0.05, noise_seed=7)
    v = model.blocks[layer].ffn.down_w[0].detach()
    e0 = ((v[:, :n] - v[:, n:]) / 2).T                     # (n, d)
    opt.zero_grad()
    _, loss = model(ids[:, :-1], ids[:, 1:])
    loss.backward()
    opt.step()
    w = model.blocks[layer].ffn.up_w[0].detach()
    b = model.blocks[layer].ffn.up_b[0].detach()
    delta = torch.cat([(w[:n] - w[n:]) / 2, ((b[:n] - b[n:]) / 2)[:, None]], 1)
    data, _ = sm.collect_layer(trunk.double(), ids, layer, batch=4)
    pred = -(k_l.double() ** 2) * sm.j_t_mv(data, e0.double())
    cos = F.cosine_similarity(delta.double(), pred, dim=1)
    assert cos.min() > 0.99, cos


@pytest.mark.parametrize("zero_momentum", [True, False])
def test_two_part_adam_step_matches_linearised_flow(zero_momentum):
    """Vector-level check of P_up, P_down / 4, eps / 2, the factor 2 J and the decoupled decay: split with
    both input (delta_rel) and output (eps_rel) perturbations, one exact AdamW step on a fixed batch, and compare
    (d delta, d e) with -lr [c1 P H theta0 + Lam theta0], c1 = (1 - beta1) / (1 - beta1^t)."""
    model = _model(dtype=torch.float64)
    # zero_momentum also uses beta2 close to 1, so that the batch gradient barely enters the second moments
    oc = OptimConfig(lr=1e-3, weight_decay=0.1, warmup_steps=0, beta2=0.99999 if zero_momentum else 0.95)
    opt = build_optimizer(model, oc)
    for s in range(300):                       # long enough that Adam's bias corrections are ~1
        batch = _tokens(n=8, length=16, seed=100 + s)
        opt.zero_grad()
        _, loss = model(batch[:, :-1], batch[:, 1:])
        loss.backward()
        opt.step()
    trunk = copy.deepcopy(model)
    st = {g["name"]: opt.state[g["params"][0]] for g in opt.param_groups}
    layer, n, d = 0, CFG["d_ff"], CFG["d_model"]
    pre = f"blocks.{layer}.ffn."
    step = int(st[pre + "up_w.0"]["step"])
    k_l, k_e, lam_l, lam_e = sm.adam_preconditioner(st[pre + "up_w.0"]["exp_avg_sq"], st[pre + "up_b.0"]["exp_avg_sq"],
                                                    st[pre + "down_w.0"]["exp_avg_sq"], step, oc.beta2, oc.eps,
                                                    oc.weight_decay)
    if zero_momentum:
        # with the trunk's first moments zeroed and beta2 ~ 1, the first-order term from the copies' unequal second
        # moments (m_sym * (1 - beta2) g g_anti / v^(3/2), Carbon R2j item 10) vanishes and the linearised step
        # is exact to O(theta^2)
        for g in opt.param_groups:
            opt.state[g["params"][0]]["exp_avg"].zero_()
    opt = split(model, opt, oc, [layer], eps_rel=1e-3, noise_seed=7, delta_rel=1e-3)
    ffn = model.blocks[layer].ffn

    def theta():
        w, b, v = (t.detach().clone() for t in (ffn.up_w[0], ffn.up_b[0], ffn.down_w[0]))
        return torch.cat([(w[:n] - w[n:]) / 2, ((b[:n] - b[n:]) / 2)[:, None]], 1), ((v[:, :n] - v[:, n:]) / 2).T
    d0, e0 = theta()
    ids = _tokens(n=8, length=16, seed=1)
    opt.zero_grad()
    _, loss = model(ids[:, :-1], ids[:, 1:])
    loss.backward()
    opt.step()
    d1, e1 = theta()
    data, _ = sm.collect_layer(trunk, ids, layer, batch=4)
    hl, he = sm.hess_mv(data, d0, e0)
    c1 = (1 - oc.beta1) / (1 - oc.beta1 ** (step + 1))
    pred_d = -oc.lr * (c1 * k_l ** 2 * hl + lam_l * d0)
    pred_e = -oc.lr * (c1 * k_e ** 2 * he + lam_e * e0)
    # (a) exact mapping: with the copies' second moments after the step (mean of the two copies, bias-corrected
    # at t + 1) the factors must hold tightly: delta uses P_copy_up / 2 (each copy's normaliser is 2 P_up after
    # the x1/4 moments and eps / 2), e uses P_copy_down / 4 (lr multiplier 1/2 times the 1/2 of e)
    st2 = {g["name"]: (opt.state[g["params"][0]], g) for g in opt.param_groups}
    c2 = 1 - oc.beta2 ** (step + 1)
    (su_w, gu_w), (su_b, gu_b), (sd, gd) = (st2[pre + k] for k in ("up_w.0", "up_b.0", "down_w.0"))
    mean2 = lambda x, dim: (x.narrow(dim, 0, n) + x.narrow(dim, n, n)) / 2
    p_up = torch.cat([1 / ((mean2(su_w["exp_avg_sq"], 0) / c2).sqrt() + gu_w["eps"]),
                      (1 / ((mean2(su_b["exp_avg_sq"], 0) / c2).sqrt() + gu_b["eps"]))[:, None]], 1)
    p_dn = (1 / ((mean2(sd["exp_avg_sq"], 1) / c2).sqrt() + gd["eps"])).T
    exact_d = -oc.lr * (c1 * (p_up / 2) * hl + lam_l * d0)
    exact_e = -oc.lr * (c1 * (p_dn / 4) * he + lam_e * e0)
    # (b) trunk moments (what modes uses). With the real momentum the per-step response is smaller by a few
    # percent (median) and up to ~20% for single neurons; a wrong factor (P_down / 2 or / 8) would move the
    # median ratio by 2x
    tight = (0.01, 0.03) if zero_momentum else (0.1, 0.25)
    checks = [("delta trunk", d1 - d0, pred_d, 0.1, 0.25), ("e trunk", e1 - e0, pred_e, 0.1, 0.25)]
    if zero_momentum:
        checks += [("delta exact", d1 - d0, exact_d, *tight), ("e exact", e1 - e0, exact_e, *tight)]
    for name, got, want, tol_med, tol_all in checks:
        cos = F.cosine_similarity(got, want, dim=1)
        ratio = got.norm(dim=1) / want.norm(dim=1)
        print(name, round(cos.min().item(), 5), [round(r, 4) for r in ratio.tolist()])
        assert cos.min() > 0.98, (name, cos)
        assert (ratio.median() - 1).abs() < tol_med and ((ratio - 1).abs() < tol_all).all(), (name, ratio)
