"""Synthetic CPU (and, when available, CUDA) checks of scripts/p0b_direction.py and the 2g report (PLAN 2g)."""
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
import report_p0b_direction as report  # noqa: E402
from emergence.grow import split  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402
from p0b_divergence import hidden_activations  # noqa: E402


# ----------------------------------------------------------------------------- weights
def test_projection_and_cosines():
    rng = np.random.default_rng(0)
    u = rng.normal(size=(5, 7))
    x = rng.normal(size=(5, 7))
    x[1] = 3 * u[1]
    u[2] = 0
    p = pd.project_out(x, u)
    np.testing.assert_allclose(np.einsum("ij,ij->i", p[[0, 3, 4]], u[[0, 3, 4]]), 0, atol=1e-12)
    np.testing.assert_allclose(p[1], 0, atol=1e-12)          # pure parent direction: nothing is left
    np.testing.assert_array_equal(p[2], x[2])                 # zero parent row removes nothing
    c = pd.row_cos(p, x)
    assert np.isnan(c[1]) and np.isfinite(c[[0, 2, 3, 4]]).all()
    assert c[2] == pytest.approx(1.0)


def _layer(rng, n, d, scale=1.0):
    w0, b0, v0 = rng.normal(size=(n, d)), rng.normal(size=n), rng.normal(size=(n, d))
    return (w0, b0, v0)


def _split_layer(trunk, dw, dv):
    """Copies j, j + n with input difference dw = [dw_x, dw_b] and output difference dv around the parent."""
    w0, b0, v0 = trunk
    d = w0.shape[1]
    w = np.r_[w0 + dw[:, :d] / 2, w0 - dw[:, :d] / 2]
    b = np.r_[b0 + dw[:, d] / 2, b0 - dw[:, d] / 2]
    v = np.r_[v0 / 2 + dv / 2, v0 / 2 - dv / 2]
    return (w, b, v)


def test_direction_vectors_and_label_swap():
    rng = np.random.default_rng(1)
    n, d = 6, 5
    trunk = _layer(rng, n, d)
    dw, dv = rng.normal(size=(n, d + 1)), rng.normal(size=(n, d))
    a = _split_layer(trunk, dw, dv)
    got = pd.direction_vectors(trunk, a)
    np.testing.assert_allclose(got["v"], dv, atol=1e-12)
    np.testing.assert_allclose(got["w"], dw, atol=1e-12)
    np.testing.assert_allclose(np.einsum("ij,ij->i", got["v_perp"], trunk[2]), 0, atol=1e-10)
    np.testing.assert_allclose(np.einsum("ij,ij->i", got["w_perp"], np.c_[trunk[0], trunk[1]]), 0, atol=1e-10)
    # swapping the copy labels flips both differences: cosines change sign, S_w does not
    swapped = tuple(np.r_[x[n:], x[:n]] for x in a)
    r = _split_layer(trunk, dw + 0.1 * rng.normal(size=dw.shape), dv + 0.1 * rng.normal(size=dv.shape))
    masks = {"common": np.ones((1, n), bool)} | {k: np.zeros((1, n), bool) for k in ("atrophy", "atrophy_one", "atrophy_both")}
    s1, a1 = pd.step_statistics([trunk], [a], [r], masks, None, np.random.default_rng(0), 50)
    s2, a2 = pd.step_statistics([trunk], [swapped], [r], masks, None, np.random.default_rng(0), 50)
    np.testing.assert_allclose(a1["S_w"], a2["S_w"], atol=1e-12)
    np.testing.assert_allclose(a1["abs_cos_v_perp"], a2["abs_cos_v_perp"], atol=1e-12)
    assert s1["null"]["S_w"]["observed"] == pytest.approx(s2["null"]["S_w"]["observed"])
    assert "S_a" not in a1 and "S_a" not in s1["null"]


def test_parent_direction_imbalance_is_removed():
    """Copies differing only in strength along the parent (Carbon's confound): raw |cos| near 1 for every
    pairing, while the perp statistics show no direction shared beyond random pairs."""
    rng = np.random.default_rng(2)
    n, d = 400, 16
    trunk = _layer(rng, n, d)
    layers = []
    for _ in range(2):
        c = rng.uniform(-1, 1, size=(n, 1))
        dv = c * trunk[2] + 0.01 * rng.normal(size=(n, d))
        dw = c * np.c_[trunk[0], trunk[1]] + 0.01 * rng.normal(size=(n, d + 1))
        layers.append(_split_layer(trunk, dw, dv))
    masks = {"common": np.ones((1, n), bool)} | {k: np.zeros((1, n), bool) for k in ("atrophy", "atrophy_one", "atrophy_both")}
    s, _ = pd.step_statistics([trunk], [layers[0]], [layers[1]], masks, None, np.random.default_rng(0), 200)
    assert s["null"]["abs_cos_v"]["observed"] > 0.99 and s["null"]["abs_cos_v"]["p"] == 0
    assert s["null"]["S_w"]["p"] > 0.01 and s["null"]["abs_cos_v_perp"]["p"] > 0.01
    assert s["perp_fraction"]["v_A"]["median"] < 0.2


def test_shared_direction_is_detected_per_layer():
    rng = np.random.default_rng(3)
    n, d = 60, 12
    trunks, la, lr = [], [], []
    for strength in (1.0, 0.0):                  # layer 0 shares directions, layer 1 does not
        t = _layer(rng, n, d)
        g, h = rng.normal(size=(n, d)), rng.normal(size=(n, d + 1))
        sign = rng.choice([-1.0, 1.0], size=(n, 1))
        la.append(_split_layer(t, h, g))
        other = (strength * sign * h + (1 - strength) * rng.normal(size=h.shape) + 0.3 * rng.normal(size=h.shape),
                 strength * sign * g + (1 - strength) * rng.normal(size=g.shape) + 0.3 * rng.normal(size=g.shape))
        lr.append(_split_layer(t, *other))
        trunks.append(t)
    masks = {"common": np.ones((2, n), bool)} | {k: np.zeros((2, n), bool) for k in ("atrophy", "atrophy_one", "atrophy_both")}
    s, arr = pd.step_statistics(trunks, la, lr, masks, None, np.random.default_rng(0), 300)
    layers = s["null"]["S_w"]["layers"]
    assert layers[0]["observed"] > 0.5 and layers[0]["p"] == 0
    assert layers[1]["p"] > 0.01
    assert arr["S_w_null"].shape == (300,)
    assert s["null"]["S_w"]["n"] == 2 * n


def test_grown_checks_on_real_split():
    cfg = ModelConfig(vocab_size=11, d_model=8, n_heads=2, n_layers=2, ctx=8, d_ff=6)
    trunk = Transformer(cfg)
    trunk.init_weights(torch.Generator().manual_seed(0))
    oc = OptimConfig(lr=0.002)
    ck = lambda m: {"model_cfg": m.cfg.to_dict(), "model": m.state_dict()}
    t = pd.ffn_arrays(ck(trunk))
    grown = {}
    for br, seed in zip(pd.BRANCHES, (1000, 2000)):
        m = copy.deepcopy(trunk)
        split(m, build_optimizer(m, oc), oc, [0, 1], eps_rel=0.05, noise_seed=seed)
        grown[br] = pd.ffn_arrays(ck(m))
    checks, eps = pd.grown_checks(t, grown)
    assert checks["passed"]
    for br in pd.BRANCHES:
        assert checks[br]["dw_max_abs"] == [0.0, 0.0] and all(checks[br]["inputs_equal_trunk"])
        assert max(checks[br]["eps_cos_parent_max_abs"]) < 1e-5
        np.testing.assert_allclose(checks[br]["eps_rel_median"], 0.05, rtol=1e-5)
        assert max(checks[br]["copy_sum_max_abs_err"]) < 1e-7
    imp = pd.imprint(grown["center"], eps["center"], eps["center_rep"])
    np.testing.assert_allclose(imp["own"], 1.0, atol=1e-12)
    assert np.abs(imp["other"]).max() < 1
    m = copy.deepcopy(trunk)
    split(m, build_optimizer(m, oc), oc, [0, 1], eps_rel=0.05, noise_seed=1000, delta_rel=0.01)
    bad, _ = pd.grown_checks(t, {"center": pd.ffn_arrays(ck(m)), "center_rep": grown["center_rep"]})
    assert not bad["passed"] and bad["center"]["dw_max_abs"][0] > 0


# ----------------------------------------------------------------------------- activations
def _residual(y, z):
    A = np.c_[np.ones_like(z), z]
    return y - A @ np.linalg.lstsq(A, y, rcond=None)[0]


def _direct_corr(x, kind):
    (da, za), (dr, zr) = pd.REGRESSIONS[kind]
    ra = np.stack([_residual(x[da][:, j], x[za][:, j]) for j in range(x["p"].shape[1])], 1)
    rr = np.stack([_residual(x[dr][:, j], x[zr][:, j]) for j in range(x["p"].shape[1])], 1)
    ra, rr = ra - ra.mean(0), rr - rr.mean(0)
    return (ra.T @ rr) / np.sqrt(np.outer((ra ** 2).sum(0), (rr ** 2).sum(0)))


def test_streaming_moments_match_direct():
    rng = np.random.default_rng(4)
    N, n = 777, 5
    p = rng.gamma(2.0, size=(N, n))
    a1 = 0.7 * p + rng.normal(size=(N, n)) + 0.3
    a2 = 0.5 * p + rng.normal(size=(N, n))
    b1 = 0.6 * p + 0.8 * (a1 - a2) + rng.normal(size=(N, n))
    b2 = 0.4 * p + rng.normal(size=(N, n))
    x = {"p": p, "dA": a1 - a2, "sA": a1 + a2, "dR": b1 - b2, "sR": b1 + b2}
    mom = pd.DirectionMoments(n, "cpu")
    chunks = np.array_split(np.arange(N), 7)
    for phase in (1, 2):
        for c in chunks:
            (mom.update1 if phase == 1 else mom.update2)({k: torch.from_numpy(v[c]) for k, v in x.items()})
        if phase == 1:
            mom.fit()
    z = {k: v[None] for k, v in mom.arrays().items()} | {"count": np.array(mom.count)}
    corr = pd.activation_corr(z, 0)
    for kind in pd.REGRESSIONS:
        np.testing.assert_allclose(corr[f"corr_{kind}"], _direct_corr(x, kind), atol=1e-10)
    fits, corrs, check = pd.acts_checks(z, 1)
    np.testing.assert_array_equal(corrs[0]["corr_p"], corr["corr_p"])
    assert check["diag_max_abs"] < 1e-10 and check["residual_mean_rel_max"] < 1e-10
    np.testing.assert_allclose(fits[0]["pass1_corr_raw"],
                               [np.corrcoef(x["dA"][:, j], x["dR"][:, j])[0, 1] for j in range(n)], atol=1e-10)
    assert np.diag(corr["corr_p"]).mean() > 0.3          # the planted shared residual
    # swapping the copy labels of A flips d_A and its residuals, not s_A
    mom2 = pd.DirectionMoments(n, "cpu")
    y = x | {"dA": -x["dA"]}
    for phase in (1, 2):
        for c in chunks:
            (mom2.update1 if phase == 1 else mom2.update2)({k: torch.from_numpy(v[c]) for k, v in y.items()})
        if phase == 1:
            mom2.fit()
    z2 = {k: v[None] for k, v in mom2.arrays().items()} | {"count": np.array(mom2.count)}
    for kind in pd.REGRESSIONS:
        np.testing.assert_allclose(pd.activation_corr(z2, 0)[f"corr_{kind}"], -corr[f"corr_{kind}"], atol=1e-10)


def test_constant_regressor_and_residual():
    n = 3
    x = {k: torch.zeros(10, n, dtype=torch.float64) for k in pd.SERIES}
    x["dA"][:, 0] = torch.arange(10.0)
    x["dR"][:, 0] = torch.arange(10.0) ** 2
    mom = pd.DirectionMoments(n, "cpu")
    mom.update1(x)
    mom.fit()
    mom.update2(x)
    arr = mom.arrays()
    assert (arr["prod_p_p"] == 0).all()
    corr = pd.activation_corr({k: v[None] for k, v in arr.items()}, 0)["corr_p"]
    assert np.isfinite(corr[0, 0]) and np.isnan(corr[1, 1]) and np.isnan(corr[0, 1])


# ----------------------------------------------------------------------------- permutation null and decision
def test_derangements():
    a = pd.derangements(np.random.default_rng(0), 7, 500)
    b = pd.derangements(np.random.default_rng(0), 7, 500)
    np.testing.assert_array_equal(a, b)
    assert (np.sort(a, axis=1) == np.arange(7)).all() and not (a == np.arange(7)).any()
    np.testing.assert_array_equal(pd.derangements(np.random.default_rng(1), 2, 3), [[1, 0]] * 3)
    with pytest.raises(ValueError):
        pd.derangements(np.random.default_rng(0), 1, 3)


def test_null_summary_p_definition():
    observed = np.array([0.1, 0.2, 0.3, np.nan])
    null = np.array([[0.0, 0.1, 0.2], [0.2, 0.2, 0.3], [0.3, 0.4, 0.5], [0.1, 0.2, np.nan]])
    s, med = pd.null_summary(observed, null)
    np.testing.assert_allclose(med, [0.1, 0.2, 0.4, 0.15])
    assert s["observed"] == pytest.approx(0.2) and s["n"] == 3 and s["n_undefined"] == 1
    assert s["n_ge"] == 2 and s["p"] == 0.5 and s["n_perm"] == 4


def _decision_input(obs, p, passed=True):
    seeds = {}
    for s in map(str, pd.SEEDS):
        null = {stat: {"observed": obs, "p": p} for stat in pd.DECISION_STATS}
        seeds[s] = {"grown": {"passed": passed}, "steps": {str(pd.FINAL): {"null": null}}}
    return {"seeds": seeds}


def test_decide():
    assert pd.decide(_decision_input(0.1, 0.0))["status"] == "reproduced"
    assert pd.decide(_decision_input(0.1, 0.0))["statement"] == pd.STATEMENT[True]
    assert pd.decide(_decision_input(0.1, 0.01))["status"] == "not_reproduced"      # p < 0.01 is strict
    assert pd.decide(_decision_input(-0.1, 0.0))["status"] == "not_reproduced"
    assert pd.decide(_decision_input(0.1, 0.0, passed=False))["status"] == "check_failed"
    r = _decision_input(0.1, 0.0)
    r["seeds"]["1"]["steps"][str(pd.FINAL)]["null"]["S_a"] = None
    d = pd.decide(r)
    assert d["status"] == "not_evaluable" and d["criteria"]["1_S_a"] is None
    r["seeds"]["0"]["steps"][str(pd.FINAL)]["null"]["S_w"]["observed"] = -1
    assert pd.decide(r)["status"] == "not_evaluable"


# ----------------------------------------------------------------------------- end to end on a synthetic run tree
CFG = ModelConfig(vocab_size=23, d_model=8, n_heads=2, n_layers=2, ctx=12, d_ff=8)
N, D, L, NDOCS, PREFIX = 8, 8, 2, 24, 10


def _patch(monkeypatch):
    for mod, values in ((gs, dict(CFG=CFG, STEPS=(1, 2, 3), PREFIX_LEN=PREFIX, N_DOCS=NDOCS)),
                        (gst, dict(STEPS=(1, 2, 3), N_DOCS=NDOCS, LENGTH=PREFIX, VOCAB=CFG.vocab_size,
                                   BATCH=64 * CFG.ctx)),
                        (pd, dict(STEPS=(2, 3), FINAL=3, FIRST_TARGET=3, CHECK_DOCS=8, N_PERM=200))):
        for k, v in values.items():
            monkeypatch.setattr(mod, k, v)


def _save(root, seed, branch, step, model, sig):
    path = gs.checkpoint_path(root, seed, branch, step)
    trunk = gs.checkpoint_path(root, seed, "B", 1)
    grow = "none" if branch == "B" else "split" if branch.startswith("center") else "expand"
    cfg = CFG.to_dict() | {"ffn_blocks": [{"none": [N], "split": [2 * N], "expand": [N, N]}[grow]] * L}
    oc = OptimConfig(lr=0.002).to_dict()
    args = dict(out=path.parent, train_data=root / "data/fineweb_edu_neox/train",
                init_from=None if path == trunk else trunk, init_seed=seed, grow=grow, split_mode="perp",
                split_eps=0.05, split_delta=0.0, reset_moments=False,
                noise_seed=1 if branch == "B" else seed + (2000 if branch == "center_rep" else 1000),
                new_warmup_frac=0.01, expand_keep_old_lr=branch == "E_prime", width_mult=1.0)
    args |= {k: cfg[k] for k in ("vocab_size", "d_model", "n_layers", "n_heads", "ctx", "d_ff")}
    args |= {k: v for k, v in sig.items() if k != "files"} | oc
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(dict(args={k: str(v) for k, v in args.items()}, model_cfg=cfg, model=model.state_dict(),
                    extra={"data": sig}, optim_cfg=oc, step=step), path)
    return path


@torch.no_grad()
def _perturb(model, h, g, sign, alpha, beta, rng):
    """Add +-(alpha h) to the copies' inputs and +-(beta g) to their outputs (signs per parent), plus noise."""
    for layer, blk in enumerate(model.blocks):
        w, b, v = blk.ffn.up_w[0], blk.ffn.up_b[0], blk.ffn.down_w[0]
        dh = torch.as_tensor(alpha * (sign[layer] * h[layer] + 0.1 * rng.normal(size=h[layer].shape)),
                             dtype=torch.float32)
        dg = torch.as_tensor(beta * (sign[layer] * g[layer] + 0.1 * rng.normal(size=g[layer].shape)),
                             dtype=torch.float32)
        w[:N] += dh[:, :D]
        w[N:] -= dh[:, :D]
        b[:N] += dh[:, D]
        b[N:] -= dh[:, D]
        v[:, :N] += dg.T
        v[:, N:] -= dg.T


def _tree(root, signal, monkeypatch):
    """Two seeds: trunk, center / center_rep made by split() and perturbed along shared (signal) or
    independent directions, B / E / E_prime for the 2e scorer, divergence files, and the 2e scores."""
    data = root / "data/fineweb_edu_neox"
    (data / "train").mkdir(parents=True)
    rng = np.random.default_rng(7)
    rng.integers(1, CFG.vocab_size, 3 * 64 * 13 + 50).astype(np.uint16).tofile(data / "train/train.bin")
    probe = data / "probe_fineweb_edu_10M.npz"
    np.savez(probe, tokens=rng.integers(1, CFG.vocab_size, (30, 12)).astype(np.int32),
             lengths=np.full(30, 12, np.int32), doc_id=np.array([f"d{i}" for i in range(30)]))
    monkeypatch.setattr(gs, "PROBE_SHA256", gs.sha256(probe))
    oc = OptimConfig(lr=0.002)
    for seed in pd.SEEDS:
        sig = pd.data_signature(root, seed)
        trunk = Transformer(ModelConfig(**CFG.to_dict()))
        trunk.init_weights(torch.Generator().manual_seed(10 + seed))
        for step in (1, 2, 3):
            _save(root, seed, "B", step, trunk, sig)
        for br in ("E", "E_prime"):
            m = Transformer(ModelConfig(**(CFG.to_dict() | {"ffn_blocks": [[N, N]] * L})))
            m.init_weights(torch.Generator().manual_seed(20 + seed))
            for step in (1, 2, 3):
                _save(root, seed, br, step, m, sig)
        h, g = rng.normal(size=(L, N, D + 1)), rng.normal(size=(L, N, D))
        for br in pd.BRANCHES:
            m = copy.deepcopy(trunk)
            split(m, build_optimizer(m, oc), oc, list(range(L)), eps_rel=0.05,
                  noise_seed=seed + (2000 if br == "center_rep" else 1000))
            _save(root, seed, br, 1, m, sig)
            if not signal and br == "center_rep":
                h, g = rng.normal(size=h.shape), rng.normal(size=g.shape)
            sign = np.ones((L, N, 1)) if br == "center" else rng.choice([-1.0, 1.0], size=(L, N, 1))
            for step in (2, 3):
                _perturb(m, h, g, sign, 0.15, 0.01, rng)
                path = _save(root, seed, br, step, m, sig)
                v = torch.load(path, weights_only=True)["model"]
                norms = np.stack([v[f"blocks.{l}.ffn.down_w.0"].norm(dim=0).numpy() for l in range(L)])
                z = {k: np.full((L, N), 0.5) for k in ("D", "D_half0", "D_half1", "freq_a", "freq_b")}
                z |= {"std_a": np.ones((L, N)), "std_b": np.ones((L, N)),
                      "vnorm_a": norms[:, :N].astype(np.float32), "vnorm_b": norms[:, N:].astype(np.float32),
                      "n_tokens": np.array(100)}
                if seed == 0 and step == 3:
                    if br == "center":
                        z["freq_b"][0, 0] = 0.0               # atrophied in A only
                    else:
                        z["std_b"][1, 1] = 1e-3               # secondary contribution below 20% in R only
                div = root / "runs/p0b" / f"seed{seed}" / "divergence"
                div.mkdir(parents=True, exist_ok=True)
                np.savez(div / f"{br}__step{step:06d}__{pd.PROBE}.npz", **z)
        gs.run(root, root / "gains" / f"seed{seed}", seed, torch.device("cpu"))


def _run(tmp_path, signal, monkeypatch, device="cpu"):
    root = tmp_path / "root"
    _tree(root, signal, monkeypatch)
    acts = [pd.run_acts(root, root / "gains", tmp_path / f"acts{s}", s, torch.device(device), batch=7)
            for s in pd.SEEDS]
    res = pd.run_analyze(root, [tmp_path / f"acts{s}" for s in pd.SEEDS], tmp_path / "an")
    return root, acts, res


def test_end_to_end_reproduced(tmp_path, monkeypatch):
    _patch(monkeypatch)
    root, acts, res = _run(tmp_path, True, monkeypatch)
    assert res["decision"]["status"] == "reproduced", res["decision"]
    assert all(res["decision"]["criteria"].values())
    for s in map(str, pd.SEEDS):
        g = res["seeds"][s]["grown"]
        assert g["passed"] and all(all(g[br]["inputs_equal_trunk"]) for br in pd.BRANCHES)
        imp = res["seeds"][s]["grown_imprint"]["center"]
        assert imp["own"]["median"] == pytest.approx(1.0) and imp["other"]["n"] == L * N
        fin = res["seeds"][s]["steps"]["3"]
        for stat in ("S_w", "S_a", "S_a_s", "abs_cos_v_perp", "abs_corr_p"):
            assert fin["null"][stat]["p"] == 0 and fin["null"][stat]["observed"] > 0
        assert fin["acts_check"]["diag_max_abs"] < 1e-8
        assert fin["imprint"]["center"]["common"]["own"]["median"] < 0.9      # the planted direction dominates
    counts = res["seeds"]["0"]["steps"]["3"]["counts"]
    assert counts == {"common": [N - 1, N - 1], "atrophy_one": [1, 1], "atrophy_both": [0, 0]}
    assert res["seeds"]["0"]["steps"]["3"]["null"]["S_w"]["n"] == 2 * (N - 1)
    assert res["seeds"]["0"]["steps"]["3"]["atrophy"]["S_w"]["n"] == 2
    for a in acts:
        assert a["n_positions"] == NDOCS * (PREFIX - pd.FIRST_TARGET)
        assert a["positions"] == [pd.FIRST_TARGET - 1, PREFIX - 2]
        assert all(c["max_abs"] <= pd.FORWARD_TOL for c in a["forward_check"].values())
        assert len(a["checkpoints"]) == 5
    assert res["outputs"]["pairs.npz"] == gs.sha256(tmp_path / "an/pairs.npz")
    assert len(res["checkpoints"]) == 2 * (3 + 2 * len(pd.STEPS)) and len(res["divergence_files"]) == 2 * 2 * len(pd.STEPS)
    assert len(res["plan_sha256"]) == 64 and len(res["script_sha256"]) == 64
    with np.load(tmp_path / "an/pairs.npz") as z:
        assert z["seed0_step3_S_a"].shape == (L, N) and z["seed1_step2_S_w_null"].shape == (200,)
        np.testing.assert_array_equal(z["seed0_step3_mask_common"], [[False] + [True] * 7, [True, False] + [True] * 6])
    # the stored correlations equal a direct computation from the activations of every analysed position
    docs = np.load(root / "gains/seed1/docs.npz")["tokens"]
    models = {}
    for key, (br, step) in {"trunk": ("B", 1), "center": ("center", 3), "center_rep": ("center_rep", 3)}.items():
        ck = torch.load(gs.checkpoint_path(root, 1, br, step), weights_only=True)
        models[key] = pd.load_model(ck, "cpu")
    ids = torch.as_tensor(docs[:, :-1], dtype=torch.long)
    with torch.no_grad():
        h = {k: hidden_activations(m, ids, use_amp=False) for k, m in models.items()}
    pos = slice(pd.FIRST_TARGET - 1, PREFIX - 1)
    with np.load(tmp_path / "acts1/step000003.npz") as z:
        for layer in range(L):
            x = {k: v.numpy() for k, v in pd.layer_series(h["trunk"][layer], h["center"][layer],
                                                          h["center_rep"][layer], N, pos).items()}
            got = pd.activation_corr(z, layer)
            for kind in pd.REGRESSIONS:
                np.testing.assert_allclose(got[f"corr_{kind}"], _direct_corr(x, kind), atol=1e-9)
    # existing outputs are never overwritten
    with pytest.raises(FileExistsError):
        pd.run_analyze(root, [tmp_path / "acts0"], tmp_path / "an")
    with pytest.raises(FileExistsError):
        pd.run_acts(root, root / "gains", tmp_path / "acts0", 0, torch.device("cpu"))
    # weights only: S_a is not evaluable, S_w is unchanged
    w = pd.run_analyze(root, [], tmp_path / "weights_only")
    assert w["decision"]["status"] == "not_evaluable"
    assert "S_a" not in w["seeds"]["0"]["steps"]["3"]["null"]
    assert w["seeds"]["0"]["steps"]["3"]["null"]["S_w"] == res["seeds"]["0"]["steps"]["3"]["null"]["S_w"]


def test_end_to_end_independent(tmp_path, monkeypatch):
    _patch(monkeypatch)
    _, _, res = _run(tmp_path, False, monkeypatch)
    assert res["decision"]["status"] == "not_reproduced", res["decision"]
    assert res["decision"]["statement"] == pd.STATEMENT[False]


def test_mismatched_inputs_are_refused(tmp_path, monkeypatch):
    _patch(monkeypatch)
    root, _, _ = _run(tmp_path, True, monkeypatch)
    # a divergence file that belongs to another checkpoint (|v| differs)
    f = root / "runs/p0b/seed1/divergence" / f"center__step000002__{pd.PROBE}.npz"
    z = dict(np.load(f))
    z["vnorm_a"] = z["vnorm_a"] * 1.01
    np.savez(f, **z)
    with pytest.raises(ValueError, match="vnorm_a"):
        pd.run_analyze(root, [], tmp_path / "x1")
    # an acts output that was modified after the run
    out = tmp_path / "acts0/step000002.npz"
    out.write_bytes(out.read_bytes() + b"\0")
    with pytest.raises(ValueError, match="sha256"):
        pd.run_analyze(root, [tmp_path / "acts0"], tmp_path / "x2")


@pytest.mark.skipif(not torch.cuda.is_available(), reason="needs CUDA")
def test_cuda_matches_cpu(tmp_path, monkeypatch):
    _patch(monkeypatch)
    monkeypatch.setattr(torch.backends.cuda.matmul, "allow_tf32", False)
    monkeypatch.setattr(torch.backends.cudnn, "allow_tf32", False)
    root = tmp_path / "root"
    _tree(root, True, monkeypatch)
    cpu = pd.run_acts(root, root / "gains", tmp_path / "cpu", 0, torch.device("cpu"), batch=7)
    gpu = pd.run_acts(root, root / "gains", tmp_path / "gpu", 0, torch.device("cuda"), batch=5)
    assert gpu["device"] != "cpu" and gpu["checkpoints"] == cpu["checkpoints"]
    for step in pd.STEPS:
        with np.load(tmp_path / f"cpu/step{step:06d}.npz") as a, np.load(tmp_path / f"gpu/step{step:06d}.npz") as b:
            assert sorted(a.files) == sorted(b.files)
            for layer in range(L):
                ca, cb = pd.activation_corr(a, layer), pd.activation_corr(b, layer)
                for k in ca:
                    np.testing.assert_allclose(ca[k], cb[k], atol=1e-4)


def test_report(tmp_path, monkeypatch):
    _patch(monkeypatch)
    root, _, res = _run(tmp_path, True, monkeypatch)
    path = tmp_path / "an/result.json"
    stored = json.loads(path.read_text())
    md, head = report.render(stored, path)
    assert head.startswith("第 3 步") and pd.STATEMENT[True] in head and pd.STATEMENT[True] in md
    for s in map(str, pd.SEEDS):
        for stat in pd.DECISION_STATS:
            r = stored["seeds"][s]["steps"]["3"]["null"][stat]
            assert f"| {s} | {stat} | {r['observed']:.4f} |" in md
    assert "nan" not in md.lower() and "None" not in md
    monkeypatch.setattr(sys, "argv", ["report", "--result", str(path), "--out", str(tmp_path / "r.md"),
                                      "--summary", str(tmp_path / "s.txt")])
    report.main()
    assert (tmp_path / "r.md").read_text() == md and (tmp_path / "s.txt").read_text() == head + "\n"
    # a statement that does not follow from the stored numbers is refused
    bad = json.loads(path.read_text())
    bad["seeds"]["0"]["steps"]["3"]["null"]["S_a"]["p"] = 0.5
    bad["seeds"]["0"]["steps"]["3"]["null"]["S_a"]["n_ge"] = 100
    with pytest.raises(ValueError, match="registered rule"):
        report.render(bad, path)
    # p = n_ge / n_perm; n_ge = 0 is shown as the bound with the count (Neon, T2)
    assert report.pval({"p": 0.0, "n_ge": 0, "n_perm": 1000}) == "< 0.001（1000 次置换中 0 次）"
    assert report.pval({"p": 0.002, "n_ge": 2, "n_perm": 1000}) == "0.002"
    assert report.pval(None) == "—" and report.pval({"p": None, "n_ge": None, "n_perm": 1000}) == "—"
    assert "< 0.005（200 次置换中 0 次）" in md and "（0.000）" not in md
    # weights only: rendered, not evaluable
    w = pd.run_analyze(root, [], tmp_path / "w")
    md, head = report.render(json.loads((tmp_path / "w/result.json").read_text()), tmp_path / "w/result.json")
    assert "不可评" in head and "未提供激活结果" in md
