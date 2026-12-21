#!/usr/bin/env python
"""Phase 0b 2i (docs/PLAN.md): is the direction of copy-pair differentiation decided by the shared trunk or by the
shared data stream?

Three split branches of one seed, all made from the trunk at step 4578 by split / perp / eps 0.05:
  A = center       noise seed 1000 + s, the trunk's data stream (step t reads batch t)
  R = center_rep   noise seed 2000 + s, the same data stream as A
  D = center_data  noise seed 1000 + s (as A), --data-offset 10681: step t reads batch t + 10681, i.e. batches
                   15259-25939, disjoint from every batch read by the trunk and the other branches
D differs from A only in the data stream; D and R share only the trunk. Pairs (A,R), (R,D), (A,D). The main pair is
(R,D). This script imports scripts/p0b_direction.py (2g) and leaves it unchanged; 2g's constants (steps, permutation
settings, first target, tolerances) are read from it at call time.

Subcommands
  acts     (GPU, one seed per run) 2g's acts with four models (trunk, A, R, D) on the same 2e documents, fp32 without
           TF32 or autocast, input positions 127-510. For each pair (X, Y) and layer, the two-pass streaming moments of
           p0b_direction.DirectionMoments with X in the role of 2g's A and Y in that of 2g's R. The trunk, A and R are
           re-scored against the 2e NLL as in 2g; D has no 2e NLL, so its check is skipped (Carbon, R2i).
           Output: <out>/step{t:06d}.npz (keys <pair>__<2g key>, and count), <out>/result.json.
  analyze  (CPU) the registered checks, in order, stopping at the first that fails (then no direction result is
           computed or written, only the checks), then the statistics and the registered statement.
           Output: <out>/result.json, <out>/pairs.npz.

Checks (2i; (i) is covered by tests/test_train_resume.py)
  (ii)  D's grown_step004578.pt and A's: every model tensor bitwise equal (dtype, shape, values); the optimizer states
        are compared the same way and reported (not part of the check).
  (iii) data_offset == 10681 in the saved args and in extra.identity of every D checkpoint used; the trunk, A and R
        checkpoints used have no data_offset or 0 (written before the option existed: offset 0) and step <= 15259, so
        the largest batch read by an existing run is 15259 - 1 = 15258; D's smallest batch 4578 + 10681 = 15259 must
        exceed it.
  (iv)  2g recomputed on 2g's own sample (parents effective in A and R) with 2g's functions, the (A,R) activation
        moments taken from this acts run: every value of 2g's result.json for the grown checks, the grown imprint
        and each step (counts, null summaries, atrophy, perp fractions, imprints, raw correlations; not the
        acts_check diagnostics) must be reproduced: integer fields and p exactly, weight-based numbers within
        WEIGHT_TOL, activation-based numbers within ACT_TOL; the checkpoint and divergence-file sha256 and the
        2e documents must be 2g's.
  (v)   on the main sample at step 15259, the observed medians of S_w and S_a of (A,R) are > 0 in both seeds.

Statistics, per seed and step
  Samples (2c effective pairs from the FineWeb-Edu divergence files): main = effective in A, R and D (pairs (A,R),
  (R,D), (A,D)); RD_only = effective in R and D (pair (R,D), sensitivity); loose = both copies active on >= 1% of
  the probe in A, R and D, no secondary-contribution filter (three pairs, sensitivity).
  Per pair and sample: 2g's statistics (|cos| of the perp and raw copy differences, S_w, Corr(r), |Corr(r)|, S_a,
  and the versions regressed on s), and
    cos_v, cos_v_perp: signed cosines (for (A,D), which share the noise: positive means the noise decides which copy
      goes which way);
    double-orthogonal sensitivity: dv_pp, dw_pp = the differences without both the trunk parent's direction and this
      step's copy mean of the same branch ((v1 + v2)/2; [(w1 + w2)/2, (b1 + b2)/2]); |cos|, S_w_pp, and on the
      activation side S_a_s_pp = Corr(r, regressed on s) cos(dv_pp);
    common-drift reference: m_v = (v1 + v2)/2 - v/2, m_w = [(w1 + w2)/2 - w, (b1 + b2)/2 - b] (v, w, b: trunk
      parent) without the trunk parent's direction; |cos(m_X, m_Y)|.
  Null: within each layer and sample, parent j of X paired with parent pi(j) of Y, pi a derangement; 1,000
  permutations from a fresh default_rng(0) for each seed, step and sample, layers in order (as 2g); the same
  permutations for the pairs and statistics of a sample. Statistic: median over the pooled layers; one-sided
  p = n_ge / n_perm.
  rho (main and loose samples): (x(P) - x0(P)) / (x(A,R) - x0(A,R)) for P = (R,D) (registered) and (A,D)
  (description); x the observed median, x0 the median of the permutation medians; x in |cos(dv_perp)|,
  |cos(dw_perp)|, |Corr(r)| (rho_x), |cos(m_v)|, |cos(m_w)| (rho_m,v, rho_m,w), and S_w, S_a (description). None
  when the denominator is not positive.
  S(A,D) - S(R,D) for S_w and S_a; overlap enrichment of the atrophied (not effective) parents of the two branches
  of each pair (2c definition, analyze_p0b.confound); D's noise imprint cos(dv_D(t), eps_A), cos(dv_D(t), eps_R)
  (eps = (v1 - v2)/2 right after growth; D's own noise is A's by (ii)); eval_loss of A, R and D from log.jsonl.
Statement (step 15259; registered): (R,D), both seeds, S_w and S_a: p < 0.01 and observed median > 0.
  All four: "consistent", plus by the six rho_x (2 seeds x 3): all >= 0.8 "trunk", all <= 0.3 "data", otherwise
  "both"; rho_m,v and rho_m,w alongside; the note when |rho_x - rho_m| < 0.1 for all six (|cos(dv_perp)| against
  rho_m,v; |cos(dw_perp)| and |Corr(r)| against rho_m,w). None of the four: "not_consistent". Otherwise "未定".
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import analyze_p0b  # noqa: E402
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
from p0b_divergence import hidden_activations  # noqa: E402

ROOT = gs.ROOT
GAINS = pd.GAINS
REF_2G = ROOT / "runs/p0b_direction_20261220/an/result.json"
D_BRANCH = "center_data"
DATA_OFFSET = 10681
NAMES = ("A", "R", "D")
PAIRS = ("AR", "RD", "AD")
SAMPLES = {"main": PAIRS, "RD_only": ("RD",), "loose": PAIRS}
FREQ_MIN = 0.01               # the activation-frequency part of analyze_p0b.effective
WEIGHT_TOL = 1e-12            # check (iv): weight-based numbers (BLAS rounding on another CPU)
ACT_TOL = 1e-5                # check (iv): activation-based numbers (GPU forward of another run)
RHO_HI, RHO_LO, RHO_M_TOL = 0.8, 0.3, 0.1
ACTS_KIND, ANALYZE_KIND = "acts_datastream", "analyze_datastream"
SOURCES = pd.SOURCES + ("scripts/p0b_direction.py",)

STATEMENT = {"consistent": "分化方向在换数据流与噪声后仍有超出随机配对的一致性",
             "not_consistent": "换数据流后未见超出随机配对的方向一致性",
             "undetermined": "未定"}
ADDENDUM = {"trunk": "在本设置内主要由分裂时的共同主干决定",
            "data": "换数据流后只剩微弱一致性，2g 的重现主要依赖共同数据流",
            "both": "主干与数据流都有贡献"}
NOTE = "下降幅度与整体轨迹分离相当，不属分化特有"
DECISION_PAIR = "RD"
RHO_STATS = {"abs_cos_v_perp": "v", "abs_cos_w_perp": "w", "abs_corr_p": "w"}    # x -> side of its rho_m
M_STATS = {"v": "abs_cos_m_v_perp", "w": "abs_cos_m_w_perp"}
S_STATS = ("S_w", "S_a")

WEIGHT_KINDS = pd.WEIGHT_KINDS + ("v_pp", "w_pp", "m_v_perp", "m_w_perp")
STATS = dict(pd.STATS) | {
    "cos_v": lambda b: b["cos_v"],
    "cos_v_perp": lambda b: b["cos_v_perp"],
    "abs_cos_v_pp": lambda b: np.abs(b["cos_v_pp"]),
    "abs_cos_w_pp": lambda b: np.abs(b["cos_w_pp"]),
    "S_w_pp": lambda b: b["cos_w_pp"] * b["cos_v_pp"],
    "S_a_s_pp": lambda b: b["corr_s"] * b["cos_v_pp"],
    "abs_cos_m_v_perp": lambda b: np.abs(b["cos_m_v_perp"]),
    "abs_cos_m_w_perp": lambda b: np.abs(b["cos_m_w_perp"]),
}
ACT_STATS = pd.ACT_STATS + ("S_a_s_pp",)


# ----------------------------------------------------------------------------- provenance and paths
def provenance() -> dict:
    head, modified = pd.git_state()
    return dict(script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
                git_head=head, git_modified=modified,
                source_sha256={s: gs.sha256(REPO / s) for s in SOURCES},
                started_utc=pd._now(), slurm_job_id=os.getenv("SLURM_JOB_ID"), python=sys.version,
                numpy=np.__version__, torch=torch.__version__,
                blas_threads={k: os.getenv(k) for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS")})


def branches(d_branch: str = D_BRANCH) -> dict:
    """Role -> branch directory. A dry run passes d_branch="center" (A's checkpoints in the role of D)."""
    return {"A": "center", "R": "center_rep", "D": d_branch}


def checkpoint_paths(root: Path, seed: int, br: dict) -> dict:
    """(role, step) -> path; ("B", grown) is the trunk."""
    g = pd.grown_step()
    keys = [("B", g)] + [(name, s) for name in NAMES for s in (g, *pd.STEPS)]
    return {k: gs.checkpoint_path(root, seed, "B" if k[0] == "B" else br[k[0]], k[1]) for k in keys}


# ----------------------------------------------------------------------------- weights
def project_out2(x: np.ndarray, u1: np.ndarray, u2: np.ndarray, rel: float = 1e-8) -> np.ndarray:
    """Rows of x minus their component in the span of the matching rows of u1 and u2 (Gram-Schmidt per row). A zero
    row of u1 removes nothing; u2 counts only where its part orthogonal to u1 exceeds rel |u2|."""
    def unit(u):
        norm = np.linalg.norm(u, axis=1, keepdims=True)
        return np.divide(u, norm, out=np.zeros_like(u), where=norm > 0)
    e1 = unit(u1)
    u2p = u2 - np.einsum("ij,ij->i", u2, e1)[:, None] * e1
    keep = np.linalg.norm(u2p, axis=1) > rel * np.linalg.norm(u2, axis=1)
    e2 = np.where(keep[:, None], unit(u2p), 0.0)
    x1 = x - np.einsum("ij,ij->i", x, e1)[:, None] * e1
    return x1 - np.einsum("ij,ij->i", x1, e2)[:, None] * e2


def branch_vectors(trunk, layer) -> dict:
    """2g's raw and perp copy differences of one split layer (p0b_direction.direction_vectors), and
    v_pp, w_pp: the differences without the trunk parent's direction and this branch's copy mean;
    m_v_perp, m_w_perp: the common drift (v1 + v2)/2 - v/2 and [(w1 + w2)/2 - w, (b1 + b2)/2 - b] without the trunk
    parent's direction (v, w, b of the trunk parent)."""
    w0, b0, v0 = trunk
    w, b, v = layer
    n = len(w0)
    out = pd.direction_vectors(trunk, layer)
    u0 = np.c_[w0, b0]
    mean_v = (v[:n] + v[n:]) / 2
    mean_w = np.c_[(w[:n] + w[n:]) / 2, (b[:n] + b[n:]) / 2]
    out["v_pp"] = project_out2(out["v"], v0, mean_v)
    out["w_pp"] = project_out2(out["w"], u0, mean_w)
    out["m_v_perp"] = pd.project_out(mean_v - v0 / 2, v0)
    out["m_w_perp"] = pd.project_out(mean_w - u0, u0)
    return out


def unit_vectors(trunk: list, layers: list) -> list:
    """Per layer {kind: unit rows} of one branch."""
    return [{k: pd.unit_rows(x) for k, x in branch_vectors(t, l).items()} for t, l in zip(trunk, layers)]


# ----------------------------------------------------------------------------- statistics
def pair_statistics(ux: list, uy: list, corr: list, mask: np.ndarray, rng, n_perm: int, names=None) -> tuple:
    """Statistics of the pair (X, Y) on one sample: the arithmetic and the use of rng of
    p0b_direction.step_statistics (per layer in order, a derangement set over the sample's parents when there are
    at least two), for the statistics of STATS. ux, uy: per layer {kind: unit rows}; corr: per layer
    {"corr_p", "corr_s"} (n, n) (row: parent of X, column: parent of Y); mask: (n_layers, n)."""
    names = list(STATS) if names is None else list(names)
    n_layers = len(ux)
    bases_all, obs, null, perms = {}, [], [], []
    for layer in range(n_layers):
        a, r = ux[layer], uy[layer]
        idx = np.flatnonzero(mask[layer])
        perm = pd.derangements(rng, len(idx), n_perm) if len(idx) >= 2 else None
        perms.append(perm)
        cols = np.arange(len(idx))[None, :]
        row, nul = {}, {}
        for k in a:
            row["cos_" + k] = np.einsum("ij,ij->i", a[k], r[k])
            if perm is not None:
                nul["cos_" + k] = (a[k][idx] @ r[k][idx].T)[cols, perm]
        for k, m in corr[layer].items():
            row[k] = np.diag(m).copy()
            if perm is not None:
                nul[k] = m[np.ix_(idx, idx)][cols, perm]
        for k, v in row.items():
            bases_all.setdefault(k, []).append(v)
        obs.append({k: v[idx] for k, v in row.items()} if perm is not None else None)
        null.append(nul if perm is not None else None)
    bases_all = {k: np.stack(v) for k, v in bases_all.items()}
    used = [layer for layer in range(n_layers) if perms[layer] is not None]
    summary = dict(counts=mask.sum(axis=1).tolist(), layers_in_null=used, null={})
    arrays = {}
    for name in names:
        f = STATS[name]
        values = f(bases_all)
        arrays[name] = values
        if used:
            pooled, med = pd.null_summary(np.concatenate([f(obs[l]) for l in used]),
                                          np.concatenate([f(null[l]) for l in used], axis=1))
            pooled["layers"] = [pd.null_summary(f(obs[l]), f(null[l]))[0] if l in used else None
                                for l in range(n_layers)]
            arrays[name + "_null"] = med
        else:
            pooled = None
        summary["null"][name] = pooled
    return summary, arrays


def observed_medians(ux: list, uy: list, corr: list, mask: np.ndarray, names=S_STATS) -> dict:
    """The pooled observed medians of pair_statistics without its permutation null: the same arithmetic over the
    layers with at least two parents in the sample; None for a statistic when there is no such layer."""
    obs = []
    for layer in range(len(ux)):
        a, r = ux[layer], uy[layer]
        idx = np.flatnonzero(mask[layer])
        if len(idx) < 2:
            continue
        row = {"cos_" + k: np.einsum("ij,ij->i", a[k], r[k]) for k in a}
        row |= {k: np.diag(m).copy() for k, m in corr[layer].items()}
        obs.append({k: v[idx] for k, v in row.items()})
    if not obs:
        return {x: None for x in names}
    return {x: pd._num(pd._median(np.concatenate([STATS[x](o) for o in obs]))) for x in names}


def excess(r) -> float | None:
    """Observed median minus the median of the permutation medians."""
    if r is None or r["observed"] is None or r["null_median"] is None:
        return None
    return r["observed"] - r["null_median"]


def rho(num, den) -> float | None:
    """(x(num) - x0(num)) / (x(den) - x0(den)); None when undefined or when the denominator is not positive."""
    a, b = excess(num), excess(den)
    if a is None or b is None or not b > 0:
        return None
    return a / b


def rho_table(nulls: dict) -> dict:
    """nulls: pair -> {statistic: null summary}; rho of (R,D) and (A,D) against (A,R)."""
    names = (*RHO_STATS, *M_STATS.values(), *S_STATS)
    return {p: {x: rho(nulls[p].get(x), nulls["AR"].get(x)) for x in names} for p in ("RD", "AD") if p in nulls}


def contrast(nulls: dict) -> dict:
    """S(A,D) - S(R,D) of the observed medians."""
    out = {}
    for x in S_STATS:
        a, b = nulls["AD"].get(x), nulls["RD"].get(x)
        ok = a is not None and b is not None and a["observed"] is not None and b["observed"] is not None
        out[x] = a["observed"] - b["observed"] if ok else None
    return out


def atrophy_enrichment(ex: np.ndarray, ey: np.ndarray) -> dict:
    """2c's overlap enrichment of the atrophied (not effective) parents of two branches (analyze_p0b.confound): per
    layer |A_x & A_y| / (|A_x||A_y| / n) over all n parents of the layer, layers with both sets non-empty; median."""
    per = []
    for layer in range(ex.shape[0]):
        ax, ay = ~ex[layer], ~ey[layer]
        per.append(float((ax & ay).sum() / (ax.sum() * ay.sum() / ax.size)) if ax.sum() * ay.sum() > 0 else None)
    vals = [v for v in per if v is not None]
    return dict(median=float(np.median(vals)) if vals else None, layers=per,
                n_atrophied=[int((~ex).sum()), int((~ey).sum())])


def branch_masks(root: Path, seed: int, step: int, layers: dict, br: dict) -> tuple:
    """Per role: effective (analyze_p0b.effective) and active (both copies active on >= FREQ_MIN of the probe tokens)
    parents from the FineWeb-Edu divergence files; the files' |v| must match the checkpoints (as in 2g)."""
    div = root / "runs/p0b" / f"seed{seed}" / "divergence"
    eff, act, files = {}, {}, {}
    for name in NAMES:
        f = div / f"{br[name]}__step{step:06d}__{pd.PROBE}.npz"
        if not f.is_file():
            raise FileNotFoundError(f"{f}: no divergence file")
        with np.load(f) as fh:
            z = {k: fh[k] for k in fh.files}
        files[str(f)] = gs.sha256(f)
        norms = np.stack([np.linalg.norm(v, axis=1) for _, _, v in layers[name]])
        n = norms.shape[1] // 2
        for key, want in (("vnorm_a", norms[:, :n]), ("vnorm_b", norms[:, n:])):
            if z[key].shape != want.shape or not np.allclose(z[key], want, rtol=pd.VNORM_RTOL, atol=0):
                raise ValueError(f"{f}: {key} does not match the checkpoint")
        eff[name] = analyze_p0b.effective(z)
        act[name] = (z["freq_a"] >= FREQ_MIN) & (z["freq_b"] >= FREQ_MIN)
    return eff, act, files


def sample_masks(eff: dict, act: dict) -> dict:
    return {"main": eff["A"] & eff["R"] & eff["D"], "RD_only": eff["R"] & eff["D"],
            "loose": act["A"] & act["R"] & act["D"]}


def sample_counts(eff: dict, act: dict) -> dict:
    """Per layer: effective parents of each branch and pair, the main sample, the parents of each pair's own sample
    left out of the main sample, and the loose sample."""
    c = lambda m: m.sum(axis=1).tolist()
    main = eff["A"] & eff["R"] & eff["D"]
    out = {f"eff_{k}": c(eff[k]) for k in NAMES}
    out |= {f"eff_{p}": c(eff[p[0]] & eff[p[1]]) for p in PAIRS}
    out["main"] = c(main)
    out |= {f"excluded_{p}": c(eff[p[0]] & eff[p[1]] & ~main) for p in PAIRS}
    out["loose"] = c(act["A"] & act["R"] & act["D"])
    return out


# ----------------------------------------------------------------------------- activations
def layer_series(acts: dict, layer: int, n: int, pos: slice) -> dict:
    """(B, T, width) post-GELU activations of the trunk and A, R, D -> float64 series (2g's arithmetic)."""
    out = {"p": acts["trunk"][layer][:, pos].reshape(-1, n).double()}
    for name in NAMES:
        a = acts[name][layer][:, pos].reshape(-1, 2 * n).double()
        out["d" + name], out["s" + name] = a[:, :n] - a[:, n:], a[:, :n] + a[:, n:]
    return out


def pair_series(x: dict, pair: str) -> dict:
    """The series of pair (X, Y) under 2g's names (X in the role of 2g's A, Y in that of 2g's R)."""
    a, r = pair
    return {"p": x["p"], "dA": x["d" + a], "sA": x["s" + a], "dR": x["d" + r], "sR": x["s" + r]}


@torch.no_grad()
def stream(models: dict, tokens: np.ndarray, moments: dict, phase: int, batch: int) -> None:
    """One pass over the documents; models: trunk, A, R, D (eval, same device); moments: pair -> per layer."""
    device = models["trunk"].embed.weight.device
    n = moments[PAIRS[0]][0].n
    pos = slice(pd.FIRST_TARGET - 1, tokens.shape[1] - 1)
    for start in range(0, len(tokens), batch):
        ids = torch.as_tensor(tokens[start:start + batch, :-1], dtype=torch.long, device=device)
        acts = {k: hidden_activations(m, ids, use_amp=False) for k, m in models.items()}
        for layer in range(len(acts["trunk"])):
            x = layer_series(acts, layer, n, pos)
            for pair, moms in moments.items():
                (moms[layer].update1 if phase == 1 else moms[layer].update2)(pair_series(x, pair))
            del x
        del acts


def run_acts(root: Path, gains: Path, out: Path, seed: int, device, batch: int = 32, d_branch: str = D_BRANCH) -> dict:
    start = time.monotonic()
    folder = gains / f"seed{seed}"
    meta2e, docs = gst.load_seed(folder, seed)          # validates the 2e metadata, hashes and documents
    tokens = docs["tokens"]
    if tokens.shape != (gs.N_DOCS, gs.PREFIX_LEN) or not 1 <= pd.FIRST_TARGET < gs.PREFIX_LEN:
        raise ValueError(f"unexpected document layout {tokens.shape}")
    br = branches(d_branch)
    paths = checkpoint_paths(root, seed, br)
    missing = [str(p) for k, p in paths.items() if (k[0] == "B" or k[1] in pd.STEPS) and not p.is_file()]
    if missing:
        raise FileNotFoundError(f"missing checkpoints: {missing}")
    signature = pd.data_signature(root, seed)
    tf32 = bool(torch.backends.cuda.matmul.allow_tf32 or torch.backends.cudnn.allow_tf32)
    if device.type == "cuda" and tf32:
        raise RuntimeError("TF32 must be disabled for the fp32 forward of 2e")
    out.mkdir(parents=True, exist_ok=False)
    g = pd.grown_step()
    res = dict(kind=ACTS_KIND, version=1, seed=seed, steps=list(pd.STEPS), grown_step=g, branches=br,
               d_branch=d_branch, dry_run=d_branch != D_BRANCH, pairs=list(PAIRS),
               gains=str(folder.resolve()), docs_sha256=meta2e["outputs"]["docs.npz"],
               n_docs=int(len(tokens)), prefix_len=int(tokens.shape[1]),
               positions=[pd.FIRST_TARGET - 1, int(tokens.shape[1]) - 2],
               n_positions=int(len(tokens) * (tokens.shape[1] - pd.FIRST_TARGET)), batch=batch,
               dtype="float64 sums of float32 activations", tf32=tf32 if device.type == "cuda" else None,
               autocast=False,
               device=torch.cuda.get_device_name(device) if device.type == "cuda" else "cpu",
               forward_tol=pd.FORWARD_TOL, checkpoints={}, forward_check={}, forward_check_skipped=[], outputs={},
               seconds={}, **provenance())
    _, losses, _ = gst.load_step(folder, meta2e, g)
    ck, sha = pd.load_checkpoint(root, seed, "B", g, signature)
    res["checkpoints"][str(paths["B", g])] = sha
    trunk = pd.load_model(ck, device)
    del ck
    n = trunk.cfg.d_ff
    res["forward_check"]["trunk"] = pd.forward_check(trunk, tokens, losses["B"])
    for step in pd.STEPS:
        t0 = time.monotonic()
        _, losses, _ = gst.load_step(folder, meta2e, step)
        models = {"trunk": trunk}
        for name in NAMES:
            ck, sha = pd.load_checkpoint(root, seed, br[name], step, signature)
            res["checkpoints"][str(paths[name, step])] = sha
            models[name] = pd.load_model(ck, device)
            del ck
            if name == "D":         # no 2e NLL for D (Carbon, R2i): losses[D] would be a KeyError
                res["forward_check_skipped"].append(f"D_{step}")
            else:
                res["forward_check"][f"{br[name]}_{step}"] = pd.forward_check(models[name], tokens, losses[br[name]])
        print(f"seed {seed} step {step}: pass 1, elapsed {time.monotonic() - start:.1f}s", flush=True)
        moments = {pair: [pd.DirectionMoments(n, device) for _ in trunk.blocks] for pair in PAIRS}
        stream(models, tokens, moments, 1, batch)
        for ms in moments.values():
            for m in ms:
                m.fit()
        print(f"seed {seed} step {step}: pass 2, elapsed {time.monotonic() - start:.1f}s", flush=True)
        stream(models, tokens, moments, 2, batch)
        arrays, counts = {}, set()
        for pair, ms in moments.items():
            per_layer = [m.arrays() for m in ms]
            arrays |= {f"{pair}__{k}": np.stack([a[k] for a in per_layer]) for k in per_layer[0]}
            counts |= {m.count for m in ms}
        if len(counts) != 1:
            raise RuntimeError(f"pairs saw different numbers of positions: {counts}")
        arrays["count"] = np.array(counts.pop())
        name = f"step{step:06d}.npz"
        res["outputs"][name] = pd.write_npz(out / name, arrays)
        res["seconds"][str(step)] = round(time.monotonic() - t0, 1)
        del models, moments, per_layer, arrays
        if device.type == "cuda":
            torch.cuda.empty_cache()
    if device.type == "cuda":
        res["max_memory_allocated_gb"] = torch.cuda.max_memory_allocated(device) / 1e9
    res["elapsed_seconds"] = round(time.monotonic() - start, 1)
    res["ended_utc"] = pd._now()
    pd.write_json(out / "result.json", res)
    print(f"seed {seed}: complete in {res['elapsed_seconds']}s", flush=True)
    return res


def read_acts(dirs: list, d_branch: str) -> dict:
    """seed -> (folder, result) of acts runs of this script; every output's sha256 is checked."""
    got = {}
    for d in dirs:
        d = Path(d)
        res = json.loads((d / "result.json").read_text())
        if (res.get("kind") != ACTS_KIND or res.get("steps") != list(pd.STEPS) or res.get("grown_step") != pd.grown_step()
                or res.get("pairs") != list(PAIRS)):
            raise ValueError(f"{d}: not an acts result of this script for steps {pd.STEPS}")
        if res["d_branch"] != d_branch:
            raise ValueError(f"{d}: D is {res['d_branch']!r}, expected {d_branch!r}")
        if res["positions"] != [pd.FIRST_TARGET - 1, res["prefix_len"] - 2]:
            raise ValueError(f"{d}: positions {res['positions']}")
        if res["seed"] in got:
            raise ValueError(f"seed {res['seed']} given twice")
        for name, sha in res["outputs"].items():
            if gs.sha256(d / name) != sha:
                raise ValueError(f"{d / name}: sha256 mismatch")
        got[res["seed"]] = (d, res)
    if len({r["docs_sha256"] for _, r in got.values()}) > 1:
        raise ValueError("acts runs used different documents")
    return got


def acts_step(folder: Path, step: int, n_layers: int, n: int, pairs=PAIRS) -> tuple:
    """Per pair: the correlation matrices (p0b_direction.acts_checks), the two-pass diagnostics and the unregressed
    Corr(d_X, d_Y) of the same parent, from one step file; the passes must agree within 2g's DIAG_TOL."""
    with np.load(folder / f"step{step:06d}.npz") as fh:
        z = {k: fh[k] for k in fh.files if k == "count" or k.split("__")[0] in pairs}
    corr, checks, raw = {}, {}, {}
    for pair in pairs:
        zp = {k[len(pair) + 2:]: v for k, v in z.items() if k.startswith(pair + "__")} | {"count": z["count"]}
        if zp["cross_p"].shape != (n_layers, n, n):
            raise ValueError(f"step {step} {pair}: acts arrays of shape {zp['cross_p'].shape}")
        fits, corr[pair], checks[pair] = pd.acts_checks(zp, n_layers)
        if checks[pair]["diag_max_abs"] > pd.DIAG_TOL or checks[pair]["residual_mean_rel_max"] > pd.DIAG_TOL:
            raise ValueError(f"step {step} {pair}: activation passes disagree {checks[pair]}")
        raw[pair] = np.stack([f["pass1_corr_raw"] for f in fits])
    return corr, checks, raw


# ----------------------------------------------------------------------------- checks
def tree_diff(a, b, path: str = "") -> list:
    """Paths where two nested dicts / lists of tensors and plain values differ (tensors: dtype, shape, bits)."""
    if isinstance(a, torch.Tensor) or isinstance(b, torch.Tensor):
        same = (isinstance(a, torch.Tensor) and isinstance(b, torch.Tensor) and a.dtype == b.dtype
                and a.shape == b.shape and torch.equal(a, b))
        return [] if same else [path]
    if isinstance(a, dict) and isinstance(b, dict):
        out = [f"{path}/{k}" for k in sorted(set(a) ^ set(b), key=str)]
        for k in sorted(set(a) & set(b), key=str):
            out += tree_diff(a[k], b[k], f"{path}/{k}")
        return out
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if len(a) != len(b):
            return [path]
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in tree_diff(x, y, f"{path}/{i}")]
    return [] if type(a) is type(b) and a == b else [path]


def check_grown_identical(ck_a: dict, ck_d: dict) -> dict:
    """(ii): every model tensor of D's grown checkpoint bitwise equal to A's; optimizer states compared and reported."""
    model = tree_diff(ck_a["model"], ck_d["model"], "model")
    has_opt = "opt" in ck_a and "opt" in ck_d
    opt = tree_diff(ck_a["opt"], ck_d["opt"], "opt") if has_opt else None
    return dict(passed=not model, n_model_tensors=len(ck_a["model"]), model_differs=model[:50],
                n_model_differs=len(model), model_cfg_equal=ck_a["model_cfg"] == ck_d["model_cfg"],
                step_equal=ck_a["step"] == ck_d["step"], opt_compared=has_opt,
                opt_identical=None if opt is None else not opt,
                n_opt_differs=None if opt is None else len(opt), opt_differs=None if opt is None else opt[:50])


def check_data_offset(d_cks: dict, other_cks: dict) -> dict:
    """(iii): d_cks / other_cks: path -> checkpoint of D / of the trunk, A and R."""
    d = {}
    for path, ck in d_cks.items():
        a, i = ck["args"].get("data_offset"), (ck["extra"].get("identity") or {}).get("data_offset")
        d[path] = dict(args=a, identity=i, step=int(ck["step"]), ok=a == str(DATA_OFFSET) and i == DATA_OFFSET)
    other = {}
    for path, ck in other_cks.items():
        a, i = ck["args"].get("data_offset"), (ck["extra"].get("identity") or {}).get("data_offset")
        step = int(ck["step"])
        other[path] = dict(args=a, identity=i, step=step, total_steps=ck["args"].get("total_steps"),
                           ok=a in (None, "0") and i in (None, 0) and step <= pd.FINAL)
    d_min = pd.grown_step() + DATA_OFFSET           # D's step t reads batch t + offset, from t = grown step
    existing_max = pd.FINAL - 1                     # offset 0, steps 0 .. FINAL - 1
    passed = all(x["ok"] for x in d.values()) and all(x["ok"] for x in other.values()) and d_min > existing_max
    return dict(passed=passed, data_offset=DATA_OFFSET, d_min_batch=d_min, d_max_batch=pd.FINAL - 1 + DATA_OFFSET,
                existing_max_batch=existing_max, d_checkpoints=d, existing_checkpoints=other)


EXACT_KEYS = {"n", "n_finite", "n_undefined", "n_ge", "n_perm", "p", "layers_in_null", "common", "atrophy_one",
              "atrophy_both"}       # counts and integer fields (the lists under counts are keyed common, atrophy_*)


def json_diff(got, want, act: bool = False, key=None, path: str = "", out: dict | None = None) -> dict:
    """Differences of two JSON values: integer fields and p exactly, other numbers within ACT_TOL below an
    activation-based statistic or raw_corr_d, else WEIGHT_TOL. Returns mismatching paths and the largest absolute
    differences of the weight- and activation-based numbers."""
    out = dict(mismatch=[], max_weight=0.0, max_act=0.0) if out is None else out
    if isinstance(want, dict):
        if not isinstance(got, dict) or set(got) != set(want):
            out["mismatch"].append(path + " (keys)")
            return out
        for k in want:
            json_diff(got[k], want[k], act or k in ACT_STATS or k == "raw_corr_d", k, f"{path}/{k}", out)
    elif isinstance(want, list):
        if not isinstance(got, list) or len(got) != len(want):
            out["mismatch"].append(path + " (length)")
            return out
        for i, (x, y) in enumerate(zip(got, want)):
            json_diff(x, y, act, key, f"{path}/{i}", out)
    elif isinstance(want, bool) or want is None or isinstance(want, str) or isinstance(got, bool) or got is None:
        if type(got) is not type(want) or got != want:
            out["mismatch"].append(path)
    elif isinstance(want, (int, float)) and isinstance(got, (int, float)):
        diff = abs(got - want)
        field = "max_act" if act else "max_weight"
        out[field] = max(out[field], diff)
        if (key in EXACT_KEYS and diff != 0) or diff > (ACT_TOL if act else WEIGHT_TOL) or not np.isfinite(diff):
            out["mismatch"].append(path)
    else:
        out["mismatch"].append(path)
    return out


def roundtrip(x):
    return json.loads(json.dumps(x, allow_nan=False))


def reproduce_2g_step(trunk, layers, masks, corr_ar, raw_ar, eps) -> dict:
    """2g's per-step summary (p0b_direction.run_analyze) without acts_check, the (A,R) moments from this acts run."""
    other = dict(zip(pd.BRANCHES, pd.BRANCHES[::-1]))
    lay = {"center": layers["A"], "center_rep": layers["R"]}
    summary, _ = pd.step_statistics(trunk, lay["center"], lay["center_rep"], masks, corr_ar,
                                    np.random.default_rng(pd.RNG_SEED), pd.N_PERM)
    summary["raw_corr_d"] = {k: pd.describe(raw_ar, masks[k]) for k in ("common", "atrophy")}
    summary["imprint"] = {}
    for br in pd.BRANCHES:
        imp = pd.imprint(lay[br], eps[br], eps[other[br]])
        summary["imprint"][br] = {k: pd.imprint_summary(imp, masks[k]) for k in ("common", "atrophy")}
    return roundtrip(summary)


# ----------------------------------------------------------------------------- decision
def _rows(result: dict, seed: str) -> dict:
    return result["seeds"].get(seed, {}).get("steps", {}).get(str(pd.FINAL), {})


def decide(result: dict) -> dict:
    """Registered statement at FINAL from the unrounded medians, p values and rho."""
    base = dict(alpha=pd.ALPHA, step=pd.FINAL, pair=DECISION_PAIR, rho_hi=RHO_HI, rho_lo=RHO_LO, rho_m_tol=RHO_M_TOL,
                criteria={}, rho=None, rho_m=None, addendum_key=None, addendum=None, note=None)
    checks = result["checks"]
    if not checks["passed"]:
        return base | dict(status="check_failed", statement="核验未通过（" + "、".join(checks["failed"]) + "），不读方向结果")
    crit = {}
    for s in map(str, pd.SEEDS):
        nul = _rows(result, s).get("samples", {}).get("main", {}).get(DECISION_PAIR, {}).get("null", {})
        for stat in S_STATS:
            r = nul.get(stat)
            undefined = r is None or r["observed"] is None or r["p"] is None
            crit[f"{s}_{stat}"] = None if undefined else bool(r["p"] < pd.ALPHA and r["observed"] > 0)
    base["criteria"] = crit
    if any(v is None for v in crit.values()):
        return base | dict(status="not_evaluable", statement="缺少统计量或统计量无定义，不可评")
    if not all(crit.values()):
        status = "undetermined" if any(crit.values()) else "not_consistent"
        return base | dict(status=status, statement=STATEMENT[status])
    rhos, rho_m = {}, {}
    for s in map(str, pd.SEEDS):
        tab = _rows(result, s)["rho"]["main"][DECISION_PAIR]
        rhos |= {f"{s}_{x}": tab[x] for x in RHO_STATS}
        rho_m |= {f"{s}_{side}": tab[x] for side, x in M_STATS.items()}
    key, note = None, None
    vals = list(rhos.values())
    if all(v is not None for v in vals):
        key = "trunk" if all(v >= RHO_HI for v in vals) else "data" if all(v <= RHO_LO for v in vals) else "both"
        if all(v is not None for v in rho_m.values()):
            note = all(abs(rhos[f"{s}_{x}"] - rho_m[f"{s}_{side}"]) < RHO_M_TOL
                       for s in map(str, pd.SEEDS) for x, side in RHO_STATS.items())
    return base | dict(status="consistent", statement=STATEMENT["consistent"], rho=rhos, rho_m=rho_m, addendum_key=key,
                       addendum=None if key is None else ADDENDUM[key], note=note)


# ----------------------------------------------------------------------------- analysis
def eval_losses(root: Path, seed: int, br: dict) -> dict:
    """role -> {step: eval_loss} from the branch's log.jsonl (the last record of a step wins); None without a log."""
    out = {}
    for name in NAMES:
        f = root / "runs/p0b" / f"seed{seed}" / br[name] / "log.jsonl"
        if not f.is_file():
            out[name] = None
            continue
        d = {}
        for line in f.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                if rec.get("eval_loss") is not None:
                    d[str(rec["step"])] = rec["eval_loss"]
        out[name] = d
    return out


def run_analyze(root: Path, acts_dirs: list, out: Path, ref_path: Path = REF_2G, d_branch: str = D_BRANCH) -> dict:
    start = time.monotonic()
    dry_run = d_branch != D_BRANCH
    acts = read_acts(acts_dirs, d_branch)
    if sorted(acts) != sorted(pd.SEEDS):
        raise ValueError(f"acts runs for seeds {sorted(acts)}; need {list(pd.SEEDS)}")
    ref_path = Path(ref_path)
    ref = json.loads(ref_path.read_text())
    if (ref.get("kind") != "analyze" or ref["steps"] != list(pd.STEPS) or ref["final"] != pd.FINAL
            or ref["grown_step"] != pd.grown_step() or sorted(ref["seeds"]) != sorted(map(str, pd.SEEDS))):
        raise ValueError(f"{ref_path}: not a 2g analyze result for steps {pd.STEPS}")
    if (ref["settings"]["n_perm"], ref["settings"]["rng_seed"]) != (pd.N_PERM, pd.RNG_SEED):
        raise ValueError(f"{ref_path}: permutation settings differ")
    br = branches(d_branch)
    paths = {s: checkpoint_paths(root, s, br) for s in pd.SEEDS}
    missing = [str(p) for s in pd.SEEDS for p in paths[s].values() if not p.is_file()]
    if missing:
        raise FileNotFoundError(f"missing checkpoints: {missing}")
    out.mkdir(parents=True, exist_ok=False)
    result = dict(kind=ANALYZE_KIND, version=1, dry_run=dry_run, steps=list(pd.STEPS), final=pd.FINAL,
                  grown_step=pd.grown_step(), branches=br, pairs=list(PAIRS),
                  samples={k: list(v) for k, v in SAMPLES.items()}, probe=pd.PROBE, data_offset=DATA_OFFSET,
                  settings=dict(n_perm=pd.N_PERM, rng_seed=pd.RNG_SEED, alpha=pd.ALPHA, diag_tol=pd.DIAG_TOL,
                                vnorm_rtol=pd.VNORM_RTOL, first_target=pd.FIRST_TARGET, freq_min=FREQ_MIN,
                                weight_tol=WEIGHT_TOL, act_tol=ACT_TOL, rho_hi=RHO_HI, rho_lo=RHO_LO,
                                rho_m_tol=RHO_M_TOL,
                                rng="fresh default_rng(rng_seed) per seed, step and sample, layers in order; "
                                    "shared by the pairs and statistics of a sample"),
                  ref_2g=dict(path=str(ref_path.resolve()), sha256=gs.sha256(ref_path),
                              script_sha256=ref["script_sha256"], git_head=ref["git_head"]),
                  acts={str(s): dict(path=str(d.resolve()), **{k: r.get(k) for k in (
                      "script_sha256", "plan_sha256", "git_head", "slurm_job_id", "device", "docs_sha256", "n_docs",
                      "n_positions", "positions", "batch", "forward_check", "forward_check_skipped",
                      "elapsed_seconds")}) for s, (d, r) in acts.items()},
                  checkpoints={}, divergence_files={}, checks={}, seeds={}, eval_loss={}, train_jobs={},
                  **provenance())
    checks = result["checks"]
    checks |= {"ii": {}, "iii": {}, "iv": {}, "v": {}, "passed": True, "failed": []}
    arrays = {}
    sha_cache = {}

    def load(seed, role, step):
        branch = "B" if role == "B" else br[role]
        path = gs.checkpoint_path(root, seed, branch, step)
        ck = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
        gs.check_checkpoint(ck, root, seed, branch, step, pd.data_signature(root, seed))
        if path not in sha_cache:
            sha_cache[path] = gs.sha256(path)
            a = acts[seed][1]["checkpoints"]
            if str(path) in a and a[str(path)] != sha_cache[path]:
                raise ValueError(f"{path}: differs from the checkpoint used by the acts run")
            if str(path) not in a and (role == "B" or step in pd.STEPS):     # the acts run read these
                raise ValueError(f"{path}: not among the checkpoints of the acts run (another --root?)")
        result["checkpoints"][str(path)] = sha_cache[path]
        return ck

    def finish(failed: list | None = None):
        if failed:
            checks["passed"] = False
            checks["failed"] = failed
            result["seeds"] = {}
        result["decision"] = decide(result)
        result["outputs"] = {} if failed else {"pairs.npz": pd.write_npz(out / "pairs.npz", arrays)}
        result["elapsed_seconds"] = round(time.monotonic() - start, 1)
        result["ended_utc"] = pd._now()
        pd.write_json(out / "result.json", result)
        print(result["decision"]["statement"], flush=True)
        return result

    g = pd.grown_step()
    trunks, eps = {}, {}
    # ---- (ii), (iii)
    for seed in pd.SEEDS:
        s = str(seed)
        trunks[seed] = pd.ffn_arrays(load(seed, "B", g))
        grown = {name: load(seed, name, g) for name in NAMES}
        checks["ii"][s] = check_grown_identical(grown["A"], grown["D"])
        d_cks = {str(paths[seed]["D", t]): load(seed, "D", t) for t in (g, *pd.STEPS)}
        other = {str(paths[seed][r, t]): load(seed, r, t) for r in ("A", "R") for t in (g, *pd.STEPS)}
        other[str(paths[seed]["B", g])] = load(seed, "B", g)
        checks["iii"][s] = check_data_offset(d_cks, other)
        checks["iii"][s]["enforced"] = not dry_run
        final_d = d_cks[str(paths[seed]["D", pd.FINAL])]
        result["train_jobs"][s] = [h.get("slurm_job_id") for h in final_d["extra"].get("resume_history", [])]
        result["eval_loss"][s] = eval_losses(root, seed, br)
        grown_l = {name: pd.ffn_arrays(grown[name]) for name in ("A", "R")}
        checks["iv"][s] = {"grown": None, "steps": {}}
        gchk, eps[seed] = pd.grown_checks(trunks[seed], {"center": grown_l["A"], "center_rep": grown_l["R"]})
        other_br = dict(zip(pd.BRANCHES, pd.BRANCHES[::-1]))
        everything = np.ones((len(trunks[seed]), len(trunks[seed][0][0])), dtype=bool)
        gimp = {b: pd.imprint_summary(pd.imprint({"center": grown_l["A"], "center_rep": grown_l["R"]}[b], eps[seed][b],
                                                 eps[seed][other_br[b]]), everything) for b in pd.BRANCHES}
        rs = ref["seeds"][s]
        checks["iv"][s]["grown"] = json_diff(roundtrip({"grown": gchk, "grown_imprint": gimp}),
                                             {"grown": rs["grown"], "grown_imprint": rs["grown_imprint"]})
        del grown, d_cks, other, final_d
    failed = [f"(ii) 种子 {s}" for s in map(str, pd.SEEDS) if not checks["ii"][s]["passed"]]
    failed += [f"(iii) 种子 {s}" for s in map(str, pd.SEEDS) if not checks["iii"][s]["passed"] and not dry_run]
    if failed:
        return finish(failed)

    # ---- (iv): 2g on its own sample
    for seed in pd.SEEDS:
        s = str(seed)
        trunk = trunks[seed]
        n_layers, n = len(trunk), len(trunk[0][0])
        a = acts[seed][1]
        rs = ref["seeds"][s]
        same_inputs = dict(docs=a["docs_sha256"] == ref["acts"][s]["docs_sha256"],
                           positions=a["positions"] == ref["acts"][s]["positions"]
                           and a["n_positions"] == ref["acts"][s]["n_positions"])
        for step in pd.STEPS:
            layers = {name: pd.ffn_arrays(load(seed, name, step)) for name in NAMES}
            masks2g, files2g = pd.effective_masks(root, seed, step, {"center": layers["A"], "center_rep": layers["R"]})
            corr, _, raw = acts_step(acts[seed][0], step, n_layers, n, pairs=("AR",))
            got = reproduce_2g_step(trunk, layers, masks2g, corr["AR"], raw["AR"], eps[seed])
            want = {k: v for k, v in rs["steps"][str(step)].items() if k != "acts_check"}
            d = json_diff(got, want)
            d["divergence_files_equal"] = all(ref["divergence_files"].get(f) == sha for f, sha in files2g.items())
            checks["iv"][s]["steps"][str(step)] = d
            del layers, corr, raw
        seed_dir = gs.checkpoint_path(root, seed, "B", g).parent.parent
        ref_shas = {p: sha for p, sha in ref["checkpoints"].items() if Path(p).parent.parent == seed_dir}
        same_inputs["checkpoints"] = bool(ref_shas) and all(result["checkpoints"].get(p) == sha
                                                            for p, sha in ref_shas.items())
        c = checks["iv"][s]
        parts = [c["grown"]] + list(c["steps"].values())
        c["same_inputs"] = same_inputs
        c["n_mismatch"] = sum(len(x["mismatch"]) for x in parts)
        c["max_weight_diff"] = max(x["max_weight"] for x in parts)
        c["max_act_diff"] = max(x["max_act"] for x in parts)
        c["passed"] = (c["n_mismatch"] == 0 and all(same_inputs.values())
                       and all(x["divergence_files_equal"] for x in c["steps"].values()))
    failed = [f"(iv) 种子 {s}" for s in map(str, pd.SEEDS) if not checks["iv"][s]["passed"]]
    if failed:
        return finish(failed)

    # ---- (v): (A,R) on the main sample at FINAL, observed medians only
    for seed in pd.SEEDS:
        trunk = trunks[seed]
        layers = {name: pd.ffn_arrays(load(seed, name, pd.FINAL)) for name in NAMES}
        corr, _, _ = acts_step(acts[seed][0], pd.FINAL, len(trunk), len(trunk[0][0]), pairs=("AR",))
        eff, act, _ = branch_masks(root, seed, pd.FINAL, layers, br)
        main = sample_masks(eff, act)["main"]
        v = observed_medians(unit_vectors(trunk, layers["A"]), unit_vectors(trunk, layers["R"]), corr["AR"], main)
        checks["v"][str(seed)] = dict(step=pd.FINAL, observed=v, n=int(main.sum()),
                                      passed=all(x is not None and x > 0 for x in v.values()))
        del layers, corr
    failed = [f"(v) 种子 {s}" for s in map(str, pd.SEEDS) if not checks["v"][s]["passed"]]
    if failed:
        return finish(failed)
    print(f"checks passed, elapsed {time.monotonic() - start:.1f}s", flush=True)

    # ---- statistics
    for seed in pd.SEEDS:
        s = str(seed)
        trunk = trunks[seed]
        n_layers, n = len(trunk), len(trunk[0][0])
        dgrown = pd.imprint(pd.ffn_arrays(load(seed, "D", g)), eps[seed]["center"], eps[seed]["center_rep"])
        everything = np.ones((n_layers, n), dtype=bool)
        sres = dict(grown_imprint_D=pd.imprint_summary(dgrown, everything), steps={})
        for step in pd.STEPS:
            layers = {name: pd.ffn_arrays(load(seed, name, step)) for name in NAMES}
            eff, act, files = branch_masks(root, seed, step, layers, br)
            result["divergence_files"].update(files)
            corr, act_check, raw = acts_step(acts[seed][0], step, n_layers, n)
            units = {name: unit_vectors(trunk, layers[name]) for name in NAMES}
            masks = sample_masks(eff, act)
            st = dict(counts=sample_counts(eff, act), acts_check=act_check, samples={}, rho={}, contrast={})
            for sname, pairs in SAMPLES.items():
                st["samples"][sname] = {}
                for pair in pairs:
                    summ, arr = pair_statistics(units[pair[0]], units[pair[1]], corr[pair], masks[sname],
                                                np.random.default_rng(pd.RNG_SEED), pd.N_PERM)
                    st["samples"][sname][pair] = summ
                    arrays |= {f"seed{seed}_step{step}_{sname}_{pair}_{k}": v for k, v in arr.items()}
                if set(pairs) == set(PAIRS):
                    nulls = {p: st["samples"][sname][p]["null"] for p in pairs}
                    st["rho"][sname] = rho_table(nulls)
                    st["contrast"][sname] = contrast(nulls)
            st["raw_corr_d"] = {p: pd.describe(raw[p], masks["main"]) for p in PAIRS}
            st["atrophy_enrichment"] = {p: atrophy_enrichment(eff[p[0]], eff[p[1]]) for p in PAIRS}
            imp = pd.imprint(layers["D"], eps[seed]["center"], eps[seed]["center_rep"])   # own: eps_A; other: eps_R
            st["imprint_D"] = {"main": pd.imprint_summary(imp, masks["main"]),
                               "not_main": pd.imprint_summary(imp, ~masks["main"])}
            arrays |= {f"seed{seed}_step{step}_imprint_D_{k}": v for k, v in imp.items()}
            arrays |= {f"seed{seed}_step{step}_eff_{k}": v for k, v in eff.items()}
            arrays |= {f"seed{seed}_step{step}_mask_{k}": v for k, v in masks.items()}
            sres["steps"][str(step)] = st
            del layers, corr, raw, units
            print(f"seed {seed} step {step}: done, elapsed {time.monotonic() - start:.1f}s", flush=True)
        result["seeds"][s] = sres
    return finish()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("acts", help="GPU: activation moments of one seed (trunk, A, R, D)")
    a.add_argument("--root", type=Path, default=ROOT)
    a.add_argument("--gains", type=Path, default=GAINS, help="2e run holding seed{s}/docs.npz (default: %(default)s)")
    a.add_argument("--seed", type=int, required=True, choices=pd.SEEDS)
    a.add_argument("--out", type=Path, required=True, help="new directory")
    a.add_argument("--batch", type=int, default=32, help="documents per forward batch (default: %(default)s)")
    b = sub.add_parser("analyze", help="CPU: checks, statistics, permutation null, statement")
    b.add_argument("--root", type=Path, default=ROOT)
    b.add_argument("--acts", type=Path, nargs="+", required=True, help="acts output directories (one per seed)")
    b.add_argument("--ref-2g", type=Path, default=REF_2G, help="2g analyze result.json (default: %(default)s)")
    b.add_argument("--out", type=Path, required=True, help="new directory")
    for p in (a, b):
        p.add_argument("--dry-run-d-as-a", action="store_true",
                       help="dry run: A's checkpoints in the role of D; check (iii) is reported, not enforced")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"--out exists: {args.out}")
    d_branch = "center" if args.dry_run_d_as_a else D_BRANCH
    if args.cmd == "acts":
        if not torch.cuda.is_available() or os.getenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
            raise SystemExit("need CUDA without a TF32 override")
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        torch.set_float32_matmul_precision("highest")
        run_acts(args.root.resolve(), args.gains.resolve(), args.out, args.seed, torch.device("cuda"), args.batch,
                 d_branch)
    else:
        torch.set_num_threads(max(1, len(os.sched_getaffinity(0))))
        res = run_analyze(args.root.resolve(), args.acts, args.out, args.ref_2g, d_branch)
        if res["decision"]["status"] == "check_failed":
            raise SystemExit(f"stopped: {res['decision']['statement']}")


if __name__ == "__main__":
    main()
