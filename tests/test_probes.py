"""Ridge from fold moments and cross-fitted token R^2 against direct numpy computations."""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.probes import FoldMoments, ridge_r2  # noqa: E402
from emergence.token_stats import TokenConditionalSums  # noqa: E402


def _np_ridge_r2(Xf, yf, Xe, ye, lam, drop=None):
    keep = np.ones(Xf.shape[1], bool)
    if drop is not None:
        keep[drop] = False
    mx, sd, my = Xf.mean(0), Xf.std(0), yf.mean()
    Zf = (Xf[:, keep] - mx[keep]) / sd[keep]
    R = Zf.T @ Zf / len(Zf)
    r = Zf.T @ (yf - my) / len(Zf)
    w = np.linalg.solve(R + lam * np.eye(keep.sum()), r) if lam > 0 else np.linalg.lstsq(R, r, rcond=None)[0]
    pred = my + ((Xe[:, keep] - mx[keep]) / sd[keep]) @ w
    return 1 - np.mean((ye - pred) ** 2) / np.var(ye)


def test_ridge_from_moments_matches_numpy():
    rng = np.random.default_rng(0)
    n, p, q = 8000, 12, 3
    X = rng.standard_normal((n, p)) @ rng.standard_normal((p, p)) + 3.0
    Y = X[:, :4] @ rng.standard_normal((4, q)) + rng.standard_normal((n, q))
    Y[:, 2] = 2 * X[:, 5] + 0.5 * rng.standard_normal(n)   # target 2 is mostly feature 5
    fold = rng.integers(0, 4, n)
    fm = FoldMoments(4, p, q, "cpu", total_device="cpu", flush_every=3)
    for idx in np.array_split(np.arange(n), 9):
        fm.update(torch.from_numpy(X[idx]).float(), torch.from_numpy(Y[idx]).float(), torch.from_numpy(fold[idx]))
    fit, ev = fm.pooled([0, 1]), fm.pooled([2])
    lams = [0.0, 1e-6, 1e-2, 1.0]
    exclude = torch.tensor([-1, -1, 5])
    res = ridge_r2(fit, ev, lams, exclude)
    f, e = np.isin(fold, [0, 1]), fold == 2
    for li, lam in enumerate(lams):
        for j in range(q):
            ref = _np_ridge_r2(X[f], Y[f, j], X[e], Y[e, j], lam)
            np.testing.assert_allclose(res["r2"][li, j].item(), ref, atol=2e-4)
            ref = _np_ridge_r2(X[f], Y[f, j], X[e], Y[e, j], lam, drop=5 if j == 2 else None)
            np.testing.assert_allclose(res["r2_excl"][li, j].item(), ref, atol=2e-4)
    rho2 = res["rho2_excl"]
    # best single feature for target 2 cannot be feature 5 (excluded)
    c = [abs(np.corrcoef(X[f, k], Y[f, 2])[0, 1]) if k != 5 else 0 for k in range(p)]
    kbest = int(np.argmax(c))
    np.testing.assert_allclose(rho2[2].item(), np.corrcoef(X[e, kbest], Y[e, 2])[0, 1] ** 2, atol=2e-4)


def test_dead_feature_is_dropped():
    rng = np.random.default_rng(3)
    n, p = 6000, 6
    X = rng.standard_normal((n, p))
    X[:, 2] = 4.0                                    # dead (constant) feature
    Y = (X[:, :2] @ np.array([[1.0], [-2.0]])) + rng.standard_normal((n, 1))
    fold = rng.integers(0, 2, n)
    fm = FoldMoments(2, p, 1, "cpu", total_device="cpu")
    fm.update(torch.from_numpy(X).float(), torch.from_numpy(Y).float(), torch.from_numpy(fold))
    res = ridge_r2(fm.pooled([0]), fm.pooled([1]), [0.0, 1.0], torch.tensor([2]))
    assert not res["singular_lambda0"]
    keep = [0, 1, 3, 4, 5]
    f, e = fold == 0, fold == 1
    ref = _np_ridge_r2(X[f][:, keep], Y[f, 0], X[e][:, keep], Y[e, 0], 0.0)
    np.testing.assert_allclose(res["r2"][0, 0].item(), ref, atol=2e-4)
    np.testing.assert_allclose(res["r2_excl"][0, 0].item(), ref, atol=2e-4)


def test_crossfit_token_r2_matches_numpy():
    rng = np.random.default_rng(1)
    vocab, n, k = 50, 20000, 20.0
    ids = rng.integers(0, vocab, n)
    half = rng.integers(0, 2, n)
    f = rng.standard_normal(vocab)
    x = (f[ids] + rng.standard_normal(n) + 7.0).astype(np.float32)[:, None]
    acc = TokenConditionalSums(vocab, 1, "cpu")
    for idx in np.array_split(np.arange(n), 5):
        acc.update(torch.from_numpy(ids[idx]), torch.from_numpy(half[idx]), torch.from_numpy(x[idx]))
    got = acc.crossfit_r2(k=k).item()
    xs = x[:, 0].astype(np.float64)
    r2 = []
    for h, h2 in ((0, 1), (1, 0)):
        a, b = half == h, half == h2
        mu = xs[a].mean()
        m = (np.bincount(ids[a], weights=xs[a], minlength=vocab) + k * mu) / (np.bincount(ids[a], minlength=vocab) + k)
        r2.append(1 - np.mean((xs[b] - m[ids[b]]) ** 2) / np.var(xs[b]))
    np.testing.assert_allclose(got, np.mean(r2), atol=1e-6)
    assert 0.4 < got < 0.6  # Var(f) = 1 of total 2
