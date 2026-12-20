"""Synthetic validation of the paired Phase 0b gain analysis."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import p0b_gain_stats as gs  # noqa: E402


def naive_distance(t):
    n, l = t.shape
    out = np.zeros((n, max(l - 1, 0)), dtype=np.int64)
    for r in range(n):
        for i in range(1, l):
            prev = [j for j in range(i) if t[r, j] == t[r, i]]
            out[r, i - 1] = i - prev[-1] if prev else 0
    return out


@pytest.mark.parametrize("dtype", [np.uint16, np.int32, np.int64])
@pytest.mark.parametrize("vocab", [1, 3, 50])
def test_distance_random(dtype, vocab):
    rng = np.random.default_rng(vocab)
    t = rng.integers(0, vocab, (6, 40)).astype(dtype)
    np.testing.assert_array_equal(gs.previous_distance(t), naive_distance(t))
    s = np.asfortranarray(t)[::2, ::3]
    np.testing.assert_array_equal(gs.previous_distance(s), naive_distance(s))


def test_distance_targeted():
    t = np.array([[65535, 0, 65535, 65535, 0]], dtype=np.uint16)
    np.testing.assert_array_equal(gs.previous_distance(t), [[0, 2, 1, 3]])
    np.testing.assert_array_equal(gs.previous_distance(np.full((2, 4), 7)), np.ones((2, 3)))
    np.testing.assert_array_equal(gs.previous_distance(np.arange(5)[None]), np.zeros((1, 4)))
    assert gs.previous_distance(np.zeros((3, 1), np.uint16)).shape == (3, 0)
    u = np.random.default_rng(1).choice([0, 65534, 65535], (4, 30)).astype(np.uint16)
    np.testing.assert_array_equal(gs.previous_distance(u), naive_distance(u))
    t = np.arange(36)[None]
    t[:, 32:] = [0, 2, 1, 0]
    np.testing.assert_array_equal(gs.distance_bins(t)[0, -5:], [0, 1, 1, 2, 1])


def test_decompose():
    rng = np.random.default_rng(0)
    g = rng.integers(0, 5, (7, 9)).astype(np.uint16)
    x = rng.normal(size=(7, 9))
    x[0, :4] = 0.0
    c, p, ng, net = gs.decompose(g, x, 8)
    assert all(a.shape == (8,) for a in (c, p, ng, net))
    for k in range(8):
        v = x[g == k]
        assert c[k] == v.size
        np.testing.assert_allclose([p[k], ng[k], net[k]], [v[v > 0].sum(), -v[v < 0].sum(), v.sum()], atol=1e-12)
    assert not c[5:].any() and not p[5:].any() and not ng[5:].any() and not net[5:].any()
    empty = gs.decompose(np.zeros((0, 3), np.int64), np.zeros((0, 3)), 4)
    assert all(a.shape == (4,) and not a.any() for a in empty)


NAMES = ("never", "near", "far")


def make(seed=0):
    rng = np.random.default_rng(seed)
    dist = rng.integers(0, 3, (24, 511))  # column = target - 1
    for k in range(2, 8):
        dist[:, 64 * k:64 * k + 3] = [0, 1, 2]  # every doc has all 3 distances in every stratum
    dist[:, 127] = 1  # target 128: alone in ppm bin [2,4) with one distance -> must be dropped
    ppm = np.ones((24, 511))
    ppm[:, 127] = 2.0
    ppm[:, :127] = rng.uniform(0, 1e6, (24, 127))
    gain = rng.normal(size=(6, 24, 511))
    gain[:, :, :127] = 1e6  # targets 1..127 must be ignored
    return dist, ppm, np.repeat([512, 768], 12), gain, rng.exponential(size=(7, 24))


def strata(skip=None):  # (rows, cols) of kept (position, length) strata, target 128 removed
    out = []
    for k in range(2, 8):
        c = np.arange(64 * k - 1, 64 * k + 63)  # targets 64k .. 64k+63
        out += [(np.arange(12 * g, 12 * g + 12), c[c != 127]) for g in (0, 1) if (k, g) != skip]
    return out


def reference(dist, _ppm, _lengths, gain, w, cells, groups=(0, 1, 2)):  # explicit loops: strata x distances
    sw, est, boot, ret = [], [], [], np.zeros(3, int)
    for rows, c in cells:
        D, G = dist[np.ix_(rows, c)], gain[:, rows][:, :, c]
        W = np.broadcast_to(w[:, rows, None], (len(w), *D.shape))  # doc weight on every position
        e, b, n = np.zeros((6, 3)), np.zeros((len(w), 6, 3)), np.zeros(3, int)
        for k in range(3):
            m = D == k
            n[k], e[:, k] = m.sum(), G[:, m].mean(1)
            b[:, :, k] = W[:, m] @ G[:, m].T / W[:, m].sum(1, keepdims=True)
        sw.append(n[list(groups)].min())
        est.append(e)
        boot.append(b)
        ret += n
    sw = np.array(sw) / np.sum(sw)  # fixed stratum weights proportional to min count over distances
    return np.tensordot(sw, est, 1), np.tensordot(sw, boot, 1), dict(zip(NAMES, ret.tolist()))


def run(data, cells, n_strata=14):
    est, boot, sup = gs.matched_summary(*data)["triple"]
    ref_est, ref_boot, ret = reference(*data, cells)
    np.testing.assert_allclose(est, ref_est, rtol=1e-10, atol=1e-12)  # also checks shape (6, 3)
    np.testing.assert_allclose(boot, ref_boot, rtol=1e-10, atol=1e-12)  # all replicates (7, 6, 3)
    elig = {s: int((data[0][:, 127:] == k).sum()) for k, s in enumerate(NAMES)}  # targets 128..511
    assert (sup["n_strata"], sup["n_kept"], sup["eligible"], sup["retained"]) == (n_strata, len(cells), elig, ret)
    assert all(sup["coverage"][s] == pytest.approx(ret[s] / elig[s]) for s in NAMES)
    assert bool(sup["evaluable"]) == all(ret[s] >= 0.5 * elig[s] for s in NAMES)
    return sup


def test_main_drops_excluded_targets_and_single_distance_stratum():
    sup = run(make(), strata())  # 14 occupied strata (12 + two target-128 strata), 12 kept
    assert sup["eligible"]["near"] - sup["retained"]["near"] == 24 and sup["evaluable"]


def test_stratum_with_far_in_only_nine_docs_is_dropped():
    data = make(1)
    dist = data[0]
    dist[:9, 447:] = 2
    dist[:9, 447:449] = [0, 1]  # (pos 7, len 512): docs 0-8 get 62 far tokens each
    dist[9:12, 447:] %= 2  # docs 9-11: no far there -> only 9 < 10 distinct far docs
    sup = run(data, strata(skip=(7, 0)))
    assert sup["eligible"]["far"] - sup["retained"]["far"] == 9 * 62


def test_missing_support_returns_none():
    data = make()
    data[0][data[0] == 2] = 0  # no far targets anywhere
    est, boot, sup = gs.matched_summary(*data)["triple"]
    assert est is None and boot is None and (sup["n_strata"], sup["n_kept"]) == (14, 0)
    assert not sup["evaluable"] and sup["eligible"]["far"] == 0 and sup["coverage"]["far"] is None
    assert sup["retained"]["never"] == 0 and sup["coverage"]["never"] == 0


def test_coverage_gate_and_minimum_document_boundary():
    distance = np.tile(np.arange(511) % 3, (20, 1))
    ppm = np.ones_like(distance)
    lengths = np.full(20, 1024)
    lengths[:10] = 1023
    gains = np.ones((4, 20, 511))
    weights = np.ones((1, 20))
    # Length 1024 has ten distinct docs, length 1023 is split into two sets of five.
    ppm[:5] = 2
    _, _, support = gs.matched_summary(distance, ppm, lengths, gains, weights)["triple"]
    assert support["n_kept"] == 6 and support["evaluable"]
    assert set(support["coverage"].values()) == {0.5}
    ppm[-1, -1] = 0
    point, _, support = gs.matched_summary(distance, ppm, lengths, gains, weights)["triple"]
    assert point is not None and not support["evaluable"]


def test_frequency_edges_hit_orientation_and_weighted_sums():
    freq = np.array([0, 10, 100, 1000, 998890])
    docs = dict(tokens=np.array([[4, 0, 1, 2, 3]]))
    losses = {b: np.array([[1., 2., 3., 4.]]) for b in gs.BRANCHES}
    losses["B"] = np.array([[1., 3., 1., 7.]])
    hits = {b: np.array([[False, True, False, True]]) for b in gs.BRANCHES}
    hits["B"] = np.array([[False, False, True, True]])
    result = gs.analyze_step(gs.STEPS[0], docs, gs.distance_bins(docs["tokens"]),
                             freq, losses, hits, None)
    assert result["jump"]["center"] == 1.5
    c = result["contrasts"]["B-center"]
    assert c["all"]["gain"] == 0.5
    assert c["all"]["improvement"] == 1 and c["all"]["regression"] == 0.5
    assert [r["gain"] for r in c["frequencies"]] == [0, 1, -2, 3]
    assert [r["gain"] for r in c["distances"]] == [0.5, None, None]
    assert [r["contribution"] for r in c["cells"]] == [0., .25, -.5, .75] + [0.] * 8
    assert [r["transition"] for r in c["transitions"]] == ["00", "01", "10", "11"]
    np.testing.assert_allclose([r["delta_p"] for r in c["transitions"]],
                               (np.exp(-losses["center"]) - np.exp(-losses["B"]))[0])
    assert result["contrasts"]["E-center"]["transitions"][1]["delta_p"] is None


def test_attach_intervals_matches_brute_force():
    rng = np.random.default_rng(0)
    n_docs, length = 15, 511
    gain = rng.normal(size=(6, n_docs, length))
    distance = rng.choice(2, size=(n_docs, length), p=[0.9, 0.1])
    frequency = rng.choice(4, size=(n_docs, length), p=[0.6, 0.25, 0.1, 0.05])
    frequency[:5] = 0
    weights = rng.exponential(1.0, size=(83, n_docs))
    originals = [a.copy() for a in (gain, distance, frequency)]
    contrasts = {n: {"all": {}, "distances": [{} for _ in range(3)],
                     "frequencies": [{} for _ in range(4)]} for n in gs.MATCHED_NAMES}
    gs.attach_intervals(contrasts, gain, distance, frequency, weights)
    for before, after in zip(originals, (gain, distance, frequency)):
        np.testing.assert_array_equal(before, after)
    w = weights[:, :, None]

    def brute(c, mask):
        return gs.interval((w * gain[c] * mask).sum((1, 2)) / (w * mask).sum((1, 2)), gs.ALPHA)

    for c, name in enumerate(gs.MATCHED_NAMES):
        np.testing.assert_allclose(contrasts[name]["all"]["ci"], brute(c, np.ones_like(gain[c])))
        assert contrasts[name]["distances"][2]["ci"] is None
        for j in range(2):
            np.testing.assert_allclose(contrasts[name]["distances"][j]["ci"], brute(c, distance == j))
        for k in range(4):
            np.testing.assert_allclose(contrasts[name]["frequencies"][k]["ci"], brute(c, frequency == k))


def test_paired_percentiles():
    distance, ppm, lengths, gain, weights = make(11)
    x = {name: {} for name in gs.MATCHED_NAMES}
    gs.primary_intervals(x, distance, ppm, lengths, gain, weights)
    for i, name in enumerate(gs.MATCHED_NAMES):
        matched = x[name]["matched"]
        for key, groups in gs.MATCHES.items():
            point, boot, _ = reference(distance, ppm, lengths, gain, weights, strata(), groups)
            for d in groups:
                label = NAMES[d]
                assert matched[key]["gain"][label] == pytest.approx(point[i, d])
                np.testing.assert_allclose(matched[key]["ci"][label],
                                           np.percentile(boot[:, i, d], [2.5, 97.5]))
            for gap in (gs.GAPS if key == "triple" else (key,)):
                a, b = gs.GAPS[gap]
                row = matched[key][gap if key == "triple" else "gap"]
                assert row["gain"] == pytest.approx(point[i, a] - point[i, b])
                tails = [.625, 99.375] if i < 4 and key.startswith("far-") else [2.5, 97.5]
                dist = boot[:, i, a] - boot[:, i, b]
                np.testing.assert_allclose(row["ci"], np.percentile(dist, tails))


def test_disjoint_pairs_and_pooled_frequency_tail():
    # Three pairs occupy separate position strata. A missing third distance
    # must not discard either group. The last three strata contain only near.
    distance = np.ones((10, 511), int)
    distance[:, 127:191] = np.tile([2, 0], 32)
    distance[:, 191:255] = np.tile([2, 1], 32)
    distance[:, 255:319] = np.tile([1, 0], 32)
    ppm = np.where(distance == 2, 1024.0, 65536.0)
    lengths = np.full(10, 512)
    rng = np.random.default_rng(4)
    gain = rng.normal(size=(6, 10, 511))
    weights = rng.exponential(size=(263, 10))  # span multiple matrix products
    c = {name: {} for name in gs.MATCHED_NAMES}
    gs.primary_intervals(c, distance, ppm, lengths, gain, weights)
    m = c["B-center"]["matched"]
    assert m["triple"]["n_kept"] == 0
    assert m["triple"]["far-near"] == {"gain": None, "ci": None}
    assert m["far-never"]["evaluable"]
    assert not m["far-near"]["evaluable"]
    assert not m["near-never"]["evaluable"]
    for j, (key, name) in enumerate((("far-never", "far"), ("far-near", "far"),
                                     ("near-never", "near"))):
        assert m[key]["n_kept"] == 1
        start = 127 + 64 * j
        left, right = (gain[0, :, start + d:start + 64:2].mean(1) for d in (0, 1))
        assert m[key]["gain"][name] == pytest.approx(left.mean())
        assert m[key]["gap"]["gain"] == pytest.approx((left - right).mean())
        values = [np.average(left - right, weights=w) for w in weights]
        tails = [2.5, 97.5] if j == 2 else [.625, 99.375]
        np.testing.assert_allclose(m[key]["gap"]["ci"], np.percentile(values, tails))


def synthetic_files(root, monkeypatch, fault=None):
    monkeypatch.setattr(gs, "N_DOCS", 12)
    monkeypatch.setattr(gs, "VOCAB", 128)
    monkeypatch.setattr(gs, "REPLICATES", 17)
    rng = np.random.default_rng(0)
    tokens = rng.integers(0, gs.VOCAB, (12, 512), dtype=np.int32)
    losses = rng.random((12, 511), dtype=np.float32)
    for seed in (0, 1):
        folder = root / f"seed{seed}"
        folder.mkdir()
        ids = np.arange(12).astype(str)
        if seed and fault == "unpaired":
            ids = ids[::-1]
        if seed and fault == "prefix":
            tokens[1] = tokens[0]
        np.savez(folder / "docs.npz", tokens=tokens, lengths=np.full(12, 513, np.int32), doc_id=ids)
        for step in gs.STEPS:
            freq = np.full(128, step * gs.BATCH // 128, np.int64)
            a = dict(freq=freq)
            for k, b in enumerate(gs.BRANCHES):
                a[b + "_loss"] = losses * (1 + k) if step != gs.STEPS[0] else losses
                a[b + "_hit"] = a[b + "_loss"] < .8
            if step == gs.STEPS[-1] and seed:
                if fault == "shape":
                    a["B_hit"] = a["B_hit"][:, 1:]
                if fault == "nan":
                    a["B_loss"][0, 0] = np.nan
                if fault == "freq":
                    freq[0] += 1
            np.savez(folder / f"step{step:06d}.npz", **a)
        hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.glob("*.npz")}
        if seed and fault == "hash":
            hashes["docs.npz"] = "a" * 64
        meta = dict(version=1, seed=seed, data_seed=100 + seed, n_docs=12, prefix_len=512,
                    vocab_size=128, steps=gs.STEPS, branches=gs.BRANCHES,
                    targets_seen={str(s): gs.BATCH * s for s in gs.STEPS}, outputs=hashes,
                    script_sha256="1" * 64, probe_sha256="2" * 64, plan_sha256="3" * 64)
        (folder / "meta.json").write_text(json.dumps(meta))


def test_identical_seeds_reuse_bootstrap_weights(tmp_path, monkeypatch):
    synthetic_files(tmp_path, monkeypatch)
    out = tmp_path / "nested" / "result.json"
    gs.write_json(out, gs.analyze(tmp_path))
    result = json.loads(out.read_text())
    assert result["seeds"]["0"] == result["seeds"]["1"]
    assert result["n_targets"] == 12 * 511
    step = result["seeds"]["0"][str(gs.STEPS[-1])]
    assert step["contrasts"]["B-center"]["matched"]["triple"]["evaluable"]
    assert step["contrasts"]["E-center"]["matched"] is None
    with pytest.raises(ValueError):
        gs.write_json(out, {"bad": float("nan")})
    assert json.loads(out.read_text()) == result


@pytest.mark.parametrize("fault,error", [
    ("unpaired", "unpaired probe"), ("prefix", "duplicate token"), ("hash", "sha256 mismatch"),
    ("shape", "B_hit"), ("nan", "B_loss"), ("freq", "bad freq"),
])
def test_reject_inconsistent_sources(tmp_path, monkeypatch, fault, error):
    synthetic_files(tmp_path, monkeypatch, fault)
    with pytest.raises(ValueError, match=error):
        gs.analyze(tmp_path)
