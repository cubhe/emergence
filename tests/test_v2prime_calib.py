"""Tests of scripts/p0b_v2prime_calib.py helpers (PLAN 2m)."""
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import analyze_p0b as ab  # noqa: E402
import p0b_v2prime_calib as vc  # noqa: E402


def test_multi_partial_single_covariate_matches_partial_spearman():
    rng = np.random.default_rng(0)
    z = rng.normal(size=300)
    x = z + rng.normal(size=300)
    y = z + 0.5 * x + rng.normal(size=300)
    assert abs(vc.multi_partial(x, y, [z]) - ab.partial_spearman(x, y, z)) < 1e-12


def test_multi_partial_removes_shared_covariates():
    rng = np.random.default_rng(1)
    z1, z2 = rng.normal(size=(2, 2000))
    x = z1 + z2 + rng.normal(size=2000)
    y = z1 + z2 + rng.normal(size=2000)
    assert vc.multi_partial(x, y, [z1]) > 0.3           # z2 still shared
    assert abs(vc.multi_partial(x, y, [z1, z2])) < 0.15  # only the rank nonlinearity is left


def test_multi_partial_constant_covariate_is_dropped():
    rng = np.random.default_rng(3)
    x, y, z = rng.normal(size=(3, 200))
    assert abs(vc.multi_partial(x, y, [z, np.ones(200)]) - vc.multi_partial(x, y, [z])) < 1e-12


def test_perm_null_equals_direct_recomputation():
    rng = np.random.default_rng(2)
    z = rng.normal(size=(2, 150))
    x, y = rng.normal(size=(2, 150))
    r1, r2 = np.random.default_rng(5), np.random.default_rng(5)
    null = vc.perm_null(x, y, list(z), r1, 4)
    perms = np.stack([r2.permutation(150) for _ in range(4)], 1)
    q = vc.basis(list(z), 150)
    ex = rankdata(x) - q @ (q.T @ rankdata(x))
    ey = rankdata(y) - q @ (q.T @ rankdata(y))
    for i in range(4):
        # Freedman-Lane: permute y's rank residuals, residualise again, correlate with x's residuals
        e = ey[perms[:, i]]
        e = e - q @ (q.T @ e)
        direct = (ex @ e) / np.sqrt((ex @ ex) * (e @ e))
        assert abs(null[i] - direct) < 1e-12
    assert np.all(np.abs(null) <= 1)
