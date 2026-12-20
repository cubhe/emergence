"""scripts/analyze_p0b.py: drift_partial's denominator floor and the seed rule's "不可评" status."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import analyze_p0b as ap  # noqa: E402


def test_drift_partial_floor():
    r1 = np.array([0.5, 1.0, 1 - 1e-10, 0.99999, 0.9, np.nan, 0.3])
    r2 = np.array([0.4, 0.2, 0.0, 0.99999, 0.9, 0.2, -0.3])
    c = np.array([0.6, 0.2, 0.0, 0.99998, 0.85, 0.1, 0.5])
    p = ap.drift_partial(r1, r2, c)
    den = (1 - r1 ** 2) * (1 - r2 ** 2)
    # den: 0.63; 0 (no drift); 2e-10 and 4e-10 (below the floor: rounding-level residuals); 0.0361; NaN; 0.8281
    assert np.isnan(p[[1, 2, 3, 5]]).all()
    keep = [0, 4, 6]
    np.testing.assert_allclose(p[keep], np.clip((c - r1 * r2)[keep] / np.sqrt(den[keep]), -1, 1), rtol=1e-12)
    # just above the floor the formula is used (and clipped to [-1, 1]); just below it, NaN
    r = np.sqrt(1 - np.array([1.01e-4, 0.99e-4]))
    q = ap.drift_partial(r, r, np.array([1.0, 1.0]))
    assert np.isclose(q[0], 1.0) and np.isnan(q[1])


def test_seed_rule_statuses():
    assert ap.seed_rule([True, True]) == "veto"
    assert ap.seed_rule([True, False]) == "third seed needed"
    assert ap.seed_rule([False, False]) == "no veto"
    assert ap.seed_rule([True, True, False]) == "veto"
    assert ap.seed_rule([True, False, False]) == "no veto"
    assert ap.seed_rule([True, True, False, False]) == "tie"
    assert ap.seed_rule([]) == "inputs missing"
    assert ap.seed_rule([True]) == "inputs missing"
    # not evaluable is its own status, not "inputs missing"
    assert ap.seed_rule([None]) == "不可评"
    assert ap.seed_rule([True, None]) == "不可评"
    assert ap.seed_rule([None, None]) == "不可评"
    assert ap.seed_rule([False, False, None]) == "不可评"


def _div_file(path, d_max, n_layers=2, n=20, seed=0):
    rng = np.random.default_rng(seed)
    z = {k: rng.uniform(0, d_max, (n_layers, n)) for k in ("D", "D_half0", "D_half1")}
    for s in ("a", "b"):
        z[f"vnorm_{s}"], z[f"std_{s}"], z[f"freq_{s}"] = (np.ones((n_layers, n)) for _ in range(3))
    np.savez(path, **z)


def test_main_separates_not_evaluable_from_missing(tmp_path, monkeypatch):
    """V2 holds None (every effective pair has D <= 0.2: no layer has both D > 0.2 sets non-empty) on both
    seeds gives "不可评"; a seed without the center_rep file has missing V2 inputs and is left out."""
    probe = "probe_x"
    for seed in ("seed0", "seed1", "seed2"):
        div = tmp_path / seed / "divergence"
        div.mkdir(parents=True)
        _div_file(div / f"center__step{ap.FINAL:06d}__{probe}.npz", 0.2, seed=1)
        if seed != "seed2":
            _div_file(div / f"center_rep__step{ap.FINAL:06d}__{probe}.npz", 0.2, seed=2)
    monkeypatch.setattr(sys, "argv", ["analyze_p0b.py", "--runs", str(tmp_path), "--probes", probe])
    ap.main()
    rep = json.loads((tmp_path / "p0b_report.json").read_text())
    assert [rep["seeds"][s]["V2"][probe]["holds"] for s in ("seed0", "seed1")] == [None, None]
    assert probe not in rep["seeds"]["seed2"]["V2"]
    assert rep["V2_decision"] == "不可评"
    assert rep["V1_decision"] == "veto"          # D > 0.2 share 0 < 1% on all three seeds
