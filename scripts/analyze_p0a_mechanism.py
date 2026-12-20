#!/usr/bin/env python
"""Phase 0a item 1c report: groups G1 / G0 / strong / G2, medians, bootstrap differences, readings.

Reads the full-probe matches (steps 1000 and 10000) and the outputs of scripts/p0a_mechanism.py, and
applies the readings registered in docs/PLAN.md (plan v2.4, item 1c, with its implementation notes).
Missing inputs are reported and their parts skipped. Writes <mech-dir>/mechanism.json and .md.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

MIN_EFFECT = 0.05          # registered: |Delta| >= 0.05 and the 95% bootstrap interval excludes 0
N_BOOT = 2000
BOUNDARY_TOL = 1e-4        # registered: a boundary lambda counts only if its inner R^2 beats the neighbour by > 1e-4


def rosetta_mask(matches: Path, n: int) -> np.ndarray:
    z = np.load(matches)
    m = np.zeros(n, dtype=bool)
    m[z["pairs"][:, 0]] = True
    return m


def match_controls(g1: np.ndarray, cand: np.ndarray, frac_pos: np.ndarray, std: np.ndarray,
                   d_ff: int, seed: int = 0) -> np.ndarray:
    """For each G1 neuron (global index), its nearest same-layer candidate, without replacement.

    Distance: Euclidean in (frac_pos, log std), each z-scored over the layer's G1 and candidate neurons.
    """
    rng = np.random.default_rng(seed)
    out = np.full(len(g1), -1, dtype=np.int64)
    layer_of = g1 // d_ff
    for layer in np.unique(layer_of):
        pos = np.flatnonzero(layer_of == layer)
        c = cand[cand // d_ff == layer]
        both = np.concatenate([g1[pos], c])
        feats = np.stack([frac_pos[both], np.log(std[both])], 1)
        feats = (feats - feats.mean(0)) / feats.std(0)
        f1, fc = feats[:len(pos)], feats[len(pos):]
        free = np.ones(len(c), dtype=bool)
        for k in rng.permutation(len(pos)):
            d = np.where(free, ((fc - f1[k]) ** 2).sum(1), np.inf)
            j = int(np.argmin(d))
            if not np.isfinite(d[j]):
                raise RuntimeError(f"layer {layer}: more G1 neurons than candidates")
            out[pos[k]] = c[j]
            free[j] = False
    return out


def boot_diff(x: np.ndarray, y: np.ndarray | None = None, paired: bool = True, seed: int = 0) -> dict:
    """median(x) - median(y) (or median(x) if y is None) with a percentile bootstrap 95% interval.

    paired: x[i] and y[i] belong together (same neuron, or a matched pair) and are resampled together.
    NaN entries (dead neurons) are dropped pairwise.
    """
    if y is None:
        y = np.zeros_like(x)
    keep = np.isfinite(x) & np.isfinite(y)
    x, y = x[keep], y[keep]
    est = float(np.median(x) - np.median(y))
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(N_BOOT, len(x)))
    reps = np.median(x[idx], axis=1) - np.median(y[idx if paired else rng.integers(0, len(y), (N_BOOT, len(y)))], axis=1)
    lo, hi = np.percentile(reps, [2.5, 97.5])
    return {"delta": est, "lo": float(lo), "hi": float(hi), "n": int(len(x)),
            "positive": bool(lo > 0 and est >= MIN_EFFECT), "negative": bool(hi < 0 and est <= -MIN_EFFECT)}


def boot_dod(x1, y1, x2, y2, seed: int = 0) -> dict:
    """[median(x1) - median(y1)] - [median(x2) - median(y2)], the four arrays indexed by the same matched pairs."""
    keep = np.isfinite(x1) & np.isfinite(y1) & np.isfinite(x2) & np.isfinite(y2)
    a = [v[keep] for v in (x1, y1, x2, y2)]
    f = lambda i: (np.median(a[0][i], -1) - np.median(a[1][i], -1)) - (np.median(a[2][i], -1) - np.median(a[3][i], -1))
    est = float(f(np.arange(len(a[0]))))
    rng = np.random.default_rng(seed)
    reps = f(rng.integers(0, len(a[0]), size=(N_BOOT, len(a[0]))))
    lo, hi = np.percentile(reps, [2.5, 97.5])
    return {"delta": est, "lo": float(lo), "hi": float(hi), "n": int(keep.sum()),
            "positive": bool(lo > 0 and est >= MIN_EFFECT), "negative": bool(hi < 0 and est <= -MIN_EFFECT)}


def chosen(z, key: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Per split and neuron: outer R^2 at the lambda with the best inner R^2, and lower / upper boundary flags.

    A boundary choice counts only if its inner R^2 exceeds that of the adjacent lambda by > BOUNDARY_TOL.
    """
    inner, outer = z[f"inner_{key}"].astype(np.float64), z[f"outer_{key}"].astype(np.float64)   # (2, L, N)
    best = np.nanargmax(np.where(np.isfinite(inner), inner, -np.inf), axis=1)   # (2, N)
    val = np.take_along_axis(outer, best[:, None, :], 1)[:, 0, :]
    last = inner.shape[1] - 1
    lower = (best == 0) & (inner[:, 0, :] - inner[:, 1, :] > BOUNDARY_TOL)
    upper = (best == last) & (inner[:, last, :] - inner[:, last - 1, :] > BOUNDARY_TOL)
    return val, lower, upper


def med(v: np.ndarray, idx: np.ndarray) -> float | None:
    w = v[idx]
    w = w[np.isfinite(w)]
    return float(np.median(w)) if len(w) else None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--full-dir", type=Path, required=True, help="runs/p0a_rosetta/full")
    ap.add_argument("--mech-dir", type=Path, required=True, help="output dir of p0a_mechanism.py")
    ap.add_argument("--run-a", default="pythia-410m")
    ap.add_argument("--run-b", default="pythia-410m-seed1")
    ap.add_argument("--d-ff", type=int, default=4096)
    args = ap.parse_args()

    z1 = np.load(args.full_dir / "match_step1000" / "matches.npz")
    n = len(z1["a_std"])
    r1000 = rosetta_mask(args.full_dir / "match_step1000" / "matches.npz", n)
    r10000 = rosetta_mask(args.full_dir / "match_step10000" / "matches.npz", n)
    live = z1["a_std"] >= 1e-6
    g1 = np.flatnonzero(r1000 & ~r10000)
    g2 = np.flatnonzero(r1000 & r10000)
    cand = np.flatnonzero(~r1000 & ~r10000 & live)
    g0 = match_controls(g1, cand, z1["a_frac_pos"], z1["a_std"], args.d_ff)
    pair_corr = np.full(n, np.nan)
    pair_corr[z1["pairs"][:, 0]] = z1["pair_corr"]
    strong_sel = pair_corr[g1] >= np.quantile(pair_corr[g1], 0.75)
    groups = {"G1": g1, "G0": g0, "strong": g1[strong_sel], "strong_G0": g0[strong_sel], "G2": g2,
              "all_live": np.flatnonzero(live)}
    out = {"n_neurons": int(n), "group_sizes": {k: int(len(v)) for k, v in groups.items()},
           "matching_balance": {
               "frac_pos_median": {k: float(np.median(z1["a_frac_pos"][groups[k]])) for k in ("G1", "G0")},
               "std_median": {k: float(np.median(z1["a_std"][groups[k]])) for k in ("G1", "G0")}},
           "missing": []}
    # per-layer matching balance: standardised mean differences (G1 - G0) and candidates per G1 neuron
    lb = []
    for layer in range(n // args.d_ff):
        i1, i0 = g1[g1 // args.d_ff == layer], g0[g1 // args.d_ff == layer]
        nc = int((cand // args.d_ff == layer).sum())
        row = {"layer": layer, "n_G1": int(len(i1)), "candidates_per_G1": nc / max(1, len(i1))}
        for name, v in (("frac_pos", z1["a_frac_pos"]), ("log_std", np.log(z1["a_std"]))):
            pool = np.concatenate([v[i1], v[cand[cand // args.d_ff == layer]]])
            row[f"smd_{name}"] = float((v[i1].mean() - v[i0].mean()) / pool.std()) if len(i1) else None
        lb.append(row)
    out["matching_balance_by_layer"] = lb

    # (i) token identity and position
    tok = {}
    for step in (1000, 10000):
        f = args.mech_dir / f"token_{args.run_a}_step{step}.npz"
        if f.exists():
            tok[step] = np.load(f)
        else:
            out["missing"].append(f.name)
    out["token"] = {f"step{s}": {q: {g: med(t[q], idx) for g, idx in groups.items()} for q in ("r2_tok", "r2_pos")}
                    for s, t in tok.items()}
    if len(tok) == 2:
        d1 = boot_diff(tok[1000]["r2_tok"][g1], tok[1000]["r2_tok"][g0])
        d2 = boot_diff(tok[10000]["r2_tok"][g1], tok[10000]["r2_tok"][g0])
        dod = boot_dod(tok[1000]["r2_tok"][g1], tok[1000]["r2_tok"][g0], tok[10000]["r2_tok"][g1], tok[10000]["r2_tok"][g0])
        s1 = boot_diff(tok[1000]["r2_tok"][g1[strong_sel]], tok[1000]["r2_tok"][g0[strong_sel]])
        out["token"]["delta_G1_G0_step1000"] = d1
        out["token"]["delta_G1_G0_step10000"] = d2
        out["token"]["shrink_1000_minus_10000"] = dod
        out["token"]["strong_delta_step1000"] = s1
        out["token"]["reading_token_driven"] = "成立" if (d1["positive"] and dod["positive"]) else "不成立"

    # (ii) linear reconstruction
    ridge = {}
    for name, run in (("a", args.run_a), ("b", args.run_b)):
        f = args.mech_dir / f"ridge_{run}_step10000.npz"
        if f.exists():
            ridge[name] = np.load(f)
        else:
            out["missing"].append(f.name)
    sets = {}
    bfrac = lambda lo, up: {"lower": [float(lo[s][live].mean()) for s in (0, 1)],
                            "upper": [float(up[s][live].mean()) for s in (0, 1)]}
    if "a" in ridge:
        sets["alpha"], *b_alpha = chosen(ridge["a"], "r2_excl")
        sets["alpha_plus"], *b_alpha_plus = chosen(ridge["a"], "r2")
        sets["rho2_alpha"] = ridge["a"]["rho2_excl"].astype(np.float64)
        sets["rho2_alpha_plus"] = ridge["a"]["rho2"].astype(np.float64)
        out["lambdas"] = ridge["a"]["lambdas"].tolist()
        out["lambda_boundary_frac"] = {"alpha": bfrac(*b_alpha), "alpha_plus": bfrac(*b_alpha_plus)}
        out["singular_lambda0_alpha"] = ridge["a"]["singular_lambda0"].tolist()
        out["psd_projected_alpha"] = psd_summary(ridge["a"])
    if "b" in ridge:
        sets["beta"], *b_beta = chosen(ridge["b"], "r2")
        sets["rho2_beta"] = ridge["b"]["rho2"].astype(np.float64)
        out.setdefault("lambda_boundary_frac", {})["beta"] = bfrac(*b_beta)
        out["singular_lambda0_beta"] = ridge["b"]["singular_lambda0"].tolist()
        out["psd_projected_beta"] = psd_summary(ridge["b"])
    out["ridge"] = {f"split{s}": {k: {g: med(v[s], idx) for g, idx in groups.items()} for k, v in sets.items()}
                    for s in (0, 1)} if sets else {}
    if "alpha" in sets and "beta" in sets:
        per_split = []
        for s in (0, 1):
            a, b, rho = sets["alpha"][s], sets["beta"][s], sets["rho2_alpha"][s]
            ab = boot_diff(a[g1], b[g1])                                 # within G1, paired by neuron
            gap = a - rho
            ro = boot_diff(gap[g1], gap[g0])                             # G1 vs matched G0
            ag = boot_diff(a[g1], a[g0])
            ab_strong = boot_diff(a[g1[strong_sel]], b[g1[strong_sel]])
            ab_g0 = boot_diff(a[g0], b[g0])                              # descriptive: own model vs other seed on G0
            d_g1 = (a - b)[g1]
            ab_paired = float(np.nanmedian(d_g1))                        # descriptive: median of per-neuron differences
            if ab["positive"] and ro["positive"]:
                reading = "保留在本模型中、以分布式读出"
            elif ag["negative"] and not ab["positive"]:
                reading = "本模型中线性不可重构"
            else:
                reading = "未定"
            per_split.append({"alpha_minus_beta_G1": ab, "readout_gap_G1_minus_G0": ro,
                              "alpha_G1_minus_G0": ag, "strong_alpha_minus_beta": ab_strong,
                              "G0_alpha_minus_beta": ab_g0, "G1_median_of_alpha_minus_beta": ab_paired,
                              "reading": reading})
        out["ridge"]["tests"] = per_split
        r = [p["reading"] for p in per_split]
        out["ridge"]["reading"] = r[0] if r[0] == r[1] else "未定"

    (args.mech_dir / "mechanism.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    (args.mech_dir / "mechanism.md").write_text(render(out))
    print(render(out))


def fmt(v) -> str:
    return "—" if v is None else f"{v:.3f}"


def fmt_test(t: dict) -> str:
    return f"{t['delta']:+.3f} [{t['lo']:+.3f}, {t['hi']:+.3f}] (n={t['n']})"


def psd_summary(z) -> dict | None:
    """Rows of psd_projected (layer, split, fit, lambda, min_eig) from p0a_mechanism.py; None for older files."""
    if "psd_projected" not in z.files:
        return None
    p = z["psd_projected"]
    return {"n_fits": int(len(p)), "layers": sorted({int(x) for x in p[:, 0]}),
            "lambdas": sorted({float(x) for x in p[:, 3]}),
            "min_eig_range": [float(p[:, 4].min()), float(p[:, 4].max())] if len(p) else None}


def render(o: dict) -> str:
    """Markdown report; every number comes from the dict o."""
    L = ["# Phase 0a 第 1c 项：2B 成员消失的机制", "", "由 scripts/analyze_p0a_mechanism.py 从 mechanism.json 生成。", ""]
    L.append("组大小：" + "，".join(f"{k} {v:,}" for k, v in o["group_sizes"].items()))
    mb = o["matching_balance"]
    L.append(f"匹配平衡（中位数）：正值比例 G1 {mb['frac_pos_median']['G1']:.3f} / G0 {mb['frac_pos_median']['G0']:.3f}；"
             f"标准差 G1 {mb['std_median']['G1']:.4f} / G0 {mb['std_median']['G0']:.4f}")
    if o["missing"]:
        L.append("缺少输入：" + "，".join(o["missing"]))
    L += ["", "## (i) 词元身份与位置（交叉拟合 R²，中位数）", ""]
    groups = list(o["group_sizes"])
    L.append("| 量 | " + " | ".join(groups) + " |")
    L.append("|---|" + "---|" * len(groups))
    for s, d in o["token"].items():
        if not s.startswith("step"):
            continue
        for q, row in d.items():
            L.append(f"| {q} {s} | " + " | ".join(fmt(row[g]) for g in groups) + " |")
    for key in ("delta_G1_G0_step1000", "delta_G1_G0_step10000", "shrink_1000_minus_10000", "strong_delta_step1000"):
        if key in o["token"]:
            L.append(f"- {key}：{fmt_test(o['token'][key])}")
    if "reading_token_driven" in o["token"]:
        L.append(f"- 判读\"早期由词元身份驱动\"：{o['token']['reading_token_driven']}")
    if o.get("ridge"):
        L += ["", "## (ii) 同层线性重构（评价折 R²，中位数）", ""]
        L.append("| 分组 | 量 | " + " | ".join(groups) + " |")
        L.append("|---|---|" + "---|" * len(groups))
        for s in ("split0", "split1"):
            for q, row in o["ridge"].get(s, {}).items():
                L.append(f"| {s} | {q} | " + " | ".join(fmt(row[g]) for g in groups) + " |")
        if "lambda_boundary_frac" in o:
            L.append("")
            L.append("λ 落在边界的比例（活神经元；下界 0 / 上界 10；两组评价折）：" + "；".join(
                f"{k} 下界 {v['lower'][0]:.3f} / {v['lower'][1]:.3f}，上界 {v['upper'][0]:.3f} / {v['upper'][1]:.3f}"
                for k, v in o["lambda_boundary_frac"].items()))
            for k in ("alpha", "beta"):
                ps, sg = o.get(f"psd_projected_{k}"), o.get(f"singular_lambda0_{k}", [])
                if ps is None:
                    continue
                txt = (f"{ps['n_fits']} 次拟合（层 {ps['layers']}，λ {ps['lambdas']}，R 的最小特征值 "
                       f"{ps['min_eig_range'][0]:.2e} 至 {ps['min_eig_range'][1]:.2e}）") if ps["n_fits"] else "0 次"
                L.append(f"- 数值（{k}）：λ=0 奇异改用伪逆的（层, 组）{len(sg)} 个；R + λI 不正定、先投影到半正定锥的 {txt}")
        for s, t in enumerate(o["ridge"].get("tests", [])):
            L.append(f"- 第 {s} 组：R²_α − R²_β（G1）{fmt_test(t['alpha_minus_beta_G1'])}；"
                     f"[R²_α − ρ²](G1 − G0) {fmt_test(t['readout_gap_G1_minus_G0'])}；"
                     f"R²_α(G1 − G0) {fmt_test(t['alpha_G1_minus_G0'])}；"
                     f"强相关子集 R²_α − R²_β {fmt_test(t['strong_alpha_minus_beta'])}；"
                     f"G0 上 R²_α − R²_β {fmt_test(t['G0_alpha_minus_beta'])}；"
                     f"G1 逐神经元差的中位数 {t['G1_median_of_alpha_minus_beta']:+.3f}；判读：{t['reading']}")
        if "reading" in o["ridge"]:
            L.append(f"- 两组合并的判读：{o['ridge']['reading']}")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
