"""Phase 0b 2f: difficulty control of the 2e prediction gains and an ordinary-training reference.

Inputs are the 2e per-position scores (steps 4578 and 15259 are read) and the extra scores at
steps 7630 and 12207 written by p0b_gain_scores.py --steps (same schema). Only targets 128..511
enter. A gain is left minus right NLL, so a positive value means the right model predicts better.
Distance groups, frequency bins, position and length strata, the pairwise matching and the
document bootstrap follow p0b_gain_stats.py. The result goes to <out>/result.json; <out> must not
exist. report_p0b_difficulty.py renders docs/results/p0b_difficulty.md from it.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_gain_stats as gs  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
SEEDS = ("0", "1")
TRUNK, EXTRA, LAST, CONSTANT_LR = 4578, (7630, 12207), 15259, 12207
FIRST = 128  # first target index used; loss column = target index - 1
POSITION_WIDTH, LENGTH_EDGES, FREQUENCY_EDGES = 64, (768, 1024), (10, 100, 1000)
QUINTILES = ("Q1", "Q2", "Q3", "Q4", "Q5")
# The other-seed variable decides; the own-trunk variable is the registered sensitivity check.
DIFFICULTIES = ("other_seed", "trunk")
MAIN_PAIRS = ("B-center", "B-center_rep")
MAIN_GAPS = {"far-never": (2, 0), "near-never": (1, 0)}
MAIN_ALPHA, DESC_ALPHA = 0.05 / len(MAIN_GAPS), 0.05
# Share-spectrum items: (left branch, left step) minus (right branch, right step).
ITEMS = {
    "B-center@15259": (("B", LAST), ("center", LAST)),
    "B-center_rep@15259": (("B", LAST), ("center_rep", LAST)),
    "B-center@12207": (("B", CONSTANT_LR), ("center", CONSTANT_LR)),
    "B-center_rep@12207": (("B", CONSTANT_LR), ("center_rep", CONSTANT_LR)),
    "B-E_prime@15259": (("B", LAST), ("E_prime", LAST)),
    "E_prime-center@15259": (("E_prime", LAST), ("center", LAST)),
    "E_prime-center_rep@15259": (("E_prime", LAST), ("center_rep", LAST)),
    "B@7630-B@12207": (("B", 7630), ("B", CONSTANT_LR)),
    "B@12207-B@15259": (("B", CONSTANT_LR), ("B", LAST)),
}
REFERENCE = "B@7630-B@12207"
SHARE_TESTS = {"center": "B-center@12207", "center_rep": "B-center_rep@12207"}
MARGINS = (("distance", gs.DISTANCES), ("frequency", gs.FREQUENCIES), ("difficulty", QUINTILES))
N_GROUPS = sum(len(labels) for _, labels in MARGINS)
SHARE_ALPHA = 0.05 / N_GROUPS
MAIN_SENTENCES = dict(negative="控制难度后未见组收益仍更大", positive="控制难度后方向反转",
                      undecided="控制难度后未定")
SHARE_SENTENCES = dict(different="与恒定学习率续训的谱形不同", compatible="与普通续训谱形相容或未定")


def frequency_step(item):
    """Training-frequency bins follow the later of the two time points (not fixed by PLAN 2f)."""
    (_, left), (_, right) = ITEMS[item]
    return max(left, right)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True,
                          check=True).stdout


def load_step(folder, meta, step):
    """gs.load_step for any scored step (it accepts only the four 2e steps). Losses in float64."""
    shape = (gs.N_DOCS, gs.LENGTH - 1)
    schema = {"freq": ((gs.VOCAB,), np.int64)}
    for b in gs.BRANCHES:
        schema[f"{b}_loss"] = (shape, np.float32)
        schema[f"{b}_hit"] = (shape, np.bool_)
    a = gs.read_arrays(folder / f"step{step:06d}.npz", meta, schema)
    freq, total = a["freq"], step * gs.BATCH
    if freq.min() < 0 or freq.max() > total or int(freq.sum()) != total:
        raise ValueError(f"{folder} step {step}: bad freq")
    losses = {}
    for b in gs.BRANCHES:
        x = a[f"{b}_loss"]
        if not np.isfinite(x).all() or (x < 0).any():
            raise ValueError(f"{folder} step {step}: bad {b}_loss")
        losses[b] = x.astype(np.float64)
    return freq, losses


def check_extra(folder, seed, docs, ref):
    """The extra scores must come from the same documents, training data and model code as 2e."""
    meta = json.loads((folder / "meta.json").read_text())
    if not isinstance(meta, dict):
        raise ValueError(f"{folder}: invalid metadata")
    want = dict(version=1, seed=seed, data_seed=100 + seed, n_docs=gs.N_DOCS, prefix_len=gs.LENGTH,
                vocab_size=gs.VOCAB, steps=list(EXTRA), branches=list(gs.BRANCHES),
                targets_seen={str(s): s * gs.BATCH for s in EXTRA})
    bad = [k for k, v in want.items() if meta.get(k) != v]
    bad += [k for k in ("probe_sha256", "train_sha256", "model_sha256", "data_signature")
            if meta.get(k) != ref.get(k)]
    if bad:
        raise ValueError(f"{folder}: metadata mismatch {bad}")
    names = {"docs.npz", *(f"step{s:06d}.npz" for s in EXTRA)}
    if not isinstance(meta.get("outputs"), dict) or not names <= set(meta["outputs"]):
        raise ValueError(f"{folder}: missing output hashes")
    schema = {"tokens": ((gs.N_DOCS, gs.LENGTH), np.int32), "lengths": ((gs.N_DOCS,), np.int32),
              "doc_id": ((gs.N_DOCS,), np.str_)}
    extra = gs.read_arrays(folder / "docs.npz", meta, schema)
    if any(not np.array_equal(extra[k], docs[k]) for k in docs):
        raise ValueError(f"{folder}: documents differ from the 2e scores")
    return meta


def provenance(folder, meta):
    keys = ("script_sha256", "plan_sha256", "probe_sha256", "model_sha256", "slurm_job_id", "steps")
    return dict(path=str(folder.resolve()), outputs=meta["outputs"], **{k: meta.get(k) for k in keys})


def load_inputs(gains, extra):
    metas, docs = {}, {}
    for seed in SEEDS:
        metas[seed], docs[seed] = gs.load_seed(gains / f"seed{seed}", int(seed))
    # PLAN 2f: the selected documents and tokens must agree position by position, otherwise stop.
    if not np.array_equal(docs["0"]["tokens"], docs["1"]["tokens"]):
        raise ValueError("probe tokens differ between seeds")
    if any(not np.array_equal(docs["0"][k], docs["1"][k]) for k in ("lengths", "doc_id")):
        raise ValueError("probe documents differ between seeds")
    data, sources = {}, {}
    for seed in SEEDS:
        folders = (gains / f"seed{seed}", extra / f"seed{seed}")
        extra_meta = check_extra(folders[1], int(seed), docs[seed], metas[seed])
        loss, freq = {}, {}
        for folder, meta, steps in zip(folders, (metas[seed], extra_meta), ((TRUNK, LAST), EXTRA)):
            for step in steps:
                freq[step], losses = load_step(folder, meta, step)
                if step == TRUNK:  # 2e growth check, recorded only (2e passed it)
                    jump = {b: float(np.abs(x - losses["B"]).mean())
                            for b, x in losses.items() if b != "B"}
                loss.update({(b, step): x[:, FIRST - 1:] for b, x in losses.items()})
        steps = sorted(freq)
        if any(np.any(freq[b] < freq[a]) for a, b in zip(steps, steps[1:])):
            raise ValueError(f"seed{seed}: training counts decreased")
        data[seed] = dict(loss=loss, freq=freq, jump=jump)
        sources[seed] = dict(gains=provenance(folders[0], metas[seed]),
                             extra=provenance(folders[1], extra_meta))
    return docs["0"], data, sources


def quintiles(x):
    """Edges at the 20/40/60/80% quantiles; a value on an edge belongs to the higher bin."""
    edges = np.quantile(x, np.arange(1, 5) / 5)
    return edges, np.searchsorted(edges, x, side="right")


def frequency_bins(freq, tokens):
    """2e marginal bins per million training targets: [0,10) [10,100) [100,1000) >=1000."""
    ppm = (freq * 1e6 / freq.sum())[tokens[:, FIRST:]]
    return np.searchsorted(FREQUENCY_EDGES, ppm, side="right")


def doc_sums(labels, n_groups, values):
    """Per-document sums of each value within each group, shape (n_doc, len(values), n_groups)."""
    n_doc = labels.shape[0]
    key = (np.arange(n_doc)[:, None] * n_groups + labels).ravel()
    size = n_doc * n_groups
    return np.stack([np.bincount(key, weights=v.ravel(), minlength=size).reshape(n_doc, n_groups)
                     for v in values], axis=1)


def matched(strata, distance, gains, weights, gaps=MAIN_GAPS):
    """gs.matched_summary with the strata supplied: one support per distance pair, shared by all
    gains. Strata need >= MIN_DOCS distinct documents on both sides and are weighted by the
    smaller side's position count; each bootstrap replicate reweights the documents."""
    n_doc = distance.shape[0]
    n_strata = int(strata.max()) + 1
    ones = np.ones(distance.shape)
    sums = doc_sums(strata * 3 + distance, n_strata * 3, [ones, *gains])
    sums = sums.reshape(n_doc, len(gains) + 1, n_strata, 3)
    counts = sums[:, 0]
    n_docs, cnt = np.count_nonzero(counts, axis=0), counts.sum(axis=0).round().astype(np.int64)
    out = {}
    for name, groups in gaps.items():
        groups = list(groups)
        keep = (n_docs[:, groups] >= gs.MIN_DOCS).all(axis=1)
        totals = cnt[:, groups]
        eligible, retained = totals.sum(axis=0), totals[keep].sum(axis=0)
        coverage = [float(r / e) if e else None for r, e in zip(retained, eligible)]
        labels = [gs.DISTANCES[d] for d in groups]
        support = dict(
            n_strata=int(np.count_nonzero(totals.sum(axis=1))), n_kept=int(keep.sum()),
            evaluable=all(c is not None and c >= gs.MIN_COVERAGE for c in coverage),
            eligible=dict(zip(labels, eligible.tolist())), retained=dict(zip(labels, retained.tolist())),
            coverage=dict(zip(labels, coverage)))
        if not keep.any():
            out[name] = (None, None, support)
            continue
        omega = totals[keep].min(axis=1)
        omega = omega / omega.sum()
        sub = sums[:, :, keep][..., groups]  # (n_doc, 1 + n_gain, n_kept, 2)

        def combine(t):  # stratum means of each side, then the fixed stratum weights
            return np.einsum("k,...gkd->...gd", omega, t[..., 1:, :, :] / t[..., :1, :, :])

        point = combine(sub.sum(axis=0))
        boot = combine((weights @ sub.reshape(n_doc, -1)).reshape(len(weights), *sub.shape[1:]))
        out[name] = (point, boot, support)
    return out


def main_comparison(strata, distance, gains, weights):
    out = {p: {} for p in MAIN_PAIRS}
    for gap, (point, boot, support) in matched(strata, distance, gains, weights).items():
        labels = gap.split("-")
        for i, pair in enumerate(MAIN_PAIRS):
            m = dict(**support, gain={}, ci={})
            for j, label in enumerate(labels):
                m["gain"][label] = None if point is None else float(point[i, j])
                m["ci"][label] = None if boot is None else gs.interval(boot[:, i, j], DESC_ALPHA)
            m["gap"] = dict(gain=None if point is None else float(point[i, 0] - point[i, 1]),
                            ci=None if boot is None else gs.interval(boot[:, i, 0] - boot[:, i, 1],
                                                                     MAIN_ALPHA))
            out[pair][gap] = m
    return out


def group_means(labels, n_groups, values, valid, weights):
    """Position means within groups; replicates divide weighted sums by weighted counts."""
    counts = doc_sums(labels, n_groups, [valid.astype(np.float64)])[:, 0]
    excluded = np.bincount(labels[~valid], minlength=n_groups)
    sums = doc_sums(labels, n_groups, [np.where(valid, v, 0.0) for v in values])
    n = counts.sum(axis=0)
    w_counts = weights @ counts
    w_sums = (weights @ sums.reshape(len(counts), -1)).reshape(len(weights), len(values), n_groups)
    rows = []
    for i in range(len(values)):
        rows.append([dict(n=int(n[g]), n_excluded=int(excluded[g]),
                          mean=float(sums[:, i, g].sum() / n[g]) if n[g] else None,
                          ci=gs.interval(w_sums[:, i, g] / w_counts[:, g], DESC_ALPHA) if n[g] else None)
                     for g in range(n_groups)])
    return rows


def relative_gain(loss, distance, difficulty, weights):
    """(L_B - L_A) / L_B per position at the last step; positions with L_B = 0 are excluded."""
    lb = loss[("B", LAST)]
    valid = lb > 0
    ratios = [np.divide(lb - loss[(a, LAST)], lb, out=np.zeros_like(lb), where=valid)
              for a in (p.split("-")[1] for p in MAIN_PAIRS)]
    nq = len(QUINTILES)
    cells = group_means(distance * nq + difficulty, len(gs.DISTANCES) * nq, ratios, valid, weights)
    by_d = group_means(distance, len(gs.DISTANCES), ratios, valid, weights)
    by_q = group_means(difficulty, nq, ratios, valid, weights)
    out = {}
    for i, pair in enumerate(MAIN_PAIRS):
        out[pair] = dict(
            cells=[dict(distance=d, difficulty=q, **cells[i][a * nq + b])
                   for a, d in enumerate(gs.DISTANCES) for b, q in enumerate(QUINTILES)],
            distances=[dict(distance=d, **r) for d, r in zip(gs.DISTANCES, by_d[i])],
            difficulties=[dict(difficulty=q, **r) for q, r in zip(QUINTILES, by_q[i])])
    return out


def share_spectrum(loss, distance, freq_bins, difficulty, weights):
    """Net contribution of each marginal group divided by the total net gain of the item."""
    names = list(ITEMS)
    n_doc, n_pos = distance.shape
    sums = np.empty((n_doc, len(names), N_GROUPS))
    counts = np.empty((len(names), N_GROUPS), dtype=np.int64)
    totals = np.empty((n_doc, len(names)))
    for i, name in enumerate(names):
        left, right = ITEMS[name]
        gain = loss[left] - loss[right]
        start = 0
        for labels, (_, groups) in zip((distance, freq_bins[frequency_step(name)], difficulty), MARGINS):
            sl = slice(start, start + len(groups))
            sums[:, i, sl] = doc_sums(labels, len(groups), [gain])[:, 0]
            counts[i, sl] = np.bincount(labels.ravel(), minlength=len(groups))
            start += len(groups)
        totals[:, i] = gain.sum(axis=1)
    n_total = n_doc * n_pos
    total = totals.sum(axis=0)
    boot_total = weights @ totals
    boot = (weights @ sums.reshape(n_doc, -1)).reshape(len(weights), len(names), N_GROUPS)
    with np.errstate(divide="ignore", invalid="ignore"):
        boot_share = boot / boot_total[:, :, None]
    defined = total != 0
    point = np.divide(sums.sum(axis=0), total[:, None], out=np.zeros((len(names), N_GROUPS)),
                      where=defined[:, None])
    groups = [(m, label) for m, labels in MARGINS for label in labels]
    items = {}
    for i, name in enumerate(names):
        (lb, ls), (rb, rs) = ITEMS[name]
        items[name] = dict(
            left=[lb, ls], right=[rb, rs], frequency_step=frequency_step(name),
            mean=float(total[i] / n_total),
            mean_ci=gs.interval(boot_total[:, i] / (weights.sum(axis=1) * n_pos), DESC_ALPHA),
            groups=[dict(margin=m, label=label, n=int(counts[i, g]),
                         contribution=float(sums[:, i, g].sum() / n_total),
                         share=float(point[i, g]) if defined[i] else None,
                         ci=gs.interval(boot_share[:, i, g], DESC_ALPHA)
                         if np.isfinite(boot_share[:, i, g]).all() else None)
                    for g, (m, label) in enumerate(groups)])
    reference = {}
    r = names.index(REFERENCE)
    for pert, name in SHARE_TESTS.items():
        i = names.index(name)
        rows = []
        for g, (m, label) in enumerate(groups):
            d = boot_share[:, i, g] - boot_share[:, r, g]
            ok = defined[i] and defined[r] and np.isfinite(d).all()
            rows.append(dict(margin=m, label=label,
                             diff=float(point[i, g] - point[r, g]) if ok else None,
                             ci=gs.interval(d, SHARE_ALPHA) if ok else None))
        reference[pert] = rows
    return dict(items=items, reference=reference)


def analyze_seed(seed, docs, data, weights):
    own, other = data[seed], data[str(1 - int(seed))]
    loss, tokens = own["loss"], docs["tokens"]
    distance = gs.distance_bins(tokens)[:, FIRST - 1:]
    n_doc, n_pos = distance.shape
    position = np.arange(n_pos) // POSITION_WIDTH  # FIRST is a multiple of 64
    length = np.searchsorted(LENGTH_EDGES, docs["lengths"], side="right")
    base = position[None, :] * (len(LENGTH_EDGES) + 1) + length[:, None]
    freq_bins = {s: frequency_bins(own["freq"][s], tokens) for s in (CONSTANT_LR, LAST)}
    variables = dict(other_seed=np.mean([other["loss"][(b, LAST)] for b in gs.BRANCHES], axis=0),
                     trunk=loss[("B", TRUNK)])
    zero = int((loss[("B", LAST)] == 0).sum())
    out = dict(checks=dict(jump=own["jump"], zero_B_loss=zero), difficulty={}, main={},
               relative={}, shares={})
    gains = np.stack([loss[("B", LAST)] - loss[(p.split("-")[1], LAST)] for p in MAIN_PAIRS])
    for name in DIFFICULTIES:
        edges, difficulty = quintiles(variables[name])
        out["difficulty"][name] = dict(
            edges=edges.tolist(),
            counts=np.bincount(difficulty.ravel(), minlength=len(QUINTILES)).tolist())
        strata = ((base * (len(FREQUENCY_EDGES) + 1) + freq_bins[LAST]) * len(QUINTILES)
                  + difficulty)
        out["main"][name] = main_comparison(strata, distance, gains, weights)
        out["relative"][name] = relative_gain(loss, distance, difficulty, weights)
        out["shares"][name] = share_spectrum(loss, distance, freq_bins, difficulty, weights)
    return out


def main_verdict(seeds):
    """PLAN 2f main rule on the other-seed difficulty strata. A gap is negative (positive) only
    when every seed and both A and R have a point estimate and a 97.5% interval below (above) 0."""
    status = {}
    for gap in MAIN_GAPS:
        rows = [seeds[s]["main"]["other_seed"][p][gap] for s in SEEDS for p in MAIN_PAIRS]
        if not all(r["evaluable"] for r in rows):
            status[gap] = "not_evaluable"
        elif all(r["gap"]["gain"] < 0 and r["gap"]["ci"][1] < 0 for r in rows):
            status[gap] = "negative"
        elif all(r["gap"]["gain"] > 0 and r["gap"]["ci"][0] > 0 for r in rows):
            status[gap] = "positive"
        else:
            status[gap] = "undecided"
    found = set(status.values())
    key = found.pop() if len(found) == 1 and found <= {"negative", "positive"} else "undecided"
    return dict(key=key, sentence=MAIN_SENTENCES[key], gaps=status)


def share_verdict(seeds):
    """PLAN 2f description 2: some marginal group must have Bonferroni intervals that exclude 0
    with the same sign in both seeds and for both A and R, and point estimates of that sign (N2)."""
    rows = [seeds[s]["shares"]["other_seed"]["reference"][p] for s in SEEDS for p in SHARE_TESTS]
    groups = []
    for g in range(N_GROUPS):
        cells = [r[g] for r in rows]
        if all(c["diff"] is not None and c["ci"] is not None for c in cells):
            for sign, ok in ((1, all(c["diff"] > 0 and c["ci"][0] > 0 for c in cells)),
                             (-1, all(c["diff"] < 0 and c["ci"][1] < 0 for c in cells))):
                if ok:
                    groups.append(dict(margin=rows[0][g]["margin"], label=rows[0][g]["label"], sign=sign))
    key = "different" if groups else "compatible"
    return dict(key=key, sentence=SHARE_SENTENCES[key], groups=groups)


def analyze(gains, extra):
    stamp = dict(script_sha256=sha256(__file__), plan_sha256=sha256(REPO / "docs/PLAN.md"),
                       git_head=git("rev-parse", "HEAD").strip(),
                       git_modified=git("status", "--porcelain", "--untracked-files=no").splitlines(),
                       gain_stats_sha256=sha256(gs.__file__))
    docs, data, sources = load_inputs(gains, extra)
    weights = np.random.default_rng(gs.RNG_SEED).exponential(size=(gs.REPLICATES, gs.N_DOCS))
    seeds = {seed: analyze_seed(seed, docs, data, weights) for seed in SEEDS}
    settings = dict(
        first_target=FIRST, last_target=gs.LENGTH - 1, main_step=LAST, trunk_step=TRUNK,
        position_width=POSITION_WIDTH, length_edges=list(LENGTH_EDGES),
        frequency_edges=list(FREQUENCY_EDGES), quantiles=len(QUINTILES), difficulties=list(DIFFICULTIES),
        main_pairs=list(MAIN_PAIRS), main_gaps=list(MAIN_GAPS), main_alpha=MAIN_ALPHA,
        desc_alpha=DESC_ALPHA, share_alpha=SHARE_ALPHA, n_groups=N_GROUPS,
        items={k: dict(left=list(v[0]), right=list(v[1]), frequency_step=frequency_step(k))
               for k, v in ITEMS.items()},
        reference=REFERENCE, share_tests=SHARE_TESTS, bootstrap_reps=gs.REPLICATES,
        bootstrap_seed=gs.RNG_SEED, min_docs=gs.MIN_DOCS, min_coverage=gs.MIN_COVERAGE)
    return dict(version=1, section="2f", **stamp, inputs=dict(gains=str(gains.resolve()),
                extra=str(extra.resolve()), sources=sources),
                n_docs=gs.N_DOCS, n_targets=gs.N_DOCS * (gs.LENGTH - FIRST), settings=settings,
                seeds=seeds, verdicts=dict(main=main_verdict(seeds), shares=share_verdict(seeds)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--gains", type=Path, required=True, help="2e scores (seed0/, seed1/)")
    ap.add_argument("--extra", type=Path, required=True, help="scores at steps 7630 and 12207")
    ap.add_argument("--out", type=Path, required=True, help="new directory for result.json")
    args = ap.parse_args()
    if args.out.exists():
        ap.error(f"{args.out} exists; refusing to overwrite")
    result = analyze(args.gains, args.extra)
    args.out.mkdir(parents=True, exist_ok=False)
    gs.write_json(args.out / "result.json", result)


if __name__ == "__main__":
    main()
