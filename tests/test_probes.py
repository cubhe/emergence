"""Ridge from fold moments and cross-fitted token R^2 against direct numpy computations."""
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.probes import FoldMoments, _ols_rank_deficient, ridge_r2  # noqa: E402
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


def test_indefinite_R_is_projected_for_positive_lambda():
    rng = np.random.default_rng(7)
    n, p = 6000, 6
    X = rng.standard_normal((n, p))
    X[:, 3] = X[:, 0] + X[:, 1]                      # exactly collinear: R has a zero eigenvalue
    Y = X[:, :3] @ np.array([[1.0, 0.0], [0.5, 1.0], [-1.0, 2.0]]) + rng.standard_normal((n, 2))
    f, e = np.arange(n) < n // 2, np.arange(n) >= n // 2
    def mom(Xs, Ys):
        mx, my = Xs.mean(0), Ys.mean(0)
        c = lambda a, b: (a - a.mean(0)).T @ (b - b.mean(0)) / len(a)
        return {k: torch.from_numpy(np.asarray(v)) for k, v in
                {"n": float(len(Xs)), "mx": mx, "my": my, "cxx": c(Xs, Xs), "cxy": c(Xs, Ys), "vy": Ys.var(0)}.items()}
    fit, ev = mom(X[f], Y[f]), mom(X[e], Y[e])
    null = np.array([1.0, 1.0, 0, -1.0, 0, 0]) / np.sqrt(3)
    fit["cxx"] = fit["cxx"] - torch.from_numpy(1e-4 * np.outer(null, null))   # rounding-like negative eigenvalue
    lams = [1e-6, 1e-2, 1.0]
    res = ridge_r2(fit, ev, lams, torch.tensor([3, -1]))
    assert res["min_eig"] < 0 and 1e-6 in res["psd_projected"] and 1.0 not in res["psd_projected"]
    cxx, cxy = fit["cxx"].numpy(), fit["cxy"].numpy()
    sd = np.sqrt(np.diag(cxx))
    R, r = cxx / np.outer(sd, sd), cxy / sd[:, None]
    ev_, V = np.linalg.eigh(R)
    for li, lam in enumerate(lams):
        Rl = (V * np.clip(ev_, 0, None)) @ V.T if lam in res["psd_projected"] else R
        A = Rl + lam * np.eye(p)
        for j, drop in ((0, 3), (1, None)):
            for key, dr in (("r2", None), ("r2_excl", drop)):
                keep = np.ones(p, bool)
                if dr is not None:
                    keep[dr] = False
                w = np.zeros(p)
                w[keep] = np.linalg.solve(A[np.ix_(keep, keep)], r[keep, j])
                pred = fit["my"].numpy()[j] + (X[e] - fit["mx"].numpy()) @ (w / sd)
                ref = 1 - np.mean((Y[e, j] - pred) ** 2) / Y[e, j].var()
                np.testing.assert_allclose(res[key][li, j].item(), ref, atol=1e-8)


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


def _mom64(Xs, Ys):
    """Fit / eval moments in float64 straight from data (no float32 accumulation)."""
    c = lambda a, b: (a - a.mean(0)).T @ (b - b.mean(0)) / len(a)
    return {k: torch.from_numpy(np.asarray(v)) for k, v in
            {"n": float(len(Xs)), "mx": Xs.mean(0), "my": Ys.mean(0), "cxx": c(Xs, Xs), "cxy": c(Xs, Ys),
             "vy": Ys.var(0)}.items()}


def test_duplicate_feature_lambda0_excl_is_refit():
    """Codex case: feature 1 duplicates feature 0 and y = x0. Removing either copy leaves the other, so the
    refit still has R^2 = 1 (the pseudo-inverse branch with the rank-one removal formula gave ~0)."""
    rng = np.random.default_rng(0)
    n, p = 4000, 5
    X = rng.standard_normal((n, p)) * rng.uniform(0.1, 10, p) + rng.uniform(-5, 5, p)
    X[:, 1] = X[:, 0]
    Y = np.c_[X[:, 0], X[:, 0], X[:, 0] + X[:, 2]]
    fold = rng.integers(0, 2, n)
    fm = FoldMoments(2, p, 3, "cpu", total_device="cpu")
    fm.update(torch.from_numpy(X).float(), torch.from_numpy(Y).float(), torch.from_numpy(fold))
    res = ridge_r2(fm.pooled([0]), fm.pooled([1]), [0.0], torch.tensor([0, 1, 2]))
    assert res["singular_lambda0"]
    np.testing.assert_allclose(res["r2"][0].numpy(), 1.0, atol=1e-5)
    np.testing.assert_allclose(res["r2_excl"][0, :2].numpy(), 1.0, atol=1e-5)
    f, e = fold == 0, fold == 1
    # target 2 without feature 2: a refit on the remaining features with one copy of the duplicate
    ref = _np_ridge_r2(X[f][:, [0, 3, 4]], Y[f, 2], X[e][:, [0, 3, 4]], Y[e, 2], 0.0)
    np.testing.assert_allclose(res["r2_excl"][0, 2].item(), ref, atol=2e-4)


def test_rank_deficient_lambda0_matches_bruteforce_refit():
    """lambda = 0 with exact dependencies (a duplicate, an affine combination, a dead feature): r2 and every
    r2_excl equal an explicit least-squares refit on the data without the excluded feature."""
    rng = np.random.default_rng(11)
    n, p = 3000, 8
    X = rng.standard_normal((n, p)) * rng.uniform(0.5, 3, p) + rng.uniform(-2, 2, p)
    X[:, 5] = X[:, 0]                                    # duplicate
    X[:, 6] = X[:, 1] - 2 * X[:, 2] + 3                  # affine combination
    X[:, 7] = 1.5                                        # dead
    noise = 0.3 * rng.standard_normal((n, 7))
    Y = np.c_[X[:, 0], X[:, 0], X[:, 1] + X[:, 2], X[:, 1] + X[:, 2], X[:, 3], X[:, 4] + X[:, 6], X[:, 3]] + noise
    exclude = np.array([0, 5, 1, 6, 3, -1, 7])
    f, e = np.arange(n) < n // 2, np.arange(n) >= n // 2
    res = ridge_r2(_mom64(X[f], Y[f]), _mom64(X[e], Y[e]), [0.0], torch.from_numpy(exclude))
    assert res["singular_lambda0"]
    mx, sd = X[f].mean(0), X[f].std(0)

    def refit(j, drop):
        keep = [k for k in range(p) if k != drop and sd[k] > 1e-12]
        Zf, Ze = (X[f][:, keep] - mx[keep]) / sd[keep], (X[e][:, keep] - mx[keep]) / sd[keep]
        w = np.linalg.lstsq(Zf, Y[f, j] - Y[f, j].mean(), rcond=None)[0]
        pred = Y[f, j].mean() + Ze @ w
        return 1 - np.mean((Y[e, j] - pred) ** 2) / Y[e, j].var()

    for j in range(len(exclude)):
        np.testing.assert_allclose(res["r2"][0, j].item(), refit(j, None), atol=1e-9)
        np.testing.assert_allclose(res["r2_excl"][0, j].item(), refit(j, exclude[j]), atol=1e-9)
    # removing one copy of a duplicate, or one member of the combination, keeps the fit; the others do not
    assert res["r2_excl"][0, 0] > 0.9 and res["r2_excl"][0, 1] > 0.9 and res["r2_excl"][0, 2] > 0.9
    assert res["r2_excl"][0, 4] < 0.1


def test_rank_deficient_path_on_full_rank_equals_cholesky():
    """The rank-deficient solver on a full-rank R reduces to the Cholesky path (B = all, D empty)."""
    rng = np.random.default_rng(5)
    n, p, q = 4000, 10, 6
    X = rng.standard_normal((n, p)) @ rng.standard_normal((p, p))
    Y = X[:, :3] @ rng.standard_normal((3, q)) + rng.standard_normal((n, q))
    m = _mom64(X, Y)
    sd = m["cxx"].diagonal().sqrt()
    R, r = m["cxx"] / sd[:, None] / sd[None, :], m["cxy"] / sd[:, None]
    js, i = torch.arange(q), torch.tensor([0, 3, 9, 2, 2, 7])
    w, w_ex = _ols_rank_deficient(R, r, p * 2.2e-16, i, js)
    A_inv = torch.cholesky_inverse(torch.linalg.cholesky(R))
    w0 = A_inv @ r
    w1 = w0.clone()
    w1 -= A_inv[:, i] * (w0[i, js] / A_inv[i, i])[None, :]
    w1[i, js] = 0.0
    assert (w - w0).abs().max() < 1e-10 and (w_ex - w1).abs().max() < 1e-10


# r2 / r2_excl of the data below from ridge_r2 before the rank-deficient change (v2.4 code, full-rank path)
_R2_OLD = [[0.9863181526243036, 0.8926440850885999, 0.8403496553784453],
           [0.9863182395489463, 0.8926450450840941, 0.8403510446332119],
           [0.9861713497090834, 0.8928429620404897, 0.8401638436266432],
           [0.8048016738278883, 0.7913835547361696, 0.7037004072396751]]
_R2_EXCL_OLD = [[0.9820081946823692, 0.8926440850885999, 0.8404386972421812],
                [0.9820078874364508, 0.8926450450840941, 0.8404388732967676],
                [0.9649281493614367, 0.8928429620404897, 0.8396969226405472],
                [0.48335392357251705, 0.7913835547361696, 0.6945795502820618]]


def test_full_rank_unchanged_from_previous_implementation():
    """Full-rank random data: lambda = 0 and lambda > 0 take the unchanged Cholesky path (no singular flag)
    and reproduce the previous implementation's values (frozen above) to < 1e-10."""
    rng = np.random.default_rng(2024)
    n, p, q = 2000, 6, 3
    X = rng.standard_normal((n, p)) @ rng.standard_normal((p, p)) + rng.uniform(-3, 3, p)
    Y = X[:, :3] @ rng.standard_normal((3, q)) + rng.standard_normal((n, q))
    f, e = np.arange(n) < 1200, np.arange(n) >= 1200
    res = ridge_r2(_mom64(X[f], Y[f]), _mom64(X[e], Y[e]), [0.0, 1e-6, 1e-2, 1.0], torch.tensor([2, -1, 4]))
    assert not res["singular_lambda0"] and res["psd_projected"] == []
    np.testing.assert_allclose(res["r2"].numpy(), _R2_OLD, rtol=0, atol=1e-10)
    np.testing.assert_allclose(res["r2_excl"].numpy(), _R2_EXCL_OLD, rtol=0, atol=1e-10)


def _projected(R):
    lam, U = np.linalg.eigh(R)
    return (U * np.clip(lam, 0, None)) @ U.T, lam[0]


@pytest.mark.parametrize("delta, b", [(1e-7, 1e-3), (1e-6, 1e-3), (1e-5, 1e-2)])
def test_indefinite_R_lambda0_equals_projected_exact_solution(delta, b):
    """Neon R6/N1 case: lambda = 0 with an R that has a small negative eigenvalue (float32 partial sums). Features
    x0, x1, x2 = 0.8 x0 + b x1, x3; target 0 is x1 and excludes it, so the refit must recover x1 through x2,
    whose residual variance given x0 (~b^2) is far above the rank tolerance but not far above |eigenvalue|.
    Fed to pstrf unprojected, the negative residual variance cancelled it and r2_excl fell to ~0.13 instead of
    0.99. The moments are built so that the exact solution for the projected R is unique: the fit
    cross-covariances lie in its range and the eval moments are the projected fit moments."""
    Sig = np.array([[1.0, 0.3, 0.0], [0.3, 1.0, 0.2], [0.0, 0.2, 1.0]])     # base variables z0, z1, z3
    T_ = np.array([[1, 0, 0], [0, 1, 0], [0.8, b, 0], [0, 0, 1.0]])         # features from base
    cxx0 = T_ @ Sig @ T_.T
    null = np.linalg.eigh(cxx0)[1][:, 0]
    cxx = cxx0 - delta * np.outer(null, null)                                 # one eigenvalue -delta
    ty = np.array([[0, 1, 0], [1, 0, 1.0]]).T                                 # targets z1, z0 + z3
    vy = np.diag(ty.T @ Sig @ ty) + 0.01
    sd = np.sqrt(np.diag(cxx))
    R = cxx / np.outer(sd, sd)
    Rp, min_eig = _projected(R)
    v = np.linalg.eigh(R)[1][:, 0]
    r = (T_ @ Sig @ ty) / sd[:, None]
    r -= np.outer(v, v @ r)
    t = lambda x: torch.from_numpy(np.asarray(x, dtype=np.float64))
    fit = {"n": t(1e3), "mx": t(np.zeros(4)), "my": t(np.zeros(2)), "cxx": t(cxx), "cxy": t(r * sd[:, None]),
           "vy": t(vy)}
    ev = fit | {"cxx": t(Rp * np.outer(sd, sd))}
    res = ridge_r2(fit, ev, [0.0, 1e-2], torch.tensor([1, -1]))
    assert min_eig < 0 and res["singular_lambda0"] and res["psd_projected"] == [0.0]
    np.testing.assert_allclose(res["min_eig"], min_eig, rtol=1e-6)

    def exact(j, drop):
        keep = [k for k in range(4) if k != drop]
        A = Rp[np.ix_(keep, keep)]
        return r[keep, j] @ np.linalg.pinv(A, rcond=1e-12, hermitian=True) @ r[keep, j] / vy[j]

    for key in ("r2", "r2_excl"):
        assert torch.isfinite(res[key]).all()
    for j, drop in ((0, 1), (1, None)):
        np.testing.assert_allclose(res["r2"][0, j].item(), exact(j, None), rtol=0, atol=1e-8)
        np.testing.assert_allclose(res["r2_excl"][0, j].item(), exact(j, drop), rtol=0, atol=1e-8)
    assert res["r2_excl"][0, 0] > 0.98                                       # x1 recovered through x2


def test_float32_moments_indefinite_lambda0_projected():
    """The same through FoldMoments: float32 partial sums of exactly dependent features leave R with an eigenvalue
    of about -1e-7 for some seeds; the first such seed is used. r2_excl of target 0 (x1 removed; then R_p minus x1
    is invertible, so the solution is unique) and r2 (x2, the copy pstrf drops, removed) equal the exact solutions
    for the projected R computed here in float64; before projection was added they differed by up to 0.08."""
    for seed in range(40):
        rng = np.random.default_rng(seed)
        n = 20000
        Z = rng.standard_normal((n, 3))
        Z[:, 1] += 0.3 * Z[:, 0]
        X = (np.c_[Z[:, 0], Z[:, 1], 0.8 * Z[:, 0] + 1e-3 * Z[:, 1], Z[:, 2]] * np.array([1.0, 2.0, 0.5, 3.0])
             + np.array([1.0, -2.0, 0.5, 4.0]))
        Y = np.c_[Z[:, 1], Z[:, 0] + Z[:, 2]] + 0.1 * rng.standard_normal((n, 2))
        fold = rng.integers(0, 2, n)
        fm = FoldMoments(2, 4, 2, "cpu", total_device="cpu", flush_every=3)
        for idx in np.array_split(np.arange(n), 9):
            fm.update(torch.from_numpy(X[idx]).float(), torch.from_numpy(Y[idx]).float(), torch.from_numpy(fold[idx]))
        fit, ev = fm.pooled([0]), fm.pooled([1])
        cxx, cxy = fit["cxx"].numpy(), fit["cxy"].numpy()
        sd = np.sqrt(np.diag(cxx))
        R, r = cxx / np.outer(sd, sd), cxy / sd[:, None]
        if int(torch.linalg.cholesky_ex(torch.from_numpy(R))[1]) != 0 and np.linalg.eigvalsh(R)[0] < 0:
            break
    else:
        pytest.fail("no seed gave an indefinite R")
    res = ridge_r2(fit, ev, [0.0], torch.tensor([1, -1]))
    Rp, min_eig = _projected(R)
    assert res["singular_lambda0"] and res["psd_projected"] == [0.0] and res["min_eig"] < 0
    dmx, dmy = (ev["mx"] - fit["mx"]).numpy(), (ev["my"] - fit["my"]).numpy()
    ezz, ezy = ev["cxx"].numpy() + np.outer(dmx, dmx), ev["cxy"].numpy() + np.outer(dmx, dmy)
    eyy, vy = ev["vy"].numpy() + dmy ** 2, ev["vy"].numpy()

    def exact(drop):
        keep = [k for k in range(4) if k != drop]
        w = np.zeros((4, 2))
        w[keep] = np.linalg.solve(Rp[np.ix_(keep, keep)], r[keep])
        u = w / sd[:, None]
        return 1 - (eyy - 2 * (u * ezy).sum(0) + (u * (ezz @ u)).sum(0)) / vy

    assert torch.isfinite(res["r2"]).all() and torch.isfinite(res["r2_excl"]).all()
    np.testing.assert_allclose(res["r2_excl"][0, 0].item(), exact(1)[0], rtol=0, atol=1e-6)
    np.testing.assert_allclose(res["r2"][0].numpy(), exact(2), rtol=0, atol=1e-6)
    np.testing.assert_allclose(res["r2_excl"][0, 1].item(), res["r2"][0, 1].item(), rtol=0, atol=0)
