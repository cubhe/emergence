"""Tests of scripts/p0b_merge.py helpers (PLAN 2k) on a tiny model (CPU)."""
import sys
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import p0b_merge as pm  # noqa: E402
from emergence import merge as mg  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402


def tiny():
    torch.manual_seed(0)
    cfg = ModelConfig(vocab_size=97, d_model=16, n_layers=3, n_heads=2, d_ff=8, ctx=32)
    m = Transformer(cfg)
    m.init_weights(torch.Generator().manual_seed(1))
    with torch.no_grad():
        for p in m.parameters():
            p.add_(0.05 * torch.randn_like(p))
    return m.eval()


def test_shift_terms_match_direct_computation():
    g = torch.Generator().manual_seed(0)
    z = 3 * torch.randn(5, 2000, generator=g, dtype=torch.float64)
    y = torch.tensor([0, 3, 5, 1000, 1999])
    p = torch.softmax(z, -1)
    lp = torch.log_softmax(z, -1)
    for scale in (1.0, 1e-1, 1e-3, 1e-5):
        dz = scale * torch.randn(5, 2000, generator=g, dtype=torch.float64)
        lq = torch.log_softmax(z - dz, -1)
        kl_ref = (p * (lp - lq)).sum(-1)
        nll_ref = -lq.gather(1, y[:, None])[:, 0] + lp.gather(1, y[:, None])[:, 0]
        # the float64 reference (difference of two log-softmaxes) itself loses ~1e-15 absolute per element
        ref_tol = 1e-9 if scale >= 1e-3 else 1e-4
        for dtype, rtol in ((torch.float64, ref_tol), (torch.float32, max(ref_tol, 1e-4))):
            nll, kl = pm.shift_terms(dz.to(dtype), p.to(dtype), y)
            assert torch.allclose(kl, kl_ref, rtol=rtol, atol=0), (scale, dtype, kl, kl_ref)
            assert torch.allclose(nll, nll_ref, rtol=rtol, atol=1e-6 * scale), (scale, dtype)
            assert (kl >= 0).all()


@torch.no_grad()
def costs_direct(model, tokens, layer, dy_fn):
    """NLL change and KL per document by a plain float64 forward with the FFN output of a layer changed."""
    model = model.double()
    ids = torch.as_tensor(tokens, dtype=torch.long)
    out_n, out_k = [], []
    for change in (False, True):
        x = model.embed(ids[:, :-1])
        for l, blk in enumerate(model.blocks):
            x = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
            xn = blk.ln2(x)
            y = blk.ffn(xn)
            if change and l == layer:
                y = y + dy_fn(mg.with_bias(xn))
            x = x + y
        lp = torch.log_softmax(F.linear(model.ln_f(x), model.embed.weight), -1)
        out_n.append(-lp.gather(2, ids[:, 1:, None])[..., 0])
        out_k.append(lp)
    model.float()
    kl = (out_k[0].exp() * (out_k[0] - out_k[1])).sum(-1)
    return (out_n[1] - out_n[0]).mean(1).numpy(), kl.mean(1).numpy()


def test_eval_costs_against_direct_forward():
    model = tiny()
    rng = np.random.default_rng(0)
    tokens = rng.integers(0, 97, size=(5, 12))
    layer, p, q = 1, 2, 5
    u, v = pm.ffn_weights(model, layer)
    up, uq, vp, vq = u[p], u[q], v[p], v[q]
    us, vs, c = 0.5 * (up + uq), vp + vq, 0.01 * torch.ones_like(vp)
    mean_p, mean_q = torch.tensor(0.1), torch.tensor(-0.05)
    merges = [dict(layer=layer, kind="merge", up=up, uq=uq, vp=vp, vq=vq, us=us, vs=vs, c=c),
              dict(layer=layer, kind="ablate", up=up, uq=uq, vp=vp, vq=vq, mean_p=mean_p, mean_q=mean_q)]
    with torch.no_grad():
        x = model.embed(torch.as_tensor(tokens[:, :-1]))
        for blk in model.blocks:
            x = blk(x, model.rope_cos, model.rope_sin)
        clean = pm.head_nll(model, x, torch.as_tensor(tokens[:, 1:])).numpy().astype(np.float64)
    merges = [{k: (v.detach() if torch.is_tensor(v) else v) for k, v in m.items()} for m in merges]
    d_nll, d_kl, check = pm.eval_costs(model, tokens, merges, clean, torch.device("cpu"), batch=2, head_rows=7)
    assert check["max_abs"] == 0.0
    fns = [lambda xt: mg.merge_delta(xt, *(t.detach().double() for t in (up, uq, vp, vq, us, vs, c))),
           lambda xt: mg.ablate_delta(xt, *(t.detach().double() for t in (up, uq, vp, vq, mean_p, mean_q)))]
    for i, fn in enumerate(fns):
        n_ref, k_ref = costs_direct(model, tokens, layer, fn)
        assert np.allclose(d_nll[i], n_ref, atol=2e-6), (d_nll[i], n_ref)
        assert np.allclose(d_kl[i], k_ref, rtol=1e-3, atol=1e-8), (d_kl[i], k_ref)


def test_zero_change_gives_zero_costs():
    model = tiny()
    tokens = np.random.default_rng(1).integers(0, 97, size=(3, 10))
    u, v = pm.ffn_weights(model, 2)
    z = torch.zeros_like(v[0])
    merges = [dict(layer=2, kind="merge", up=u[0], uq=u[0], vp=v[0], vq=z, us=u[0], vs=v[0], c=z)]
    with torch.no_grad():
        x = model.embed(torch.as_tensor(tokens[:, :-1]))
        for blk in model.blocks:
            x = blk(x, model.rope_cos, model.rope_sin)
        clean = pm.head_nll(model, x, torch.as_tensor(tokens[:, 1:])).numpy().astype(np.float64)
    d_nll, d_kl, _ = pm.eval_costs(model, tokens, merges, clean, torch.device("cpu"))
    assert np.abs(d_nll).max() < 1e-12 and np.abs(d_kl).max() < 1e-12


def test_folds_and_partner_rules():
    f = pm.folds(30, 5)
    assert set(f["screen"] % 3) == {0} and set(f["fit"] % 3) == {1} and list(f["eval"]) == [2, 5, 8, 11, 14]
    st = dict(freq=np.array([0.5, 0.5, 0.005, 0.5, 0.5]), s=np.array([1.0, 1.0, 1.0, 0.1, 1.0]),
              corr=np.array([[1, .9, .95, .99, .5]] * 5, dtype=float))
    ok = pm.valid_partner(st, 0)
    assert ok.tolist() == [True, True, False, False, True]      # 2: rate < 1%; 3: secondary < 0.2
    assert pm.nearest(st, 0, (0, 1)) == 4
