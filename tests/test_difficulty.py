"""Synthetic validation of the Phase 0b 2f difficulty analysis (p0b_difficulty.py) and its report."""
import hashlib
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import p0b_difficulty as dif  # noqa: E402
import p0b_gain_stats as gs  # noqa: E402
import report_p0b_difficulty as rp  # noqa: E402

ALL_STEPS = (4578, 5341, 7630, 10682, 12207, 15259)


# ---------------------------------------------------------------- building blocks

def test_matched_reproduces_gain_stats():
    """With the 2e strata (12 frequency bins), the generalized matcher equals gs.matched_summary."""
    rng = np.random.default_rng(3)
    n_doc = 40
    distance = rng.choice(3, (n_doc, 511), p=[.5, .2, .3])
    ppm = rng.choice([0.5, 3.0, 50.0, 200.0, 5000.0], (n_doc, 511), p=[.1, .2, .3, .005, .395])
    lengths = np.repeat([512, 1024], n_doc // 2)
    gain = rng.normal(size=(3, n_doc, 511))
    weights = rng.exponential(size=(9, n_doc))
    ref = gs.matched_summary(distance, ppm, lengths, gain, weights)
    pos = np.arange(128, 512)
    strata = (((pos // 64 - 2) * 3 + np.searchsorted([768, 1024], lengths, side="right")[:, None]) * 12
              + np.searchsorted(2.0 ** np.arange(11), ppm[:, 127:], side="right"))
    mine = dif.matched(strata, distance[:, 127:], gain[:, :, 127:], weights, gaps=gs.GAPS)
    for gap, (a, b) in gs.GAPS.items():
        p_ref, b_ref, s_ref = ref[gap]
        point, boot, support = mine[gap]
        assert support == s_ref and 0 < support["n_kept"] < support["n_strata"]
        np.testing.assert_allclose(point, p_ref[:, [a, b]], rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(boot, b_ref[:, :, [a, b]], rtol=1e-12, atol=1e-12)


def test_matched_without_support():
    distance = np.zeros((12, 384), int)
    distance[:, ::2] = 1  # no far targets
    out = dif.matched(np.zeros((12, 384), int), distance, np.ones((2, 12, 384)), np.ones((3, 12)))
    point, boot, support = out["far-never"]
    assert point is None and boot is None and support["n_kept"] == 0 and not support["evaluable"]
    assert support["coverage"] == {"far": None, "never": 0.0}
    assert out["near-never"][2]["evaluable"]


def test_quintiles_edges_go_up():
    edges, bins = dif.quintiles(np.arange(6.0))
    np.testing.assert_array_equal(edges, [1, 2, 3, 4])
    np.testing.assert_array_equal(bins, [0, 1, 2, 3, 4, 4])
    x = np.random.default_rng(0).normal(size=(50, 384))
    edges, bins = dif.quintiles(x)
    np.testing.assert_allclose(edges, np.quantile(x, [.2, .4, .6, .8]))
    assert np.bincount(bins.ravel()).tolist() == [3840] * 5


def test_frequency_bins_use_targets_from_128():
    freq = np.array([0, 10, 100, 1000, 998890])  # sums to 1e6, so counts are per million
    tokens = np.full((1, 512), 4)
    tokens[0, 128:133] = [0, 1, 2, 3, 4]
    tokens[0, 127] = 0  # target 127 is not used
    bins = dif.frequency_bins(freq, tokens)
    assert bins.shape == (1, 384)
    assert bins[0, :5].tolist() == [0, 1, 2, 3, 3] and (bins[0, 5:] == 3).all()


def test_frequency_step_takes_later_time_point():
    assert dif.frequency_step("B@7630-B@12207") == 12207
    assert dif.frequency_step("B@12207-B@15259") == 15259
    assert dif.frequency_step("B-center@12207") == 12207
    assert all(dif.frequency_step(k) in (12207, 15259) for k in dif.ITEMS)
    assert dif.SHARE_ALPHA == pytest.approx(0.05 / 12) and dif.MAIN_ALPHA == 0.025


def test_relative_gain_brute_force():
    rng = np.random.default_rng(5)
    n_doc = 7
    lb = rng.uniform(0.5, 3, (n_doc, 384))
    lb[0, :10] = 0.0  # excluded, whatever L_A is
    loss = {("B", dif.LAST): lb, ("center", dif.LAST): lb - rng.normal(0, .3, lb.shape),
            ("center_rep", dif.LAST): lb * 0.9}
    loss[("center", dif.LAST)][0, :10] = 1.0
    distance = rng.integers(0, 3, lb.shape)
    difficulty = rng.integers(0, 5, lb.shape)
    weights = rng.exponential(size=(11, n_doc))
    rel = dif.relative_gain(loss, distance, difficulty, weights)
    np.testing.assert_allclose([c["mean"] for c in rel["B-center_rep"]["cells"] if c["n"]], 0.1)
    w = np.broadcast_to(weights[:, :, None], (11, *lb.shape))
    for pair, a in zip(dif.MAIN_PAIRS, ("center", "center_rep")):
        ratio = (lb - loss[(a, dif.LAST)]) / np.where(lb > 0, lb, 1)
        for c in rel[pair]["cells"]:
            m = ((distance == gs.DISTANCES.index(c["distance"])) &
                 (difficulty == dif.QUINTILES.index(c["difficulty"])))
            assert c["n_excluded"] == (m & (lb == 0)).sum()
            m &= lb > 0
            assert c["n"] == m.sum()
            assert c["mean"] == pytest.approx(ratio[m].mean())
            boot = (w * ratio * m).sum((1, 2)) / (w * m).sum((1, 2))
            np.testing.assert_allclose(c["ci"], np.percentile(boot, [2.5, 97.5]))
        for d, r in zip(range(3), rel[pair]["distances"]):
            m = (distance == d) & (lb > 0)
            assert r["mean"] == pytest.approx(ratio[m].mean())


def share_inputs(seed=0, n_doc=9):
    rng = np.random.default_rng(seed)
    shape = (n_doc, 384)
    loss = {}
    for (lb, ls), (rb, rs) in dif.ITEMS.values():
        for key in ((lb, ls), (rb, rs)):
            loss.setdefault(key, rng.uniform(1, 4, shape))
    distance = rng.integers(0, 3, shape)
    freq_bins = {12207: rng.integers(0, 4, shape), 15259: rng.integers(0, 2, shape)}
    difficulty = rng.integers(0, 5, shape)
    return loss, distance, freq_bins, difficulty, rng.exponential(size=(13, n_doc))


def test_share_spectrum_brute_force():
    loss, distance, freq_bins, difficulty, weights = share_inputs()
    out = dif.share_spectrum(loss, distance, freq_bins, difficulty, weights)
    w = weights[:, :, None]
    boot = {}
    for name, ((lb, ls), (rb, rs)) in dif.ITEMS.items():
        gain = loss[(lb, ls)] - loss[(rb, rs)]
        it = out["items"][name]
        assert it["frequency_step"] == max(ls, rs)
        assert it["mean"] == pytest.approx(gain.mean())
        labels = {"distance": distance, "frequency": freq_bins[max(ls, rs)], "difficulty": difficulty}
        rows = it["groups"]
        boot[name] = []
        for r in rows:
            m = labels[r["margin"]] == dict(dif.MARGINS)[r["margin"]].index(r["label"])
            assert r["n"] == m.sum()
            assert r["contribution"] == pytest.approx(gain[m].sum() / gain.size)
            assert r["share"] == pytest.approx(gain[m].sum() / gain.sum())
            b = (w * gain * m).sum((1, 2)) / (w * gain).sum((1, 2))
            np.testing.assert_allclose(r["ci"], np.percentile(b, [2.5, 97.5]))
            boot[name].append(b)
        for margin, _ in dif.MARGINS:
            assert sum(r["share"] for r in rows if r["margin"] == margin) == pytest.approx(1)
    for pert, name in dif.SHARE_TESTS.items():
        for g, r in enumerate(out["reference"][pert]):
            a, b = out["items"][name]["groups"][g], out["items"][dif.REFERENCE]["groups"][g]
            assert r["diff"] == pytest.approx(a["share"] - b["share"])
            d = boot[name][g] - boot[dif.REFERENCE][g]
            np.testing.assert_allclose(r["ci"], np.quantile(d, [dif.SHARE_ALPHA / 2, 1 - dif.SHARE_ALPHA / 2]))
    # The B(7630)-B(12207) frequency margin follows step 12207, B(12207)-B(15259) follows 15259.
    for name, step in (("B@7630-B@12207", 12207), ("B@12207-B@15259", 15259)):
        counts = [r["n"] for r in out["items"][name]["groups"] if r["margin"] == "frequency"]
        assert counts == np.bincount(freq_bins[step].ravel(), minlength=4).tolist()


# ---------------------------------------------------------------- decision rules

def _main_seeds(values, evaluable=True):
    """values[(seed, pair, gap)] = (point, lo, hi)."""
    seeds = {s: {"main": {"other_seed": {p: {} for p in dif.MAIN_PAIRS}}} for s in dif.SEEDS}
    for (s, p, g), (x, lo, hi) in values.items():
        seeds[s]["main"]["other_seed"][p][g] = dict(evaluable=evaluable, gap=dict(gain=x, ci=[lo, hi]))
    return seeds


def _all(value):
    return {k: value for k in product(dif.SEEDS, dif.MAIN_PAIRS, dif.MAIN_GAPS)}


@pytest.mark.parametrize("change,key,status", [
    (None, "negative", {"far-never": "negative", "near-never": "negative"}),
    ((("1", "B-center_rep", "near-never"), (-.02, -.04, .001)), "undecided",
     {"far-never": "negative", "near-never": "undecided"}),
    ((("0", "B-center", "far-never"), (.01, -.04, -.001)), "undecided",
     {"far-never": "undecided", "near-never": "negative"}),
])
def test_main_verdict_negative(change, key, status):
    values = _all((-.02, -.04, -.001))
    if change:
        values[change[0]] = change[1]
    v = dif.main_verdict(_main_seeds(values))
    assert (v["key"], v["gaps"]) == (key, status)
    assert v["sentence"] == dif.MAIN_SENTENCES[key]


def test_main_verdict_positive_mixed_and_coverage():
    assert dif.main_verdict(_main_seeds(_all((.02, .001, .04))))["sentence"] == "控制难度后方向反转"
    values = _all((.02, .001, .04))
    values.update({k: (-.02, -.04, -.001) for k in values if k[2] == "near-never"})
    v = dif.main_verdict(_main_seeds(values))
    assert v["key"] == "undecided" and v["gaps"] == {"far-never": "positive", "near-never": "negative"}
    seeds = _main_seeds(_all((-.02, -.04, -.001)))
    seeds["1"]["main"]["other_seed"]["B-center"]["far-never"]["evaluable"] = False
    v = dif.main_verdict(seeds)
    assert v["key"] == "undecided" and v["gaps"]["far-never"] == "not_evaluable"
    assert v["sentence"] == "控制难度后未定"


def _share_seeds(ci):
    rows = lambda: [dict(margin=m, label=label, diff=0.0, ci=list(ci))  # noqa: E731
                    for m, labels in dif.MARGINS for label in labels]
    return {s: {"shares": {"other_seed": {"reference": {p: rows() for p in dif.SHARE_TESTS}}}}
            for s in dif.SEEDS}


def test_share_verdict():
    seeds = _share_seeds((-.01, .01))
    assert dif.share_verdict(seeds) == dict(key="compatible", sentence="与普通续训谱形相容或未定", groups=[])
    for s, p in product(dif.SEEDS, dif.SHARE_TESTS):
        cell = seeds[s]["shares"]["other_seed"]["reference"][p][7]  # 3 distances + 4 frequencies
        cell["diff"], cell["ci"] = .01, [.001, .02]
    v = dif.share_verdict(seeds)
    assert v["key"] == "different" and v["sentence"] == "与恒定学习率续训的谱形不同"
    assert v["groups"] == [dict(margin="difficulty", label="Q1", sign=1)]
    seeds["1"]["shares"]["other_seed"]["reference"]["center_rep"][7]["ci"] = [-.02, -.001]  # opposite sign
    assert dif.share_verdict(seeds)["key"] == "compatible"
    seeds["1"]["shares"]["other_seed"]["reference"]["center_rep"][7]["ci"] = None
    assert dif.share_verdict(seeds)["key"] == "compatible"
    seeds["1"]["shares"]["other_seed"]["reference"]["center_rep"][7].update(diff=None, ci=[.001, .02])  # N3: no point
    assert dif.share_verdict(seeds)["key"] == "compatible"


@pytest.mark.parametrize("sign", [1, -1])
def test_share_verdict_requires_point_estimate_sign(sign):
    """N2 (Neon, item 5): intervals that exclude 0 with one sign are not enough when a point estimate has the
    other sign (or is 0); the rule then matches main_verdict."""
    seeds = _share_seeds((-.01, .01))
    rows = [seeds[s]["shares"]["other_seed"]["reference"][p] for s, p in product(dif.SEEDS, dif.SHARE_TESTS)]
    for r in rows:
        r[2]["diff"], r[2]["ci"] = sign * .01, sorted([sign * .001, sign * .02])  # distance "far"
    assert dif.share_verdict(seeds)["groups"] == [dict(margin="distance", label="far", sign=sign)]
    for bad in (-sign * .001, 0.0):
        rows[3][2]["diff"] = bad
        assert dif.share_verdict(seeds) == dict(key="compatible", sentence="与普通续训谱形相容或未定", groups=[])


def test_share_table_column_follows_the_verdict_rule(tmp_path, monkeypatch):
    """The report's "四项同号且排除 0" column uses the same rule as share_verdict, point estimates included."""
    gains, extra = synthetic(tmp_path, monkeypatch)
    result = json.loads(json.dumps(dif.analyze(gains, extra)))
    never = dict(margin="distance", label="never", sign=1)
    assert never in dif.share_verdict(result["seeds"])["groups"]

    def never_row():
        rows = rp.share_tables(result, "other_seed")
        return next(r for r in rows if r.startswith("| 距离 未见 |") and r.endswith(("是 |", "否 |")))
    assert never_row().endswith("| 是 |")
    cell = result["seeds"]["0"]["shares"]["other_seed"]["reference"]["center"][0]
    assert cell["ci"][0] > 0 and cell["diff"] > 0
    cell["diff"] = -cell["diff"]
    assert never not in dif.share_verdict(result["seeds"])["groups"]
    assert never_row().endswith("| 否 |")
    cell["diff"] = None                          # N3: a missing point estimate with an interval: no TypeError
    assert never not in dif.share_verdict(result["seeds"])["groups"]
    assert never_row().endswith("| 否 |")


# ---------------------------------------------------------------- synthetic files end to end

def write_run(folder, seed, scored, docs, arrays, **meta_extra):
    folder.mkdir(parents=True)
    np.savez(folder / "docs.npz", **docs)
    for step in scored:
        np.savez(folder / f"step{step:06d}.npz", **arrays[step])
    outputs = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.glob("*.npz")}
    meta = dict(version=1, seed=seed, data_seed=100 + seed, n_docs=gs.N_DOCS, prefix_len=512,
                vocab_size=gs.VOCAB, steps=list(scored), branches=list(gs.BRANCHES),
                targets_seen={str(s): s * gs.BATCH for s in scored}, outputs=outputs,
                script_sha256="1" * 64, plan_sha256="3" * 64, probe_sha256="2" * 64,
                slurm_job_id=str(seed))
    meta.update(meta_extra)
    (folder / "meta.json").write_text(json.dumps(meta))


def synthetic(root, monkeypatch, main="negative", share="different", fault=None, n_docs=60, rich=False):
    """Planted gains: 'negative' makes never gain 0.5 and the rest 0.1 (far/near minus never < 0)."""
    monkeypatch.setattr(gs, "N_DOCS", n_docs)
    monkeypatch.setattr(gs, "VOCAB", 256)
    monkeypatch.setattr(gs, "REPLICATES", 40)
    rng = np.random.default_rng(0)
    tokens = rng.integers(0, 256, (n_docs, 512), dtype=np.int32)
    lengths = rng.choice([512, 900, 1024], n_docs).astype(np.int32) if rich else np.full(n_docs, 512, np.int32)
    docs = dict(tokens=tokens, lengths=lengths, doc_id=np.array([f"doc{i}" for i in range(n_docs)]))
    never = gs.distance_bins(tokens) == 0
    if rich:  # all four 2e frequency bins, proportional to the step
        p = np.r_[np.full(32, 5e-6), np.full(32, 5e-5), np.full(64, 5e-4), np.zeros(128)]
        p[128:] = (1 - p.sum()) / 128
    else:
        p = np.full(256, 1 / 256)

    def freq(step):
        total = step * gs.BATCH
        f = np.floor(total * p).astype(np.int64)
        f[-1] += total - f.sum()
        return f

    def pattern(kind):
        hi, lo = {"negative": (.5, .1), "positive": (.1, .5)}[kind]
        return np.where(never, hi, lo) + rng.normal(0, .01, never.shape)

    for seed in (0, 1):
        def noisy(x):
            return x + rng.normal(0, .01, x.shape)
        base = {s: rng.uniform(1, 5, never.shape) for s in ALL_STEPS}
        loss = {s: {b: noisy(base[s]) for b in gs.BRANCHES} for s in ALL_STEPS}
        loss[4578] = {b: base[4578] for b in gs.BRANCHES}
        last = loss[15259]
        last["B"] = base[15259]
        kinds = {"negative": ("negative", "negative"), "positive": ("positive", "positive"),
                 "mixed": ("negative", "positive")}[main]
        for b, kind in zip(("center", "center_rep"), kinds):
            last[b] = base[15259] - pattern(kind)
        mid = loss[12207]
        mid["B"] = base[12207]
        mid["center"] = base[12207] - pattern("negative")
        mid["center_rep"] = mid["center"].copy()
        loss[7630]["B"] = base[12207] + (noisy(np.full(never.shape, .3)) if share == "different"
                                         else mid["B"] - mid["center"])
        arrays = {}
        for s in ALL_STEPS:
            a = dict(freq=freq(s))
            for b in gs.BRANCHES:
                a[f"{b}_loss"] = loss[s][b].astype(np.float32)
                a[f"{b}_hit"] = a[f"{b}_loss"] < 1
            arrays[s] = a
        if fault == "counts" and seed == 1:
            arrays[12207]["freq"][0] += 800_000
            arrays[12207]["freq"][1] -= 800_000
        seed_docs = dict(docs)
        if fault == "tokens" and seed == 1:
            seed_docs["tokens"] = tokens.copy()
            seed_docs["tokens"][3, 300] = (tokens[3, 300] + 1) % 256
        write_run(root / "gains" / f"seed{seed}", seed, gs.STEPS, seed_docs, arrays)
        extra_docs = dict(docs)
        if fault == "extra_docs" and seed == 0:
            extra_docs["lengths"] = lengths + 1
        extra = dict(steps=[7630, 12208]) if fault == "extra_meta" and seed == 1 else {}
        write_run(root / "extra" / f"seed{seed}", seed, dif.EXTRA, extra_docs, arrays, **extra)
    return root / "gains", root / "extra"


@pytest.mark.parametrize("main,share,key,share_key", [
    ("negative", "different", "negative", "different"),
    ("positive", "compatible", "positive", "compatible"),
    ("mixed", "different", "undecided", "different"),
])
def test_planted_effects_reach_the_registered_sentences(tmp_path, monkeypatch, main, share, key, share_key):
    gains, extra = synthetic(tmp_path, monkeypatch, main, share)
    result = dif.analyze(gains, extra)
    assert result["verdicts"]["main"]["key"] == key
    assert result["verdicts"]["shares"]["key"] == share_key
    for s, p, g in product(dif.SEEDS, dif.MAIN_PAIRS, dif.MAIN_GAPS):
        m = result["seeds"][s]["main"]["other_seed"][p][g]
        assert m["evaluable"] and m["n_kept"] == m["n_strata"] == 30
    if share_key == "different":
        assert dict(margin="distance", label="never", sign=1) in result["verdicts"]["shares"]["groups"]
    rp.validate(json.loads(json.dumps(result)))


def reference_gap(distance, keys, gain, a, b):
    """Explicit loops over strata: both sides need >= 10 documents; weight = smaller side."""
    num = den = 0.0
    for key in set(map(tuple, keys.reshape(-1, keys.shape[-1]))):
        in_s = (keys == key).all(axis=-1)
        sides = [in_s & (distance == d) for d in (a, b)]
        if all(len(np.unique(np.nonzero(m)[0])) >= 10 for m in sides):
            w = min(m.sum() for m in sides)
            num += w * (gain[sides[0]].mean() - gain[sides[1]].mean())
            den += w
    return num / den


def test_strata_match_explicit_loops_and_other_seed_difficulty(tmp_path, monkeypatch):
    gains, extra = synthetic(tmp_path, monkeypatch, n_docs=200, rich=True)
    docs, data, _ = dif.load_inputs(gains, extra)
    weights = np.ones((3, gs.N_DOCS))
    out = dif.analyze_seed("0", docs, data, weights)
    tokens = docs["tokens"]
    other = np.mean([data["1"]["loss"][(b, dif.LAST)] for b in gs.BRANCHES], axis=0)
    edges = np.quantile(other, [.2, .4, .6, .8])
    assert out["difficulty"]["other_seed"]["edges"] == pytest.approx(edges.tolist())
    trunk = data["0"]["loss"][("B", dif.TRUNK)]
    assert out["difficulty"]["trunk"]["edges"] == pytest.approx(np.quantile(trunk, [.2, .4, .6, .8]).tolist())
    quint = (other[..., None] >= edges).sum(-1)
    freq = data["0"]["freq"][dif.LAST]
    ppm = freq[tokens[:, 128:]] / freq.sum() * 1e6
    fbin = (ppm[..., None] >= np.array([10, 100, 1000])).sum(-1)
    assert set(np.unique(fbin)) == {0, 1, 2, 3}
    lbin = np.select([docs["lengths"] < 768, docs["lengths"] < 1024], [0, 1], 2)
    pos = np.broadcast_to(np.arange(128, 512) // 64, fbin.shape)
    keys = np.stack([pos, np.broadcast_to(lbin[:, None], fbin.shape), fbin, quint], axis=-1)
    distance = gs.distance_bins(tokens)[:, 127:]
    loss = data["0"]["loss"]
    for pair in dif.MAIN_PAIRS:
        gain = loss[("B", dif.LAST)] - loss[(pair.split("-")[1], dif.LAST)]
        for gap, (a, b) in dif.MAIN_GAPS.items():
            m = out["main"]["other_seed"][pair][gap]
            assert m["n_kept"] > 0
            assert m["gap"]["gain"] == pytest.approx(reference_gap(distance, keys, gain, a, b), rel=1e-9)


@pytest.mark.parametrize("fault,error", [
    ("tokens", "probe tokens differ"), ("extra_docs", "documents differ"),
    ("extra_meta", "metadata mismatch"), ("counts", "training counts decreased"),
])
def test_reject_inconsistent_inputs(tmp_path, monkeypatch, fault, error):
    gains, extra = synthetic(tmp_path, monkeypatch, fault=fault)
    with pytest.raises(ValueError, match=error):
        dif.analyze(gains, extra)


def test_cli_end_to_end(tmp_path, monkeypatch):
    gains, extra = synthetic(tmp_path, monkeypatch)
    out = tmp_path / "out"
    argv = ["p0b_difficulty.py", "--gains", str(gains), "--extra", str(extra), "--out", str(out)]
    monkeypatch.setattr(sys, "argv", argv)
    dif.main()
    result = json.loads((out / "result.json").read_text())
    assert result["script_sha256"] == hashlib.sha256(Path(dif.__file__).read_bytes()).hexdigest()
    assert result["plan_sha256"] == hashlib.sha256((dif.REPO / "docs/PLAN.md").read_bytes()).hexdigest()
    assert len(result["git_head"]) == 40 and result["n_targets"] == 60 * 384
    with pytest.raises(SystemExit):  # the output directory must not exist
        dif.main()
    md_path, summary_path = tmp_path / "report.md", tmp_path / "summary.txt"
    monkeypatch.setattr(sys, "argv", ["report", "--result", str(out / "result.json"),
                                      "--out", str(md_path), "--summary", str(summary_path)])
    rp.main()
    md, summary = md_path.read_text(), summary_path.read_text().strip()
    assert md.split("\n")[2] == summary
    assert summary.startswith("第 15,259 步") and "控制难度后未见组收益仍更大" in summary
    assert "与恒定学习率续训的谱形不同" in summary
    m = result["seeds"]["1"]["main"]["other_seed"]["B-center_rep"]["far-never"]["gap"]
    assert f"{m['gain']:.5f} [{m['ci'][0]:.5f}, {m['ci'][1]:.5f}]" in summary
    r = result["seeds"]["0"]["shares"]["other_seed"]["reference"]["center"][0]
    assert f"{100 * r['diff']:.2f} [{100 * r['ci'][0]:.2f}, {100 * r['ci'][1]:.2f}]" in md
    assert "97.5%" in md and "99.58%" in md and "B(7630)−B(12207)" in md
    for block in md.split("\n\n"):
        if block.startswith("|"):
            assert len({s.count("|") for s in block.splitlines()}) == 1
    with pytest.raises(SystemExit):  # the report refuses to overwrite as well
        rp.main()


def test_report_rejects_tampered_verdict(tmp_path, monkeypatch):
    gains, extra = synthetic(tmp_path, monkeypatch, "positive", "compatible")
    result = json.loads(json.dumps(dif.analyze(gains, extra)))
    rp.validate(result)
    result["verdicts"]["main"] = dif.main_verdict(_main_seeds(_all((-.02, -.04, -.001))))
    with pytest.raises(ValueError, match="main verdict"):
        rp.validate(result)
    result = json.loads(json.dumps(dif.analyze(gains, extra)))
    result["seeds"]["0"]["main"]["other_seed"]["B-center"]["far-never"]["gap"]["gain"] += 1e-3
    with pytest.raises(ValueError, match="far-never"):
        rp.validate(result)
