"""Check streaming correlation and mutual-nearest-neighbour matching against brute force."""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.neuron_stats import (ColumnTopTwo, NeuronMoments, PairedMoments, mutual_best,  # noqa: E402
                                    row_top_two, standardize)


def _synthetic(seed: int = 0, n_tok: int = 5000):
    rng = np.random.default_rng(seed)
    latent = rng.standard_normal((n_tok, 6))
    a = rng.standard_normal((n_tok, 24)) * 0.5
    b = rng.standard_normal((n_tok, 20)) * 0.5
    # planted shared features: a[:, i] ~ b[:, j] for a few (i, j)
    for i, j, k in [(0, 3, 0), (5, 11, 1), (9, 0, 2), (17, 19, 3), (23, 7, 4)]:
        a[:, i] += latent[:, k] * 2.0
        b[:, j] += latent[:, k] * 1.5 + 0.3
    a[:, 12] = 0.7          # dead neuron on side A
    b[:, 4] = np.abs(latent[:, 5])  # non-Gaussian marginal
    return a.astype(np.float32), b.astype(np.float32)


def _brute_force(a: np.ndarray, b: np.ndarray, min_corr: float = 0.0):
    za = (a - a.mean(0)) / np.where(a.std(0) < 1e-6, np.inf, a.std(0))
    zb = (b - b.mean(0)) / np.where(b.std(0) < 1e-6, np.inf, b.std(0))
    corr = za.T @ zb / a.shape[0]
    dead_a, dead_b = a.std(0) < 1e-6, b.std(0) < 1e-6
    c = corr.copy()
    c[dead_a, :] = -np.inf
    c[:, dead_b] = -np.inf
    row_best, col_best = c.argmax(1), c.argmax(0)
    pairs = {(i, int(row_best[i])) for i in range(c.shape[0])
             if np.isfinite(c[i, row_best[i]]) and c[i, row_best[i]] >= min_corr and col_best[row_best[i]] == i}
    return corr, pairs


def test_streaming_matches_brute_force():
    a, b = _synthetic()
    corr_ref, pairs_ref = _brute_force(a, b)

    # pass 1: moments, streamed in uneven batches
    ma, mb = NeuronMoments(a.shape[1], "cpu"), NeuronMoments(b.shape[1], "cpu")
    batches = np.array_split(np.arange(a.shape[0]), 7)
    for idx in batches:
        ma.update(torch.from_numpy(a[idx]))
        mb.update(torch.from_numpy(b[idx]))
    sa, sb = ma.finalize(), mb.finalize()
    assert bool(sa["dead"][12]) and int(sa["dead"].sum()) == 1

    # pass 2: A in row blocks of 10, B all columns
    cols = ColumnTopTwo(b.shape[1], "cpu")
    row_parts, corr_rows = [], []
    for start in range(0, a.shape[1], 10):
        stop = min(start + 10, a.shape[1])
        acc = torch.zeros(stop - start, b.shape[1])
        for idx in batches:
            za = standardize(torch.from_numpy(a[idx][:, start:stop].copy()), sa, slice(start, stop))
            zb = standardize(torch.from_numpy(b[idx].copy()), sb)
            acc.addmm_(za.T, zb)
        corr = acc / ma.n
        corr_rows.append(corr.clone())
        corr[sa["dead"][start:stop], :] = float("-inf")
        corr[:, sb["dead"]] = float("-inf")
        row_parts.append(row_top_two(corr))
        cols.update(corr, start)
    corr_stream = torch.cat(corr_rows).numpy()
    live = ~sa["dead"].numpy()
    np.testing.assert_allclose(corr_stream[live], corr_ref[live], atol=1e-5)

    rows = type(row_parts[0])(*[torch.cat([getattr(p, f) for p in row_parts])
                                for f in ("best_val", "best_idx", "second_val")])
    pairs = {tuple(map(int, p)) for p in mutual_best(rows, cols.result())}
    assert pairs == pairs_ref
    assert {(0, 3), (5, 11), (9, 0), (17, 19), (23, 7)} <= pairs
    assert all(p[0] != 12 for p in pairs)


def test_paired_moments_match_corrcoef():
    rng = np.random.default_rng(1)
    n_tok, n = 4000, 9
    base = rng.standard_normal((n_tok, n))
    xs = [base + rng.standard_normal((n_tok, n)) * s for s in (0.1, 0.5, 2.0)]
    xs = [(x + 50.0).astype(np.float32) for x in xs]  # large mean relative to spread
    xs[2][:, 4] = 3.0                                    # dead in one set
    pm = PairedMoments(3, n, "cpu")
    for idx in np.array_split(np.arange(n_tok), 5):
        pm.update([torch.from_numpy(x[idx].copy()) for x in xs])
    stats, corr = pm.finalize()
    assert pm.pairs == [(0, 1), (0, 2), (1, 2)]
    for k, (c, c2) in enumerate(pm.pairs):
        for i in range(n):
            if c2 == 2 and i == 4:
                assert corr[k, i] == 0.0 and bool(stats[2]["dead"][4])
                continue
            ref = np.corrcoef(xs[c][:, i].astype(np.float64), xs[c2][:, i].astype(np.float64))[0, 1]
            assert abs(float(corr[k, i]) - ref) < 1e-4, (c, c2, i, float(corr[k, i]), ref)


if __name__ == "__main__":
    test_streaming_matches_brute_force()
    test_paired_moments_match_corrcoef()
    print("ok")
