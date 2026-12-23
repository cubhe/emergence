"""Tests for scripts/p0b_probes_active.py (layer-selection rules)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import p0b_probes_active as act  # noqa: E402


def _fake():
    rng = np.random.default_rng(0)
    res, arr = {"stats": {}}, {}
    pts, devs = [0.60, 0.70, 0.65, 0.55], [0.30, 0.10, 0.20, 0.05]
    for l in range(4):
        res["stats"][f"B|digit|{l}|gated"] = dict(auc=pts[l], cal_dev=devs[l])
        arr[f"reps|B|digit|{l}|gated"] = pts[l] + 0.01 * rng.normal(size=50)
    return res, arr


def test_eval_rule_takes_best_evaluation_layer_and_replicate_max():
    res, arr = _fake()
    p, reps, layer = act.best(res, arr, "B", "digit", "gated", "eval")
    assert layer == 1 and p == 0.70
    assert np.array_equal(reps, np.stack([arr[f"reps|B|digit|{l}|gated"] for l in range(4)]).max(0))


def test_cal_rule_takes_layer_with_largest_calibration_deviation():
    res, arr = _fake()
    p, reps, layer = act.best(res, arr, "B", "digit", "gated", "cal")
    assert layer == 0 and p == 0.60
    assert np.array_equal(reps, arr["reps|B|digit|0|gated"])


def test_gated_pick_skips_dormant_unit_and_keeps_boundary():
    import torch
    from emergence import readout as ro
    auc = torch.tensor([0.95, 0.70, 0.40, 0.80], dtype=torch.float64)
    rate = torch.tensor([0.001, 0.5, 0.01, 0.009], dtype=torch.float64)
    active = torch.nonzero(rate >= act.GATE).flatten()
    assert active.tolist() == [1, 2]
    assert ro.pick(auc, active) == (1, 1)


def _c(**ci):
    keys = {"AB": ("A", "B"), "EB": ("E", "B"), "QB": ("E_prime", "B"), "AE": ("A", "E"), "AQ": ("A", "E_prime")}
    return {keys[k]: {"ci": v} for k, v in ci.items()}


def test_symmetric_and_eprime_classes():
    pos, zero, neg = [0.01, 0.03], [-0.01, 0.01], [-0.03, -0.01]
    cap = _c(AB=pos, EB=pos, QB=pos, AE=zero, AQ=zero)
    assert act.classify_sym(cap) == "capacity" and act.classify_eprime(cap) == "capacity"
    eq_only = _c(AB=pos, EB=pos, QB=zero, AE=zero, AQ=zero)
    assert act.classify_sym(eq_only) == "other"
    none = _c(AB=zero, EB=neg, QB=zero, AE=zero, AQ=zero)
    assert act.classify_sym(none) == "none" and act.classify_eprime(none) == "none"
    clone = _c(AB=pos, EB=zero, QB=zero, AE=pos, AQ=pos)
    assert act.classify_sym(clone) == "clone" and act.classify_eprime(clone) == "clone"


def test_best_rejects_unknown_rule():
    import pytest
    res, arr = _fake()
    with pytest.raises(ValueError):
        act.best(res, arr, "B", "digit", "gated", "other")
