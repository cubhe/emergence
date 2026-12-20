#!/usr/bin/env python
"""Phase 0a calibration (PLAN v2.4, item 1a): what makes up the 2B-token peak of Rosetta counts?

Reads, from --runs (default /global/scratch/users/cubhe/emergence/runs/p0a_rosetta):
  full/match_step{S}/matches.npz            10M-token cross-seed matching (item 1)
  perm_exact_100k/step{S}/{real,global_s*,within_token_s*}/matches.npz   exact nulls, item 1a(2)
  pair_track/step{S}/pair_track.npz         token share tau of each pair, item 1a(3) [optional]
  ref_probe/match_step{S}/matches.npz       matching on the reference-rule probe, item 1a(4) [optional;
                                            robustness report only, not used by the verdict]
Writes calibration.json and calibration.md into --runs. Sections whose inputs are missing are skipped,
and the verdict on criterion H0a-1'' is given only when all of its inputs exist.

Definitions (PLAN v2.4): N_theta(t) = number of mutual-best pairs with corr >= theta; peak height
H = N_0.2(1000) - N_0.2(10000). Gap = best minus second-best correlation (a side, or either side).
"""
import argparse
import json
from pathlib import Path

import numpy as np

STEPS = [0, 1000, 10000, 25000, 143000]
THETAS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
REF_STEPS = [0, 1000, 10000, 143000]
# Rosetta counts of the original paper for Pythia-410M (Table 4; appendix C.4 of the arXiv HTML version)
PAPER_COUNTS = {0: 106, 1000: 9770, 10000: 3787, 143000: 5178}


def load(path: Path):
    return np.load(path) if path.exists() else None


def decompose(m) -> dict:
    """Threshold sweep, near-tie fractions and the distinct-target x mutual-rate decomposition."""
    pairs, corr = m["pairs"], m["pair_corr"]
    a, b = pairs[:, 0], pairs[:, 1]
    gap_a = m["a_best_val"][a] - m["a_second_val"][a]
    gap_b = m["b_best_val"][b] - m["b_second_val"][b]
    best_a = m["a_best_idx"][m["a_best_idx"] >= 0]
    best_b = m["b_best_idx"][m["b_best_idx"] >= 0]
    indeg_b = np.bincount(best_a, minlength=len(m["b_best_idx"]))
    indeg_a = np.bincount(best_b, minlength=len(m["a_best_idx"]))
    distinct = int((indeg_b > 0).sum())
    return {
        "n_pairs": int(len(pairs)),
        "n_theta": {f"{t:.1f}": int((corr >= t).sum()) for t in THETAS},
        "n_gap_a_ge": {g: int((gap_a >= g).sum()) for g in (0.01, 0.05)},
        "frac_gap_lt_0.01": {"a_side": float(np.mean(gap_a < 0.01)) if len(a) else None,
                             "either_side": float(np.mean((gap_a < 0.01) | (gap_b < 0.01))) if len(a) else None},
        "distinct_best_targets_a_to_b": distinct,
        "mutual_rate": len(pairs) / distinct if distinct else None,
        "indegree_b": {"max": int(indeg_b.max()), "p99": float(np.percentile(indeg_b[indeg_b > 0], 99)),
                       "frac_targets_indegree_1": float(np.mean(indeg_b[indeg_b > 0] == 1))},
        "indegree_a": {"max": int(indeg_a.max()), "p99": float(np.percentile(indeg_a[indeg_a > 0], 99)),
                       "frac_targets_indegree_1": float(np.mean(indeg_a[indeg_a > 0] == 1))},
    }


def n_theta(m, theta: float) -> int:
    return int((m["pair_corr"] >= theta).sum())


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=Path("/global/scratch/users/cubhe/emergence/runs/p0a_rosetta"))
    ap.add_argument("--theta", type=float, default=0.2)
    ap.add_argument("--probe", type=Path, default=Path("/global/scratch/users/cubhe/emergence/data/probe_pile_val_10M.npz"))
    args = ap.parse_args()
    rep = {"theta": args.theta, "full": {}, "perm_exact": {}, "tau": {}, "ref_probe": {}, "verdict": None}

    for s in STEPS:
        m = load(args.runs / f"full/match_step{s}/matches.npz")
        if m is not None:
            rep["full"][s] = decompose(m)

    # share of the 100k-token prefix whose token ID occurs once there (left in place by the within-token
    # permutation); the rest of frac_tokens_fixed is random fixed points of the permutation
    probe = np.load(args.probe)
    real_summary = args.runs / "perm_exact_100k" / "step1000" / "real" / "summary.json"
    n_prefix = json.loads(real_summary.read_text())["n_tokens"]           # rows of whole batches of 8
    cum = np.cumsum(probe["lengths"])
    n_seq = int(np.searchsorted(cum, n_prefix)) + 1
    assert cum[n_seq - 1] == n_prefix, (cum[n_seq - 1], n_prefix)
    ids = np.concatenate([probe["tokens"][r, :probe["lengths"][r]] for r in range(n_seq)])
    _, inv, cnt = np.unique(ids, return_inverse=True, return_counts=True)
    rep["prefix_100k"] = {"n_tokens": int(len(ids)), "frac_singleton_tokens": float((cnt[inv] == 1).mean())}

    pe = args.runs / "perm_exact_100k"
    for s in STEPS:
        d = pe / f"step{s}"
        runs = {}
        for name in ["real"] + [f"global_s{k}" for k in (1, 2, 3)] + [f"within_token_s{k}" for k in (1, 2, 3)]:
            m = load(d / name / "matches.npz")
            if m is not None:
                summ = json.loads((d / name / "summary.json").read_text())
                runs[name] = {"n_theta": {f"{t:.1f}": n_theta(m, t) for t in THETAS},
                              "n_tokens": summ["n_tokens"], "frac_tokens_fixed": summ.get("frac_tokens_fixed")}
        if runs:
            rep["perm_exact"][s] = runs

    for s in STEPS:
        z = load(args.runs / f"pair_track/step{s}/pair_track.npz")
        if z is not None and "tau" in z.files:
            i = list(z["steps"]).index(s)
            # full-probe Rosetta pairs of step s (not controls), evaluated at step s
            sel = ((z["full_mask"] & (1 << i)) != 0) & ~z["is_control"].astype(bool)
            hi = sel & (z["corr_pooled"] >= args.theta)        # descriptive: the pairs that make up N_theta
            rep["tau"][s] = {"median_tau_own_pairs": float(np.nanmedian(z["tau"][sel])), "n": int(sel.sum()),
                             "median_tau_corr_ge_theta": float(np.nanmedian(z["tau"][hi])) if hi.any() else None,
                             "n_corr_ge_theta": int(hi.sum())}

    for s in REF_STEPS:
        m = load(args.runs / f"ref_probe/match_step{s}/matches.npz")
        if m is not None:
            summ = json.loads((args.runs / f"ref_probe/match_step{s}/summary.json").read_text())
            rep["ref_probe"][s] = decompose(m) | {"n_tokens": summ.get("n_tokens")}

    rep["verdict"] = verdict(rep, args.theta)
    (args.runs / "calibration.json").write_text(json.dumps(rep, indent=1))
    md = render(rep)
    (args.runs / "calibration.md").write_text(md)
    print(md)


def verdict(rep: dict, theta: float) -> dict:
    key = f"{theta:.1f}"
    pe = rep["perm_exact"]
    need = [f"global_s{k}" for k in (1, 2, 3)] + [f"within_token_s{k}" for k in (1, 2, 3)] + ["real"]
    if not all(s in pe and all(n in pe[s] for n in need) for s in (1000, 10000)):
        return {"status": "inputs missing (exact permutation runs)"}
    h = {n: pe[1000][n]["n_theta"][key] - pe[10000][n]["n_theta"][key] for n in need}
    h_real = h["real"]
    out = {"H_real": h_real, "H_glob": [h[f"global_s{k}"] for k in (1, 2, 3)],
           "H_tok": [h[f"within_token_s{k}"] for k in (1, 2, 3)]}
    if h_real <= 0:
        return out | {"status": "undetermined: no peak at this theta on the 100k tokens"}
    a = all(x >= 0.5 * h_real for x in out["H_glob"])
    a_any = any(x >= 0.5 * h_real for x in out["H_glob"])
    out["A"] = a
    if a_any and not a:
        return out | {"status": "undetermined: permutation seeds disagree on A"}
    if a:
        return out | {"status": "A: peak does not depend on input alignment"}
    tok_hi = all(x >= 0.5 * h_real for x in out["H_tok"])
    tok_lo = all(x < 0.5 * h_real for x in out["H_tok"])
    tau = rep["tau"].get(1000, {}).get("median_tau_own_pairs")
    out["median_tau_1000"] = tau
    if tau is None:
        return out | {"status": "inputs missing (token share tau)"}
    if tok_hi and tau >= 0.5:
        return out | {"status": "B: peak mainly token-identity-level shared responses"}
    if tok_lo and tau < 0.5:
        return out | {"status": "C: peak mainly shared responses beyond token identity"}
    return out | {"status": "undetermined: within-token permutation and tau disagree, or seeds disagree"}


def render(rep: dict) -> str:
    L = ["Generated by scripts/analyze_p0a_calibration.py (PLAN v2.4, item 1a).", "",
         "**Threshold sweep on the 10M-token matching.** Pairs with corr >= theta.", "",
         "| step | " + " | ".join(f">= {t:.1f}" for t in THETAS) + " | gap_a >= 0.01 | gap_a >= 0.05 | gap < 0.01 (a / either) |",
         "|---:|" + "---:|" * (len(THETAS) + 3)]
    for s, d in rep["full"].items():
        f = d["frac_gap_lt_0.01"]
        L.append(f"| {s} | " + " | ".join(f"{d['n_theta'][f'{t:.1f}']:,}" for t in THETAS)
                 + f" | {d['n_gap_a_ge'][0.01]:,} | {d['n_gap_a_ge'][0.05]:,} | {f['a_side']:.1%} / {f['either_side']:.1%} |")
    L += ["", "**Decomposition.** Mutual-best count = distinct best targets (a to b) x mutual rate.", "",
          "| step | pairs | distinct targets | mutual rate | in-degree b: max / p99 / share with 1 | in-degree a: max / p99 / share with 1 |",
          "|---:|---:|---:|---:|---|---|"]
    for s, d in rep["full"].items():
        ib, ia = d["indegree_b"], d["indegree_a"]
        L.append(f"| {s} | {d['n_pairs']:,} | {d['distinct_best_targets_a_to_b']:,} | {d['mutual_rate']:.3f} | "
                 f"{ib['max']} / {ib['p99']:.0f} / {ib['frac_targets_indegree_1']:.1%} | "
                 f"{ia['max']} / {ia['p99']:.0f} / {ia['frac_targets_indegree_1']:.1%} |")
    if rep["perm_exact"]:
        L += ["", "**Exact permutation nulls on the first 100k probe tokens.** Pairs with corr >= theta.", "",
              "| step | run | tokens | fixed by within-token perm | " + " | ".join(f">= {t:.1f}" for t in THETAS) + " |",
              "|---:|---|---:|---:|" + "---:|" * len(THETAS)]
        for s, runs in rep["perm_exact"].items():
            for name, r in runs.items():
                fx = "–" if r["frac_tokens_fixed"] is None else f"{r['frac_tokens_fixed']:.1%}"
                L.append(f"| {s} | {name} | {r['n_tokens']:,} | {fx} | "
                         + " | ".join(f"{r['n_theta'][f'{t:.1f}']:,}" for t in THETAS) + " |")
    p = rep["prefix_100k"]
    L += ["", f"Within the {p['n_tokens']:,}-token prefix, {p['frac_singleton_tokens']:.1%} of tokens have a token ID that "
          "occurs only once there (kept in place by the within-token permutation); the rest of the fixed share is "
          "random fixed points."]
    if rep["tau"]:
        L += ["", "**Token share tau of the full-probe pairs, evaluated at their own step (10M tokens).**", "",
              "| step | pairs | median tau | pairs with pooled corr >= theta | their median tau |", "|---:|---:|---:|---:|---:|"]
        for s, t in rep["tau"].items():
            hi = "–" if t["median_tau_corr_ge_theta"] is None else f"{t['median_tau_corr_ge_theta']:.3f}"
            L.append(f"| {s} | {t['n']:,} | {t['median_tau_own_pairs']:.3f} | {t['n_corr_ge_theta']:,} | {hi} |")
    if rep["ref_probe"]:
        key = f"{rep['theta']:.1f}"
        L += ["", "**Reference-rule probe (item 1a(4); robustness only, not part of the verdict).** Pairs with corr "
              ">= theta on the reference-rule probe, next to the main probe (full 10M-token matching) and the paper.", "",
              "| step | ref tokens | " + " | ".join(f">= {t:.1f}" for t in THETAS) + " | main probe, all pairs | paper |",
              "|---:|---:|" + "---:|" * (len(THETAS) + 2)]
        for s, d in rep["ref_probe"].items():
            main = rep["full"].get(s, {}).get("n_pairs")
            L.append(f"| {s} | {d['n_tokens']:,} | " + " | ".join(f"{d['n_theta'][f'{t:.1f}']:,}" for t in THETAS)
                     + f" | {'–' if main is None else f'{main:,}'} | {PAPER_COUNTS[s]:,} |")
        if all(s in rep["ref_probe"] for s in (1000, 10000)):
            h_ref = rep["ref_probe"][1000]["n_theta"][key] - rep["ref_probe"][10000]["n_theta"][key]
            h_main = rep["full"][1000]["n_theta"][key] - rep["full"][10000]["n_theta"][key]
            L += ["", f"Peak height N_{key}(1000) - N_{key}(10000) on 10M tokens: reference-rule probe {h_ref:,}, "
                  f"main probe {h_main:,}."]
    L += ["", f"**Criterion H0a-1'' (theta = {rep['theta']}).** " + json.dumps(rep["verdict"], ensure_ascii=False)]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
