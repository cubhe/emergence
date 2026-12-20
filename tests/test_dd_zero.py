"""Synthetic CPU checks for last-layer zero ablation, collapse and calibration."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pytest
import torch
import torch.nn.functional as F

from emergence.model import ModelConfig, Transformer
from emergence.dd_core import measure, calibrate, collapse

DOMAINS = [np.random.default_rng(s).integers(0, 31, size=(3, 128), dtype=np.int64) for s in (11, 22)]
GROUPS = [(0,), (4,), (0, 4)]


@pytest.fixture(params=[[8], [4, 4]], ids=["one_block", "two_blocks"])
def model(request):
    m = Transformer(ModelConfig(vocab_size=31, d_model=16, n_layers=2, n_heads=2, d_ff=8, ctx=128,
                                ffn_blocks=[[8], request.param]))
    m.init_weights(torch.Generator().manual_seed(7))
    return m.eval().requires_grad_(False)


def arr(x):
    """Convert tensor or array-like to float64 numpy."""
    return np.asarray(x.detach().cpu() if torch.is_tensor(x) else x, dtype=np.float64)


def forward(model, t, edit=None, grad=False):
    """Full forward with the last FFN recomputed from GELU activations h."""
    keep = []

    def hook(mod, inp, out):
        w, b, v = mod.weights()
        h = F.gelu(F.linear(inp[0], w, b))
        if grad:
            h.requires_grad_(True)
        if edit is not None:
            h = edit(h.clone())
        keep.append(h)
        return F.linear(h, v, mod.down_b)

    handle = model.blocks[-1].ffn.register_forward_hook(hook)
    try:
        return model(t[:, :127]), keep[0]
    finally:
        handle.remove()


def nll(logits, t, reduction="none"):
    """Cross entropy of positions 63:127 predicting tokens 64:128."""
    return F.cross_entropy(logits[:, 63:127].transpose(1, 2), t[:, 64:128], reduction=reduction)


def doc_loss(model, docs, edit=None):
    """Per-document mean NLL under an optional activation edit."""
    t = torch.as_tensor(docs)
    with torch.no_grad():
        logits, _ = forward(model, t, edit)
    return arr(nll(logits, t).mean(1))


def zero(idx):
    def edit(h):
        h[..., list(idx)] = 0.0
        return h
    return edit


def merge(parents):
    def edit(h):
        for j in parents:
            m = (h[..., j] + h[..., j + 4]) / 2
            h[..., j] = m
            h[..., j + 4] = m
        return h
    return edit


def test_zero_and_collapse_match_full_forward(model):
    docs = DOMAINS[0]
    cal = calibrate(model, DOMAINS, "cpu", batch_size=2)
    out = measure(model, docs, GROUPS, cal["mean"], "cpu", batch_size=2, chunk=2)
    base, deltas = arr(out[0]), arr(out[1])
    ref_base = doc_loss(model, docs)
    ref = np.stack([doc_loss(model, docs, zero(g)) for g in GROUPS], 1)
    np.testing.assert_allclose(base, ref_base, atol=2e-6, rtol=0)
    np.testing.assert_allclose(deltas + base[:, None], ref, atol=2e-6, rtol=0)
    col = arr(collapse(model, docs, [[0, 2], []], "cpu", batch_size=2))
    ref_c = np.stack([ref_base, doc_loss(model, docs, merge([0, 2])), ref_base], 1)
    np.testing.assert_allclose(col, ref_c, atol=2e-6, rtol=0)


def test_calibrate_matches_autograd(model):
    cal = calibrate(model, DOMAINS, "cpu", batch_size=2)
    hs, proxy = [], []
    for d in DOMAINS:
        t = torch.as_tensor(d)
        logits, h = forward(model, t, grad=True)
        (g,) = torch.autograd.grad(nll(logits, t, "sum"), h)
        proxy.append(arr((-g * h).detach()[:, 63:127]).mean((0, 1)))
        hs.append(arr(h.detach()[:, 63:127]).reshape(-1, 8))
    H, v = np.concatenate(hs), arr(model.blocks[-1].ffn.weights()[2])
    rms = [np.sqrt(np.mean((H[:, j] - H[:, j + 4]) ** 2)) * np.linalg.norm(v[:, j] - v[:, j + 4]) / 2
           for j in range(4)]
    ref = {"proxy": np.stack(proxy), "mean": H.mean(0), "freq": (H > 0).mean(0),
           "std": H.std(0), "rms": np.array(rms), "norm": np.linalg.norm(v, axis=0)}
    for k, r in ref.items():
        np.testing.assert_allclose(arr(cal[k]), r, atol=1e-6, rtol=0, err_msg=k)
