"""Synthetic checks of the analysis part of scripts/p0b_splitmode.py (PLAN 2j)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import p0b_splitmode as ps  # noqa: E402


def _pred(rng, n, d, kscale=1.0):
    kl = np.exp(kscale * rng.normal(size=(n, d + 1)))
    ke = np.exp(kscale * rng.normal(size=(n, d)))
    uw, uv = rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))
    xi_w, xi_v = rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))
    return {"w": kl * uw, "v": ke * uv, "uw": uw, "uv": uv, "kl": kl, "ke": ke, "liu": rng.normal(size=(n, d + 1)),
            "rw": kl * xi_w, "rv": ke * xi_v}


def _layer(rng, n=60, d=8, align=0.0, sign_flip=True, kscale=0.0):
    w0, b0, v0 = rng.normal(size=(n, d)), rng.normal(size=n), rng.normal(size=(n, d))
    pred = _pred(rng, n, d, kscale)
    s = rng.choice([-1.0, 1.0], size=(n, 1)) if sign_flip else np.ones((n, 1))
    # observation follows the linearised flow: theta = K (align * s * u + noise), i.e. whitened = u + noise
    dw = pred["kl"] * (align * s * pred["uw"] + rng.normal(size=(n, d + 1)))
    dv = pred["ke"] * (align * s * pred["uv"] + rng.normal(size=(n, d)))
    return (w0, b0, v0), {"w": dw, "v": dv}, pred


def test_aligned_predictions_are_detected_and_random_ones_are_not():
    rng = np.random.default_rng(0)
    for align, expect in ((3.0, True), (0.0, False)):
        layers = [_layer(rng, align=align) for _ in range(3)]
        trunk, obs, pred = zip(*layers)
        mask = np.ones((3, 60), dtype=bool)
        mask[1, :5] = False
        out = ps.step_stats(list(trunk), list(obs), list(pred), mask, np.random.default_rng(0))
        for k in ("S_m", "S_m_perp", "S_m_y", "abs_c_wy", "abs_c_vy"):
            assert (out[k]["p"] < 0.01) == expect, (align, k, out[k])
        assert out["S_m_y"]["n"] == mask.sum()
        assert out["layers_used"] == [0, 1, 2]
        if expect:
            assert out["S_m_perp"]["observed"] > 0 and out["S_m_y"]["observed"] > 0


def test_preconditioner_inflates_unsigned_but_not_signed_statistics():
    """Curvature-free modes (u independent of the observation) with a parent-specific K: the unsigned theta-space
    |c_w| of true pairs beats the derangement null, the signed S_m_perp and S_m_y do not (Carbon R2j item 5)."""
    rng = np.random.default_rng(5)
    layers = [_layer(rng, n=400, d=8, align=0.0, kscale=1.5) for _ in range(2)]
    trunk, obs, pred = zip(*layers)
    out = ps.step_stats(list(trunk), list(obs), list(pred), np.ones((2, 400), dtype=bool), np.random.default_rng(0))
    assert out["abs_c_w"]["p"] < 0.01 and out["rand_abs_c_w"]["p"] < 0.01
    assert out["S_m_perp"]["p"] > 0.01 and out["S_m_y"]["p"] > 0.01


def test_layers_with_too_few_parents_are_skipped():
    rng = np.random.default_rng(3)
    layers = [_layer(rng, align=3.0) for _ in range(3)]
    trunk, obs, pred = zip(*layers)
    mask = np.ones((3, 60), dtype=bool)
    mask[0] = False
    mask[2, 1:] = False                                    # a single parent
    out = ps.step_stats(list(trunk), list(obs), list(pred), mask, np.random.default_rng(0))
    assert out["layers_used"] == [1]
    assert ps.step_stats(list(trunk), list(obs), list(pred), np.zeros((3, 60), bool), np.random.default_rng(0)) is None


def test_sign_of_mode_and_copy_swap_do_not_matter():
    rng = np.random.default_rng(1)
    trunk, obs, pred = _layer(rng, align=3.0)
    idx = np.arange(60)
    base = ps.pair_matrices(obs, pred, trunk, idx)
    flipped = ps.pair_matrices({"w": -obs["w"], "v": -obs["v"]}, pred, trunk, idx)          # copy swap
    neg = ps.pair_matrices(obs, dict(pred, w=-pred["w"], v=-pred["v"], uw=-pred["uw"], uv=-pred["uv"]), trunk, idx)
    for k in ("S_m", "abs_c_w", "abs_c_v", "S_m_perp", "S_m_y"):
        np.testing.assert_allclose(np.diag(flipped[k]), np.diag(base[k]), atol=1e-12)
        np.testing.assert_allclose(np.diag(neg[k]), np.diag(base[k]), atol=1e-12)


def test_perp_removes_parent_direction():
    rng = np.random.default_rng(2)
    trunk, obs, pred = _layer(rng)
    w0, b0, v0 = trunk
    p0 = np.c_[w0, b0]
    obs = {"w": obs["w"] + 50 * p0, "v": obs["v"] + 50 * v0}
    pred = dict(pred, w=pred["w"] + 50 * p0, v=pred["v"] + 50 * v0)     # shared parent component only
    m = ps.pair_matrices(obs, pred, trunk, np.arange(60))
    assert np.median(np.diag(m["abs_c_w"])) > 0.9                     # raw: inflated by the parent
    assert np.median(np.diag(m["abs_c_w_perp"])) < 0.6                # perp: back to chance level
    # null pairs: each prediction loses its own parent's direction, not the observation's (R2j item 5)
    off = m["abs_c_w_perp"][~np.eye(60, dtype=bool)]
    assert np.median(off) < 0.6


def test_decide():
    good = {k: {"p": 0.0, "observed": 0.2} for k in ps.DECISION_STATS}
    mk = lambda c: {s: {"steps": {str(ps.FINAL): {b: c for b in ps.BRANCHES}}} for s in ps.SEEDS}
    assert ps.decide(mk(good)) == "yes"
    assert ps.decide(mk(dict(good, S_m_y={"p": 0.5, "observed": 0.01}))) == "partial"
    assert ps.decide(mk({k: {"p": 0.5, "observed": 0.0} for k in ps.DECISION_STATS})) == "no"
    assert ps.decide(mk({k: {"p": 0.0, "observed": -0.1} for k in ps.DECISION_STATS})) == "no"   # wrong sign
    assert ps.decide(mk(None)) == "na"
    mixed = {s: {"steps": {str(ps.FINAL): {"center": good, "center_rep": dict(good, S_m_perp={"p": 0.2, "observed": 0.1})}}}
             for s in ps.SEEDS}
    assert ps.decide(mixed) == "partial"
