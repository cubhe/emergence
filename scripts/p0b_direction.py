#!/usr/bin/env python
"""Phase 0b 2g (docs/PLAN.md): is the direction of copy-pair differentiation reproduced after the split noise changes?

center (A) and center_rep (R) start from the same trunk (step 4578) and see the same data order; they differ
only in the split noise direction. Parent j of the trunk became copies j and j + n (n = 2048) in both.
Neither branch can separate the trunk from the shared data order: a reproduced direction is read only as
"decided by the common trunk and data order".

Subcommands
  acts     (GPU, one seed per run) clean forwards of the trunk, A and R at steps 5341, 10682, 15259 on the
           2e documents (docs.npz of the 2e run: 2048 documents, first 512 tokens), fp32 without TF32 or
           autocast, through the forward path of p0b_gain_scores.score (embed(tokens[:, :-1]), blocks);
           post-GELU activations at the input positions of targets 128-511, i.e. positions 127-510.
           Two streaming passes per step, nothing stored per position (float64 sums):
             1. per-unit sums for the OLS of d = a1 - a2 on [1, p_j] (p = trunk parent activation) and on
                [1, s] (s = a1 + a2 of the same branch, sensitivity);
             2. the residuals r of these regressions and their A x R cross products sum r_A,j r_R,k for all
                j, k (n x n), from which Corr(r_A,j, r_R,k) follows for the true (k = j) and permuted pairs.
           The first 32 documents are also scored with p0b_gain_scores.score and compared with the 2e NLL.
           Output: <out>/step{t:06d}.npz, <out>/result.json.
  analyze  (CPU) weight-level quantities from the checkpoints, the activation correlations from the acts
           outputs (optional; without them only the weight part is evaluated), the permutation null and the
           registered statement. Output: <out>/result.json, <out>/pairs.npz.

Weights, per layer and parent j (v_j: down-projection column; w_j, b_j: up-projection row and bias):
  dv = v_j - v_{j+n}; dw = [w_j - w_{j+n}, b_j - b_{j+n}]; dv_perp, dw_perp: the components orthogonal to
  the trunk parent's v_j and [w_j, b_j]. Between A and R: |cos| of the perp and raw differences,
  S_w = cos(dw_perp_A, dw_perp_R) cos(dv_perp_A, dv_perp_R) (invariant to swapping the copy labels).
  Noise imprint: cos(dv(t), eps_own), cos(dv(t), eps_other), eps = (v_j - v_{j+n}) / 2 right after growth.
  Check right after growth (registered): dw == 0 exactly, since the input weights were not perturbed.
Activations: Corr(r_A, r_R), its absolute value, S_a = Corr(r_A, r_R) cos(dv_perp_A, dv_perp_R); the same
  with s in place of p.
Sample: per step, the parents effective in both branches at that step (2c: analyze_p0b.effective on the
  FineWeb-Edu divergence files); the other (atrophied) parents are described separately.
Null: within each layer and among those parents, parent j of A is paired with parent pi(j) of R, pi a
  uniformly random permutation without fixed points (rejection sampling); 1,000 permutations from a fresh
  default_rng(0) for each seed and step, layers in order, shared by every statistic of that seed and step.
  The statistic is the median over the pairs of all layers pooled; one-sided p = share of permutation
  medians >= the observed median.
Statement (step 15259 only): both seeds have p < 0.01 and a positive observed median for S_w and for S_a.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import warnings
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import analyze_p0b  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from p0b_divergence import hidden_activations  # noqa: E402

ROOT = gs.ROOT
GAINS = ROOT / "runs/p0b_gains_20261220_226OT3"
SEEDS = (0, 1)
BRANCHES = ("center", "center_rep")
STEPS = (5341, 10682, 15259)
FINAL = 15259
PROBE = "probe_fineweb_edu_10M"
FIRST_TARGET = 128            # targets FIRST_TARGET..PREFIX_LEN-1; input positions one less
CHECK_DOCS = 32               # documents re-scored against the 2e NLL (one score() batch)
N_PERM, RNG_SEED, ALPHA = 1000, 0, 0.01
FORWARD_TOL = 1e-4            # max |NLL - 2e NLL| on the re-scored documents
DIAG_TOL = 1e-6               # true-pair correlations: pass-2 cross products vs pass-1 moments
VNORM_RTOL = 1e-5             # divergence-file |v| vs the checkpoint (identity of the effective mask)
SOURCES = ("scripts/p0b_gain_scores.py", "scripts/p0b_gain_stats.py", "scripts/p0b_divergence.py",
           "scripts/analyze_p0b.py", "src/emergence/model.py")
STATEMENT = {True: "分化方向在换噪声后重现（由共同主干与数据顺序决定，不能区分两者）",
             False: "未见超出随机配对的方向一致性"}

WEIGHT_KINDS = ("v", "w", "v_perp", "w_perp")
STATS = {
    "abs_cos_v_perp": lambda b: np.abs(b["cos_v_perp"]),
    "abs_cos_w_perp": lambda b: np.abs(b["cos_w_perp"]),
    "S_w": lambda b: b["cos_w_perp"] * b["cos_v_perp"],
    "abs_cos_v": lambda b: np.abs(b["cos_v"]),
    "abs_cos_w": lambda b: np.abs(b["cos_w"]),
    "S_w_raw": lambda b: b["cos_w"] * b["cos_v"],
    "corr_p": lambda b: b["corr_p"],
    "abs_corr_p": lambda b: np.abs(b["corr_p"]),
    "S_a": lambda b: b["corr_p"] * b["cos_v_perp"],
    "corr_s": lambda b: b["corr_s"],
    "abs_corr_s": lambda b: np.abs(b["corr_s"]),
    "S_a_s": lambda b: b["corr_s"] * b["cos_v_perp"],
}
ACT_STATS = ("corr_p", "abs_corr_p", "S_a", "corr_s", "abs_corr_s", "S_a_s")
DECISION_STATS = ("S_w", "S_a")

# streaming activation moments: series per position, first moments and products (pass 1)
SERIES = ("p", "dA", "sA", "dR", "sR")
PRODUCTS = (("p", "p"), ("dA", "dA"), ("sA", "sA"), ("dR", "dR"), ("sR", "sR"), ("dA", "p"), ("dR", "p"),
            ("dA", "sA"), ("dR", "sR"), ("dA", "dR"), ("dA", "sR"), ("sA", "dR"), ("sA", "sR"))
# regressions: residual name -> ((d of A, regressor of A), (d of R, regressor of R))
REGRESSIONS = {"p": (("dA", "p"), ("dR", "p")), "s": (("dA", "sA"), ("dR", "sR"))}


# ----------------------------------------------------------------------------- provenance and I/O
def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _num(x):
    x = float(x)
    return x if np.isfinite(x) else None


def git_state():
    """HEAD and the tracked files modified in the work tree; None, None if git is unavailable."""
    try:
        run = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True,
                                        check=True).stdout
        return run("rev-parse", "HEAD").strip(), run("status", "--porcelain", "--untracked-files=no").splitlines()
    except (OSError, subprocess.CalledProcessError):
        return None, None


def provenance() -> dict:
    head, modified = git_state()
    return dict(script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
                git_head=head, git_modified=modified,
                source_sha256={s: gs.sha256(REPO / s) for s in SOURCES},
                started_utc=_now(), slurm_job_id=os.getenv("SLURM_JOB_ID"), python=sys.version,
                numpy=np.__version__, torch=torch.__version__)


def write_json(path: Path, obj) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, allow_nan=False) + "\n")
    os.replace(tmp, path)


def write_npz(path: Path, arrays: dict) -> str:
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as f:
        np.savez(f, **arrays)
    os.replace(tmp, path)
    return gs.sha256(path)


def data_signature(root: Path, seed: int) -> dict:
    """The data signature stored in every 0b checkpoint (as built in p0b_gain_scores.run)."""
    files = sorted((root / "data/fineweb_edu_neox/train").glob("*.bin"))
    return dict(data_seed=100 + seed, batch=64, micro_batch=16, deterministic=True,
                files=[[f.name, f.stat().st_size] for f in files])


def grown_step() -> int:
    return gs.STEPS[0]


def checkpoint_paths(root: Path, seed: int) -> dict:
    """(branch, step) -> path; ("B", grown) is the trunk."""
    keys = [("B", grown_step())] + [(b, s) for b in BRANCHES for s in (grown_step(), *STEPS)]
    return {k: gs.checkpoint_path(root, seed, *k) for k in keys}


def load_checkpoint(root: Path, seed: int, branch: str, step: int, signature: dict):
    """Validated checkpoint (memory-mapped) and its sha256."""
    path = gs.checkpoint_path(root, seed, branch, step)
    ck = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
    gs.check_checkpoint(ck, root, seed, branch, step, signature)
    return ck, gs.sha256(path)


# ----------------------------------------------------------------------------- weights
def ffn_arrays(ck: dict) -> list:
    """Per layer (w (m, d), b (m,), v (m, d)) in float64; rows of v are the down-projection columns."""
    out = []
    for layer in range(ck["model_cfg"]["n_layers"]):
        pre = f"blocks.{layer}.ffn."
        if pre + "up_w.1" in ck["model"]:
            raise ValueError("expects a single FFN block per layer")
        w, b, v = (ck["model"][pre + k].double().numpy() for k in ("up_w.0", "up_b.0", "down_w.0"))
        out.append((w, b, np.ascontiguousarray(v.T)))
    return out


def unit_rows(x: np.ndarray) -> np.ndarray:
    """Rows scaled to unit norm; NaN rows where the norm is zero (cosine undefined)."""
    norm = np.linalg.norm(x, axis=1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(norm > 0, x / norm, np.nan)


def row_cos(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    return np.einsum("ij,ij->i", unit_rows(x), unit_rows(y))


def project_out(x: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Rows of x minus their component along the matching rows of u (a zero row of u removes nothing)."""
    norm2 = np.einsum("ij,ij->i", u, u)
    coef = np.divide(np.einsum("ij,ij->i", x, u), norm2, out=np.zeros(len(u)), where=norm2 > 0)
    return x - coef[:, None] * u


def copy_differences(w, b, v, n: int):
    """Split layer of width 2n: dv = v_j - v_{j+n}, dw = [w_j - w_{j+n}, b_j - b_{j+n}] for parents j < n."""
    if len(w) != 2 * n or len(b) != 2 * n or len(v) != 2 * n:
        raise ValueError(f"expects a split layer of width {2 * n}")
    return v[:n] - v[n:], np.c_[w[:n] - w[n:], b[:n] - b[n:]]


def direction_vectors(trunk, branch) -> dict:
    """Raw and perp copy differences of one split layer; perp removes the trunk parent's v_j and [w_j, b_j]."""
    w0, b0, v0 = trunk
    dv, dw = copy_differences(*branch, len(w0))
    return {"v": dv, "w": dw, "v_perp": project_out(dv, v0), "w_perp": project_out(dw, np.c_[w0, b0])}


def grown_checks(trunk: list, grown: dict) -> dict:
    """Right after growth, per branch: max |dw| (registered check: exactly 0), copies' inputs equal to the
    trunk's, |cos(eps, v)| (eps perpendicular to the parent column), |eps| / |v / 2|, max |v_1 + v_2 - v|;
    and |cos(eps_A, eps_R)| between the branches."""
    out, eps = {}, {}
    for br, layers in grown.items():
        dw_max, same, cos_v, rel, sums = [], [], [], [], []
        eps[br] = []
        for (w0, b0, v0), (w, b, v) in zip(trunk, layers):
            n = len(w0)
            dv, dw = copy_differences(w, b, v, n)
            e = dv / 2
            eps[br].append(e)
            dw_max.append(float(np.abs(dw).max()))
            same.append(bool(np.array_equal(w[:n], w0) and np.array_equal(w[n:], w0)
                             and np.array_equal(b[:n], b0) and np.array_equal(b[n:], b0)))
            cos_v.append(float(np.nanmax(np.abs(row_cos(e, v0)))))
            with np.errstate(invalid="ignore", divide="ignore"):
                rel.append(float(np.nanmedian(np.linalg.norm(e, axis=1) / np.linalg.norm(v0 / 2, axis=1))))
            sums.append(float(np.abs(v[:n] + v[n:] - v0).max()))
        out[br] = dict(dw_max_abs=dw_max, inputs_equal_trunk=same, eps_cos_parent_max_abs=cos_v,
                       eps_rel_median=rel, copy_sum_max_abs_err=sums)
    a, r = (eps[b] for b in BRANCHES)
    out["eps_between_abs_cos_median"] = [float(np.median(np.abs(row_cos(x, y)))) for x, y in zip(a, r)]
    out["passed"] = all(x == 0.0 for br in BRANCHES for x in out[br]["dw_max_abs"])
    return out, eps


# ----------------------------------------------------------------------------- activations: streaming moments
def regression_fit(sums: dict) -> dict:
    """Means, OLS slopes (d on [1, z] per residual kind and branch) and the true-pair correlations implied by
    the pass-1 sums. sums: count and 1-D arrays sum_<series>, prod_<a>_<b> (any backend convertible to
    numpy). A regressor without variance gets slope 0 (the residual is d minus its mean)."""
    n = float(sums["count"])
    m = {k: np.asarray(sums[f"sum_{k}"], dtype=np.float64) / n for k in SERIES}

    def cov(a, b):
        key = f"prod_{a}_{b}" if f"prod_{a}_{b}" in sums else f"prod_{b}_{a}"
        return np.asarray(sums[key], dtype=np.float64) / n - m[a] * m[b]

    out = {f"mean_{k}": v for k, v in m.items()}
    with np.errstate(invalid="ignore", divide="ignore"):
        for kind, ((da, za), (dr, zr)) in REGRESSIONS.items():
            slope = {}
            for side, d, z in (("A", da, za), ("R", dr, zr)):
                vz = cov(z, z)
                slope[side] = np.where(vz > 0, cov(d, z) / np.where(vz > 0, vz, 1), 0.0)
                out[f"slope_{kind}_{side}"] = slope[side]
            c = (cov(da, dr) - slope["R"] * cov(da, zr) - slope["A"] * cov(za, dr)
                 + slope["A"] * slope["R"] * cov(za, zr))
            va = cov(da, da) - slope["A"] * cov(da, za)
            vr = cov(dr, dr) - slope["R"] * cov(dr, zr)
            out[f"pass1_corr_{kind}"] = np.where((va > 0) & (vr > 0), c / np.sqrt(va * vr), np.nan)
        vd = cov("dA", "dA") * cov("dR", "dR")
        out["pass1_corr_raw"] = np.where(vd > 0, cov("dA", "dR") / np.sqrt(vd), np.nan)
    return out


class DirectionMoments:
    """Streaming float64 sums for one layer. Pass 1: update1 over all batches, then fit(); pass 2: update2
    over the same batches. x: dict of (N, n) tensors p, dA, sA, dR, sR."""

    def __init__(self, n: int, device):
        z = lambda *shape: torch.zeros(*shape, dtype=torch.float64, device=device)
        self.n, self.count, self.count2 = n, 0, 0
        self.s = {f"sum_{k}": z(n) for k in SERIES} | {f"prod_{a}_{b}": z(n) for a, b in PRODUCTS}
        self.cross = {k: z(n, n) for k in REGRESSIONS}
        self.res = {f"{q}_{k}_{side}": z(n) for q in ("sq", "sum") for k in REGRESSIONS for side in "AR"}
        self.fit_ = None

    def update1(self, x: dict) -> None:
        self.count += len(x["p"])
        for k in SERIES:
            self.s[f"sum_{k}"] += x[k].sum(0)
        for a, b in PRODUCTS:
            self.s[f"prod_{a}_{b}"] += (x[a] * x[b]).sum(0)

    def fit(self) -> None:
        sums = {k: v.cpu().numpy() for k, v in self.s.items()} | {"count": self.count}
        dev = self.cross["p"].device
        self.fit_ = {k: torch.as_tensor(v, device=dev) for k, v in regression_fit(sums).items()
                     if k.startswith(("mean_", "slope_"))}

    def residual(self, x: dict, kind: str, side: str) -> torch.Tensor:
        d, z = REGRESSIONS[kind][side == "R"]
        f = self.fit_
        return (x[d] - f[f"mean_{d}"]) - f[f"slope_{kind}_{side}"] * (x[z] - f[f"mean_{z}"])

    def update2(self, x: dict) -> None:
        self.count2 += len(x["p"])
        for kind in REGRESSIONS:
            ra, rr = self.residual(x, kind, "A"), self.residual(x, kind, "R")
            self.cross[kind] += ra.T @ rr
            for side, r in (("A", ra), ("R", rr)):
                self.res[f"sq_{kind}_{side}"] += r.square().sum(0)
                self.res[f"sum_{kind}_{side}"] += r.sum(0)

    def arrays(self) -> dict:
        if self.count2 != self.count:
            raise RuntimeError("pass 2 saw a different number of positions than pass 1")
        out = {k: v.cpu().numpy() for k, v in (self.s | self.res).items()}
        out |= {f"cross_{k}": v.cpu().numpy() for k, v in self.cross.items()}
        return out


def layer_series(trunk_h: torch.Tensor, a_h: torch.Tensor, r_h: torch.Tensor, n: int, pos: slice) -> dict:
    """(B, T, width) post-GELU activations -> float64 series at the analysed positions."""
    p = trunk_h[:, pos].reshape(-1, n).double()
    a = a_h[:, pos].reshape(-1, 2 * n).double()
    r = r_h[:, pos].reshape(-1, 2 * n).double()
    return {"p": p, "dA": a[:, :n] - a[:, n:], "sA": a[:, :n] + a[:, n:],
            "dR": r[:, :n] - r[:, n:], "sR": r[:, :n] + r[:, n:]}


@torch.no_grad()
def stream(models: dict, tokens: np.ndarray, moments: list, phase: int, batch: int) -> None:
    """One pass over the documents; models: trunk, center, center_rep (eval, same device)."""
    device = models["trunk"].embed.weight.device
    n = moments[0].n
    pos = slice(FIRST_TARGET - 1, tokens.shape[1] - 1)
    for start in range(0, len(tokens), batch):
        ids = torch.as_tensor(tokens[start:start + batch, :-1], dtype=torch.long, device=device)
        acts = {k: hidden_activations(m, ids, use_amp=False) for k, m in models.items()}
        for layer, mom in enumerate(moments):
            x = layer_series(acts["trunk"][layer], acts["center"][layer], acts["center_rep"][layer], n, pos)
            (mom.update1 if phase == 1 else mom.update2)(x)
            del x
        del acts


def load_model(ck: dict, device) -> Transformer:
    model = Transformer(ModelConfig(**ck["model_cfg"]))
    model.load_state_dict(ck["model"])
    return model.to(device).eval()


def forward_check(model: Transformer, tokens: np.ndarray, reference: np.ndarray) -> dict:
    """Re-score the first CHECK_DOCS documents with p0b_gain_scores.score and compare with the 2e NLL."""
    loss, _ = gs.score(model, tokens[:CHECK_DOCS])
    diff = np.abs(loss.astype(np.float64) - reference[:CHECK_DOCS].astype(np.float64))
    out = dict(docs=int(len(loss)), max_abs=float(diff.max()), mean_abs=float(diff.mean()))
    if out["max_abs"] > FORWARD_TOL:
        raise ValueError(f"forward path differs from the 2e scores: {out}")
    return out


def run_acts(root: Path, gains: Path, out: Path, seed: int, device, batch: int = 32) -> dict:
    start = time.monotonic()
    folder = gains / f"seed{seed}"
    meta2e, docs = gst.load_seed(folder, seed)          # validates the 2e metadata, hashes and documents
    tokens = docs["tokens"]
    if tokens.shape != (gs.N_DOCS, gs.PREFIX_LEN) or not 1 <= FIRST_TARGET < gs.PREFIX_LEN:
        raise ValueError(f"unexpected document layout {tokens.shape}")
    paths = checkpoint_paths(root, seed)
    missing = [str(p) for k, p in paths.items() if k[1] in (grown_step(), *STEPS) and not p.is_file()]
    if missing:
        raise FileNotFoundError(f"missing checkpoints: {missing}")
    signature = data_signature(root, seed)
    tf32 = bool(torch.backends.cuda.matmul.allow_tf32 or torch.backends.cudnn.allow_tf32)
    if device.type == "cuda" and tf32:
        raise RuntimeError("TF32 must be disabled for the fp32 forward of 2e")
    out.mkdir(parents=True, exist_ok=False)
    res = dict(kind="acts", version=1, seed=seed, steps=list(STEPS), grown_step=grown_step(),
               gains=str(folder.resolve()), docs_sha256=meta2e["outputs"]["docs.npz"],
               n_docs=int(len(tokens)), prefix_len=int(tokens.shape[1]),
               positions=[FIRST_TARGET - 1, int(tokens.shape[1]) - 2],
               n_positions=int(len(tokens) * (tokens.shape[1] - FIRST_TARGET)), batch=batch,
               dtype="float64 sums of float32 activations", tf32=tf32 if device.type == "cuda" else None,
               autocast=False,
               device=torch.cuda.get_device_name(device) if device.type == "cuda" else "cpu",
               forward_tol=FORWARD_TOL, checkpoints={}, forward_check={}, outputs={}, seconds={},
               **provenance())
    _, losses, _ = gst.load_step(folder, meta2e, grown_step())
    ck, sha = load_checkpoint(root, seed, "B", grown_step(), signature)
    res["checkpoints"][str(paths["B", grown_step()])] = sha
    trunk = load_model(ck, device)
    del ck
    n = trunk.cfg.d_ff
    res["forward_check"]["trunk"] = forward_check(trunk, tokens, losses["B"])
    for step in STEPS:
        t0 = time.monotonic()
        _, losses, _ = gst.load_step(folder, meta2e, step)
        models = {"trunk": trunk}
        for br in BRANCHES:
            ck, sha = load_checkpoint(root, seed, br, step, signature)
            res["checkpoints"][str(paths[br, step])] = sha
            models[br] = load_model(ck, device)
            del ck
            res["forward_check"][f"{br}_{step}"] = forward_check(models[br], tokens, losses[br])
        print(f"seed {seed} step {step}: pass 1, elapsed {time.monotonic() - start:.1f}s", flush=True)
        moments = [DirectionMoments(n, device) for _ in trunk.blocks]
        stream(models, tokens, moments, 1, batch)
        for m in moments:
            m.fit()
        print(f"seed {seed} step {step}: pass 2, elapsed {time.monotonic() - start:.1f}s", flush=True)
        stream(models, tokens, moments, 2, batch)
        per_layer = [m.arrays() for m in moments]
        arrays = {k: np.stack([a[k] for a in per_layer]) for k in per_layer[0]}
        arrays["count"] = np.array(moments[0].count)
        name = f"step{step:06d}.npz"
        res["outputs"][name] = write_npz(out / name, arrays)
        res["seconds"][str(step)] = round(time.monotonic() - t0, 1)
        del models, moments, per_layer, arrays
        if device.type == "cuda":
            torch.cuda.empty_cache()
    if device.type == "cuda":
        res["max_memory_allocated_gb"] = torch.cuda.max_memory_allocated(device) / 1e9
    res["elapsed_seconds"] = round(time.monotonic() - start, 1)
    res["ended_utc"] = _now()
    write_json(out / "result.json", res)
    print(f"seed {seed}: complete in {res['elapsed_seconds']}s", flush=True)
    return res


# ----------------------------------------------------------------------------- analysis
def read_acts(dirs: list) -> dict:
    """seed -> (folder, result) of acts runs; every output's sha256 is checked."""
    got = {}
    for d in dirs:
        res = json.loads((d / "result.json").read_text())
        if res.get("kind") != "acts" or res.get("steps") != list(STEPS) or res.get("grown_step") != grown_step():
            raise ValueError(f"{d}: not an acts result for steps {STEPS}")
        if res["positions"] != [FIRST_TARGET - 1, res["prefix_len"] - 2]:
            raise ValueError(f"{d}: positions {res['positions']}")
        if res["seed"] in got:
            raise ValueError(f"seed {res['seed']} given twice")
        for name, sha in res["outputs"].items():
            if gs.sha256(d / name) != sha:
                raise ValueError(f"{d / name}: sha256 mismatch")
        got[res["seed"]] = (d, res)
    docs = {r["docs_sha256"] for _, r in got.values()}
    if len(docs) > 1:
        raise ValueError("acts runs used different documents")
    return got


def activation_corr(z, layer: int) -> dict:
    """Corr(r_A,j, r_R,k) for all j, k from the pass-2 sums; NaN where a residual is constant."""
    out = {}
    for kind in REGRESSIONS:
        den = np.sqrt(np.outer(z[f"sq_{kind}_A"][layer], z[f"sq_{kind}_R"][layer]))
        with np.errstate(invalid="ignore", divide="ignore"):
            out[f"corr_{kind}"] = np.clip(np.where(den > 0, z[f"cross_{kind}"][layer] / den, np.nan), -1, 1)
    return out


def acts_checks(z: dict, n_layers: int) -> tuple:
    """Per layer: the pass-1 fit and the correlation matrices; and the consistency of the two passes:
    true-pair correlations from the cross products vs from the pass-1 moments, and the residual means
    (both differences should vanish). z: the arrays of one acts step file."""
    fits, corrs, diag_err, mean_err = [], [], 0.0, 0.0
    for layer in range(n_layers):
        sums = {k: v[layer] for k, v in z.items() if k.startswith(("sum_", "prod_"))} | {"count": int(z["count"])}
        f = regression_fit(sums)
        fits.append(f)
        corr = activation_corr(z, layer)
        corrs.append(corr)
        for kind in REGRESSIONS:
            a, b = np.diag(corr[f"corr_{kind}"]), f[f"pass1_corr_{kind}"]
            ok = np.isfinite(a) & np.isfinite(b)
            if ok.any():
                diag_err = max(diag_err, float(np.abs(a[ok] - b[ok]).max()))
            for side in "AR":
                sq, s = z[f"sq_{kind}_{side}"][layer], z[f"sum_{kind}_{side}"][layer]
                with np.errstate(invalid="ignore", divide="ignore"):
                    rel = np.abs(s) / np.sqrt(sq * int(z["count"]))
                if np.isfinite(rel).any():
                    mean_err = max(mean_err, float(np.nanmax(rel)))
    return fits, corrs, dict(diag_max_abs=diag_err, residual_mean_rel_max=mean_err)


def effective_masks(root: Path, seed: int, step: int, layers: dict) -> tuple:
    """Common / atrophied parents at a step from the FineWeb-Edu divergence files; the files' |v| must match
    the checkpoints (the divergence file of another checkpoint would give another mask)."""
    div = root / "runs/p0b" / f"seed{seed}" / "divergence"
    eff, files = {}, {}
    for br in BRANCHES:
        f = div / f"{br}__step{step:06d}__{PROBE}.npz"       # the name analyze_p0b.load reads
        if not f.is_file():
            raise FileNotFoundError(f"{f}: no divergence file")
        with np.load(f) as fh:
            z = {k: fh[k] for k in fh.files}
        files[str(f)] = gs.sha256(f)
        norms = np.stack([np.linalg.norm(v, axis=1) for _, _, v in layers[br]])
        n = norms.shape[1] // 2
        for key, want in (("vnorm_a", norms[:, :n]), ("vnorm_b", norms[:, n:])):
            if z[key].shape != want.shape or not np.allclose(z[key], want, rtol=VNORM_RTOL, atol=0):
                raise ValueError(f"{f}: {key} does not match the checkpoint")
        eff[br] = analyze_p0b.effective(z)
    a, r = (eff[b] for b in BRANCHES)
    return {"common": a & r, "atrophy": ~(a & r), "atrophy_one": a ^ r, "atrophy_both": ~a & ~r}, files


def derangements(rng, n: int, n_perm: int) -> np.ndarray:
    """n_perm uniformly random permutations of range(n) without fixed points (rejection sampling)."""
    if n < 2:
        raise ValueError("a permutation without fixed points needs at least two elements")
    idx, out = np.arange(n), np.empty((n_perm, n), dtype=np.intp)
    for i in range(n_perm):
        p = rng.permutation(n)
        while (p == idx).any():
            p = rng.permutation(n)
        out[i] = p
    return out


def _median(x, axis=None):
    if not np.isnan(x).any():
        return np.median(x, axis=axis)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmedian(x, axis=axis)


def null_summary(observed: np.ndarray, null: np.ndarray) -> tuple:
    """observed: values of the true pairs; null: (n_perm, m) values of the permuted pairs. Median over
    pairs (undefined values skipped); one-sided p = share of permutation medians >= the observed median."""
    obs = _median(observed) if observed.size else np.nan
    med = _median(null, axis=1) if null.size else np.full(len(null), np.nan)
    ok = np.isfinite(obs) and np.isfinite(med).all()
    n_ge = int((med >= obs).sum()) if ok else None
    fin = med[np.isfinite(med)]
    q = lambda a: _num(np.quantile(fin, a)) if fin.size else None
    return dict(observed=_num(obs), n=int(np.isfinite(observed).sum()), n_undefined=int((~np.isfinite(observed)).sum()),
                null_median=q(0.5), null_q95=q(0.95), null_q99=q(0.99), n_ge=n_ge,
                p=None if n_ge is None else n_ge / len(med), n_perm=int(len(med))), med


def describe(values: np.ndarray, mask: np.ndarray) -> dict:
    """Median over the masked pairs of all layers pooled and per layer; undefined values skipped."""
    def med(x):
        x = x[np.isfinite(x)]
        return _num(np.median(x)) if x.size else None
    return dict(median=med(values[mask]), n=int(mask.sum()), n_finite=int(np.isfinite(values[mask]).sum()),
                layers=[med(values[layer][mask[layer]]) for layer in range(len(mask))])


def step_statistics(trunk: list, layers_a: list, layers_r: list, masks: dict, corr: list | None,
                    rng, n_perm: int) -> tuple:
    """Weight (and, with corr, activation) statistics of one seed and step.

    corr: per layer {"corr_p", "corr_s"} (n, n) matrices (row: parent of A, column: parent of R) or None.
    The permutations (per layer, over the parents of masks["common"]) are drawn from rng layer by layer and
    shared by every statistic. Returns the summary and the per-pair arrays."""
    n_layers = len(trunk)
    bases_all, obs, null, perms, fracs = {}, [], [], [], []
    for layer in range(n_layers):
        da = direction_vectors(trunk[layer], layers_a[layer])
        dr = direction_vectors(trunk[layer], layers_r[layer])
        ua = {k: unit_rows(da[k]) for k in WEIGHT_KINDS}
        ur = {k: unit_rows(dr[k]) for k in WEIGHT_KINDS}
        idx = np.flatnonzero(masks["common"][layer])
        perm = derangements(rng, len(idx), n_perm) if len(idx) >= 2 else None
        perms.append(perm)
        cols = np.arange(len(idx))[None, :]
        row, nul = {}, {}
        for k in WEIGHT_KINDS:
            row["cos_" + k] = np.einsum("ij,ij->i", ua[k], ur[k])
            if perm is not None:
                nul["cos_" + k] = (ua[k][idx] @ ur[k][idx].T)[cols, perm]
        if corr is not None:
            for k, m in corr[layer].items():
                row[k] = np.diag(m).copy()
                if perm is not None:
                    nul[k] = m[np.ix_(idx, idx)][cols, perm]
        for k, v in row.items():
            bases_all.setdefault(k, []).append(v)
        obs.append({k: v[idx] for k, v in row.items()} if perm is not None else None)
        null.append(nul if perm is not None else None)
        with np.errstate(invalid="ignore", divide="ignore"):
            fracs.append({f"{k}_{side}": np.linalg.norm(d[k + "_perp"], axis=1) / np.linalg.norm(d[k], axis=1)
                          for side, d in (("A", da), ("R", dr)) for k in ("v", "w")})
    bases_all = {k: np.stack(v) for k, v in bases_all.items()}
    used = [layer for layer in range(n_layers) if perms[layer] is not None]
    names = [s for s in STATS if corr is not None or s not in ACT_STATS]
    summary = dict(counts={k: masks[k].sum(axis=1).tolist() for k in ("common", "atrophy_one", "atrophy_both")},
                   layers_in_null=used, null={}, atrophy={}, atrophy_one={}, atrophy_both={},
                   perp_fraction={k: describe(np.stack([f[k] for f in fracs]), masks["common"])
                                  for k in fracs[0]})
    arrays = {}
    for name in names:
        f = STATS[name]
        values = f(bases_all)
        arrays[name] = values
        if used:
            pooled, med = null_summary(np.concatenate([f(obs[l]) for l in used]),
                                       np.concatenate([f(null[l]) for l in used], axis=1))
            pooled["layers"] = [null_summary(f(obs[l]), f(null[l]))[0] if l in used else None
                                for l in range(n_layers)]
            arrays[name + "_null"] = med
        else:
            pooled = None
        summary["null"][name] = pooled
        for key in ("atrophy", "atrophy_one", "atrophy_both"):
            summary[key][name] = describe(values, masks[key])
    return summary, arrays


def imprint(layers: list, eps_own: list, eps_other: list) -> dict:
    """cos(dv(t), eps_own) and cos(dv(t), eps_other) per layer and parent, (n_layers, n)."""
    out = {"own": [], "other": []}
    for (w, b, v), e_own, e_other in zip(layers, eps_own, eps_other):
        dv, _ = copy_differences(w, b, v, len(e_own))
        out["own"].append(row_cos(dv, e_own))
        out["other"].append(row_cos(dv, e_other))
    return {k: np.stack(v) for k, v in out.items()}


def imprint_summary(values: dict, mask: np.ndarray) -> dict:
    return {f"{k}{suffix}": describe(f(v), mask) for k, v in values.items()
            for suffix, f in (("", lambda x: x), ("_abs", np.abs))}


def decide(result: dict) -> dict:
    """Registered statement at FINAL from the unrounded medians and p values."""
    seeds = result["seeds"]
    rows = {}
    for s in map(str, SEEDS):
        for stat in DECISION_STATS:
            r = seeds.get(s, {}).get("steps", {}).get(str(FINAL), {}).get("null", {}).get(stat)
            undefined = r is None or r["observed"] is None or r["p"] is None
            rows[f"{s}_{stat}"] = None if undefined else bool(r["p"] < ALPHA and r["observed"] > 0)
    if not all(seeds[str(s)]["grown"]["passed"] for s in SEEDS):
        status, statement = "check_failed", "扩容即刻核验未通过（Δw ≠ 0），不判读"
    elif any(v is None for v in rows.values()):
        status, statement = "not_evaluable", "缺少激活结果或统计量无定义，不可评"
    else:
        status = "reproduced" if all(rows.values()) else "not_reproduced"
        statement = STATEMENT[all(rows.values())]
    return dict(status=status, statement=statement, criteria=rows, alpha=ALPHA, step=FINAL)


def run_analyze(root: Path, acts_dirs: list, out: Path) -> dict:
    start = time.monotonic()
    acts = read_acts(acts_dirs)
    if set(acts) - set(SEEDS):
        raise ValueError(f"acts runs for unknown seeds {sorted(set(acts) - set(SEEDS))}")
    paths = {s: checkpoint_paths(root, s) for s in SEEDS}
    missing = [str(p) for s in SEEDS for p in paths[s].values() if not p.is_file()]
    if missing:
        raise FileNotFoundError(f"missing checkpoints: {missing}")
    out.mkdir(parents=True, exist_ok=False)
    result = dict(kind="analyze", version=1, steps=list(STEPS), final=FINAL, grown_step=grown_step(),
                  branches=list(BRANCHES), probe=PROBE,
                  settings=dict(n_perm=N_PERM, rng_seed=RNG_SEED, alpha=ALPHA, diag_tol=DIAG_TOL,
                                vnorm_rtol=VNORM_RTOL, first_target=FIRST_TARGET,
                                rng="fresh default_rng(rng_seed) per seed and step, layers in order"),
                  acts={str(s): dict(path=str(d.resolve()), **{k: r[k] for k in (
                      "script_sha256", "plan_sha256", "git_head", "device", "docs_sha256", "n_docs", "n_positions",
                      "positions", "forward_check", "elapsed_seconds")}) for s, (d, r) in acts.items()},
                  checkpoints={}, divergence_files={}, seeds={}, **provenance())
    arrays = {}
    for seed in SEEDS:
        sig = data_signature(root, seed)

        def load(branch, step):
            ck, sha = load_checkpoint(root, seed, branch, step, sig)
            path = str(paths[seed][branch, step])
            result["checkpoints"][path] = sha
            if seed in acts and path in acts[seed][1]["checkpoints"] and acts[seed][1]["checkpoints"][path] != sha:
                raise ValueError(f"{path}: differs from the checkpoint used by the acts run")
            return ffn_arrays(ck)

        trunk = load("B", grown_step())
        grown = {br: load(br, grown_step()) for br in BRANCHES}
        checks, eps = grown_checks(trunk, grown)
        other = dict(zip(BRANCHES, BRANCHES[::-1]))
        n_layers, n = len(trunk), len(trunk[0][0])
        everything = np.ones((n_layers, n), dtype=bool)
        # right after growth dv = 2 eps_own; summarized over all parents
        sres = dict(grown=checks, steps={}, grown_imprint={
            br: imprint_summary(imprint(grown[br], eps[br], eps[other[br]]), everything) for br in BRANCHES})
        del grown
        for step in STEPS:
            layers = {br: load(br, step) for br in BRANCHES}
            masks, files = effective_masks(root, seed, step, layers)
            result["divergence_files"].update(files)
            corr, act_check = None, None
            if seed in acts:
                with np.load(acts[seed][0] / f"step{step:06d}.npz") as fh:
                    z = {k: fh[k] for k in fh.files}
                if z["cross_p"].shape != (n_layers, n, n):
                    raise ValueError(f"seed {seed} step {step}: acts arrays of shape {z['cross_p'].shape}")
                fits, corr, act_check = acts_checks(z, n_layers)
                if act_check["diag_max_abs"] > DIAG_TOL or act_check["residual_mean_rel_max"] > DIAG_TOL:
                    raise ValueError(f"seed {seed} step {step}: activation passes disagree {act_check}")
                raw = np.stack([fit["pass1_corr_raw"] for fit in fits])
                del z
            rng = np.random.default_rng(RNG_SEED)
            summary, arr = step_statistics(trunk, layers["center"], layers["center_rep"], masks, corr, rng, N_PERM)
            summary["acts_check"] = act_check
            if corr is not None:
                summary["raw_corr_d"] = {k: describe(raw, masks[k]) for k in ("common", "atrophy")}
                arr["raw_corr_d"] = raw
            summary["imprint"] = {}
            for br in BRANCHES:
                imp = imprint(layers[br], eps[br], eps[other[br]])
                summary["imprint"][br] = {k: imprint_summary(imp, masks[k]) for k in ("common", "atrophy")}
                arr |= {f"imprint_{br}_{k}": v for k, v in imp.items()}
            sres["steps"][str(step)] = summary
            arrays |= {f"seed{seed}_step{step}_{k}": v for k, v in arr.items()}
            arrays |= {f"seed{seed}_step{step}_mask_{k}": v for k, v in masks.items()}
            print(f"seed {seed} step {step}: done, elapsed {time.monotonic() - start:.1f}s", flush=True)
        result["seeds"][str(seed)] = sres
    result["decision"] = decide(result)
    result["outputs"] = {"pairs.npz": write_npz(out / "pairs.npz", arrays)}
    result["elapsed_seconds"] = round(time.monotonic() - start, 1)
    result["ended_utc"] = _now()
    write_json(out / "result.json", result)
    print(result["decision"]["statement"], flush=True)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("acts", help="GPU: activation moments of one seed")
    a.add_argument("--root", type=Path, default=ROOT)
    a.add_argument("--gains", type=Path, default=GAINS, help="2e run holding seed{s}/docs.npz (default: %(default)s)")
    a.add_argument("--seed", type=int, required=True, choices=SEEDS)
    a.add_argument("--out", type=Path, required=True, help="new directory")
    a.add_argument("--batch", type=int, default=32, help="documents per forward batch (default: %(default)s)")
    b = sub.add_parser("analyze", help="CPU: weights, permutation null, statement")
    b.add_argument("--root", type=Path, default=ROOT)
    b.add_argument("--acts", type=Path, nargs="*", default=[], help="acts output directories (one per seed)")
    b.add_argument("--out", type=Path, required=True, help="new directory")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"--out exists: {args.out}")
    if args.cmd == "acts":
        if not torch.cuda.is_available() or os.getenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
            raise SystemExit("need CUDA without a TF32 override")
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        torch.set_float32_matmul_precision("highest")
        run_acts(args.root.resolve(), args.gains.resolve(), args.out, args.seed, torch.device("cuda"), args.batch)
    else:
        torch.set_num_threads(max(1, len(os.sched_getaffinity(0))))
        run_analyze(args.root.resolve(), args.acts, args.out)


if __name__ == "__main__":
    main()
