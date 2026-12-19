#!/usr/bin/env python
"""Phase 0a, item 1: are the Rosetta neurons at different Pythia-410M checkpoints the same neurons?

Reads one run directory produced by scripts/rosetta_match.py and scripts/rosetta_persistence.py:
  match_step{S}/matches.npz   cross-seed mutual-best pairs (a, b) at training step S
  persistence_{run}.npz       Pearson corr of each neuron with itself between two checkpoints
                              of the same run, on the same probe tokens; corr has shape (P, N)
Writes turnover.json (every number of the report) and turnover.md (tables generated from it).

Conventions: neuron index = layer * d_ff + channel (both models: 24 layers x 4096).
Model a is the first run (--run-a), model b the second; pairs[:, 0] indexes a, pairs[:, 1] indexes b.
Tokens seen = step * tokens_per_step (Pythia: 1024 sequences x 2048 tokens per step).
"""
import argparse
import json
from pathlib import Path

import numpy as np

# Dravid, Bahri, Efros, Gandelsman, arXiv:2606.03990v2, Appendix C.4, Table 4, row "410M"
# (read from the arXiv HTML version on 2026-12-18). The paper names "two Pythia seeds" without
# saying which; our pair is EleutherAI/pythia-410m vs EleutherAI/pythia-410m-seed1.
PAPER_TABLE4_410M = {0: 106, 1000: 9770, 10000: 3787, 25000: 5154,
                     50000: 5125, 100000: 5195, 143000: 5178}


def quartiles(x: np.ndarray) -> list[float]:
    x = x[np.isfinite(x)]
    return [float(v) for v in np.percentile(x, [25, 50, 75])] if x.size else [float("nan")] * 3


def load_persistence(path: Path) -> tuple[list[int], dict[tuple[int, int], np.ndarray]]:
    z = np.load(path)
    steps = [int(str(s).removeprefix("step")) for s in z["labels"]]
    corr = {(steps[i], steps[j]): z["corr"][k] for k, (i, j) in enumerate(z["pair_index"])}
    return steps, corr


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", type=Path, required=True)
    ap.add_argument("--run-a", default="pythia-410m")
    ap.add_argument("--run-b", default="pythia-410m-seed1")
    ap.add_argument("--d-ff", type=int, default=4096)
    ap.add_argument("--tokens-per-step", type=int, default=1024 * 2048)
    ap.add_argument("--force", action="store_true", help="overwrite existing turnover.json / .md")
    args = ap.parse_args()

    out_json, out_md = args.run_dir / "turnover.json", args.run_dir / "turnover.md"
    if not args.force and (out_json.exists() or out_md.exists()):
        raise SystemExit(f"{out_json} or {out_md} exists; pass --force to overwrite")

    match_dirs = sorted(args.run_dir.glob("match_step*"), key=lambda p: int(p.name.removeprefix("match_step")))
    steps = [int(p.name.removeprefix("match_step")) for p in match_dirs]
    m = {s: np.load(p / "matches.npz") for s, p in zip(steps, match_dirs)}
    pairs = {s: m[s]["pairs"] for s in steps}
    n_neurons = m[steps[0]]["a_best_idx"].shape[0]
    n_layers = n_neurons // args.d_ff

    p_steps_a, rho_a = load_persistence(args.run_dir / f"persistence_{args.run_a}.npz")
    p_steps_b, rho_b = load_persistence(args.run_dir / f"persistence_{args.run_b}.npz")
    assert p_steps_a == p_steps_b == steps, (p_steps_a, p_steps_b, steps)

    member_a = {s: np.zeros(n_neurons, bool) for s in steps}
    member_b = {s: np.zeros(n_neurons, bool) for s in steps}
    layer_count_a, layer_count_b, pair_sets = {}, {}, {}
    for s in steps:
        member_a[s][pairs[s][:, 0]] = True
        member_b[s][pairs[s][:, 1]] = True
        layer_count_a[s] = np.bincount(pairs[s][:, 0] // args.d_ff, minlength=n_layers)
        layer_count_b[s] = np.bincount(pairs[s][:, 1] // args.d_ff, minlength=n_layers)
        pair_sets[s] = set(map(tuple, pairs[s].tolist()))

    report = {"run_dir": str(args.run_dir), "run_a": args.run_a, "run_b": args.run_b,
              "n_neurons": n_neurons, "paper_table4_410m": PAPER_TABLE4_410M,
              "counts": [], "overlap": [], "fate": [], "self_persistence": []}

    for s in steps:
        la, lb = pairs[s][:, 0] // args.d_ff, pairs[s][:, 1] // args.d_ff
        paper = PAPER_TABLE4_410M.get(s)
        report["counts"].append({
            "step": s, "tokens_B": s * args.tokens_per_step / 1e9, "n_rosetta": len(pairs[s]),
            "paper": paper, "ratio_to_paper": len(pairs[s]) / paper if paper else None,
            "pair_corr_q": quartiles(m[s]["pair_corr"].astype(np.float64)),
            "frac_same_layer": float(np.mean(la == lb)),
            "median_abs_layer_diff": float(np.median(np.abs(la - lb))),
            # hubness of the best-match graph a -> b: mutual-best counts depend on it, not only on corr
            "median_best_corr_a": float(np.median(m[s]["a_best_val"])),
            "n_distinct_best_targets_a": int(np.unique(m[s]["a_best_idx"]).size),
            "max_indegree_best_a": int(np.bincount(m[s]["a_best_idx"], minlength=n_neurons).max()),
        })

    for i, s in enumerate(steps):
        for t in steps[i + 1:]:
            common_a = int(np.sum(member_a[s] & member_a[t]))
            common_b = int(np.sum(member_b[s] & member_b[t]))
            # expected overlap if the t-members were drawn uniformly within each layer
            null_a = float(np.sum(layer_count_a[s] * layer_count_a[t]) / args.d_ff)
            null_b = float(np.sum(layer_count_b[s] * layer_count_b[t]) / args.d_ff)
            common_pairs = len(pair_sets[s] & pair_sets[t])
            report["overlap"].append({
                "s": s, "t": t, "n_s": len(pairs[s]), "n_t": len(pairs[t]),
                "common_a": common_a, "null_a": null_a, "common_b": common_b, "null_b": null_b,
                "common_pairs": common_pairs,
                "frac_s_retained_a": common_a / len(pairs[s]), "null_frac_s_retained_a": null_a / len(pairs[s]),
                "frac_t_from_s_a": common_a / len(pairs[t]),
                "frac_s_pairs_retained": common_pairs / len(pairs[s]),
            })

            # fate at t of every pair (a, b) found at s
            a, b = pairs[s][:, 0], pairs[s][:, 1]
            kept = np.array([(x, y) in pair_sets[t] for x, y in zip(a.tolist(), b.tolist())], bool)
            in_t = member_a[t][a] | member_b[t][b]
            repartnered = ~kept & in_t
            dropped = ~in_t
            one_sided = ~kept & ((m[t]["a_best_idx"][a] == b) | (m[t]["b_best_idx"][b] == a))
            # a-side self-correlation, the same quantity as the all-neurons column (PLAN v2.4 item 1d)
            rho_side_a = rho_a[(s, t)][a].astype(np.float64)
            cats = {"kept": kept, "repartnered": repartnered, "dropped": dropped}
            report["fate"].append({
                "s": s, "t": t, "n_s": len(pairs[s]),
                **{f"n_{k}": int(v.sum()) for k, v in cats.items()},
                "n_one_sided_not_kept": int(one_sided.sum()),
                **{f"rho_q_{k}": quartiles(rho_side_a[v]) for k, v in cats.items()},
                "rho_q_all_neurons_a": quartiles(rho_a[(s, t)].astype(np.float64)),
                "rho_q_all_neurons_b": quartiles(rho_b[(s, t)].astype(np.float64)),
            })

            ra = rho_a[(s, t)].astype(np.float64)
            report["self_persistence"].append({
                "s": s, "t": t,
                "rho_q_rosetta_at_s_a": quartiles(ra[member_a[s]]),
                "rho_q_non_rosetta_at_s_a": quartiles(ra[~member_a[s]]),
            })

    out_json.write_text(json.dumps(report, indent=1))
    out_md.write_text(render_markdown(report))
    print(out_md.read_text())


def render_markdown(r: dict) -> str:
    f2 = lambda q: f"{q[1]:.2f} [{q[0]:.2f}, {q[2]:.2f}]"
    tok = {c["step"]: c["tokens_B"] for c in r["counts"]}
    lines = [f"Generated by scripts/analyze_p0a_turnover.py from {r['run_dir']}/turnover.json.",
             f"Model a = {r['run_a']}, model b = {r['run_b']}; {r['n_neurons']:,} MLP neurons each.",
             "Paper column: arXiv:2606.03990v2, Appendix C.4, Table 4, row 410M.",
             "Best-match graph: each neuron of a points to its most correlated neuron of b; distinct targets and "
             "the largest in-degree measure how concentrated (hub-like) these choices are.",
             "Quartiles are written median [25%, 75%].", "",
             "**Counts.**", "",
             "| step | tokens (B) | Rosetta pairs | paper Table 4 | ours / paper | pair corr | same layer | median abs layer diff "
             "| median best corr (a) | distinct best targets (a) | max in-degree |",
             "|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|"]
    for c in r["counts"]:
        ratio = f"{c['ratio_to_paper']:.2f}" if c["ratio_to_paper"] is not None else "–"
        lines.append(f"| {c['step']} | {c['tokens_B']:.2f} | {c['n_rosetta']:,} | {c['paper']:,} | {ratio} | "
                     f"{f2(c['pair_corr_q'])} | {c['frac_same_layer']:.1%} | {c['median_abs_layer_diff']:.0f} | "
                     f"{c['median_best_corr_a']:.2f} | {c['n_distinct_best_targets_a']:,} | {c['max_indegree_best_a']:,} |")
    lines += ["", "**Membership overlap between checkpoints s < t.** Neuron-level overlap of the Rosetta sets in "
              "model a and model b; the null is the overlap expected if the t-members were drawn uniformly within "
              "each layer. Pair-level overlap requires the same (a, b) pair.", "",
              "| s → t (B tokens) | n_s | n_t | common neurons a (null) | of s retained (null) | of t present at s | "
              "common neurons b (null) | common pairs | of s pairs retained |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for o in r["overlap"]:
        lines.append(f"| {o['s']} → {o['t']} ({tok[o['s']]:.0f} → {tok[o['t']]:.0f}) | {o['n_s']:,} | {o['n_t']:,} | "
                     f"{o['common_a']:,} ({o['null_a']:.0f}) | {o['frac_s_retained_a']:.1%} ({o['null_frac_s_retained_a']:.1%}) | "
                     f"{o['frac_t_from_s_a']:.1%} | "
                     f"{o['common_b']:,} ({o['null_b']:.0f}) | {o['common_pairs']:,} | {o['frac_s_pairs_retained']:.1%} |")
    lines += ["", "**Fate at t of the pairs found at s.** kept: the same (a, b) is a pair at t; repartnered: a or b "
              "is in a different pair at t; dropped: neither is a Rosetta neuron at t. One-sided: not kept, but at t "
              "one of the two is still the other's best match. rho: correlation of each neuron with itself between "
              "s and t, of the pair's neuron in model a; the last column gives the same rho over all neurons of model a.", "",
              "| s → t | n_s | kept | repartnered | dropped | one-sided | rho kept | rho repartnered | rho dropped | rho all neurons (a) |",
              "|---|---:|---:|---:|---:|---:|---|---|---|---|"]
    for x in r["fate"]:
        if x["s"] == 0:
            continue
        n = x["n_s"]
        lines.append(f"| {x['s']} → {x['t']} | {n:,} | {x['n_kept']:,} ({x['n_kept']/n:.0%}) | "
                     f"{x['n_repartnered']:,} ({x['n_repartnered']/n:.0%}) | {x['n_dropped']:,} ({x['n_dropped']/n:.0%}) | "
                     f"{x['n_one_sided_not_kept']:,} | {f2(x['rho_q_kept'])} | {f2(x['rho_q_repartnered'])} | "
                     f"{f2(x['rho_q_dropped'])} | {f2(x['rho_q_all_neurons_a'])} |")
    lines += ["", "**Self-persistence in model a: Rosetta neurons at s versus the other neurons.**", "",
              "| s → t | rho, Rosetta at s | rho, not Rosetta at s |", "|---|---|---|"]
    for x in r["self_persistence"]:
        if x["s"] == 0:
            continue
        lines.append(f"| {x['s']} → {x['t']} | {f2(x['rho_q_rosetta_at_s_a'])} | {f2(x['rho_q_non_rosetta_at_s_a'])} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
