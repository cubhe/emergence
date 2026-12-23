"""Tests of src/emergence/merge.py (PLAN 2k)."""
import sys
from pathlib import Path

import numpy as np
import pytest
import torch
import torch.nn.functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence import merge as mg  # noqa: E402

D64 = torch.float64      # exact-algebra tests run in float64; the fp32 path (the one p0b_merge.py uses) has its own


def make(t=4000, d=6, p=5, seed=0, same=False, dtype=D64):
    g = torch.Generator().manual_seed(seed)
    x = mg.with_bias(torch.randn(t, d, generator=g, dtype=dtype))
    up = torch.randn(p, d + 1, generator=g, dtype=dtype)
    uq = up.clone() if same else torch.randn(p, d + 1, generator=g, dtype=dtype)
    vp, vq = torch.randn(p, d, generator=g, dtype=dtype), torch.randn(p, d, generator=g, dtype=dtype)
    return x, mg.PairBatch(up, uq, vp, vq)


def rnd(shape, seed, scale=1.0):
    return scale * torch.randn(shape, generator=torch.Generator().manual_seed(seed), dtype=D64)


def brute(x, pb, u):
    """Least squares of f on [a*, 1] per pair, by lstsq over the d output coordinates."""
    out = []
    for i in range(pb.up.shape[0]):
        f = F.gelu(x @ pb.up[i])[:, None] * pb.vp[i] + F.gelu(x @ pb.uq[i])[:, None] * pb.vq[i]
        a = F.gelu(x @ u[i])
        design = torch.stack([a, torch.ones_like(a)], 1)
        coef = torch.linalg.lstsq(design, f).solution          # (2, d): v*, c
        resid = (f - design @ coef).square().sum(1).mean()
        tr = (f - f.mean(0)).square().sum(1).mean()
        out.append((float(resid / tr), coef[0], coef[1]))
    return out


def test_rho_and_output_match_least_squares():
    x, pb = make()
    u = rnd(pb.up.shape, 3)
    t = mg.PairTargets(x, pb)
    rho = t.rho(u)
    vs, c = t.output(u)
    for i, (r, v_ref, c_ref) in enumerate(brute(x, pb, u)):
        assert rho[i].item() == pytest.approx(r, rel=1e-9, abs=1e-12)
        assert torch.allclose(vs[i], v_ref, atol=1e-9) and torch.allclose(c[i], c_ref, atol=1e-9)


def test_identical_copies_merge_exactly():
    x, pb = make(same=True)
    pb = mg.PairBatch(pb.up, pb.uq, pb.vp, pb.vq)
    res = mg.fit(x, pb, iters=20, lr=1e-2)
    assert res["rho"].abs().max().item() < 1e-10
    assert res["rho_start"].abs().max().item() < 1e-10     # all three starts coincide
    for i in range(pb.up.shape[0]):
        dy = mg.merge_delta(x, pb.up[i], pb.uq[i], pb.vp[i], pb.vq[i], res["u"][i], res["v"][i], res["c"][i])
        assert dy.abs().max().item() < 1e-9


def test_fit_never_worse_than_start_and_improves():
    x, pb = make(p=6, seed=1)
    # near-identical inputs: the mean start is close, the fit should improve on it
    uq = pb.up + rnd(pb.up.shape, 5, 0.1)
    pb = mg.PairBatch(pb.up, uq, pb.vp, pb.vp + rnd(pb.vp.shape, 6, 0.05))
    res = mg.fit(x, pb, iters=200, lr=1e-2)
    assert (res["rho"] <= res["rho_start"] + 1e-12).all()
    assert (res["rho"] < res["rho_start"]).any()
    assert (res["rho"] >= -1e-9).all() and (res["rho"] <= 1 + 1e-9).all()


def test_chunking_does_not_change_results():
    x, pb = make(p=7, seed=2)
    a = mg.fit(x, pb, iters=30, lr=1e-2, chunk=7)
    b = mg.fit(x, pb, iters=30, lr=1e-2, chunk=3)
    # Adam on the summed objective is separable across pairs: chunking must not matter
    for k in ("u", "v", "c", "rho", "rho_start", "start"):
        assert torch.allclose(a[k].double(), b[k].double(), atol=1e-10), k


def test_relative_residual_matches_fit():
    x, pb = make(p=4, seed=4)
    res = mg.fit(x, pb, iters=10)
    assert torch.allclose(mg.relative_residual(x, pb, res["u"], chunk=3), res["rho"], atol=1e-12)


def test_ablate_delta_has_zero_mean_on_fit_tokens():
    x, pb = make(p=3, seed=6)
    t = mg.PairTargets(x, pb)
    for i in range(3):
        dy = mg.ablate_delta(x, pb.up[i], pb.uq[i], pb.vp[i], pb.vq[i], t.mean_p[i], t.mean_q[i])
        assert dy.mean(0).abs().max().item() < 1e-12
        full = F.gelu(x @ pb.up[i])[:, None] * pb.vp[i] + F.gelu(x @ pb.uq[i])[:, None] * pb.vq[i]
        assert torch.allclose(full + dy, full.mean(0).expand_as(full), atol=1e-10)


def test_merge_delta_is_change_of_ffn_output():
    x, pb = make(p=2, seed=7)
    res = mg.fit(x, pb, iters=5)
    i = 1
    old = F.gelu(x @ pb.up[i])[:, None] * pb.vp[i] + F.gelu(x @ pb.uq[i])[:, None] * pb.vq[i]
    new = F.gelu(x @ res["u"][i])[:, None] * res["v"][i] + res["c"][i]
    dy = mg.merge_delta(x, pb.up[i], pb.uq[i], pb.vp[i], pb.vq[i], res["u"][i], res["v"][i], res["c"][i])
    assert torch.allclose(dy, new - old, atol=1e-12)
    # the merged unit is the least-squares fit: its residual energy over tr Cov(f) equals rho
    r = (dy - dy.mean(0)).square().sum(1).mean() / (old - old.mean(0)).square().sum(1).mean()
    assert r.item() == pytest.approx(res["rho"][i].item(), rel=1e-8)


def test_float32_copies_with_large_mean_and_small_variance():
    """fp32 path, as in p0b_merge.py: identical copies whose activation has a large mean and a small spread over
    many tokens must still merge to rho ~ 0 (moments reduced in float64 from centred activations)."""
    t, d, p = 300_000, 6, 4
    g = torch.Generator().manual_seed(11)
    x = mg.with_bias(torch.randn(t, d, generator=g))                       # float32
    up = torch.cat([1e-3 * torch.randn(p, d, generator=g), torch.full((p, 1), 5.0)], 1)   # pre-act 5 +- 0.002
    vp = torch.randn(p, d, generator=g)
    pb = mg.PairBatch(up, up.clone(), vp, vp.clone())
    res = mg.fit(x, pb, iters=20, lr=1e-3)
    assert res["rho"].dtype == torch.float64 and res["u"].dtype == torch.float32 and res["v"].dtype == torch.float32
    assert res["rho"].abs().max().item() < 1e-5
    for i in range(p):
        dy = mg.merge_delta(x[:4096], up[i], up[i], vp[i], vp[i], res["u"][i], res["v"][i], res["c"][i])
        assert dy.abs().max().item() < 1e-4


def test_keep_best_with_a_large_step():
    x, pb = make(p=5, seed=8)
    res = mg.fit(x, pb, iters=50, lr=10.0)
    assert torch.isfinite(res["rho"]).all()
    assert (res["rho"] <= res["rho_start"] + 1e-12).all()
    assert (res["rho"] >= -1e-9).all() and (res["rho"] <= 1 + 1e-9).all()


def test_constant_merged_unit_and_dead_pair():
    x, pb = make(p=3, seed=9)
    t = mg.PairTargets(x, pb)
    u = torch.zeros_like(pb.up)
    u[:, -1] = -60.0                                     # GELU(-60) underflows to 0: a* constant
    assert torch.allclose(t.rho(u), torch.ones(3, dtype=D64))
    vs, c = t.output(u)
    assert (vs == 0).all()
    ef = pb.vp * t.mean_p[:, None] + pb.vq * t.mean_q[:, None]
    assert torch.allclose(c, ef)
    dead = mg.PairBatch(u.clone(), u.clone(), pb.vp, pb.vq)   # both neurons constant: tr Cov(f) = 0
    assert (mg.PairTargets(x, dead).rho(pb.up) == 0).all()


def test_describe():
    x, pb = make(p=4, seed=10)
    t = mg.PairTargets(x, pb)
    dsc = t.describe()
    ap, aq = F.gelu(x @ pb.up.T), F.gelu(x @ pb.uq.T)
    for i in range(4):
        ref = np.corrcoef(ap[:, i].numpy(), aq[:, i].numpy())[0, 1]
        assert dsc["corr"][i].item() == pytest.approx(ref, rel=1e-9)
        f = ap[:, i:i + 1] * pb.vp[i] + aq[:, i:i + 1] * pb.vq[i]
        ev = torch.linalg.eigvalsh(torch.cov(f.T, correction=0))
        assert dsc["tr_cov"][i].item() == pytest.approx(ev.sum().item(), rel=1e-9)
        assert dsc["rho_svd"][i].item() == pytest.approx((ev[-2] / ev.sum()).item(), rel=1e-6, abs=1e-12)
        s_p = (pb.vp[i].norm() * ap[:, i].std(correction=0)).item()
        s_q = (pb.vq[i].norm() * aq[:, i].std(correction=0)).item()
        assert dsc["secondary"][i].item() == pytest.approx(min(s_p, s_q) / (s_p + s_q), rel=1e-9)
    # the rank-one floor: no merged unit beats rho_svd
    res = mg.fit(x, pb, iters=50, lr=1e-2)
    assert (res["rho"] >= res["rho_svd"] - 1e-9).all()


def test_keeping_one_of_two_independent_neurons():
    """Disjoint inputs: a_p and a_q are independent, so the start u_p gives rho = s_q^2 / (s_p^2 + s_q^2)."""
    t, d = 200_000, 4
    g = torch.Generator().manual_seed(12)
    x = mg.with_bias(torch.randn(t, d, generator=g, dtype=D64))
    up = torch.tensor([[1.0, 0, 0, 0, 0]], dtype=D64)
    uq = torch.tensor([[0, 1.0, 0, 0, 0]], dtype=D64)
    vp = torch.tensor([[1.0, 0, 0, 0]], dtype=D64)
    vq = torch.tensor([[0, 0.5, 0, 0]], dtype=D64)
    t_ = mg.PairTargets(x, mg.PairBatch(up, uq, vp, vq))
    s_p2, s_q2 = (t_.g_pp * t_.var_p).item(), (t_.g_qq * t_.var_q).item()
    assert t_.rho(up).item() == pytest.approx(s_q2 / (s_p2 + s_q2), abs=0.01)
    assert t_.rho(up).item() < 0.5
