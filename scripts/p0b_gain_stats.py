"""Paired prediction gains on the Phase 0b FineWeb-Edu prefixes.

Loss differences are left minus right. Contributions (including the positive
and negative parts) are normalized by the number of targets in the full probe.
Only within-stratum means are reweighted in the paired document bootstrap.
"""
import argparse
import hashlib
import io
import json
import os
import re
import tempfile
from pathlib import Path

import numpy as np


BRANCHES = ("center", "center_rep", "B", "E", "E_prime")
PRIMARY = ("B-center", "E_prime-center", "B-center_rep", "E_prime-center_rep")
MATCHED_NAMES = PRIMARY + ("B-E_prime", "center_rep-center")
CONTRASTS = PRIMARY + ("B-E", "E-center", "E-center_rep", "B-E_prime", "E-E_prime",
                       "center_rep-center")
STEPS = (4578, 5341, 10682, 15259)
N_DOCS, LENGTH, VOCAB, BATCH = 2048, 512, 50304, 65536
DISTANCES = ("never", "near", "far")
GAPS = {"far-never": (2, 0), "far-near": (2, 1), "near-never": (1, 0)}
MATCHES = GAPS | {"triple": (0, 1, 2)}
FREQUENCIES = ("0-10", "10-100", "100-1000", "1000+")
REPLICATES, RNG_SEED, JUMP_TOL = 5000, 0, 1e-4
ALPHA, MATCHED_ALPHA = 0.05, 0.05 / 4
MIN_DOCS, MIN_COVERAGE = 10, 0.5


def read_arrays(path: Path, meta: dict, schema: dict) -> dict:
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != meta["outputs"].get(path.name):
        raise ValueError(f"{path}: sha256 mismatch")
    z = np.load(io.BytesIO(data), allow_pickle=False)
    if not isinstance(z, np.lib.npyio.NpzFile):
        raise ValueError(f"{path}: not an npz archive")
    with z:
        if sorted(z.files) != sorted(schema):
            raise ValueError(f"{path}: fields {sorted(z.files)}")
        out = {}
        for k, (shape, dtype) in schema.items():
            a = z[k]
            if a.shape != tuple(shape) or not np.issubdtype(a.dtype, dtype):
                raise ValueError(f"{path}:{k} bad {a.shape} {a.dtype}")
            out[k] = a
    return out


def load_seed(folder: Path, seed: int):
    meta = json.loads((folder / "meta.json").read_text())
    want = dict(version=1, seed=seed, data_seed=100 + seed, n_docs=N_DOCS,
                prefix_len=LENGTH, vocab_size=VOCAB, steps=list(STEPS),
                branches=list(BRANCHES),
                targets_seen={str(s): s * BATCH for s in STEPS})
    if not isinstance(meta, dict):
        raise ValueError(f"{folder}: invalid metadata")
    bad = [k for k, v in want.items() if meta.get(k) != v]
    if bad:
        raise ValueError(f"{folder}: metadata mismatch {bad}")
    for k in ("script_sha256", "plan_sha256", "probe_sha256"):
        if not re.fullmatch("[a-f0-9]{64}", str(meta.get(k))):
            raise ValueError(f"{folder}: missing or invalid {k}")
    names = {"docs.npz", *(f"step{s:06d}.npz" for s in STEPS)}
    if not isinstance(meta.get("outputs"), dict) or not names <= set(meta["outputs"]):
        raise ValueError(f"{folder}: missing output hashes")
    docs = read_arrays(folder / "docs.npz", meta, {
        "tokens": ((N_DOCS, LENGTH), np.int32),
        "lengths": ((N_DOCS,), np.int32),
        "doc_id": ((N_DOCS,), np.str_)})
    t, n, ids = docs["tokens"], docs["lengths"], docs["doc_id"]
    if t.min() < 0 or t.max() >= VOCAB:
        raise ValueError("docs: token out of vocabulary")
    if n.min() < LENGTH or n.max() > 1024:
        raise ValueError("docs: length out of range")
    if len(set(ids.tolist())) != N_DOCS or not all(ids):
        raise ValueError("docs: duplicate or missing doc_id")
    if len(np.unique(t, axis=0)) != N_DOCS:
        raise ValueError("docs: duplicate token rows")
    return meta, docs


def load_step(folder: Path, meta: dict, step: int):
    if step not in STEPS:
        raise ValueError(f"unknown step {step}")
    shp = (N_DOCS, LENGTH - 1)
    schema = {"freq": ((VOCAB,), np.int64)}
    for b in BRANCHES:
        schema[f"{b}_loss"] = (shp, np.float32)
        schema[f"{b}_hit"] = (shp, np.bool_)
    a = read_arrays(folder / f"step{step:06d}.npz", meta, schema)
    freq, total = a["freq"], step * BATCH
    if freq.min() < 0 or freq.max() > total or int(freq.sum()) != total:
        raise ValueError(f"step {step}: bad freq")
    losses = {b: a[f"{b}_loss"] for b in BRANCHES}
    hits = {b: a[f"{b}_hit"] for b in BRANCHES}
    for b, x in losses.items():
        if not np.isfinite(x).all() or (x < 0).any():
            raise ValueError(f"step {step}: bad {b}_loss")
    return freq, losses, hits


def previous_distance(tokens):
    """Return distances for targets 1..L-1. Stable sorting preserves document order."""
    order = np.argsort(tokens, axis=1, kind="stable")
    sorted_tokens = np.take_along_axis(tokens, order, axis=1)
    equal = sorted_tokens[:, 1:] == sorted_tokens[:, :-1]
    out = np.zeros_like(order)
    np.put_along_axis(out, order[:, 1:], np.where(equal, np.diff(order, axis=1), 0), axis=1)
    return out[:, 1:]


def distance_bins(tokens):
    d = previous_distance(tokens)
    return (d > 0).astype(np.intp) + (d > 32)


def decompose(group, gain, size):
    """Count, total improvement, total regression (magnitude), and net gain."""
    g = group.ravel().astype(np.intp, copy=False)
    x = gain.ravel()

    def total(w):
        return np.bincount(g, weights=w, minlength=size)

    return total(None), total(np.maximum(x, 0)), total(np.maximum(-x, 0)), total(x)


def row(n, improvement, regression, net, n_total, **labels):
    return dict(**labels, n=int(n), share=float(n / n_total),
                gain=float(net / n) if n else None, contribution=float(net / n_total),
                improvement=float(improvement / n_total), regression=float(regression / n_total),
                ci=None)


def summarize(gain, cells, transitions, delta_p):
    """Derive distance and frequency margins from their joint partition."""
    nd, nf = len(DISTANCES), len(FREQUENCIES)
    totals = [a.reshape(nd, nf) for a in decompose(cells, gain, nd * nf)]
    n = gain.size
    overall = row(*(a.sum() for a in totals), n)
    joint = [row(*(a[i, j] for a in totals), n, distance=d, frequency=f)
             for i, d in enumerate(DISTANCES) for j, f in enumerate(FREQUENCIES)]
    by_d = [row(*(a[i].sum() for a in totals), n, distance=d)
            for i, d in enumerate(DISTANCES)]
    by_f = [row(*(a[:, j].sum() for a in totals), n, frequency=f)
            for j, f in enumerate(FREQUENCIES)]
    p = np.bincount(transitions.ravel(), weights=delta_p.ravel(), minlength=4)
    by_hit = [row(*values, n, transition=f"{k:02b}",
                  delta_p=float(p[k] / values[0]) if values[0] else None)
              for k, values in enumerate(zip(*decompose(transitions, gain, 4)))]
    expected = float(gain.mean())
    for rows in ([overall], joint, by_d, by_f, by_hit):
        net = sum(r["contribution"] for r in rows)
        gross = sum(r["improvement"] - r["regression"] for r in rows)
        if sum(r["n"] for r in rows) != n or not np.allclose(
                [net, gross], expected, rtol=0, atol=1e-10):
            raise ValueError("inconsistent gain partition")
    return dict(all=overall, cells=joint, distances=by_d, frequencies=by_f,
                transitions=by_hit, matched=None)


def matched_summary(distance, ppm, lengths, gain, weights):
    """Fixed common support and stratum weights, shared across all primary comparisons."""
    n_doc, n_target = distance.shape
    pos = np.arange(128, n_target + 1)
    length_bin = np.searchsorted([768, 1024], lengths, side="right")
    ppm_edges = 2.0 ** np.arange(11)  # pooled tail [1024, infinity)
    freq_bin = np.searchsorted(ppm_edges, ppm[:, 127:], side="right")
    strata = ((pos // 64 - 2) * 3 + length_bin[:, None]) * (len(ppm_edges) + 1) + freq_bin
    n_strata = int(strata.max()) + 1
    cell = (np.arange(n_doc)[:, None] * n_strata + strata) * 3 + distance[:, 127:]

    def by_doc(values=None):
        total = np.bincount(cell.ravel(), weights=values, minlength=n_doc * n_strata * 3)
        return total.reshape(n_doc, n_strata, 3)

    counts = by_doc()
    n_docs = np.count_nonzero(counts, axis=0)
    cnt = counts.sum(axis=0)
    supports = {}
    common = np.zeros((len(MATCHES), n_strata))
    for k, (name, groups) in enumerate(MATCHES.items()):
        keep = (n_docs[:, groups] >= MIN_DOCS).all(axis=1)
        totals = cnt[:, groups]
        labels = [DISTANCES[d] for d in groups]
        eligible, retained = totals.sum(axis=0), totals[keep].sum(axis=0)
        coverage = [float(r / e) if e else None for r, e in zip(retained, eligible)]
        supports[name] = dict(
            n_strata=int(np.count_nonzero(totals.sum(axis=1))), n_kept=int(keep.sum()),
            evaluable=all(c is not None and c >= MIN_COVERAGE for c in coverage),
            eligible=dict(zip(labels, eligible.tolist())),
            retained=dict(zip(labels, retained.tolist())),
            coverage=dict(zip(labels, coverage)),
        )
        if keep.any():
            common[k, keep] = totals[keep].min(axis=1)
            common[k] /= common[k].sum()

    # Aggregate counts and loss sums once per document, across the union of supports.
    used = common.any(axis=0)
    if not used.any():
        return {name: (None, None, s) for name, s in supports.items()}
    common = common[:, used]
    mat = np.empty((n_doc, len(gain) + 1, used.sum(), 3), dtype=np.float64)
    mat[:, 0] = counts[:, used]
    for i, x in enumerate(gain):
        mat[:, i + 1] = by_doc(x[:, 127:].ravel())[:, used]

    def combine(totals):
        t = totals.reshape(-1, *mat.shape[1:])
        # An absent third group can contribute to neither member of a retained pair.
        means = np.divide(t[:, 1:], t[:, :1], out=np.zeros_like(t[:, 1:]), where=t[:, :1] > 0)
        return np.einsum("ks,bcsd->kbcd", common, means)

    point = combine(mat.sum(axis=0))[:, 0]
    boot = np.empty((len(MATCHES), len(weights), len(gain), 3))
    for start in range(0, len(weights), 256):
        sl = slice(start, start + 256)
        boot[:, sl] = combine(weights[sl] @ mat.reshape(n_doc, -1))
    return {name: (point[k], boot[k], s) if s["n_kept"] else (None, None, s)
            for k, (name, s) in enumerate(supports.items())}


def interval(values, alpha):
    return np.quantile(values, [alpha / 2, 1 - alpha / 2]).tolist()


def attach_intervals(contrasts, gain, distance, frequency, weights):
    """Unmatched averages, normalized by each replicate's weighted target count."""
    n_c, n_docs, _ = gain.shape
    overall = (weights @ gain.mean(axis=2).T) / weights.sum(axis=1, keepdims=True)
    for c, name in enumerate(MATCHED_NAMES):
        contrasts[name]["all"]["ci"] = interval(overall[:, c], ALPHA)
    for field, labels, n in (("distances", distance, 3), ("frequencies", frequency, 4)):
        size = n_docs * n
        key = (np.arange(n_docs)[:, None] * n + labels).ravel()
        counts = np.bincount(key, minlength=size).reshape(n_docs, n)
        sums = np.stack([np.bincount(key, weights=x.ravel(), minlength=size) for x in gain], axis=1)
        totals = (weights @ sums.reshape(n_docs, -1)).reshape(len(weights), n, n_c)
        denom = weights @ counts
        for j in range(n):
            for c, name in enumerate(MATCHED_NAMES):
                ci = interval(totals[:, j, c] / denom[:, j], ALPHA) if counts[:, j].any() else None
                contrasts[name][field][j]["ci"] = ci


def primary_intervals(contrasts, distance, ppm, lengths, gain, weights):
    """Share each support across models. The two main far contrasts use adjusted intervals."""
    estimates = matched_summary(distance, ppm, lengths, gain, weights)
    for i, name in enumerate(MATCHED_NAMES):
        matched = {}
        for key, (point, boot, support) in estimates.items():
            m = dict(**support, gain={}, ci={})
            for d in MATCHES[key]:
                label = DISTANCES[d]
                m["gain"][label] = None if point is None else float(point[i, d])
                m["ci"][label] = None if boot is None else interval(boot[:, i, d], ALPHA)
            for gap in (GAPS if key == "triple" else (key,)):
                a, b = GAPS[gap]
                adjusted = name in PRIMARY and key in ("far-never", "far-near")
                alpha = MATCHED_ALPHA if adjusted else ALPHA
                m[gap if key == "triple" else "gap"] = dict(
                    gain=None if point is None else float(point[i, a] - point[i, b]),
                    ci=None if boot is None else interval(boot[:, i, a] - boot[:, i, b], alpha))
            matched[key] = m
        contrasts[name]["matched"] = matched


def analyze_step(step, docs, distance, freq, losses, hits, weights):
    # Normalize in float64 before indexing the training targets. A value on a
    # boundary belongs to the higher bin, including at exactly one per million.
    ppm = (freq * 1e6 / freq.sum())[docs["tokens"][:, 1:]]
    frequency = np.searchsorted([10, 100, 1000], ppm, side="right")
    cells = distance * len(FREQUENCIES) + frequency
    loss = {b: x.astype(np.float64) for b, x in losses.items()}
    prob = {b: np.exp(-x) for b, x in loss.items()}
    branches = {b: dict(loss=float(loss[b].mean()), accuracy=float(hits[b].mean()))
                for b in BRANCHES}
    contrasts = {}
    result = dict(branches=branches, contrasts=contrasts)
    if step == STEPS[0]:
        result["jump"] = {b: float(np.abs(loss[b] - loss["B"]).mean())
                          for b in BRANCHES if b != "B"}
    primary = {}
    for name in CONTRASTS:
        left, right = name.split("-")
        gain = loss[left] - loss[right]
        transitions = 2 * hits[left].astype(np.int8) + hits[right]
        contrasts[name] = summarize(gain, cells, transitions, prob[right] - prob[left])
        if step == STEPS[-1] and name in MATCHED_NAMES:
            primary[name] = gain
    if primary:
        gains = np.stack([primary[b] for b in MATCHED_NAMES])
        attach_intervals(contrasts, gains, distance, frequency, weights)
        primary_intervals(contrasts, distance, ppm, docs["lengths"], gains, weights)
    return result


def analyze(root):
    sources, seeds = {}, {}
    for seed in (0, 1):
        folder = root / f"seed{seed}"
        meta, docs = load_seed(folder, seed)
        sources[str(seed)] = dict(path=str(folder.resolve()), meta=meta)
        if seed == 0:
            reference = docs
        else:
            if any(not np.array_equal(x, reference[k]) for k, x in docs.items()):
                raise ValueError("unpaired probe documents between seeds")
            for field in ("script_sha256", "probe_sha256", "train_sha256", "model_sha256"):
                if meta.get(field) != sources["0"]["meta"].get(field):
                    raise ValueError(f"input {field} differs between seeds")

    distance = distance_bins(reference["tokens"])
    # One matrix for every branch and both seeds. Columns refer to the same doc IDs.
    weights = np.random.default_rng(RNG_SEED).exponential(size=(REPLICATES, N_DOCS))
    for seed, source in sources.items():
        seeds[seed] = {}
        previous = None
        for step in STEPS:
            freq, losses, hits = load_step(Path(source["path"]), source["meta"], step)
            if previous is not None and np.any(freq < previous):
                raise ValueError(f"seed{seed} step {step}: training counts decreased")
            previous = freq
            seeds[seed][str(step)] = analyze_step(
                step, reference, distance, freq, losses, hits, weights)
    settings = dict(bootstrap_reps=REPLICATES, bootstrap_seed=RNG_SEED, jump_tol=JUMP_TOL,
                    alpha=ALPHA, matched_alpha=MATCHED_ALPHA, min_docs=MIN_DOCS,
                    min_coverage=MIN_COVERAGE)
    return dict(n_docs=N_DOCS, length=LENGTH, n_targets=distance.size, steps=list(STEPS),
                contrasts=list(CONTRASTS), settings=settings, sources=sources, seeds=seeds,
                stats_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


def write_json(path, result):
    text = json.dumps(result, indent=1, allow_nan=False) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w") as tmp:
        try:
            tmp.write(text)
            tmp.close()
            os.replace(tmp.name, path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    write_json(args.out, analyze(args.root))


if __name__ == "__main__":
    main()
