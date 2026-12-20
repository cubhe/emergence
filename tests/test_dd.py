"""Synthetic CPU tests for the registered domain dissociation contrasts."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.dd_stats import (  # noqa: E402
    bootstrap_delta, holm, select, stratified, test_pair as pair_test,
    effective_pairs, matched_controls,
)


def test_select_ranking_roles_and_fixed_ids():
    p = np.ones((2, 4))
    c = np.array([[0, 1, 0, -1, 1, 0, 0, -1],
                  [1, 0, 0, -1, 0, 1, 0, -1]], dtype=float)
    ids, xy, scores = select(p, c, k=4)
    np.testing.assert_array_equal(ids, [0, 1, 2, 3])
    np.testing.assert_array_equal(xy, [[4, 0], [1, 5], [2, 6], [3, 7]])
    np.testing.assert_array_equal(scores, [1, 1, 0, -3])
    ids, xy, _ = select(p, c, fixed=[3, 0])
    np.testing.assert_array_equal(ids, [3, 0])
    np.testing.assert_array_equal(xy, [[3, 7], [4, 0]])


def ideal_pair(n=128):
    rng = np.random.default_rng(53)
    parent = rng.normal(1., .05, (2, n))
    child = rng.normal(0., .05, (2, n, 3))
    child[0, :, 0] += 1.
    child[1, :, 1] += 1.
    child[:, :, 2] += 1.
    return parent, child, rng


def centered(rng, shape):
    a = rng.normal(size=shape)
    return a - a.mean(axis=-1, keepdims=True)


def test_ideal_pair_passes_full_family():
    p, c, _ = ideal_pair()
    r = pair_test(p, c)
    assert all(x > 0 for x in r["effects"].values())
    assert r["p"] == max(r["pvals"].values()) < 0.05 / 72


@pytest.mark.parametrize("case,idx,floor", [
        ("no_double", (10, 11), 0.49),
        ("no_parent", (0,), 0.49),
        ("same_direction", (6, 8), 0.99),
        ("x_side_effect", (7,), 0.99),
        ("y_side_effect", (9,), 0.99),
    ],
)
def test_pair_failure_modes(case, idx, floor):
    parent, child, rng = ideal_pair()
    n = parent.shape[1]
    if case == "no_double":
        child[:, :, 2] = centered(rng, (2, n))
    elif case == "no_parent":
        parent[0] = centered(rng, (n,))
    elif case == "same_direction":
        child[:, :, :2] = 1.0 + 0.05 * rng.standard_normal((2, n, 2))
    elif case == "x_side_effect":
        child[1, :, 0] = -0.8 + 0.05 * rng.standard_normal(n)
    else:
        child[0, :, 1] = -0.8 + 0.05 * rng.standard_normal(n)
    res = pair_test(parent, child)
    json.dumps(res, allow_nan=False)
    keys = list(res["pvals"])
    assert res["p"] > floor
    for i in idx:
        assert res["pvals"][keys[i]] > floor


def test_pair_constant_zero_variance_fails():
    n = 8
    parent = np.ones((2, n))
    base = np.array([[1.0, 0.0, 2.0], [0.0, 1.0, 2.0]])
    child = np.broadcast_to(base[:, None, :], (2, n, 3)).copy()
    res = pair_test(parent, child)
    json.dumps(res, allow_nan=False)
    assert res["p"] == 1.0
    assert all(p == 1.0 for p in res["pvals"].values())
    keys = list(res["effects"])
    np.testing.assert_allclose([res["effects"][k] for k in keys],
                               [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2], rtol=0, atol=1e-12)


@pytest.mark.parametrize("case", ["one_doc", "child_last", "n_mismatch", "parent_nan", "child_inf"])
def test_pair_rejects_bad_input(case):
    parent, child, _ = ideal_pair(n=4)
    if case == "one_doc":
        parent, child = parent[:, :1], child[:, :1]
    elif case == "child_last":
        child = child[..., :2]
    elif case == "n_mismatch":
        parent = parent[:, :3]
    elif case == "parent_nan":
        parent[0, 1] = np.nan
    else:
        child[1, 2, 0] = np.inf
    with pytest.raises(ValueError):
        pair_test(parent, child)


# ---------------------------------------------------------------------------
# dd_stats: holm, stratified, matched_controls, bootstrap_delta
# ---------------------------------------------------------------------------

def test_holm_known_values_and_ties():
    adj = holm(np.array([0.01, 0.04, 0.03, 0.005]))
    assert isinstance(adj, np.ndarray) and adj.shape == (4,)
    np.testing.assert_allclose(adj, [0.03, 0.06, 0.06, 0.02], rtol=1e-12, atol=0)
    tied = holm(np.array([0.02, 0.01, 0.02, 0.5]))
    np.testing.assert_allclose(tied, [0.06, 0.04, 0.06, 0.5], rtol=1e-12, atol=0)
    assert tied[0] == tied[2]
    np.testing.assert_allclose(holm(np.array([0.6, 0.7])), [1.0, 1.0], rtol=0, atol=0)
    np.testing.assert_allclose(holm(np.array([0.3])), [0.3], rtol=0, atol=0)


@pytest.mark.parametrize("bad", [[1.2], [-0.1], [np.nan], [[0.1, 0.2]]])
def test_holm_rejects_invalid(bad):
    with pytest.raises(ValueError):
        holm(np.array(bad))


STRAT_CAL = np.array([[0.0, 1.0, 2.0, 3.0], [4.0, 5.0, 6.0, 7.0]])   # pooled quartiles 1.75, 3.5, 5.25


def test_stratified_bins_and_standardisation():
    strength = np.array([[0.0, 1.75, 3.5, 6.0, 1.0], [5.25, 2.0, 4.0, 9.0, 0.5]])
    seg = np.array([[0, 1, 2, 3, 0], [3, 1, 2, 3, 0]])   # side="right": values on an edge move up
    child = np.random.default_rng(6).normal(size=(2, 5, 3))
    res = stratified(STRAT_CAL, strength, child)
    assert isinstance(res["counts"], list)
    assert np.asarray(res["counts"]).tolist() == [[2, 1, 1, 1], [1, 1, 1, 2]]
    expect = np.stack([np.mean([child[d][seg[d] == s].mean(0) for s in range(4)], axis=0)
                       for d in range(2)])
    assert isinstance(res["matrix"], list)
    np.testing.assert_allclose(res["matrix"], expect, rtol=1e-12, atol=1e-12)


def test_stratified_empty_cell_returns_none():
    strength = np.array([[0.0, 1.75, 3.5, 6.0, 1.0], [5.25, 2.0, 4.0, 9.0, 2.5]])
    child = np.random.default_rng(6).normal(size=(2, 5, 3))
    res = stratified(STRAT_CAL, strength, child)
    assert np.asarray(res["counts"]).tolist() == [[2, 1, 1, 1], [0, 2, 1, 2]]
    assert res["matrix"] is None


def test_bootstrap_delta_pairing_bounds_and_repeatability():
    rng = np.random.default_rng(4)
    a = rng.normal(0.3, 1.0, 400)
    x = np.column_stack([a, a, a + 1.0, np.full(400, 0.5)])
    point, lo, hi = bootstrap_delta(x, seed=0)
    for arr in (point, lo, hi):
        assert isinstance(arr, np.ndarray) and arr.shape == (4,)
    np.testing.assert_allclose(point, x.mean(0), rtol=0, atol=1e-12)
    # documents are resampled jointly across columns
    np.testing.assert_allclose([lo[1], hi[1]], [lo[0], hi[0]], rtol=0, atol=1e-12)
    np.testing.assert_allclose([lo[2], hi[2]], [lo[0] + 1.0, hi[0] + 1.0], rtol=0, atol=1e-9)
    np.testing.assert_allclose([lo[3], hi[3]], [0.5, 0.5], rtol=0, atol=1e-12)
    assert np.all(lo <= point + 1e-12) and np.all(point <= hi + 1e-12)
    assert lo[0] < hi[0]
    se = a.std(ddof=1) / np.sqrt(a.size)
    assert 0.85 < (hi[0] - lo[0]) / (2 * 1.96 * se) < 1.15
    again = bootstrap_delta(x, seed=0)
    for u, v in zip(again, (point, lo, hi)):
        np.testing.assert_array_equal(u, v)
    other = bootstrap_delta(x, seed=1, reps=1001)
    assert all(arr.shape == (4,) for arr in other)
    assert not np.array_equal(other[1], lo)
    assert np.all(other[1] <= other[2])


@pytest.mark.parametrize("value", [np.nan, np.inf])
def test_bootstrap_delta_rejects_non_finite(value):
    x = np.random.default_rng(8).normal(size=(10, 2))
    x[3, 1] = value
    with pytest.raises(ValueError):
        bootstrap_delta(x, seed=0, reps=100)


def test_effective_pairs_thresholds_degenerate_and_errors():
    # Pairs: ratio == 0.2, ratio < 0.2, freq < 0.01, std == 0, zero total, freq == 1.
    freq = np.r_[[0.01, 0.5, 0.0099, 0.5, 0.5, 1.0], [0.01, 0.5, 0.5, 0.5, 0.5, 1.0]]
    std = np.r_[[1.0, 1.0, 1.0, 0.0, 1.0, 2.0], [4.0, 4.0, 1.0, 1.0, 1.0, 1.0]]
    norm = np.r_[[1.0, 1.0, 1.0, 1.0, 0.0, 0.5], [1.0, 1.01, 1.0, 1.0, 0.0, 1.0]]
    got = effective_pairs(freq, std, norm)
    assert got.dtype == bool and got.shape == (6,)
    assert got.tolist() == [True, False, False, False, False, True]
    swap = np.r_[6:12, 0:6]
    assert effective_pairs(freq[swap], std[swap], norm[swap]).tolist() == got.tolist()
    assert not effective_pairs(np.full(2, 0.5), np.ones(2), np.r_[0.0, 1.0])[0]
    bad = [(freq[:11], std[:11], norm[:11]), (freq[:10], std, norm),
           (np.zeros(0),) * 3, (np.r_[1.5, freq[1:]], std, norm),
           (freq, -std, norm), (freq, std, -norm)]
    for args in bad:
        with pytest.raises(ValueError):
            effective_pairs(*args)


def test_matched_controls_optimal_order_exclusion_and_shortage():
    rms = np.array([1.0, 2.0, 2.9, 4.5, 2.9, 1.0, 10.0])
    chosen = np.array([2, 0], dtype=np.int64)
    forb = np.array([0, 2, 4, 5], dtype=np.int64)  # 4, 5 would be exact matches
    # Nearest-neighbour greedy: 2->1 then 0->3 (cost 4.4); optimum 2->3, 0->1 (2.6).
    got = matched_controls(chosen, rms, forb)
    assert got.dtype == np.int64 and got.tolist() == [3, 1]
    assert matched_controls(chosen[::-1], rms, forb).tolist() == [1, 3]
    assert matched_controls(chosen, rms, forb[2:]).tolist() == [3, 1]  # chosen excluded
    empty = matched_controls(np.zeros(0, dtype=np.int64), rms, forb)
    assert empty.dtype == np.int64 and empty.shape == (0,)
    with pytest.raises(ValueError):
        matched_controls(chosen, rms, np.arange(6))
