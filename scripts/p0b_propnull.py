"""Phase 0b 2f supplement: proportional null model of the 2e prediction gains (PLAN 2f 补充).

For a group g of targets, R_g = sum_{i in g} (L_left,i - L_right,i) / sum_{i in g} L_den,i: the gain as a
share of the denominator model's own loss. Items: B-A and B-R (denominator L_B; they decide), B-E' (L_B)
and E'-A (L_E'), at step 15259 (main) and 12207 (alongside). Groups are the three margins of 2f: distance
(never / near / far), the four 2e training-frequency bins at the same step, and the 2f difficulty quintiles
(the other seed's mean NLL over five branches at step 15259); no stratified matching. Only targets
128..511 enter. The proportional null predicts equal R_g. Intervals come from the 2f document bootstrap
(Exp(1) weights, default_rng(0), 5000 replicates, shared by seeds, steps and items); every replicate
recomputes the weighted numerator and denominator sums and divides them (ratio estimator, not a mean of
per-position ratios). R_never - R_near and R_never - R_far get two-sided 97.5% intervals (two-term
Bonferroni), the groups 95%. Inputs are loaded and checked by p0b_difficulty.load_inputs. The result goes
to <out>/result.json; <out> must not exist. report_p0b_propnull.py renders docs/results/p0b_propnull.md.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_difficulty as dif  # noqa: E402
import p0b_gain_stats as gs  # noqa: E402

REPO = dif.REPO
SEEDS = dif.SEEDS
MAIN_STEP = dif.LAST
STEPS = (dif.LAST, dif.CONSTANT_LR)  # 15259 decides, 12207 alongside
# item: (left branch, right branch, denominator branch); gain = left - right
ITEMS = {"B-center": ("B", "center", "B"), "B-center_rep": ("B", "center_rep", "B"),
         "B-E_prime": ("B", "E_prime", "B"), "E_prime-center": ("E_prime", "center", "E_prime")}
DECISION_ITEMS = ("B-center", "B-center_rep")
CONTRASTS = {"never-near": (0, 1), "never-far": (0, 2)}  # indices into gs.DISTANCES
MAIN_ALPHA, DESC_ALPHA = 0.05 / len(CONTRASTS), 0.05
MARGINS = dif.MARGINS
SENTENCES = dict(negative="未见组的相对收益低于比例零模型", positive="未见组的相对收益高于比例零模型",
                 compatible="与比例零模型相容或未定")


def margin_sums(gain, base, margins):
    """Per-document sums of the gain and of the denominator loss: column 0 is the whole target set, then
    the groups of each margin in MARGINS order. Returns sums (n_doc, 2, 1 + n_groups) and counts."""
    whole = np.stack([gain.sum(axis=1), base.sum(axis=1)], axis=1)[:, :, None]
    cols, counts = [whole], [gain.size]
    for labels, (_, groups) in zip(margins, MARGINS):
        cols.append(dif.doc_sums(labels, len(groups), [gain, base]))
        counts += np.bincount(labels.ravel(), minlength=len(groups)).tolist()
    return np.concatenate(cols, axis=2), counts


def ratio_summary(gain, base, margins, weights):
    """R for the whole target set, each marginal group and the two distance contrasts. A replicate divides
    the document-weighted gain sum by the document-weighted denominator sum of the same group."""
    sums, counts = margin_sums(gain, base, margins)
    num, den = sums[:, 0].sum(axis=0), sums[:, 1].sum(axis=0)
    defined = den > 0
    point = np.divide(num, den, out=np.zeros_like(num), where=defined)
    with np.errstate(divide="ignore", invalid="ignore"):
        boot = (weights @ sums[:, 0]) / (weights @ sums[:, 1])

    def row(g):
        ok = defined[g] and np.isfinite(boot[:, g]).all()
        return dict(n=int(counts[g]), gain_sum=float(num[g]), base_sum=float(den[g]),
                    ratio=float(point[g]) if defined[g] else None,
                    ci=gs.interval(boot[:, g], DESC_ALPHA) if ok else None)

    labels = [(m, label) for m, groups in MARGINS for label in groups]
    out = dict(all=row(0), groups=[dict(margin=m, label=label, **row(g + 1)) for g, (m, label) in enumerate(labels)],
               contrasts={})
    for name, (a, b) in CONTRASTS.items():  # distance groups are columns 1..3
        ok = defined[1 + a] and defined[1 + b]
        d = boot[:, 1 + a] - boot[:, 1 + b]
        ok_ci = ok and np.isfinite(d).all()
        out["contrasts"][name] = dict(ratio=float(point[1 + a] - point[1 + b]) if ok else None,
                                      ci=gs.interval(d, MAIN_ALPHA) if ok_ci else None)
    return out


def analyze_seed(seed, docs, data, weights):
    own, other = data[seed], data[str(1 - int(seed))]
    loss, tokens = own["loss"], docs["tokens"]
    distance = gs.distance_bins(tokens)[:, dif.FIRST - 1:]
    # the 2f difficulty variable (p0b_difficulty.analyze_seed, "other_seed")
    edges, difficulty = dif.quintiles(np.mean([other["loss"][(b, dif.LAST)] for b in gs.BRANCHES], axis=0))
    out = dict(difficulty=dict(edges=edges.tolist(),
                               counts=np.bincount(difficulty.ravel(), minlength=len(dif.QUINTILES)).tolist()),
               steps={})
    for step in STEPS:
        margins = (distance, dif.frequency_bins(own["freq"][step], tokens), difficulty)
        items = {}
        for name, (left, right, den) in ITEMS.items():
            items[name] = dict(left=left, right=right, denominator=den,
                               **ratio_summary(loss[(left, step)] - loss[(right, step)], loss[(den, step)],
                                               margins, weights))
        out["steps"][str(step)] = dict(frequency_step=step, items=items)
    return out


def verdict(seeds, step=MAIN_STEP):
    """PLAN 2f 补充: both contrasts, in both seeds and for both A and R, have a point estimate and a 97.5%
    interval on the same side of 0, the same side for both contrasts; otherwise compatible or undecided."""
    status = {}
    for c in CONTRASTS:
        rows = [seeds[s]["steps"][str(step)]["items"][p]["contrasts"][c] for s in SEEDS for p in DECISION_ITEMS]
        if any(r["ratio"] is None or r["ci"] is None for r in rows):
            status[c] = "undecided"
        elif all(r["ratio"] < 0 and r["ci"][1] < 0 for r in rows):
            status[c] = "negative"
        elif all(r["ratio"] > 0 and r["ci"][0] > 0 for r in rows):
            status[c] = "positive"
        else:
            status[c] = "undecided"
    found = set(status.values())
    key = found.pop() if len(found) == 1 and found <= {"negative", "positive"} else "compatible"
    return dict(step=step, key=key, sentence=SENTENCES[key], contrasts=status)


def input_files(gains, extra):
    """sha256 of every file p0b_difficulty.load_inputs reads."""
    files = []
    for seed in SEEDS:
        for folder, steps in ((gains / f"seed{seed}", (dif.TRUNK, dif.LAST)), (extra / f"seed{seed}", dif.EXTRA)):
            files += [folder / "meta.json", folder / "docs.npz", *(folder / f"step{s:06d}.npz" for s in steps)]
    return {str(p.resolve()): dif.sha256(p) for p in files}


def analyze(gains, extra):
    stamp = dict(script_sha256=dif.sha256(__file__), plan_sha256=dif.sha256(REPO / "docs/PLAN.md"),
                 git_head=dif.git("rev-parse", "HEAD").strip(),
                 git_modified=dif.git("status", "--porcelain", "--untracked-files=no").splitlines(),
                 difficulty_sha256=dif.sha256(dif.__file__), gain_stats_sha256=dif.sha256(gs.__file__))
    files = input_files(gains, extra)
    docs, data, sources = dif.load_inputs(gains, extra)
    weights = np.random.default_rng(gs.RNG_SEED).exponential(size=(gs.REPLICATES, gs.N_DOCS))
    seeds = {seed: analyze_seed(seed, docs, data, weights) for seed in SEEDS}
    settings = dict(
        first_target=dif.FIRST, last_target=gs.LENGTH - 1, main_step=MAIN_STEP, steps=list(STEPS),
        items={k: dict(left=v[0], right=v[1], denominator=v[2]) for k, v in ITEMS.items()},
        decision_items=list(DECISION_ITEMS), contrasts={k: [gs.DISTANCES[i] for i in v] for k, v in CONTRASTS.items()},
        margins={m: list(labels) for m, labels in MARGINS}, difficulty="other_seed",
        frequency_edges=list(dif.FREQUENCY_EDGES), main_alpha=MAIN_ALPHA, desc_alpha=DESC_ALPHA,
        bootstrap_reps=gs.REPLICATES, bootstrap_seed=gs.RNG_SEED)
    return dict(version=1, section="2f-propnull", **stamp,
                inputs=dict(gains=str(gains.resolve()), extra=str(extra.resolve()), files=files, sources=sources),
                n_docs=gs.N_DOCS, n_targets=gs.N_DOCS * (gs.LENGTH - dif.FIRST), settings=settings, seeds=seeds,
                verdicts=dict(main=verdict(seeds, MAIN_STEP), parallel=verdict(seeds, dif.CONSTANT_LR)))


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
