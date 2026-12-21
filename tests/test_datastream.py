"""Synthetic CPU checks of scripts/p0b_datastream.py and its report (PLAN 2i)."""
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_p0b  # noqa: E402
import p0b_datastream as ds  # noqa: E402
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import report_p0b_datastream as report  # noqa: E402
import test_direction as td  # noqa: E402
from emergence.grow import split  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402

SEEDS = tuple(map(str, pd.SEEDS))


def assert_json_close(a, b, atol=1e-12, path=""):
    """Equal JSON values; floats within atol (BLAS rounding may depend on memory alignment), the rest exactly."""
    if isinstance(b, dict):
        assert isinstance(a, dict) and set(a) == set(b), path
        for k in b:
            assert_json_close(a[k], b[k], atol, f"{path}/{k}")
    elif isinstance(b, list):
        assert isinstance(a, list) and len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            assert_json_close(x, y, atol, f"{path}/{i}")
    elif isinstance(b, float) and isinstance(a, float):
        assert abs(a - b) <= atol, (path, a, b)
    else:
        assert type(a) is type(b) and a == b, (path, a, b)


# ----------------------------------------------------------------------------- weights
def test_double_projection():
    rng = np.random.default_rng(0)
    x, u1, u2 = rng.normal(size=(3, 6, 5))
    p = ds.project_out2(x, u1, u2)
    np.testing.assert_allclose(np.einsum("ij,ij->i", p, u1), 0, atol=1e-12)
    np.testing.assert_allclose(np.einsum("ij,ij->i", p, u2), 0, atol=1e-12)
    for i in range(len(x)):                       # the residual of least squares on [u1, u2]
        A = np.c_[u1[i], u2[i]]
        np.testing.assert_allclose(p[i], x[i] - A @ np.linalg.lstsq(A, x[i], rcond=None)[0], atol=1e-12)
    # u2 along u1 or zero: 2g's single projection; zero u1: only u2 is removed
    np.testing.assert_allclose(ds.project_out2(x, u1, 3 * u1), pd.project_out(x, u1), atol=1e-12)
    np.testing.assert_allclose(ds.project_out2(x, u1, 0 * u1), pd.project_out(x, u1), atol=1e-12)
    np.testing.assert_allclose(ds.project_out2(x, 0 * u1, u2), pd.project_out(x, u2), atol=1e-12)


def test_branch_vectors_common_drift_and_double_orthogonal():
    rng = np.random.default_rng(1)
    n, d = 7, 5
    trunk = td._layer(rng, n, d)
    dw, dv = rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))
    mw, mv = rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))        # common drift of both copies
    w, b, v = td._split_layer(trunk, dw, dv)
    layer = (w + np.r_[mw[:, :d], mw[:, :d]], b + np.r_[mw[:, d], mw[:, d]], v + np.r_[mv, mv])
    got = ds.branch_vectors(trunk, layer)
    w0, b0, v0 = trunk
    u0 = np.c_[w0, b0]
    ref = pd.direction_vectors(trunk, layer)
    for k in pd.WEIGHT_KINDS:                     # the 2g quantities are p0b_direction's
        np.testing.assert_array_equal(got[k], ref[k])
    np.testing.assert_allclose(got["v"], dv, atol=1e-12)
    np.testing.assert_allclose(got["w"], dw, atol=1e-12)
    np.testing.assert_allclose(got["m_v_perp"], pd.project_out(mv, v0), atol=1e-12)      # (v1+v2)/2 - v/2 = mv
    np.testing.assert_allclose(got["m_w_perp"], pd.project_out(mw, u0), atol=1e-12)      # (w1+w2)/2 - w = mw
    for k, base, mean in (("v_pp", v0, v0 / 2 + mv), ("w_pp", u0, u0 + mw)):
        np.testing.assert_allclose(np.einsum("ij,ij->i", got[k], base), 0, atol=1e-10)
        np.testing.assert_allclose(np.einsum("ij,ij->i", got[k], mean), 0, atol=1e-10)
        assert (np.linalg.norm(got[k], axis=1) > 1e-3).all()


def _layers(rng, n, d, n_layers):
    trunks = [td._layer(rng, n, d) for _ in range(n_layers)]
    return trunks, [td._split_layer(t, rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))) for t in trunks]


def test_pair_statistics_equals_2g_step_statistics():
    rng = np.random.default_rng(3)
    n, d, n_layers = 40, 6, 2
    trunks, la = _layers(rng, n, d, n_layers)
    lr = [td._split_layer(t, rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))) for t in trunks]
    corr = [{"corr_p": rng.uniform(-1, 1, (n, n)), "corr_s": rng.uniform(-1, 1, (n, n))} for _ in range(n_layers)]
    common = rng.random((n_layers, n)) < 0.8
    common[1, :] = False
    common[1, :1] = True                          # one parent: no null in that layer
    masks = {"common": common, "atrophy": ~common, "atrophy_one": ~common, "atrophy_both": np.zeros_like(common)}
    s2g, a2g = pd.step_statistics(trunks, la, lr, masks, corr, np.random.default_rng(0), 100)
    s, a = ds.pair_statistics(ds.unit_vectors(trunks, la), ds.unit_vectors(trunks, lr), corr, common,
                              np.random.default_rng(0), 100)
    assert set(s["null"]) == set(ds.STATS) and s["layers_in_null"] == s2g["layers_in_null"] == [0]
    assert s["counts"] == common.sum(axis=1).tolist()
    for name in pd.STATS:
        assert_json_close(s["null"][name], s2g["null"][name])
        np.testing.assert_allclose(a[name], a2g[name], rtol=0, atol=1e-12)
        np.testing.assert_allclose(a[name + "_null"], a2g[name + "_null"], rtol=0, atol=1e-12)
    # the added statistics: signed cosines and the double-orthogonal / common-drift kinds
    assert s["null"]["cos_v"]["observed"] == pytest.approx(np.median(a["cos_v"][0][common[0]]))   # layers in the null
    ua, ur = ds.unit_vectors(trunks, la), ds.unit_vectors(trunks, lr)
    cos_pp = np.stack([np.einsum("ij,ij->i", ua[l]["v_pp"], ur[l]["v_pp"]) for l in range(n_layers)])
    np.testing.assert_allclose(a["S_a_s_pp"], np.stack([np.diag(c["corr_s"]) for c in corr]) * cos_pp, atol=1e-12)
    np.testing.assert_allclose(a["abs_cos_m_w_perp"], np.abs(np.stack(
        [np.einsum("ij,ij->i", ua[l]["m_w_perp"], ur[l]["m_w_perp"]) for l in range(n_layers)])), atol=1e-12)
    # names: a subset uses the same permutations
    sub, _ = ds.pair_statistics(ds.unit_vectors(trunks, la), ds.unit_vectors(trunks, lr), corr, common,
                                np.random.default_rng(0), 100, names=ds.S_STATS)
    assert set(sub["null"]) == set(ds.S_STATS) and sub["null"]["S_w"] == s["null"]["S_w"]
    # check (v)'s observed medians without the permutations: bitwise the pooled observed medians
    ua, ur = ds.unit_vectors(trunks, la), ds.unit_vectors(trunks, lr)
    obs = ds.observed_medians(ua, ur, corr, common)
    assert obs == {x: s["null"][x]["observed"] for x in ds.S_STATS}
    assert ds.observed_medians(ua, ur, corr, common, names=list(ds.STATS)) == {x: s["null"][x]["observed"]
                                                                               for x in ds.STATS}
    one = np.zeros_like(common)
    one[:, 0] = True                              # no layer with two parents: undefined, as pair_statistics
    assert ds.observed_medians(ua, ur, corr, one) == {"S_w": None, "S_a": None}
    assert ds.pair_statistics(ua, ur, corr, one, np.random.default_rng(0), 100, names=ds.S_STATS)[0]["null"] == {
        "S_w": None, "S_a": None}


def test_shared_directions_across_three_branches():
    """D sharing A's and R's planted directions (random signs) is detected for (R,D); independent ones are not."""
    rng = np.random.default_rng(4)
    n, d = 300, 12
    trunk = td._layer(rng, n, d)
    h, g = rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))

    def branch(h, g):
        sign = rng.choice([-1.0, 1.0], size=(n, 1))
        return td._split_layer(trunk, sign * h + 0.5 * rng.normal(size=h.shape), sign * g + 0.5 * rng.normal(size=g.shape))
    a, r = branch(h, g), branch(h, g)
    shared, indep = branch(h, g), branch(rng.normal(size=h.shape), rng.normal(size=g.shape))
    corr = [{}]
    mask = np.ones((1, n), bool)
    u = {k: ds.unit_vectors([trunk], [x]) for k, x in (("A", a), ("R", r), ("Ds", shared), ("Di", indep))}
    names = [k for k in ds.STATS if k not in ds.ACT_STATS]
    run = lambda x, y: ds.pair_statistics(u[x], u[y], corr, mask, np.random.default_rng(0), 200, names)[0]["null"]
    nulls = {"AR": run("A", "R"), "RD": run("R", "Ds"), "AD": run("A", "Ds")}
    assert nulls["AR"]["S_w"]["p"] == 0 and nulls["RD"]["S_w"]["p"] == 0 and nulls["RD"]["S_w"]["observed"] > 0.3
    tab = ds.rho_table(nulls)
    assert 0.7 < tab["RD"]["abs_cos_v_perp"] < 1.3 and 0.7 < tab["RD"]["abs_cos_w_perp"] < 1.3
    nulls_i = {"AR": nulls["AR"], "RD": run("R", "Di"), "AD": run("A", "Di")}
    assert nulls_i["RD"]["S_w"]["p"] > 0.01
    tab_i = ds.rho_table(nulls_i)
    assert abs(tab_i["RD"]["abs_cos_v_perp"]) < 0.3 and abs(tab_i["RD"]["abs_cos_w_perp"]) < 0.3
    c = ds.contrast(nulls)
    assert c["S_w"] == pytest.approx(nulls["AD"]["S_w"]["observed"] - nulls["RD"]["S_w"]["observed"])
    assert c["S_a"] is None                       # no activation statistics here


def _r(obs, null, p=0.0):
    return {"observed": obs, "null_median": null, "p": p}


def test_rho():
    assert ds.rho(_r(0.3, 0.1), _r(0.5, 0.1)) == pytest.approx(0.5)
    assert ds.rho(_r(0.05, 0.1), _r(0.5, 0.1)) == pytest.approx(-0.125)
    assert ds.rho(_r(0.3, 0.1), _r(0.1, 0.1)) is None          # zero denominator
    assert ds.rho(_r(0.3, 0.1), _r(0.05, 0.1)) is None         # negative denominator
    assert ds.rho(None, _r(0.5, 0.1)) is None
    assert ds.rho(_r(None, 0.1), _r(0.5, 0.1)) is None
    names = (*ds.RHO_STATS, *ds.M_STATS.values(), *ds.S_STATS)
    nulls = {"AR": {x: _r(0.5, 0.1) for x in names}, "RD": {x: _r(0.3, 0.1) for x in names},
             "AD": {x: _r(0.5, 0.1) for x in names}}
    tab = ds.rho_table(nulls)
    assert tab["RD"] == {x: pytest.approx(0.5) for x in names} and tab["AD"] == {x: pytest.approx(1.0) for x in names}
    assert ds.contrast(nulls) == {x: pytest.approx(0.2) for x in ds.S_STATS}


def test_atrophy_enrichment_is_the_2c_definition():
    rng = np.random.default_rng(5)
    n_layers, n = 3, 60
    z = []
    for _ in range(2):
        x = {k: rng.uniform(0.5, 1.5, (n_layers, n)) for k in ("vnorm_a", "vnorm_b", "std_a", "std_b")}
        x |= {"freq_a": rng.uniform(0, 0.05, (n_layers, n)), "freq_b": rng.uniform(0, 0.05, (n_layers, n)),
              "D": rng.uniform(0, 1, (n_layers, n))}
        z.append(x)
    z[1]["freq_a"] = np.where(z[0]["freq_a"] < 0.01, 0.0, z[1]["freq_a"])      # overlap above chance
    drift = lambda: {"rho_1": rng.uniform(0, 1, (n_layers, n)), "rho_2": rng.uniform(0, 1, (n_layers, n)),
                     "c_12": rng.uniform(0, 1, (n_layers, n)), "freq_parent": rng.uniform(0, 1, (n_layers, n))}
    want = analyze_p0b.confound(z[0], z[1], drift(), drift(), drift())
    got = ds.atrophy_enrichment(analyze_p0b.effective(z[0]), analyze_p0b.effective(z[1]))
    assert got["median"] == want["atrophy_enrichment_layer_median"] and got["median"] > 1
    assert got["n_atrophied"] == want["n_atrophied"]
    none = ds.atrophy_enrichment(np.ones((2, 4), bool), np.zeros((2, 4), bool))
    assert none["median"] is None and none["layers"] == [None, None]


# ----------------------------------------------------------------------------- checks
def test_grown_identity_check():
    ck = {"model": {"a": torch.arange(4.0), "b": torch.zeros(2, 3)}, "model_cfg": {"d_ff": 2}, "step": 1,
          "opt": {"state": {0: {"exp_avg": torch.ones(2), "step": torch.tensor(1.0)}}, "param_groups": [{"lr": 1.0}]}}
    d = copy.deepcopy(ck)
    r = ds.check_grown_identical(ck, d)
    assert r["passed"] and r["opt_identical"] and r["n_model_tensors"] == 2 and r["n_model_differs"] == 0
    d["opt"]["param_groups"][0]["lr"] = 2.0
    d["opt"]["state"][0]["exp_avg"][0] = 0.5
    r = ds.check_grown_identical(ck, d)
    assert r["passed"] and r["opt_identical"] is False and r["n_opt_differs"] == 2        # reported only
    d["model"]["a"][1] = torch.nextafter(torch.tensor(1.0), torch.tensor(2.0))
    r = ds.check_grown_identical(ck, d)
    assert not r["passed"] and r["model_differs"] == ["model/a"]
    d = copy.deepcopy(ck)
    d["model"]["b"] = d["model"]["b"].double()                                               # dtype
    assert not ds.check_grown_identical(ck, d)["passed"]
    d = copy.deepcopy(ck)
    del d["opt"]
    r = ds.check_grown_identical(ck, d)
    assert r["passed"] and r["opt_compared"] is False and r["opt_identical"] is None


def _ck(offset_args, offset_identity, step):
    extra = {} if offset_identity is None else {"identity": {"data_offset": offset_identity}}
    args = {} if offset_args is None else {"data_offset": offset_args}
    return {"args": args | {"total_steps": "15259"}, "extra": extra, "step": step}


def test_data_offset_check(monkeypatch):
    monkeypatch.setattr(pd, "FINAL", 15259)
    monkeypatch.setattr(gs, "STEPS", (4578, 5341, 10682, 15259))
    d = {"d1": _ck("10681", 10681, 4578), "d2": _ck("10681", 10681, 15259)}
    other = {"a": _ck(None, None, 15259), "r": _ck("0", 0, 15259), "b": _ck(None, None, 4578)}
    r = ds.check_data_offset(d, other)
    assert r["passed"] and (r["d_min_batch"], r["d_max_batch"], r["existing_max_batch"]) == (15259, 25939, 15258)
    for bad in ({"d1": _ck("10681", None, 4578)}, {"d1": _ck(None, 10681, 4578)}, {"d1": _ck("10680", 10680, 4578)}):
        assert not ds.check_data_offset(bad, other)["passed"]
    assert not ds.check_data_offset(d, other | {"x": _ck("3", 3, 15259)})["passed"]
    assert not ds.check_data_offset(d, other | {"x": _ck(None, None, 15260)})["passed"]
    monkeypatch.setattr(ds, "DATA_OFFSET", 10680)                      # 4578 + 10680 = 15258: not beyond 15258
    r = ds.check_data_offset({"d": _ck("10680", 10680, 4578)}, other)
    assert not r["passed"] and r["d_min_batch"] == 15258


def test_json_diff():
    want = {"null": {"S_w": {"observed": 0.5, "n": 10, "p": 0.0, "layers": [{"observed": 0.4, "n": 5}, None]},
                     "S_a": {"observed": 0.3, "n": 10, "p": 0.0}},
            "counts": {"common": [3, 4]}, "raw_corr_d": {"common": {"median": 0.2, "layers": [0.1, None]}}}
    assert ds.json_diff(copy.deepcopy(want), want) == {"mismatch": [], "max_weight": 0.0, "max_act": 0.0}
    g = copy.deepcopy(want)
    g["null"]["S_a"]["observed"] += 1e-6                               # activation: within ACT_TOL
    g["raw_corr_d"]["common"]["layers"][0] += 1e-6
    r = ds.json_diff(g, want)
    assert r["mismatch"] == [] and 0 < r["max_act"] < 2e-6 and r["max_weight"] == 0
    for path, change in ((("null", "S_w", "observed"), 1e-9), (("null", "S_a", "observed"), 1e-4),
                         (("null", "S_a", "p"), 0.001)):
        g = copy.deepcopy(want)
        x = g
        for k in path[:-1]:
            x = x[k]
        x[path[-1]] += change
        assert ds.json_diff(g, want)["mismatch"] == ["/" + "/".join(path)]
    g = copy.deepcopy(want)
    g["null"]["S_w"]["layers"][0]["n"] = 6
    g["counts"]["common"][0] = 4
    g["null"]["S_w"]["layers"][1] = {"observed": 0.1}
    del g["null"]["S_a"]["n"]
    assert ds.json_diff(g, want)["mismatch"] == ["/null/S_w/layers/0/n", "/null/S_w/layers/1", "/null/S_a (keys)",
                                                 "/counts/common/0"]


# ----------------------------------------------------------------------------- decision
def _result(obs=(0.2, 0.2), p=(0.0, 0.0), rho=0.9, rho_m=0.85, passed=True):
    """obs, p: for S_w and S_a (both seeds); rho, rho_m: a value for all or a dict seed_stat -> value."""
    seeds = {}
    for s in SEEDS:
        null = {stat: {"observed": o, "p": q} for stat, o, q in zip(ds.S_STATS, obs, p)}
        tab = {x: rho[f"{s}_{x}"] if isinstance(rho, dict) else rho for x in ds.RHO_STATS}
        tab |= {m: rho_m[f"{s}_{side}"] if isinstance(rho_m, dict) else rho_m for side, m in ds.M_STATS.items()}
        seeds[s] = {"steps": {str(pd.FINAL): {"samples": {"main": {"RD": {"null": null}}}, "rho": {"main": {"RD": tab}}}}}
    return {"checks": {"passed": passed, "failed": [] if passed else ["(iv) 种子 0"]}, "seeds": seeds}


def test_decide_branches():
    d = ds.decide(_result())
    assert (d["status"], d["addendum_key"], d["note"]) == ("consistent", "trunk", True)
    assert d["statement"] == ds.STATEMENT["consistent"] and d["addendum"] == ds.ADDENDUM["trunk"]
    assert all(d["criteria"].values()) and len(d["rho"]) == 6 and len(d["rho_m"]) == 4
    assert ds.decide(_result(rho=0.8))["addendum_key"] == "trunk"                   # >= 0.8 inclusive
    assert ds.decide(_result(rho=0.3, rho_m=0.3))["addendum_key"] == "data"         # <= 0.3 inclusive
    mixed = {f"{s}_{x}": 0.9 for s in SEEDS for x in ds.RHO_STATS} | {"1_abs_corr_p": 0.5}
    d = ds.decide(_result(rho=mixed, rho_m=0.9))
    assert d["addendum_key"] == "both" and d["note"] is False                      # |0.5 - 0.9| >= 0.1
    assert ds.decide(_result(rho=0.9, rho_m=0.75))["note"] is False                 # |0.9 - 0.75| >= 0.1
    rm = {"0_v": 0.95, "0_w": 0.85, "1_v": 0.85, "1_w": 0.95}
    assert ds.decide(_result(rho=0.9, rho_m=rm))["note"] is True
    # each rho_x against the rho_m of its own side: |cos(dv)| -> v; |cos(dw)| and |Corr| -> w
    sided = {f"{s}_{x}": r for s in SEEDS for x, r in (("abs_cos_v_perp", 0.88), ("abs_cos_w_perp", 0.52),
                                                        ("abs_corr_p", 0.51))}
    d = ds.decide(_result(rho=sided, rho_m={f"{s}_{side}": m for s in SEEDS for side, m in (("v", 0.85), ("w", 0.5))}))
    assert (d["addendum_key"], d["note"]) == ("both", True)
    assert ds.decide(_result(rho=sided, rho_m={f"{s}_{side}": m for s in SEEDS
                                               for side, m in (("v", 0.5), ("w", 0.85))}))["note"] is False
    # |rho_x - rho_m| == 0.1 exactly (0.2 - 0.1 == 0.1 in binary): not < 0.1; one ulp closer: < 0.1
    assert 0.2 - 0.1 == ds.RHO_M_TOL and ds.decide(_result(rho=0.2, rho_m=0.1))["note"] is False
    assert ds.decide(_result(rho=0.2, rho_m=float(np.nextafter(0.1, 1.0))))["note"] is True
    d = ds.decide(_result(rho={f"{s}_{x}": None if x == "abs_corr_p" else 0.9 for s in SEEDS for x in ds.RHO_STATS}))
    assert d["status"] == "consistent" and d["addendum_key"] is None and d["addendum"] is None and d["note"] is None
    assert ds.decide(_result(rho_m=None))["note"] is None
    # the four criteria: p < 0.01 strictly and observed > 0
    assert ds.decide(_result(p=(0.0, 0.01)))["status"] == "undetermined"
    assert ds.decide(_result(obs=(0.2, -0.1)))["status"] == "undetermined"
    d = ds.decide(_result(obs=(-0.2, 0.2), p=(0.0, 0.5)))
    assert d["status"] == "not_consistent" and d["statement"] == ds.STATEMENT["not_consistent"]
    assert d["rho"] is None and d["addendum"] is None
    r = _result()
    r["seeds"]["1"]["steps"][str(pd.FINAL)]["samples"]["main"]["RD"]["null"]["S_a"] = None
    assert ds.decide(r)["status"] == "not_evaluable"
    d = ds.decide(_result(passed=False))
    assert d["status"] == "check_failed" and "(iv) 种子 0" in d["statement"]


# ----------------------------------------------------------------------------- end to end on a synthetic run tree
OFF = 2           # grown step 1 + 2 = 3 > FINAL - 1 = 2


def _save_d(root, seed, step, model, sig, jobs=("111",)):
    path = td._save(root, seed, ds.D_BRANCH, step, model, sig)
    ck = torch.load(path, weights_only=False)
    ck["args"]["data_offset"] = str(OFF)
    ck["extra"]["identity"] = {"data_offset": OFF}
    ck["extra"]["resume_history"] = [{"kind": "branch", "slurm_job_id": j} for j in jobs]
    torch.save(ck, path)
    return path


@torch.no_grad()
def _common_drift(model, cw, cv, rng):
    """Add the same drift (cw to both copies' inputs and bias, cv to both outputs), plus 10% noise, per layer."""
    N, D = td.N, td.D
    for layer, blk in enumerate(model.blocks):
        w, b, v = blk.ffn.up_w[0], blk.ffn.up_b[0], blk.ffn.down_w[0]
        dw = torch.as_tensor(cw[layer] * (1 + 0.1 * rng.normal(size=cw[layer].shape)), dtype=torch.float32)
        dv = torch.as_tensor(cv[layer] * (1 + 0.1 * rng.normal(size=cv[layer].shape)), dtype=torch.float32)
        for half in (slice(0, N), slice(N, 2 * N)):
            w[half] += dw[:, :D]
            b[half] += dw[:, D]
            v[:, half] += dv.T


def _tree3(root, mode, mp):
    """td's 2g tree (trunk; A and R with shared planted directions; B, E, E' and the 2e scores) plus D, split with
    A's noise and given the same planted directions (mode "trunk") or independent ones ("data"); every branch also
    gets the same common drift of its two copies."""
    data = root / "data/fineweb_edu_neox"
    (data / "train").mkdir(parents=True)
    rng = np.random.default_rng(7)
    rng.integers(1, td.CFG.vocab_size, 3 * 64 * 13 + 50).astype(np.uint16).tofile(data / "train/train.bin")
    probe = data / "probe_fineweb_edu_10M.npz"
    np.savez(probe, tokens=rng.integers(1, td.CFG.vocab_size, (30, 12)).astype(np.int32),
             lengths=np.full(30, 12, np.int32), doc_id=np.array([f"d{i}" for i in range(30)]))
    mp.setattr(gs, "PROBE_SHA256", gs.sha256(probe))
    oc = OptimConfig(lr=0.002)
    N, L, D = td.N, td.L, td.D
    for seed in pd.SEEDS:
        sig = pd.data_signature(root, seed)
        trunk = Transformer(ModelConfig(**td.CFG.to_dict()))
        trunk.init_weights(torch.Generator().manual_seed(10 + seed))
        for step in (1, 2, 3):
            td._save(root, seed, "B", step, trunk, sig)
        for br in ("E", "E_prime"):
            m = Transformer(ModelConfig(**(td.CFG.to_dict() | {"ffn_blocks": [[N, N]] * L})))
            m.init_weights(torch.Generator().manual_seed(20 + seed))
            for step in (1, 2, 3):
                td._save(root, seed, br, step, m, sig)
        h, g = rng.normal(size=(L, N, D + 1)), rng.normal(size=(L, N, D))
        cw, cv = 0.05 * rng.normal(size=(L, N, D + 1)), 0.005 * rng.normal(size=(L, N, D))
        for br in ("center", "center_rep", ds.D_BRANCH):
            m = copy.deepcopy(trunk)
            split(m, build_optimizer(m, oc), oc, list(range(L)), eps_rel=0.05,
                  noise_seed=seed + (2000 if br == "center_rep" else 1000))
            save = (lambda step, model: _save_d(root, seed, step, model, sig)) if br == ds.D_BRANCH else (
                lambda step, model: td._save(root, seed, br, step, model, sig))
            save(1, m)
            hh, gg = (h, g) if br != ds.D_BRANCH or mode == "trunk" else (rng.normal(size=h.shape), rng.normal(size=g.shape))
            sign = np.ones((L, N, 1)) if br == "center" else rng.choice([-1.0, 1.0], size=(L, N, 1))
            log = []
            for step in (2, 3):
                td._perturb(m, hh, gg, sign, 0.15, 0.01, rng)
                _common_drift(m, cw, cv, rng)
                path = save(step, m)
                log.append({"step": step, "loss": 1.0, "eval_loss": 3.0 + step + 0.1 * len(br)})
                v = torch.load(path, weights_only=True)["model"]
                norms = np.stack([v[f"blocks.{l}.ffn.down_w.0"].norm(dim=0).numpy() for l in range(L)])
                z = {k: np.full((L, N), 0.5) for k in ("D", "D_half0", "D_half1", "freq_a", "freq_b")}
                z |= {"std_a": np.ones((L, N)), "std_b": np.ones((L, N)),
                      "vnorm_a": norms[:, :N].astype(np.float32), "vnorm_b": norms[:, N:].astype(np.float32),
                      "n_tokens": np.array(100)}
                if seed == 0 and step == 3:
                    if br == "center":
                        z["freq_b"][0, 0] = 0.0               # atrophied in A only (and not in the loose sample)
                    elif br == "center_rep":
                        z["std_b"][1, 1] = 1e-3               # secondary contribution below 20% in R only (loose: kept)
                    else:
                        z["freq_a"][1, 2] = 0.005             # atrophied in D only (and not in the loose sample)
                div = root / "runs/p0b" / f"seed{seed}" / "divergence"
                div.mkdir(parents=True, exist_ok=True)
                np.savez(div / f"{br}__step{step:06d}__{pd.PROBE}.npz", **z)
            (root / "runs/p0b" / f"seed{seed}" / br / "log.jsonl").write_text(
                "\n".join(json.dumps(x) for x in log) + "\n")
        gs.run(root, root / "gains" / f"seed{seed}", seed, torch.device("cpu"))


def _run3(tmp, mode, mp):
    root = tmp / "root"
    _tree3(root, mode, mp)
    for s in pd.SEEDS:
        pd.run_acts(root, root / "gains", tmp / f"g_acts{s}", s, torch.device("cpu"), batch=7)
    ref = pd.run_analyze(root, [tmp / f"g_acts{s}" for s in pd.SEEDS], tmp / "g_an")
    acts = [ds.run_acts(root, root / "gains", tmp / f"acts{s}", s, torch.device("cpu"), batch=7) for s in pd.SEEDS]
    res = ds.run_analyze(root, [tmp / f"acts{s}" for s in pd.SEEDS], tmp / "an", tmp / "g_an/result.json")
    return dict(tmp=tmp, root=root, ref=ref, acts=acts, res=res)


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    mp = pytest.MonkeyPatch()
    td._patch(mp)
    mp.setattr(ds, "DATA_OFFSET", OFF)
    out = {mode: _run3(tmp_path_factory.mktemp(mode), mode, mp) for mode in ("trunk", "data")}
    out["mp"] = mp
    yield out
    mp.undo()


def test_end_to_end_trunk(built):
    b = built["trunk"]
    res, tmp = b["res"], b["tmp"]
    c = res["checks"]
    assert c["passed"] and c["failed"] == [] and not res["dry_run"]
    for s in SEEDS:
        assert c["ii"][s]["passed"] and c["ii"][s]["n_model_differs"] == 0
        assert c["iii"][s]["passed"] and c["iii"][s]["d_min_batch"] == 1 + OFF and c["iii"][s]["existing_max_batch"] == 2
        assert all(x["ok"] for x in c["iii"][s]["d_checkpoints"].values()) and len(c["iii"][s]["d_checkpoints"]) == 3
        iv = c["iv"][s]
        assert iv["passed"] and iv["n_mismatch"] == 0 and all(iv["same_inputs"].values())
        assert iv["max_weight_diff"] <= 1e-12 and iv["max_act_diff"] <= 1e-12
        assert c["v"][s]["passed"] and c["v"][s]["observed"]["S_w"] > 0
    d = res["decision"]
    assert d["status"] == "consistent", d
    assert d["addendum_key"] in ds.ADDENDUM and d["note"] in (True, False), d
    for s in SEEDS:                                  # the shared common drift: rho_m defined, near 1
        assert 0.5 < d["rho_m"][f"{s}_v"] < 1.5 and 0.5 < d["rho_m"][f"{s}_w"] < 1.5
    assert res["train_jobs"] == {s: ["111"] for s in SEEDS}
    assert res["eval_loss"]["0"]["D"] == {"2": pytest.approx(5.0 + 0.1 * len(ds.D_BRANCH)),
                                         "3": pytest.approx(6.0 + 0.1 * len(ds.D_BRANCH))}
    st = res["seeds"]["0"]["steps"]["3"]
    N, L = td.N, td.L
    assert st["counts"]["main"] == [N - 1, N - 2] and st["counts"]["loose"] == [N - 1, N - 1]
    assert st["counts"]["eff_RD"] == [N, N - 2] and [sum(st["counts"][f"excluded_{p}"]) for p in ds.PAIRS] == [1, 1, 1]
    assert set(st["samples"]) == set(ds.SAMPLES) and set(st["samples"]["RD_only"]) == {"RD"}
    assert st["samples"]["RD_only"]["RD"]["null"]["S_w"]["n"] == 2 * N - 2
    assert st["samples"]["loose"]["AR"]["null"]["S_w"]["n"] == 2 * N - 2
    assert set(st["rho"]) == {"main", "loose"} and set(st["rho"]["main"]) == {"RD", "AD"}
    assert st["imprint_D"]["main"]["own"]["n"] == 2 * N - 3
    assert res["seeds"]["0"]["grown_imprint_D"]["own"]["median"] == pytest.approx(1.0)    # D's noise is A's
    for p in ds.PAIRS:
        assert st["acts_check"][p]["diag_max_abs"] < 1e-8
    # the (A,R) moments equal 2g's, and (A,R) on the main sample is the (v) value
    for s in pd.SEEDS:
        for step in pd.STEPS:
            with np.load(tmp / f"acts{s}/step{step:06d}.npz") as z, np.load(tmp / f"g_acts{s}/step{step:06d}.npz") as g:
                assert sorted(k[4:] for k in z.files if k.startswith("AR__")) == sorted(k for k in g.files if k != "count")
                for k in g.files:
                    np.testing.assert_allclose(z[k if k == "count" else "AR__" + k], g[k], rtol=0, atol=1e-12)
        fin = res["seeds"][str(s)]["steps"][str(pd.FINAL)]["samples"]["main"]["AR"]["null"]
        assert fin["S_w"]["observed"] == c["v"][str(s)]["observed"]["S_w"]
    assert res["acts"]["0"]["forward_check_skipped"] == [f"D_{t}" for t in pd.STEPS]
    assert set(res["acts"]["0"]["forward_check"]) == {"trunk"} | {f"{br}_{t}" for br in pd.BRANCHES for t in pd.STEPS}
    assert res["outputs"]["pairs.npz"] == gs.sha256(tmp / "an/pairs.npz")
    with np.load(tmp / "an/pairs.npz") as z:
        assert z["seed0_step3_main_RD_S_w"].shape == (L, N) and z["seed1_step2_loose_AD_S_w_null"].shape == (pd.N_PERM,)
    stored = json.loads((tmp / "an/result.json").read_text())
    assert stored["decision"] == ds.decide(stored)
    with pytest.raises(FileExistsError):
        ds.run_analyze(b["root"], [tmp / f"acts{s}" for s in pd.SEEDS], tmp / "an", tmp / "g_an/result.json")


def test_end_to_end_data(built):
    res = built["data"]["res"]
    assert res["checks"]["passed"]
    assert res["decision"]["status"] == "not_consistent", res["decision"]
    st = res["seeds"]["1"]["steps"][str(pd.FINAL)]
    assert st["samples"]["main"]["AR"]["null"]["S_w"]["p"] == 0               # (A,R) still shares its directions
    assert st["samples"]["main"]["RD"]["null"]["S_w"]["p"] > 0.01


def test_checks_stop_the_analysis(built):
    b, mp = built["trunk"], built["mp"]
    root, tmp = b["root"], b["tmp"]
    acts = [tmp / f"acts{s}" for s in pd.SEEDS]
    # (iii): D's checkpoints record another offset than the registered one
    mp.setattr(ds, "DATA_OFFSET", OFF + 1)
    r = ds.run_analyze(root, acts, tmp / "x3", tmp / "g_an/result.json")
    mp.setattr(ds, "DATA_OFFSET", OFF)
    assert r["decision"]["status"] == "check_failed" and r["checks"]["failed"] == ["(iii) 种子 0", "(iii) 种子 1"]
    assert r["seeds"] == {} and r["outputs"] == {} and not (tmp / "x3/pairs.npz").exists()
    assert r["checks"]["iv"]["0"]["steps"] == {}                                 # stopped before (iv)
    # (iv): a 2g value that is not reproduced
    ref = json.loads((tmp / "g_an/result.json").read_text())
    ref["seeds"]["1"]["steps"]["2"]["null"]["S_w"]["observed"] += 1e-9
    (tmp / "bad_ref.json").write_text(json.dumps(ref))
    r = ds.run_analyze(root, acts, tmp / "x4", tmp / "bad_ref.json")
    assert r["decision"]["status"] == "check_failed" and r["checks"]["failed"] == ["(iv) 种子 1"]
    assert r["checks"]["iv"]["1"]["steps"]["2"]["mismatch"] == ["/null/S_w/observed"] and r["seeds"] == {}
    assert r["checks"]["v"] == {}                                                # (v) only after (iv) passed
    # (iv): every checkpoint of 2g's list is checked, not only those this run loads
    ref = json.loads((tmp / "g_an/result.json").read_text())
    extra = next(p for p in ref["checkpoints"] if "/seed1/" in p).replace(".pt", "_unused.pt")
    ref["checkpoints"][extra] = "0" * 64
    (tmp / "extra_ref.json").write_text(json.dumps(ref))
    r = ds.run_analyze(root, acts, tmp / "x4b", tmp / "extra_ref.json")
    assert r["checks"]["failed"] == ["(iv) 种子 1"] and r["checks"]["iv"]["1"]["n_mismatch"] == 0
    assert r["checks"]["iv"]["1"]["same_inputs"]["checkpoints"] is False
    assert r["checks"]["iv"]["0"]["same_inputs"]["checkpoints"] is True
    # the acts run must list the checkpoints it read (trunk; A, R, D at the steps)
    res0 = json.loads((tmp / "acts0/result.json").read_text())
    (tmp / "acts0_short").mkdir()
    for f in (tmp / "acts0").iterdir():
        (tmp / "acts0_short" / f.name).write_bytes(f.read_bytes())
    trunk_path = str(gs.checkpoint_path(root, 0, "B", pd.grown_step()))
    del res0["checkpoints"][trunk_path]
    (tmp / "acts0_short/result.json").write_text(json.dumps(res0))
    with pytest.raises(ValueError, match="not among the checkpoints of the acts run"):
        ds.run_analyze(root, [tmp / "acts0_short", acts[1]], tmp / "x4c", tmp / "g_an/result.json")
    # (v): (A,R) on the main sample not positive
    real = ds.observed_medians

    def negated(*a, **k):
        v = real(*a, **k)
        v["S_a"] = -abs(v["S_a"])
        return v
    mp.setattr(ds, "observed_medians", negated)
    r = ds.run_analyze(root, acts, tmp / "x5", tmp / "g_an/result.json")
    mp.setattr(ds, "observed_medians", real)
    assert r["checks"]["failed"] == ["(v) 种子 0", "(v) 种子 1"] and r["decision"]["status"] == "check_failed"
    md, head = report.render(json.loads((tmp / "x5/result.json").read_text()), tmp / "x5/result.json")
    assert head.startswith("核验未通过（(v) 种子 0、(v) 种子 1）") and "## 判定" not in md and "未通过" in md


def test_dry_run_d_as_a(built):
    b = built["trunk"]
    root, tmp = b["root"], b["tmp"]
    acts = [ds.run_acts(root, root / "gains", tmp / f"dry{s}", s, torch.device("cpu"), batch=7, d_branch="center")
            for s in pd.SEEDS]
    assert all(a["dry_run"] and a["d_branch"] == "center" for a in acts)
    with pytest.raises(ValueError, match="D is 'center'"):
        ds.run_analyze(root, [tmp / f"dry{s}" for s in pd.SEEDS], tmp / "dry_x", tmp / "g_an/result.json")
    r = ds.run_analyze(root, [tmp / f"dry{s}" for s in pd.SEEDS], tmp / "dry_an", tmp / "g_an/result.json",
                       d_branch="center")
    assert r["dry_run"] and r["checks"]["passed"] and not r["checks"]["iii"]["0"]["passed"]
    assert r["checks"]["iii"]["0"]["enforced"] is False and r["checks"]["ii"]["0"]["passed"]
    st = r["seeds"]["0"]["steps"][str(pd.FINAL)]["samples"]["main"]
    assert st["AD"]["null"]["abs_cos_v_perp"]["observed"] == pytest.approx(1.0)     # A against itself
    with pytest.raises(ValueError, match="dry run"):
        report.render(json.loads((tmp / "dry_an/result.json").read_text()), tmp / "dry_an/result.json")
    md, _ = report.render(json.loads((tmp / "dry_an/result.json").read_text()), tmp / "dry_an/result.json", True)
    assert "**干跑**" in md and "（干跑：不强制）" in md
    assert "D 读第 1–2 批" in md and "D 读第 3–4 批" not in md          # the offset A's checkpoints record (none: 0)


def test_report(built, tmp_path, monkeypatch):
    b = built["trunk"]
    path = b["tmp"] / "an/result.json"
    stored = json.loads(path.read_text())
    md, head = report.render(stored, path)
    d = stored["decision"]
    assert md.splitlines()[2] == head and head.startswith("第 3 步，主对 (R,D)")
    assert f"按登记判据记“{d['statement']}”" in head and f"追加“{d['addendum']}”" in head
    assert ("注明“" + ds.NOTE + "”") in head if d["note"] else ds.NOTE not in head
    for s in SEEDS:
        for stat in ds.S_STATS:
            r = stored["seeds"][s]["steps"]["3"]["samples"]["main"]["RD"]["null"][stat]
            assert f"| {s} | {stat} | {r['observed']:.4f} |" in md
        for x in ds.RHO_STATS:
            assert f"{report.RHO_LABEL[x]} = {d['rho'][f'{s}_{x}']:.3f}" in head
    assert "< 0.005（200 次置换中 0 次）" in md                     # n_ge = 0 with N_PERM 200
    assert "nan" not in md.lower() and "None" not in md
    for title in ("## 核验", "## 扣底噪的线性比值 ρ", "## 样本", "## (A,D)", "## 萎缩对", "## D 的噪声印记", "## 训练日志的 eval_loss"):
        assert title in md
    verdict = md.split("\n## 判定")[1].split("\n## ")[0]                 # the verdict section repeats the summary's tail
    assert f"判定：{d['statement']}；" in verdict and f"追加“{d['addendum']}”" in verdict and "并列共同漂移参照" in verdict
    assert ("注明“" + ds.NOTE + "”") in verdict if d["note"] else ds.NOTE not in verdict
    assert "D 读第 3–4 批" in md                                       # grown step 1 + OFF 2 to FINAL - 1 + OFF
    assert set(stored["blas_threads"]) == {"OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"}
    monkeypatch.setattr(sys, "argv", ["report", "--result", str(path), "--out", str(tmp_path / "r.md"),
                                      "--summary", str(tmp_path / "s.txt")])
    report.main()
    assert (tmp_path / "r.md").read_text() == md and (tmp_path / "s.txt").read_text() == head + "\n"
    bad = copy.deepcopy(stored)
    bad["seeds"]["0"]["steps"]["3"]["samples"]["main"]["RD"]["null"]["S_a"]["p"] = 0.5
    bad["seeds"]["0"]["steps"]["3"]["samples"]["main"]["RD"]["null"]["S_a"]["n_ge"] = 100
    with pytest.raises(ValueError, match="registered rule"):
        report.render(bad, path)
    md, head = report.render(json.loads((built["data"]["tmp"] / "an/result.json").read_text()), path)
    assert ds.STATEMENT["not_consistent"] in head and "追加" not in head
