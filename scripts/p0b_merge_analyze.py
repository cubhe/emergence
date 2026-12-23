"""Analysis of PLAN 2k (merge costs of FFN neuron pairs); called by scripts/p0b_merge.py analyze.

Per pair, over the evaluation documents (document means, then their mean; standard errors over documents):
  kl_m, kl_a  mean KL(clean || changed) of the next-token distribution when the pair is replaced by the fitted
              merged unit (merge) or both neurons are set to their mean activations (ablate);
  m, a        the same for the NLL change of the true next token.
Redundancy ratio R = kl_m / kl_a (primary; KL is non-negative and has small relative noise). R near 0: merging
keeps the pair's effect on the output distribution. Scale (Carbon R2k item 4): keeping the stronger neuron and
mean-ablating the weaker one is always a candidate merge, so for two independent neurons with additive effects
R is about the weaker neuron's share of the pair's ablation cost: about 0.5 for two equally strong ones, lower when
one is weaker (pairs with weaker share s_w / (s_p + s_q) near the validity floor 0.2 can give R near 0.06 to 0.2).
R well above 0.5 needs cancelling or synergistic outputs, or noise. randA (unrelated valid pairs of the same layer)
is the empirical anchor. R_nll = m / a, defined when a > 2 se(a), is descriptive (the NLL change of one pair is
mostly first-order noise).
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import stats as ss

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import analyze_p0b as ap  # noqa: E402
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402

MAIN_SETS = ("sib", "nnA", "nnE", "randA")
CONTROLS = ("nnA", "nnE")
N_BOOT, BOOT_SEED, ALPHA = 2000, 0, 0.05
MIN_LAYER = 20               # pairs with R defined per layer for a layer-wise Spearman
STRONG, WEAK = 0.5, 0.2
SIM_DRAWS, SIM_SEED, SIM_PER_STRATUM, N_QUART = 2000, 0, (2, 4), 4
BH_Q = 0.05
STATEMENT1 = {
    "lower": "副本对比同模型最相似的非同胞对、也比随机扩容模型中最相似的单元对更容易合并（R 更低）",
    "higher": "副本对比两种最相似的非同胞对更难合并（R 更高）",
    "none": "未检出副本对与最相似非同胞对在可合并性上的差异（不推断等效）",
    "mixed": "副本对与最相似非同胞对的可合并性比较结果不一致，逐项列出",
    "not_evaluable": "有效配对不足，判定句 1 不可评",
}
STATEMENT2 = {
    "strong": "激活分化度 D_i 与功能不可合并性 R_i 强相关",
    "weak": "激活分化度 D_i 几乎不能预测功能不可合并性 R_i",
    "middle": "激活分化度 D_i 与功能不可合并性 R_i 中等相关或种子间不一致",
    "negative": "激活分化度 D_i 与功能不可合并性 R_i 负相关（与预期方向相反）",
    "not_evaluable": "有效配对不足，判定句 2 不可评",
}


def clean(obj):
    """JSON-safe copy: non-finite floats become None, numpy scalars become Python numbers."""
    if isinstance(obj, dict):
        return {str(k): clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [clean(v) for v in obj]
    if isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        return float(obj) if np.isfinite(obj) else None
    return obj


def load_run(d: Path) -> tuple:
    res = json.loads((d / "result.json").read_text())
    if not res.get("complete"):
        raise ValueError(f"{d}: incomplete run")
    if res["part"] == "early" and not res["zero_check"]["passed"]:
        raise ValueError(f"{d}: failed zero check")
    if gs.sha256(d / "pairs.npz") != res["outputs"]["pairs.npz"]:
        raise ValueError(f"{d}: pairs.npz sha256 mismatch")
    with np.load(d / "pairs.npz") as z:
        arr = {k: z[k] for k in z.files}
    return res, arr


def merge_parts(parts: list) -> tuple:
    """The parts A, RE and early of one seed, as one result and one array dict."""
    have = sorted(r["part"] for r, _ in parts)
    if have != sorted(["A1", "A2", "A3", "R", "E", "early"]):
        raise ValueError(f"seed {parts[0][0]['seed']}: parts {have}")
    settings = {json.dumps(r["settings"], sort_keys=True) for r, _ in parts}
    if len(settings) != 1:
        raise ValueError("parts ran with different settings")
    shared = ("D_center_15259", "eff_center_15259", "eff_center_rep_15259", "parents_main", "eval_docs")
    arr = {}
    for _, a in parts:
        for k in shared:
            if k in arr and not np.array_equal(arr[k], a[k]):
                raise ValueError(f"parts disagree on {k}")
            arr[k] = a[k]
        for k, v in a.items():
            if k.startswith("row_"):
                arr[k] = np.concatenate([arr[k], v]) if k in arr else v
            elif k not in shared:
                if k in arr:
                    raise ValueError(f"{k} in two parts")
                arr[k] = v
    res = dict(seed=parts[0][0]["seed"], settings=parts[0][0]["settings"],
               zero_check=next(r for r, _ in parts if r["part"] == "early")["zero_check"],
               forward_checks={k: v for r, _ in parts for k, v in r["forward_checks"].items()},
               checkpoints={k: v for r, _ in parts for k, v in r["checkpoints"].items()},
               divergence_files={k: v for r, _ in parts for k, v in r.get("divergence_files", {}).items()},
               provenance={r["part"]: r["provenance"] for r, _ in parts})
    return res, arr


def pair_table(arr: dict, name: str) -> dict:
    sel = arr["row_set"] == name
    m_docs, a_docs = arr[f"{name}_merge"], arr[f"{name}_ablate"]
    km_docs, ka_docs = arr[f"{name}_merge_kl"], arr[f"{name}_ablate_kl"]
    n = m_docs.shape[1]
    t = {k[4:]: arr[k][sel] for k in arr if k.startswith("row_") and k != "row_set"}
    for k in ("layer", "parent", "p", "q", "start"):
        t[k] = t[k].astype(np.int64)
    t["valid_screen"] = t["valid_screen"].astype(float)
    t["m"], t["a"] = m_docs.mean(1), a_docs.mean(1)
    t["se_m"], t["se_a"] = m_docs.std(1, ddof=1) / np.sqrt(n), a_docs.std(1, ddof=1) / np.sqrt(n)
    t["kl_m"], t["kl_a"] = km_docs.mean(1), ka_docs.mean(1)
    t["se_kl_m"], t["se_kl_a"] = km_docs.std(1, ddof=1) / np.sqrt(n), ka_docs.std(1, ddof=1) / np.sqrt(n)
    h = n // 2
    with np.errstate(invalid="ignore", divide="ignore"):
        t["R"] = np.where(t["kl_a"] > 0, t["kl_m"] / t["kl_a"], np.nan)
        t["R_nll"] = np.where(t["a"] > 2 * t["se_a"], t["m"] / t["a"], np.nan)
        tstat = np.where(t["se_m"] > 0, t["m"] / t["se_m"], 0.0)
        # split halves of the evaluation documents (descriptive): R on each half; R_nll screened on one half
        # (a > 2 se there) and computed on the other, against the same-half winner's curse
        halves = (slice(0, h), slice(h, n))
        for i, s in enumerate(halves):
            kam, kmm = ka_docs[:, s].mean(1), km_docs[:, s].mean(1)
            t[f"R_h{i}"] = np.where(kam > 0, kmm / kam, np.nan)
        for i, (s0, s1) in enumerate((halves, halves[::-1])):
            a0, se0 = a_docs[:, s0].mean(1), a_docs[:, s0].std(1, ddof=1) / np.sqrt(a_docs[:, s0].shape[1])
            a1, m1 = a_docs[:, s1].mean(1), m_docs[:, s1].mean(1)
            t[f"R_nll_x{i}"] = np.where((a0 > 2 * se0) & (a1 != 0), m1 / a1, np.nan)
    t["p_m"] = np.where(t["se_m"] > 0, ss.t.sf(tstat, n - 1), 1.0)
    if len(t["m"]) != int(sel.sum()):
        raise ValueError(f"{name}: rows and cost arrays disagree")
    return t


def q(x, p=50):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    return float(np.percentile(x, p)) if len(x) else None


def bh(p: np.ndarray, q_level: float = BH_Q) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    order = np.argsort(p)
    ranked = p[order] * len(p) / np.arange(1, len(p) + 1)
    passed = np.zeros(len(p), dtype=bool)
    below = np.flatnonzero(ranked <= q_level)
    if len(below):
        passed[order[: below[-1] + 1]] = True
    return passed


def summary(t: dict, n_layers: int = 4) -> dict:
    with np.errstate(invalid="ignore", divide="ignore"):
        return _summary(t, n_layers)


def _summary(t: dict, n_layers: int) -> dict:
    ok = np.isfinite(t["R"])
    out = dict(n=int(len(ok)), n_R=int(ok.sum()), R_median=q(t["R"]), R_q25=q(t["R"], 25), R_q75=q(t["R"], 75),
               R_nll_median=q(t["R_nll"]), n_R_nll=int(np.isfinite(t["R_nll"]).sum()),
               kl_m_median=q(t["kl_m"]), kl_a_median=q(t["kl_a"]),
               rel_se_kl_m_median=q(t["se_kl_m"] / t["kl_m"]), rel_se_kl_a_median=q(t["se_kl_a"] / t["kl_a"]),
               m_median=q(t["m"]), a_median=q(t["a"]), rho_fit_median=q(t["rho_fit"]),
               rho_screen_median=q(t["rho_screen"]), corr_screen_median=q(t["corr_screen"]),
               se_m_median=q(t["se_m"]), se_a_median=q(t["se_a"]),
               secondary_screen_median=q(t["secondary_screen"]), cos_v_median=q(t["cos_v"]),
               rho_svd_fit_median=q(t["rho_svd_fit"]), valid_screen_share=float(np.nanmean(t["valid_screen"]))
               if len(ok) else None,
               R_nll_cross_median=[q(t["R_nll_x0"]), q(t["R_nll_x1"])],
               n_R_nll_cross=[int(np.isfinite(t["R_nll_x0"]).sum()), int(np.isfinite(t["R_nll_x1"]).sum())],
               bh_share=float(bh(t["p_m"]).mean()) if len(ok) else None, layers={})
    for l in range(n_layers):
        s = t["layer"] == l
        out["layers"][str(l)] = dict(n=int(s.sum()), n_R=int((s & ok).sum()), R_median=q(t["R"][s]),
                                     kl_m_median=q(t["kl_m"][s]), kl_a_median=q(t["kl_a"][s]),
                                     m_median=q(t["m"][s]), a_median=q(t["a"][s]), rho_fit_median=q(t["rho_fit"][s]),
                                     corr_screen_median=q(t["corr_screen"][s]),
                                     secondary_screen_median=q(t["secondary_screen"][s]))
    return out


def paired(t1: dict, t2: dict, rng, key: str = "R", layer=None) -> dict:
    """median(key) of set 1 minus median(key) of set 2 over parents with the value defined in both (only layer
    `layer` if given); parent bootstrap within layers."""
    k1 = {(int(l), int(p)): i for i, (l, p) in enumerate(zip(t1["layer"], t1["parent"]))}
    k2 = {(int(l), int(p)): i for i, (l, p) in enumerate(zip(t2["layer"], t2["parent"]))}
    common = [k for k in k1 if k in k2 and np.isfinite(t1[key][k1[k]]) and np.isfinite(t2[key][k2[k]])
              and (layer is None or k[0] == layer)]
    if len(common) < 2:
        return dict(n=len(common), diff=None, ci=None)
    r1 = np.array([t1[key][k1[k]] for k in common])
    r2 = np.array([t2[key][k2[k]] for k in common])
    layer = np.array([k[0] for k in common])
    groups = [np.flatnonzero(layer == l) for l in np.unique(layer)]
    boot = np.empty(N_BOOT)
    for b in range(N_BOOT):
        idx = np.concatenate([g[rng.integers(0, len(g), len(g))] for g in groups])
        boot[b] = np.median(r1[idx]) - np.median(r2[idx])
    lo, hi = np.percentile(boot, [100 * ALPHA / 2, 100 * (1 - ALPHA / 2)])
    return dict(n=len(common), diff=float(np.median(r1) - np.median(r2)), ci=[float(lo), float(hi)],
                median_paired_diff=float(np.median(r1 - r2)), share_sib_lower=float(np.mean(r1 < r2)))


def layer_spearman(t: dict, x: np.ndarray, y: np.ndarray, z=None) -> dict:
    """Per layer with >= MIN_LAYER finite pairs: Spearman of x and y (partial on the rank of z if given);
    median over layers. Undefined values (constant input) are left out."""
    vals = {}
    for l in np.unique(t["layer"]):
        s = (t["layer"] == l) & np.isfinite(x) & np.isfinite(y)
        if z is not None:
            s &= np.isfinite(z)
        if s.sum() >= MIN_LAYER:
            with np.errstate(invalid="ignore", divide="ignore"):
                v = (ss.spearmanr(x[s], y[s]).statistic if z is None else ap.partial_spearman(x[s], y[s], z[s]))
            if np.isfinite(v):
                vals[str(int(l))] = float(v)
    return dict(layers=vals, median=float(np.median(list(vals.values()))) if vals else None)


def wmedian(v: np.ndarray, w: np.ndarray) -> float:
    """Weighted median by linear interpolation of the mid-point cumulative weights (equal weights: np.median)."""
    o = np.argsort(v)
    c = np.cumsum(w[o])
    return float(np.interp(0.5 * c[-1], c - 0.5 * w[o], v[o]))


def simulate(t: dict, rng) -> dict:
    """Two-stage design check (Carbon R2k item 3). Frame: the sampled sibling pairs with rho_screen defined (only
    rho_screen is known when the pairs for exact evaluation are drawn). Strata: layer x screening quartile within
    layer. Draw k pairs per stratum without replacement (budget k x strata), keep those with R defined, estimate
    the frame median of R by the weighted median with weights M_h / k_h; the simple random sample of the same budget
    takes the median of its defined R. Target: the median of R over the frame pairs with R defined."""
    frame = np.isfinite(t["rho_screen"])
    R, rho, layer = t["R"][frame], t["rho_screen"][frame], t["layer"][frame]
    okR = np.isfinite(R)
    if okR.sum() < 2:
        return dict(population_median=None, population_n=int(okR.sum()), designs={})
    pop = float(np.median(R[okR]))
    strata = []
    for l in np.unique(layer):
        idx = np.flatnonzero(layer == l)
        edges = np.percentile(rho[idx], np.linspace(0, 100, N_QUART + 1)[1:-1])
        lab = np.searchsorted(edges, rho[idx], side="right")
        strata += [idx[lab == k] for k in range(N_QUART) if (lab == k).any()]
    out = dict(population_median=pop, population_n=int(okR.sum()), frame_n=int(len(R)), n_strata=len(strata),
               designs={})
    for k in SIM_PER_STRATUM:
        est_s, est_r = np.empty(SIM_DRAWS), np.empty(SIM_DRAWS)
        size = int(sum(min(k, len(s)) for s in strata))
        for b in range(SIM_DRAWS):
            pick, w = [], []
            for s in strata:
                take = rng.choice(s, size=min(k, len(s)), replace=False)
                pick.append(take)
                w.append(np.full(len(take), len(s) / len(take)))
            pick, w = np.concatenate(pick), np.concatenate(w)
            keep = np.isfinite(R[pick])
            est_s[b] = wmedian(R[pick][keep], w[keep]) if keep.any() else np.nan
            srs = R[rng.choice(len(R), size=size, replace=False)]
            est_r[b] = float(np.median(srs[np.isfinite(srs)])) if np.isfinite(srs).any() else np.nan
        es, er = est_s[np.isfinite(est_s)], est_r[np.isfinite(est_r)]
        out["designs"][f"{size}"] = dict(
            per_stratum=k, stratified_rmse=float(np.sqrt(np.mean((es - pop) ** 2))),
            random_rmse=float(np.sqrt(np.mean((er - pop) ** 2))),
            stratified_range95=[float(x) for x in np.percentile(es, [2.5, 97.5])],
            random_range95=[float(x) for x in np.percentile(er, [2.5, 97.5])])
    return out


def bins(t1: dict, t2: dict, key: str = "corr_screen", n_bins: int = 5) -> dict:
    """Median R of two sets within bins of a pair descriptor (corr_screen: screening-fold activation
    correlation; secondary_screen: weaker share; bin edges: quantiles of the pooled values of both sets).
    Descriptive."""
    c = np.concatenate([t1[key], t2[key]])
    c = c[np.isfinite(c)]
    if len(c) < n_bins:
        return {}
    edges = np.percentile(c, np.linspace(0, 100, n_bins + 1))
    out = []
    for b in range(n_bins):
        lo, hi = edges[b], edges[b + 1]
        row = dict(lo=float(lo), hi=float(hi))
        for name, t in (("sib", t1), ("ctrl", t2)):
            s = (t[key] >= lo) & ((t[key] <= hi) if b == n_bins - 1 else (t[key] < hi))
            row[f"{name}_n"] = int((s & np.isfinite(t["R"])).sum())
            row[f"{name}_R_median"] = q(t["R"][s])
        out.append(row)
    return dict(key=key, bins=out)


def decide1(cmp: dict) -> tuple:
    cis = [cmp[s][c]["ci"] for s in cmp for c in CONTROLS]
    if any(ci is None for ci in cis):
        return "not_evaluable", STATEMENT1["not_evaluable"]
    if all(ci[1] < 0 for ci in cis):
        key = "lower"
    elif all(ci[0] > 0 for ci in cis):
        key = "higher"
    elif all(ci[0] <= 0 <= ci[1] for ci in cis):
        key = "none"
    else:
        key = "mixed"
    return key, STATEMENT1[key]


def decide2(rho_by_seed: dict) -> tuple:
    vals = list(rho_by_seed.values())
    if any(v is None for v in vals):
        key = "not_evaluable"
    elif all(v >= STRONG for v in vals):
        key = "strong"
    elif all(abs(v) <= WEAK for v in vals):
        key = "weak"
    elif all(v <= -WEAK for v in vals):
        key = "negative"
    else:
        key = "middle"
    return key, STATEMENT2[key]


def run_analyze(runs: list, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=False)
    result = dict(version=1, runs=[str(r) for r in runs], provenance=dict(
        script_sha256=gs.sha256(Path(__file__)), driver_sha256=gs.sha256(REPO / "scripts/p0b_merge.py"),
        plan_sha256=gs.sha256(REPO / "docs/PLAN.md"), started_utc=pd._now()), seeds={})
    cmp_all, q2 = {}, {}
    grouped = {}
    for d in runs:
        res, arr = load_run(Path(d))
        grouped.setdefault(str(res["seed"]), []).append((res, arr))
    for seed, parts in sorted(grouped.items()):
        res, arr = merge_parts(parts)
        rng = np.random.default_rng([BOOT_SEED, int(seed)])
        sets = sorted(set(arr["row_set"].tolist()))
        tabs = {s: pair_table(arr, s) for s in sets}
        sib = tabs["sib"]
        sib["D"] = arr["D_center_15259"][sib["layer"], sib["parent"]]
        block = dict(sets={s: summary(t) for s, t in tabs.items()}, zero_check=res["zero_check"],
                     forward_checks=res["forward_checks"], settings=res["settings"],
                     checkpoints=res["checkpoints"], divergence_files=res["divergence_files"],
                     run_provenance=res["provenance"])
        sib_start = np.bincount(sib["start"].astype(int), minlength=3)
        block["fit"] = dict(start_share=dict(zip(("p", "q", "mean"), (sib_start / sib_start.sum()).tolist())),
                            rho_fit_gain_median=q(sib["rho_fit_start"] - sib["rho_fit"]))
        block["compare"] = {c: paired(sib, tabs[c], rng) for c in CONTROLS + ("randA",) if c in tabs}
        cmp_all[seed] = {c: block["compare"][c] for c in CONTROLS}
        # descriptive comparisons (own generators, so the registered bootstrap above is unchanged)
        n_layers, n_old = arr["D_center_15259"].shape
        drng = np.random.default_rng([1, int(seed)])
        block["compare_descriptive"] = {c: dict(
            kl_m=paired(sib, tabs[c], drng, key="kl_m"), m=paired(sib, tabs[c], drng, key="m"),
            layers={str(l): paired(sib, tabs[c], drng, layer=l) for l in range(n_layers)})
            for c in CONTROLS + ("randA",) if c in tabs}
        if "nnE" in tabs:
            e = tabs["nnE"]
            block["nnE_partner_new_share"] = float(np.mean(e["q"] >= n_old)) if len(e["q"]) else None
        block["corr_bins"] = {c: bins(sib, tabs[c]) for c in CONTROLS + ("randA",) if c in tabs}
        block["secondary_bins"] = {c: bins(sib, tabs[c], "secondary_screen", 3)
                                   for c in CONTROLS + ("randA",) if c in tabs}
        # decoupling U = 1 - partial correlation of the copies' drift given the parent (2c / v2.5 r_i)
        dpath = pd.ROOT / "runs/p0b" / f"seed{seed}" / "drift" / f"center__step{15259:06d}__{pd.PROBE}.npz"
        with np.load(dpath) as z:
            U = 1 - ap.drift_partial(z["rho_1"], z["rho_2"], z["c_12"])
        result["provenance"].setdefault("drift_sha256", {})[seed] = gs.sha256(dpath)
        sib["U"] = U[sib["layer"].astype(int), sib["parent"].astype(int)]
        corr_dist = 1 - sib["corr_screen"]
        block["spearman"] = dict(
            D_R=layer_spearman(sib, sib["D"], sib["R"]), D_m=layer_spearman(sib, sib["D"], sib["m"]),
            D_kl_m=layer_spearman(sib, sib["D"], sib["kl_m"]), D_R_nll=layer_spearman(sib, sib["D"], sib["R_nll"]),
            R_R_nll=layer_spearman(sib, sib["R"], sib["R_nll"]),
            rho_screen_kl_m=layer_spearman(sib, sib["rho_screen"], sib["kl_m"]),
            rho_screen_m=layer_spearman(sib, sib["rho_screen"], sib["m"]),
            rho_screen_R=layer_spearman(sib, sib["rho_screen"], sib["R"]),
            rho_fit_R=layer_spearman(sib, sib["rho_fit"], sib["R"]),
            one_minus_corr_R=layer_spearman(sib, corr_dist, sib["R"]),
            rho_screen_rho_fit=layer_spearman(sib, sib["rho_screen"], sib["rho_fit"]),
            U_R=layer_spearman(sib, sib["U"], sib["R"]), U_kl_m=layer_spearman(sib, sib["U"], sib["kl_m"]),
            D_U=layer_spearman(sib, sib["D"], sib["U"]),
            D_R_given_secondary=layer_spearman(sib, sib["D"], sib["R"], sib["secondary_screen"]),
            U_R_given_secondary=layer_spearman(sib, sib["U"], sib["R"], sib["secondary_screen"]),
            secondary_R=layer_spearman(sib, sib["secondary_screen"], sib["R"]),
            rho_svd_fit_R=layer_spearman(sib, sib["rho_svd_fit"], sib["R"]),
            split_half_R=layer_spearman(sib, sib["R_h0"], sib["R_h1"]))
        q2[seed] = block["spearman"]["D_R"]["median"]
        # same parents across steps and branches
        series = {}
        for name in ("sib5341", "sib10682", "sibR"):
            if name not in tabs:
                continue
            t = tabs[name]
            keys = {(int(l), int(p)) for l, p in zip(t["layer"], t["parent"])}
            s15 = np.array([(int(l), int(p)) in keys for l, p in zip(sib["layer"], sib["parent"])])
            series[name] = dict(R_median=q(t["R"]), m_median=q(t["m"]), n=int(len(t["R"])),
                                sib15259_same_parents_R_median=q(sib["R"][s15]),
                                sib15259_same_parents_m_median=q(sib["m"][s15]))
            ki = {(int(l), int(p)): i for i, (l, p) in enumerate(zip(t["layer"], t["parent"]))}
            both = [(i, ki[(int(l), int(p))]) for i, (l, p) in enumerate(zip(sib["layer"], sib["parent"]))
                    if (int(l), int(p)) in ki and np.isfinite(sib["R"][i]) and np.isfinite(t["R"][ki[(int(l), int(p))]])]
            series[name]["common_defined"] = dict(
                n=len(both), R_median=q([t["R"][k] for _, k in both]),
                sib15259_R_median=q([sib["R"][i] for i, _ in both]))
            if name == "sibR":
                idx = {(int(l), int(p)): i for i, (l, p) in enumerate(zip(t["layer"], t["parent"]))}
                pair_i = [(i, idx[(int(l), int(p))]) for i, (l, p) in enumerate(zip(sib["layer"], sib["parent"]))
                          if (int(l), int(p)) in idx]
                a_r = np.array([sib["R"][i] for i, _ in pair_i])
                r_r = np.array([t["R"][k] for _, k in pair_i])
                lay = np.array([sib["layer"][i] for i, _ in pair_i])
                fake = dict(layer=lay)
                series[name]["spearman_A_R"] = layer_spearman(fake, a_r, r_r)
                series[name]["spearman_A_R_m"] = layer_spearman(
                    fake, np.array([sib["m"][i] for i, _ in pair_i]), np.array([t["m"][k] for _, k in pair_i]))
                series[name]["spearman_A_R_kl_m"] = layer_spearman(
                    fake, np.array([sib["kl_m"][i] for i, _ in pair_i]), np.array([t["kl_m"][k] for _, k in pair_i]))
        block["series"] = series
        block["simulation"] = simulate(sib, np.random.default_rng([SIM_SEED, int(seed)]))
        result["seeds"][seed] = block
    if len(cmp_all) == 2:
        k1, s1 = decide1(cmp_all)
        k2, s2 = decide2(q2)
        result["statement1"] = dict(key=k1, text=s1)
        result["statement2"] = dict(key=k2, text=s2, medians=q2)
    result = clean(result)
    pd.write_json(out / "result.json", result)
    return result
