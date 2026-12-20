"""scripts/p0b_cross_seed.py against brute force on synthetic activations (delta = 0, merged twins, self-match)
and scripts/report_p0b_cross_seed.py: same-parent double pairs, their random baseline (checked by enumerating
every sibling relation of small layers) and the report's input checks and output."""
import hashlib
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import pytest
import torch

REPO = Path(__file__).resolve().parents[1]
for sub in ("src", "scripts"):
    sys.path.insert(0, str(REPO / sub))
import p0b_cross_seed as pcs  # noqa: E402
import report_p0b_cross_seed as rcs  # noqa: E402

N_LAYERS, HALF = 2, 6
WIDTH = 2 * HALF                        # one split FFN layer: copies j and j + HALF of parent j
N_TOK = 4000


def twins() -> torch.Tensor:
    j = torch.arange(HALF)
    return torch.cat([torch.stack([l * WIDTH + j, l * WIDTH + HALF + j], 1) for l in range(N_LAYERS)])


def synthetic(seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Activations (N_TOK, N_LAYERS * WIDTH) of two split models built from shared latent features. Parent i
    of a has copies u_i +- s_i w_i + noise; b reuses the (u, w) of 8 of a's 12 parents in another order, with
    its own s and noise, and has 4 parents of its own; one copy in each model is dead (constant). Copies
    with a large s then match the same copy of the corresponding b parent (same-parent double pairs), copies
    with a small s compete for one partner; the two copies of a's parent 5 are made to resemble two different
    parents of b's own (a both-matched pair with different parents)."""
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((N_TOK, 64))
    n_par = N_LAYERS * HALF
    s_a = np.tile([0.0, 0.05, 0.2, 0.5, 0.8, 1.2], N_LAYERS)
    uw_a = [(2 * i, 2 * i + 1) for i in range(n_par)]
    shared = rng.permutation(n_par)[:8]
    uw_b = [uw_a[i] for i in shared] + [(40 + 2 * i, 41 + 2 * i) for i in range(n_par - 8)]
    uw_b = [uw_b[i] for i in rng.permutation(n_par)]
    s_b = rng.permutation(s_a)

    def model(uw, s, dead, override=None):
        x = np.empty((N_TOK, N_LAYERS * WIDTH))
        for i, ((u, w), si) in enumerate(zip(uw, s)):
            l, j = divmod(i, HALF)
            for c, sign in ((j, 1), (j + HALF, -1)):
                x[:, l * WIDTH + c] = g[:, u] + sign * si * g[:, w] + 0.3 * rng.standard_normal(N_TOK)
        for c, u in (override or {}).items():
            x[:, c] = g[:, u] + 0.3 * rng.standard_normal(N_TOK)
        x[:, dead] = 0.25
        return x
    return model(uw_a, s_a, dead=WIDTH + HALF + 5, override={5: 40, 5 + HALF: 42}), model(uw_b, s_b, dead=3)


def moments(a: np.ndarray, b: np.ndarray, batch: int = 700) -> dict:
    ta, tb = twins(), twins()
    acc = pcs.CrossMoments(a.shape[1], b.shape[1], ta, tb, torch.device("cpu"))
    for i in range(0, len(a), batch):
        acc.update(torch.from_numpy(a[i:i + batch]), torch.from_numpy(b[i:i + batch]))
    fin = acc.finalize()
    fin["n_layers"] = N_LAYERS
    return fin


def brute_units(x: np.ndarray, delta: float) -> tuple[np.ndarray, np.ndarray, int]:
    """Unit ids (first copy), unit activations and number of merged twin pairs: a pair with
    D = 1 - Corr(copy 1, copy 2) < delta (any pair at delta = inf, D NaN included) becomes their mean."""
    ids, cols, n_merged = [], [], 0
    for c1, c2 in twins().numpy():
        d = 1 - np.corrcoef(x[:, c1], x[:, c2])[0, 1] if x[:, c1].std() > 0 and x[:, c2].std() > 0 else np.nan
        if delta == np.inf or d < delta:
            ids.append(c1)
            cols.append((x[:, c1] + x[:, c2]) / 2)
            n_merged += 1
        else:
            ids += [c1, c2]
            cols += [x[:, c1], x[:, c2]]
    order = np.argsort(ids)
    return np.asarray(ids)[order], np.stack(cols, 1)[:, order], n_merged


def brute_match(a: np.ndarray, b: np.ndarray, delta: float) -> dict:
    ia, ua, ma = brute_units(a, delta)
    ib, ub, mb = brute_units(b, delta)
    za = (ua - ua.mean(0)) / np.where(ua.std(0) > 0, ua.std(0), 1)
    zb = (ub - ub.mean(0)) / np.where(ub.std(0) > 0, ub.std(0), 1)
    corr = za.T @ zb / len(ua)
    corr[ua.std(0) < pcs.DEAD_STD] = -np.inf
    corr[:, ub.std(0) < pcs.DEAD_STD] = -np.inf
    rb, cb = corr.argmax(1), corr.argmax(0)
    rows = np.arange(len(ia))
    ok = (cb[rb] == rows) & (corr[rows, rb] >= 0)
    return {"pairs": {(int(ia[r]), int(ib[rb[r]])): corr[r, rb[r]] for r in rows[ok]},
            "n_units": (len(ia), len(ib)), "n_merged": (ma, mb)}


def parent(x):
    return (x // WIDTH) * HALF + x % HALF


def brute_twin_counts(pairs: dict) -> tuple[list[int], int]:
    partner = {ia: ib for ia, ib in pairs}
    k, same = [0, 0, 0], 0
    for c1, c2 in twins().numpy():
        hit = [c in partner for c in (c1, c2)]
        k[sum(hit)] += 1
        if all(hit):
            same += int(parent(partner[c1]) == parent(partner[c2]))
    return k, same


def d_thresholds(a: np.ndarray) -> list[float]:
    """Two merge thresholds between observed D values of a (none within 1e-4), so some pairs merge."""
    d = sorted(1 - np.corrcoef(a[:, c1], a[:, c2])[0, 1] for c1, c2 in twins().numpy() if a[:, c2].std() > 0)
    out = []
    for i in (len(d) // 3, 2 * len(d) // 3):
        assert d[i + 1] - d[i] > 2e-4
        out.append((d[i] + d[i + 1]) / 2)
    return out


@pytest.fixture(scope="module")
def data():
    a, b = synthetic()
    return a, b, moments(a, b)


def test_delta0_matches_brute_force(data):
    a, b, fin = data
    res, pairs, pc = pcs.match(fin, twins(), twins(), 0.0, 0.0, WIDTH)
    bf = brute_match(a, b, 0.0)
    got = {tuple(map(int, p)): c for p, c in zip(pairs, pc)}
    assert set(got) == set(bf["pairs"])
    np.testing.assert_allclose([got[p] for p in sorted(got)], [bf["pairs"][p] for p in sorted(got)], atol=1e-5)
    assert res["n_rosetta"] == len(bf["pairs"]) and (res["n_units_a"], res["n_units_b"]) == bf["n_units"]
    assert res["rosetta_per_layer_a"] == np.bincount([p[0] // WIDTH for p in bf["pairs"]], minlength=N_LAYERS).tolist()
    k, same = brute_twin_counts(bf["pairs"])
    assert res["twins_a_matched_copies"] == k and res["twins_a_same_parent_double"] == same
    assert "twins_a_double_counted" not in res
    assert k[1] > 0 and k[2] > 0 and 0 < same < k[2]          # the synthetic data exercise every class


def test_merged_units_match_brute_force(data):
    a, b, fin = data
    for delta in d_thresholds(a) + [np.inf]:
        res, pairs, pc = pcs.match(fin, twins(), twins(), delta, 0.0, WIDTH)
        bf = brute_match(a, b, delta)
        got = {tuple(map(int, p)): c for p, c in zip(pairs, pc)}
        assert set(got) == set(bf["pairs"]), delta
        np.testing.assert_allclose([got[p] for p in sorted(got)], [bf["pairs"][p] for p in sorted(got)], atol=1e-5)
        assert (res["n_units_a"], res["n_units_b"]) == bf["n_units"]
        assert (res["n_merged_a"], res["n_merged_b"]) == bf["n_merged"]
        assert "twins_a_matched_copies" not in res


def test_self_match():
    a, _ = synthetic(1)
    fin = moments(a, a)
    alive = np.flatnonzero(a.std(0) >= pcs.DEAD_STD)
    _, pairs, _ = pcs.match(fin, twins(), twins(), 0.0, 0.0, WIDTH)
    assert sorted(map(tuple, pairs.tolist())) == [(int(i), int(i)) for i in alive]
    res, pairs, _ = pcs.match(fin, twins(), twins(), np.inf, 0.0, WIDTH)
    first = twins()[:, 0].tolist()
    assert sorted(map(tuple, pairs.tolist())) == [(i, i) for i in first] and res["n_merged_a"] == len(first)


def perfect_matchings(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for i, other in enumerate(rest):
        for m in perfect_matchings(rest[:i] + rest[i + 1:]):
            yield [(first, other)] + m


def test_both_matched_null_by_enumeration():
    n = 8
    matchings = list(perfect_matchings(list(range(n))))
    assert len(matchings) == 105
    for m in range(n + 1):
        hit = set(range(m))
        counts = [sum(u in hit and v in hit for u, v in mm) for mm in matchings]
        mean = Fraction(sum(counts), len(counts))
        var = Fraction(sum(c * c for c in counts), len(counts)) - mean ** 2
        got = rcs.both_matched_null(n, [m])
        assert got[0] == pytest.approx(float(mean), rel=1e-12, abs=1e-15)
        assert got[1] == pytest.approx(float(var), rel=1e-12, abs=1e-15)
    assert rcs.both_matched_null(n, [3, 5]) == pytest.approx(np.add(rcs.both_matched_null(n, [3]),
                                                                    rcs.both_matched_null(n, [5])))
    with pytest.raises(ValueError):
        rcs.both_matched_null(7, [2])


def test_both_matched_null_reproduces_hand_calculation():
    """seed 0 vs seed 1, center at +0.7B, unmerged: per-layer matched counts of a (PLAN 2c / R6)."""
    mean, var = rcs.both_matched_null(4096, [510, 1008, 959, 1171])
    assert round(mean, 1) == 435.1 and round(var ** 0.5, 1) == 15.7
    assert mean == pytest.approx(sum(m * (m - 1) / (2 * 4095) for m in [510, 1008, 959, 1171]), rel=1e-12)


def test_twin_counts_and_same_parent_mean_by_enumeration():
    n_layers, width, half = 2, 8, 4
    rng = np.random.default_rng(3)
    a = rng.permutation(n_layers * width)[:11]
    b = rng.permutation(n_layers * width)[:11]
    # force two same-parent double pairs: a's twins (0, 4) -> b's twins (9, 13); a's (10, 14) -> b's (1, 5)
    forced = {0: 9, 4: 13, 10: 1, 14: 5}
    keep = [i for i in range(11) if a[i] not in forced and b[i] not in forced.values()]
    pairs = np.array([(int(x), int(y)) for x, y in zip(a[keep], b[keep])] + list(forced.items()))
    pid = lambda x: (x // width) * half + x % half
    tc = rcs.twin_counts(pairs, width, width, n_layers)
    partner = dict(map(tuple, pairs.tolist()))
    sib = lambda x: x - half if x % width >= half else x + half
    both = [c for c in range(n_layers * width) if c % width < half and c in partner and sib(c) in partner]
    assert tc["both"] == len(both)
    assert tc["same_parent"] == sum(pid(partner[c]) == pid(partner[sib(c)]) for c in both) >= 2
    assert tc["matched_per_layer"] == np.bincount(pairs[:, 0] // width, minlength=n_layers).tolist()
    # expectation of same-parent double pairs over every sibling relation of each a-layer
    expect = Fraction(0)
    for l in range(n_layers):
        layer = list(range(l * width, (l + 1) * width))
        ms = list(perfect_matchings(layer))
        hits = sum(u in partner and v in partner and pid(partner[u]) == pid(partner[v]) for mm in ms for u, v in mm)
        expect += Fraction(hits, len(ms))
        h_l = sum(1 for p in set(pid(partner[c]) for c in layer if c in partner)
                  if sum(pid(partner[c]) == p for c in layer if c in partner) == 2)
        assert tc["h_per_layer"][l] == h_l
    assert sum(Fraction(h, width - 1) for h in tc["h_per_layer"]) == expect
    with pytest.raises(ValueError):
        rcs.twin_counts(np.array([[0, 1], [0, 2]]), width, width, n_layers)


def write_result(d: Path, name: str, fin: dict, deltas, split_b=True, old_key=False, tamper=False):
    results, arrays = [], {}
    for delta in deltas:
        res, pairs, pc = pcs.match(fin, twins(), twins() if split_b else None, delta, 0.0, WIDTH)
        if old_key and "twins_a_same_parent_double" in res:
            res["twins_a_double_counted"] = res.pop("twins_a_same_parent_double")
        if tamper and delta == 0:
            res["twins_a_matched_copies"][2] += 1
        results.append(res)
        arrays[f"pairs_delta{delta}"], arrays[f"corr_delta{delta}"] = pairs, pc
    summary = {"a": "a.pt", "b": "b.pt", "probe": "probe_x", "n_tokens": N_TOK, "split_a": True, "split_b": split_b,
               "min_corr": 0.0, "results": results}
    np.savez(d / f"{name}__probe_x.npz", **arrays)
    (d / f"{name}__probe_x.json").write_text(json.dumps(summary))
    return results


def test_report_main(data, tmp_path, monkeypatch):
    a, b, fin = data
    src = tmp_path / "in"
    src.mkdir()
    new = write_result(src, "seed0-center-step015259__seed1-center-step015259", fin, [0.0, 0.05, np.inf])
    write_result(src, "seed0-center-step004731__seed1-center-step004731", fin, [0.0, 0.05, np.inf], old_key=True)
    write_result(src, "seed0-center-step005341__seed1-center-step005341", fin, [0.0, 0.05, np.inf], split_b=False)
    out = tmp_path / "out"
    monkeypatch.setattr(sys, "argv", ["report_p0b_cross_seed.py", "--dir", str(src), "--out", str(out)])
    rcs.main()
    res = json.loads((out / "p0b_cross_seed.json").read_text())
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    pv = res["provenance"]
    assert pv["script_sha256"] == sha(rcs.__file__) and pv["plan_sha256"] == sha(REPO / "docs/PLAN.md")
    assert pv["git_head"] is None or len(pv["git_head"]) == 40
    rows = {r["step"]: r for r in res["rows"]}
    r0 = new[0]
    x = rows[15259]["delta0_baseline"]
    mean, var = rcs.both_matched_null(WIDTH, r0["rosetta_per_layer_a"])
    assert x["both_matched"] == r0["twins_a_matched_copies"][2] and x["same_parent"] == r0["twins_a_same_parent_double"]
    assert (x["both_matched_mean"], x["both_matched_sd"]) == pytest.approx((mean, var ** 0.5))
    assert x["other_parent"] == x["both_matched"] - x["same_parent"]
    assert x["other_parent_mean"] == pytest.approx(mean - x["same_parent_mean"])
    assert rows[4731]["delta0_baseline"] == x                  # old field name read the same way
    y = rows[5341]["delta0_baseline"]                          # b not split: no same-parent counts
    assert y["same_parent"] is None and y["same_parent_mean"] is None and y["both_matched"] == x["both_matched"]
    md = (out / "p0b_cross_seed.md").read_text()
    assert "同母体双配对" in md and "重复计数" not in md.replace("原称“重复计数”", "")
    assert md == rcs.render(res)
    with pytest.raises(SystemExit):
        rcs.main()                                             # existing output directory
    bad = tmp_path / "bad"
    bad.mkdir()
    write_result(bad, "seed0-center-step015259__seed1-center-step015259", fin, [0.0], tamper=True)
    monkeypatch.setattr(sys, "argv", ["report_p0b_cross_seed.py", "--dir", str(bad), "--out", str(tmp_path / "o2")])
    with pytest.raises(ValueError, match="differ"):
        rcs.main()
    assert not (tmp_path / "o2").exists()
