"""scripts/analyze_p0b.py: drift_partial's denominator floor, the seed rule's "不可评" status, the confound
check's parent-frequency and parent-output-norm controls (for D and, T2, for U), and the output directory /
provenance."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.stats import spearmanr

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
    out = tmp_path / "report"
    monkeypatch.setattr(sys, "argv", ["analyze_p0b.py", "--runs", str(tmp_path), "--probes", probe, "--out", str(out)])
    ap.main()
    rep = json.loads((out / "p0b_report.json").read_text())
    assert [rep["seeds"][s]["V2"][probe]["holds"] for s in ("seed0", "seed1")] == [None, None]
    assert probe not in rep["seeds"]["seed2"]["V2"]
    assert rep["V2_decision"] == "不可评"
    assert rep["V1_decision"] == "veto"          # D > 0.2 share 0 < 1% on all three seeds


OLD_CONFOUND_KEYS = ["spearman_D_layer_median", "spearman_D_given_B_layer_median", "spearman_Dc_vs_B_layer_median",
                     "spearman_U_layer_median", "spearman_U_given_B_layer_median", "n", "n_atrophied",
                     "atrophy_enrichment_layer_median"]
NEW_CONFOUND_KEYS = ["spearman_D_given_freq_parent_layer_median", "spearman_D_given_vnorm_parent_layer_median"]
U_CONFOUND_KEYS = ["spearman_U_given_freq_parent_layer_median", "spearman_U_given_vnorm_parent_layer_median"]


def _confound_inputs(n_layers=3, n=400, seed=0):
    """Pairs effective in both branches whose D in center and center_rep shares only a parent property:
    D = f + noise (f = parent frequency) or D = g + noise (g = parent output norm)."""
    rng = np.random.default_rng(seed)
    f, g = rng.uniform(0.01, 0.3, (2, n_layers, n))
    ones = np.ones((n_layers, n))
    eff = {f"{k}_{s}": ones for k in ("vnorm", "std", "freq") for s in ("a", "b")}
    noise = lambda: 0.05 * rng.standard_normal((n_layers, n))
    z = {"f": [eff | {"D": f + noise()} for _ in range(2)], "g": [eff | {"D": 10 * g + noise()} for _ in range(2)]}
    drift = lambda: {"rho_1": rng.uniform(0.3, 0.9, (n_layers, n)), "rho_2": rng.uniform(0.3, 0.9, (n_layers, n)),
                     "c_12": rng.uniform(0.1, 0.5, (n_layers, n)), "freq_parent": f}
    dc, dr, db = drift(), drift(), drift()
    half = g / 2 * np.sqrt(1 + 0.05 ** 2)                    # copies right after a perp split, |eps| = 0.05 |v/2|
    zg = {"vnorm_a": half, "vnorm_b": half * (1 + 1e-8)}
    return z, (dc, dr, db), zg, f, g


def test_confound_parent_controls():
    z, ds, zg, f, g = _confound_inputs()
    for case, prop in (("f", f), ("g", g)):
        zc, zr = z[case]
        without, res = ap.confound(zc, zr, *ds), ap.confound(zc, zr, *ds, zg)
        # appended after the existing fields; those do not depend on the new inputs
        assert list(res) == OLD_CONFOUND_KEYS + NEW_CONFOUND_KEYS + U_CONFOUND_KEYS
        assert {k: res[k] for k in OLD_CONFOUND_KEYS} == {k: without[k] for k in OLD_CONFOUND_KEYS}
        assert without["spearman_D_given_vnorm_parent_layer_median"] is None
        assert without["spearman_D_given_freq_parent_layer_median"] == res["spearman_D_given_freq_parent_layer_median"]
        # the definition: median over layers of the partial Spearman with the parent property
        for key, ctrl in (("freq_parent", f), ("vnorm_parent", zg["vnorm_a"] + zg["vnorm_b"])):
            want = np.median([ap.partial_spearman(zc["D"][l], zr["D"][l], ctrl[l]) for l in range(f.shape[0])])
            assert res[f"spearman_D_given_{key}_layer_median"] == pytest.approx(want, abs=1e-12)
        # the norm control has the ranks of |v|: same value as controlling g itself
        assert res["spearman_D_given_vnorm_parent_layer_median"] == pytest.approx(
            np.median([ap.partial_spearman(zc["D"][l], zr["D"][l], g[l]) for l in range(g.shape[0])]), abs=1e-12)
        # D shares only the parent property: high raw correlation, none once that property is controlled
        controlled = res["spearman_D_given_freq_parent_layer_median" if case == "f" else
                         "spearman_D_given_vnorm_parent_layer_median"]
        assert res["spearman_D_layer_median"] > 0.7 and abs(controlled) < 0.15
        assert res["spearman_D_layer_median"] == pytest.approx(
            np.median([spearmanr(zc["D"][l], zr["D"][l]).statistic for l in range(f.shape[0])]))


def test_confound_U_parent_controls():
    """T2: the cross-branch Spearman of U = 1 - partial correlation with the parent frequency or output norm
    regressed out. With rho_1 = rho_2 = 0 the partial correlation is c_12, so U = 1 - c_12; U in both branches
    shares only a parent property. The D fields do not depend on the U inputs."""
    z, (dc, dr, db), zg, f, g = _confound_inputs(seed=2)
    zc, zr = z["f"]
    rng = np.random.default_rng(3)
    zero = np.zeros_like(f)
    before = ap.confound(zc, zr, dc, dr, db, zg)
    for case, prop in (("f", f), ("g", g)):
        def drift():
            return {"rho_1": zero, "rho_2": zero, "c_12": 0.5 - prop - 0.03 * rng.standard_normal(f.shape),
                    "freq_parent": f}
        dcu, dru = drift(), drift()
        res = ap.confound(zc, zr, dcu, dru, db, zg)
        assert list(res) == OLD_CONFOUND_KEYS + NEW_CONFOUND_KEYS + U_CONFOUND_KEYS
        for k in ("n", "spearman_D_layer_median", "spearman_D_given_B_layer_median", "spearman_Dc_vs_B_layer_median",
                  *NEW_CONFOUND_KEYS):
            assert res[k] == before[k]
        uc, ur = (1 - ap.drift_partial(d["rho_1"], d["rho_2"], d["c_12"]) for d in (dcu, dru))
        np.testing.assert_allclose(uc, 1 - dcu["c_12"], atol=1e-12)
        for key, ctrl in (("freq_parent", f), ("vnorm_parent", zg["vnorm_a"] + zg["vnorm_b"])):
            want = np.median([ap.partial_spearman(uc[l], ur[l], ctrl[l]) for l in range(f.shape[0])])
            assert res[f"spearman_U_given_{key}_layer_median"] == pytest.approx(want, abs=1e-12)
        controlled = res[U_CONFOUND_KEYS[0] if case == "f" else U_CONFOUND_KEYS[1]]
        assert res["spearman_U_layer_median"] > 0.7 and abs(controlled) < 0.15
        assert ap.confound(zc, zr, dcu, dru, db)["spearman_U_given_vnorm_parent_layer_median"] is None


def test_confound_property_with_nan_uses_finite_pairs():
    z, (dc, dr, db), zg, f, _ = _confound_inputs(n_layers=2, n=50, seed=1)
    zc, zr = z["f"]
    dc = dc | {"freq_parent": np.where(np.arange(50) < 5, np.nan, f)}
    res = ap.confound(zc, zr, dc, dr, db, zg)
    ok = np.arange(50) >= 5
    want = np.median([ap.partial_spearman(zc["D"][l][ok], zr["D"][l][ok], f[l][ok]) for l in range(2)])
    assert res["spearman_D_given_freq_parent_layer_median"] == pytest.approx(want, abs=1e-12)
    uc, ur = (1 - ap.drift_partial(d["rho_1"], d["rho_2"], d["c_12"]) for d in (dc, dr))
    want = np.median([ap.partial_spearman(uc[l][ok], ur[l][ok], f[l][ok]) for l in range(2)])
    assert res["spearman_U_given_freq_parent_layer_median"] == pytest.approx(want, abs=1e-12)
    assert res["n"] == 100                                      # the pair set of the existing fields is unchanged


def test_main_out_dir_provenance_and_new_columns(tmp_path, monkeypatch):
    probe = "probe_x"
    z, (dc, dr, db), zg, _, _ = _confound_inputs(n_layers=2, n=40)
    runs = tmp_path / "runs"
    div, drift = runs / "seed0" / "divergence", runs / "seed0" / "drift"
    div.mkdir(parents=True)
    drift.mkdir()
    base = {"D_half0": z["f"][0]["D"], "D_half1": z["f"][1]["D"]}
    np.savez(div / f"center__step{ap.FINAL:06d}__{probe}.npz", **(z["f"][0] | base))
    np.savez(div / f"center_rep__step{ap.FINAL:06d}__{probe}.npz", **(z["f"][1] | base))
    np.savez(div / f"center__grown_step{ap.GROW:06d}__{probe}.npz", **(z["f"][0] | base | zg))
    for b, d in (("center", dc), ("center_rep", dr), ("B", db)):
        np.savez(drift / f"{b}__step{ap.FINAL:06d}__{probe}.npz", **d)
    out = tmp_path / "report"
    monkeypatch.setattr(sys, "argv", ["analyze_p0b.py", "--runs", str(runs), "--probes", probe, "--out", str(out)])
    ap.main()
    assert not (runs / "p0b_report.json").exists()
    rep = json.loads((out / "p0b_report.json").read_text())
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    pv = rep["provenance"]
    assert pv["script_sha256"] == sha(ap.__file__) and pv["plan_sha256"] == sha(ap.REPO / "docs/PLAN.md")
    assert pv["git_head"] is None or len(pv["git_head"]) == 40
    assert list(rep)[-1] == "provenance"
    c = rep["seeds"]["seed0"]["confound"][probe][str(ap.FINAL)]
    assert list(c)[-4:] == NEW_CONFOUND_KEYS + U_CONFOUND_KEYS
    assert all(c[k] is not None for k in NEW_CONFOUND_KEYS + U_CONFOUND_KEYS)
    md = (out / "p0b_report.md").read_text()
    assert "控制母体激活频率后" in md and "控制母体输出范数后" in md and pv["script_sha256"] in md
    assert md == ap.render(rep)
    assert "解耦度 U 的母体属性控制" in md and f"{c['spearman_U_given_vnorm_parent_layer_median']:.3f} |" in md
    # a report JSON written before the U controls renders as before (no U table)
    old = json.loads(json.dumps(rep))
    for k in U_CONFOUND_KEYS:
        del old["seeds"]["seed0"]["confound"][probe][str(ap.FINAL)][k]
    assert "解耦度 U 的母体属性控制" not in ap.render(old)
    rest = iter(md.split("\n"))
    assert all(line in rest for line in ap.render(old).split("\n"))     # the U table only adds lines
    with pytest.raises(SystemExit):
        ap.main()                                               # refuses an existing output directory
