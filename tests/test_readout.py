"""Tests of src/emergence/readout.py (PLAN 2l)."""
import sys
from pathlib import Path

import numpy as np
import torch
from scipy import stats as ss

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence import readout as ro  # noqa: E402


def roc_auc_score(y, s):
    """Brute-force P(s_pos > s_neg) + P(=) / 2."""
    y = np.asarray(y, dtype=bool)
    d = np.asarray(s)[y][:, None] - np.asarray(s)[~y][None, :]
    return float((d > 0).mean() + 0.5 * (d == 0).mean())


def test_average_ranks_match_scipy_with_ties():
    rng = np.random.default_rng(0)
    x = rng.integers(0, 5, size=(50, 7)).astype(np.float32)
    r = ro.average_ranks(torch.as_tensor(x)).numpy()
    for j in range(7):
        assert np.allclose(r[:, j], ss.rankdata(x[:, j]))


def test_auc_matches_sklearn():
    rng = np.random.default_rng(1)
    x = rng.normal(size=(300, 9)).astype(np.float32)
    x[:, 3] = np.round(x[:, 3])                     # ties
    y = rng.random(300) < 0.3
    x[y, 0] += 1.0
    a = ro.auc(torch.as_tensor(x), torch.as_tensor(y), chunk=4).numpy()
    for j in range(9):
        assert abs(a[j] - roc_auc_score(y, x[:, j])) < 1e-12


def test_pick_orientation_and_subset():
    a = torch.tensor([0.5, 0.2, 0.7, 0.55], dtype=torch.float64)
    assert ro.pick(a) == (1, -1)
    assert ro.pick(a, torch.tensor([0, 2, 3])) == (2, 1)


def test_weighted_auc_unit_weights_and_duplicates():
    rng = np.random.default_rng(2)
    s = np.round(rng.normal(size=200), 1)
    y = rng.random(200) < 0.4
    w = np.ones((1, 200))
    assert abs(ro.weighted_auc(s, y, w)[0] - roc_auc_score(y, s)) < 1e-12
    k = rng.integers(0, 3, size=200).astype(float)          # integer weights = duplicated rows
    rep = np.repeat(np.arange(200), k.astype(int))
    if y[rep].any() and (~y[rep]).any():
        assert abs(ro.weighted_auc(s, y, k[None])[0] - roc_auc_score(y[rep], s[rep])) < 1e-12


def test_logistic_probe_separates_linear_signal():
    g = torch.Generator().manual_seed(0)
    xc, xe = torch.randn(2000, 20, generator=g), torch.randn(1000, 20, generator=g)
    beta = torch.zeros(20)
    beta[:3] = 2.0
    yc = (xc @ beta + 0.5 * torch.randn(2000, generator=g)) > 0
    ye = (xe @ beta + 0.5 * torch.randn(1000, generator=g)) > 0
    fold = torch.arange(2000) % 2
    res = ro.logistic_probe(xc, yc, fold, xe)
    assert float(ro.auc(res["scores"][:, None], ye)[0]) > 0.95
