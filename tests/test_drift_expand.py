"""CPU synthetic checks for scripts/report_p0b_drift_expand.py: the copies' sum a1 + a2 (Corr with the parent from
the drift and divergence files), the cross-file consistency checks and the provenance of the summary JSON."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import report_p0b_drift_expand as rde  # noqa: E402

L, N, T = 2, 8, 400            # layers, parents per layer, probe tokens
STEPS = (10, 20)


def corr(x, y):
    """Pearson correlation along the last axis (population moments, as CopyPairMoments)."""
    x, y = x - x.mean(-1, keepdims=True), y - y.mean(-1, keepdims=True)
    return (x * y).sum(-1) / np.sqrt((x * x).sum(-1) * (y * y).sum(-1))


def copies(rng, shape):
    """A parent p and two copies with unequal scales, opposite or shared drift, and GELU-like positive parts."""
    p = rng.normal(size=(*shape, T))
    shared = rng.normal(size=(*shape, T))
    w = rng.uniform(-1, 1, (4, *shape, 1))
    a1 = rng.uniform(0.1, 3, (*shape, 1)) * (w[0] * p + w[1] * shared + rng.normal(size=(*shape, T)))
    a2 = rng.uniform(0.1, 3, (*shape, 1)) * (w[2] * p - w[3] * shared + 0.5 * rng.normal(size=(*shape, T)))
    return p, np.maximum(a1, -0.1), np.maximum(a2, -0.1)


def test_sum_corr_is_the_direct_correlation():
    p, a1, a2 = copies(np.random.default_rng(0), (50,))
    got = rde.sum_corr(corr(a1, p), corr(a2, p), a1.std(-1), a2.std(-1), corr(a1, a2))
    want = np.array([np.corrcoef(x1 + x2, q)[0, 1] for x1, x2, q in zip(a1, a2, p)])
    np.testing.assert_allclose(got, want, rtol=1e-12, atol=1e-14)
    # scale-free, and equal copies give the copy's own correlation
    np.testing.assert_allclose(rde.sum_corr(corr(a1, p), corr(a2, p), 7 * a1.std(-1), 7 * a2.std(-1),
                                            corr(a1, a2)), got, rtol=1e-12)
    np.testing.assert_allclose(rde.sum_corr(corr(a1, p), corr(a1, p), a1.std(-1), a1.std(-1), 1.0), corr(a1, p),
                               rtol=1e-12)


def test_sum_corr_edge_cases():
    """A constant copy (s = 0, its rho and c_12 NaN as CopyPairMoments writes them): the live copy's rho; both
    constant, or c_12 = -1 with equal scales (a constant sum): NaN; round-off below 0 under the root is clipped."""
    nan = np.nan
    got = rde.sum_corr(np.array([0.7, nan, nan, 0.5, 0.3]), np.array([nan, -0.4, nan, -0.5, 0.2]),
                       np.array([2.0, 0.0, 0.0, 1.5, 1.0]), np.array([0.0, 3.0, 0.0, 1.5, 1.0]),
                       np.array([nan, nan, nan, -1.0, -1.0 - 1e-15]))
    assert got[0] == 0.7 and got[1] == -0.4 and np.isnan(got[2:]).all()
    # the defined cases are unchanged (the earlier formula)
    p, a1, a2 = copies(np.random.default_rng(5), (20,))
    r1, r2, s1, s2, c = corr(a1, p), corr(a2, p), a1.std(-1), a2.std(-1), corr(a1, a2)
    earlier = (r1 * s1 + r2 * s2) / np.sqrt(s1 ** 2 + s2 ** 2 + 2 * c * s1 * s2)
    assert np.array_equal(rde.sum_corr(r1, r2, s1, s2, c), earlier)


def make_runs(root):
    """Drift (and, for the split branches, divergence) files of both seeds and probes; the expected sums."""
    rng = np.random.default_rng(1)
    want = {}
    for seed in (0, 1):
        for probe in rde.PROBES:
            freq = rng.uniform(0.02, 0.5, (L, N))
            freq[0, :2] = 0.005                                  # parents below MIN_FREQ are left out
            for step in STEPS:
                for b in rde.BRANCHES:
                    sub = "drift_expand" if b in ("E", "E_prime") else "drift"
                    f = root / f"seed{seed}" / sub / f"{b}__step{step:06d}__{probe}.npz"
                    f.parent.mkdir(parents=True, exist_ok=True)
                    if b in ("center", "center_rep"):
                        p, a1, a2 = copies(rng, (L, N))
                        c12 = corr(a1, a2)
                        np.savez(f, rho_1=corr(p, a1), rho_2=corr(p, a2), c_12=c12, freq_parent=freq,
                                 n_tokens=np.array(T))
                        div = root / f"seed{seed}" / "divergence" / f"{b}__step{step:06d}__{probe}.npz"
                        div.parent.mkdir(parents=True, exist_ok=True)
                        np.savez(div, D=1 - c12, std_a=a1.std(-1), std_b=a2.std(-1), n_tokens=np.array(T))
                        keep = freq >= rde.MIN_FREQ
                        want[seed, probe, step, b] = np.median(corr(p, a1 + a2)[keep])
                    else:
                        nan = np.full((L, N), np.nan)
                        np.savez(f, rho_1=rng.uniform(0.3, 1, (L, N)), rho_2=nan, c_12=nan, freq_parent=freq,
                                 n_tokens=np.array(T))
    return want


def resave(path, **changes):
    with np.load(path) as z:
        arrays = {k: z[k] for k in z.files}
    np.savez(path, **(arrays | changes))


@pytest.fixture
def runs(tmp_path, monkeypatch):
    monkeypatch.setattr(rde, "STEPS", STEPS)
    return tmp_path / "runs"


def test_summarize_copy_sum_and_counts(runs):
    want = make_runs(runs)
    rows, files = rde.summarize(runs)
    assert len(rows) == 2 * len(rde.PROBES) * len(STEPS)
    kept = L * N - 2
    for r in rows:
        for b in ("center", "center_rep"):
            assert r[b + "_sum"] == pytest.approx(want[r["seed"], r["probe"], r["step"], b], rel=1e-12)
            assert r["n_" + b] == 2 * kept and r["n_" + b + "_max"] == kept and r["n_" + b + "_sum"] == kept
        assert all(r["n_" + b] == kept for b in ("B", "E", "E_prime"))
    # inputs: every drift file and the divergence files of the split branches, with their hashes
    assert len(files) == 2 * len(rde.PROBES) * len(STEPS) * (len(rde.BRANCHES) + 2)
    assert sum("/divergence/" in f for f in files) == 2 * len(rde.PROBES) * len(STEPS) * 2
    # the pooled and better-copy columns are computed as before (r1 and r2 of the drift file only)
    z = np.load(runs / "seed1/drift" / f"center_rep__step{STEPS[1]:06d}__{rde.PROBES[1]}.npz")
    keep = z["freq_parent"] >= rde.MIN_FREQ
    r = next(x for x in rows if (x["seed"], x["probe"], x["step"]) == (1, rde.PROBES[1], STEPS[1]))
    assert r["center_rep"] == np.median(np.concatenate([z["rho_1"][keep], z["rho_2"][keep]]))
    assert r["center_rep_max"] == np.median(np.fmax(z["rho_1"][keep], z["rho_2"][keep]))


@pytest.mark.parametrize("what, match", [("n_tokens", "n_tokens"), ("c_12", "c_12 differs"),
                                         ("nan", "c_12 differs"), ("identity", "records"), ("seed", "records")])
def test_divergence_must_match_drift(runs, what, match):
    make_runs(runs)
    div = runs / "seed0/divergence" / f"center__step{STEPS[0]:06d}__{rde.PROBES[0]}.npz"
    with np.load(div) as z:
        D = z["D"].copy()
    if what == "n_tokens":
        resave(div, n_tokens=np.array(T + 1))
    elif what == "c_12":                     # e.g. the divergence file of another checkpoint
        D[1, 3] += 1e-9
        resave(div, D=D)
    elif what == "nan":
        D[1, 3] = np.nan
        resave(div, D=D)
    elif what == "identity":                 # a divergence file that records another step
        resave(div, ckpt_step=np.array(STEPS[1]), ckpt_path=np.array(f"/x/seed0/center/step{STEPS[1]:06d}.pt"),
               probe_path=np.array(f"/x/{rde.PROBES[0]}.npz"))
    else:                                    # ... or the same branch, step and probe of the other seed
        resave(div, ckpt_step=np.array(STEPS[0]), ckpt_path=np.array(f"/x/seed1/center/step{STEPS[0]:06d}.pt"),
               probe_path=np.array(f"/x/{rde.PROBES[0]}.npz"))
    with pytest.raises(ValueError, match=match):
        rde.summarize(runs)


def test_divergence_identity_when_recorded(runs):
    make_runs(runs)
    div = runs / "seed0/divergence" / f"center__step{STEPS[0]:06d}__{rde.PROBES[0]}.npz"
    resave(div, ckpt_step=np.array(STEPS[0]), ckpt_path=np.array(f"/x/seed0/center/step{STEPS[0]:06d}.pt"),
           probe_path=np.array(f"/x/{rde.PROBES[0]}.npz"))
    rde.summarize(runs)


@pytest.mark.parametrize("branch, step, key", [("E", STEPS[0], "freq_parent"), ("center_rep", STEPS[1], "freq_parent"),
                                               ("B", STEPS[1], "n_tokens")])
def test_branches_must_share_parent_and_tokens(runs, branch, step, key):
    make_runs(runs)
    sub = "drift_expand" if branch in ("E", "E_prime") else "drift"
    f = runs / f"seed1/{sub}/{branch}__step{step:06d}__{rde.PROBES[1]}.npz"
    with np.load(f) as z:
        value = z[key].copy()
    if key == "freq_parent":
        value[0, 5] *= 1 + 1e-12
    else:
        value = value + 1
    resave(f, **{key: value})
    with pytest.raises(ValueError, match="freq_parent or n_tokens differs"):
        rde.summarize(runs)


def test_main_writes_provenance_and_columns(runs, tmp_path, monkeypatch):
    make_runs(runs)
    out_json, out_md = tmp_path / "summary.json", tmp_path / "report.md"
    argv = ["report_p0b_drift_expand.py", "--runs", str(runs), "--json", str(out_json), "--md", str(out_md)]
    monkeypatch.setattr(sys, "argv", argv)
    rde.main()
    s = json.loads(out_json.read_text())
    assert s["script_sha256"] == hashlib.sha256(Path(rde.__file__).read_bytes()).hexdigest()
    assert s["plan_sha256"] == hashlib.sha256((rde.REPO / "docs/PLAN.md").read_bytes()).hexdigest()
    assert len(s["git_head"]) == 40 and set(s["git_head"]) <= set("0123456789abcdef")
    assert isinstance(s["git_modified"], list) and all(isinstance(x, str) for x in s["git_modified"])
    assert s["min_freq"] == rde.MIN_FREQ and s["c12_tol"] == rde.C12_TOL
    md = out_md.read_text()
    assert md.count("| center 副本和 | center_rep 副本和 |") == 2 * len(rde.PROBES)
    r = s["rows"][-1]
    assert (f"| {r['step']:,} | {r['B']:.3f} | {r['E']:.3f} | {r['E_prime']:.3f} | {r['center']:.3f} | "
            f"{r['center_max']:.3f} | {r['center_rep']:.3f} | {r['center_rep_max']:.3f} | {r['center_sum']:.3f} | "
            f"{r['center_rep_sum']:.3f} |") in md.split("\n")
    with pytest.raises(SystemExit, match="refusing"):
        rde.main()
