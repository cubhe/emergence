#!/usr/bin/env python
"""Phase 0b 2j (docs/PLAN.md): does the direction of copy-pair differentiation follow the most unstable mode of
the split's antisymmetric curvature?

Theory (src/emergence/splitmode.py). Right after a function-preserving split of parent i, in the antisymmetric
coordinates theta = (delta, e), delta = [w1 - w2, b1 - b2] / 2 and e = (v1 - v2) / 2, the exact Hessian of the
mean next-token loss is H_i = [[S_i, 2 J_i^T], [2 J_i, 0]] (S_i: the splitting matrix of Liu et al. 2019); it is
indefinite whenever J_i != 0. With AdamW linearised at the trunk's second moments, theta follows
d theta / d(eta t) = -(P_i H_i + Lam) theta, similar to the symmetric A_i = K_i H_i K_i + Lam, K_i = P_i^(1/2).
The smallest eigenpair (lambda_i, u_i) of A_i gives the predicted direction m_i = K_i u_i: input part m_w
(d + 1), output part m_v (d).

Subcommands
  modes    (GPU, one seed) trunk (B, step 4578) on the 2e documents (2048 x 512 tokens, every position),
           fp32 without TF32; documents ordered even-index first so that the two halves are contiguous.
           Per layer: batched Lanczos (k = 160, full reorthogonalisation) for A_i on all documents (4 lowest
           Ritz pairs, largest Ritz value, residual), for A_i on each half (lowest pair; reliability), and for
           S_i (lowest pair, largest value). Linear response of each branch: r_i = -2 P_up J_i^T e0_i, the
           initial velocity d delta / d(eta t) for e0 = (v_j - v_{j+n}) / 2 of the grown checkpoint (center,
           center_rep). Output: <out>/modes.npz, <out>/result.json.
  analyze  (CPU) observed copy differences dw = [w_j - w_{j+n}, b_j - b_{j+n}], dv = v_j - v_{j+n} of center
           (A) and center_rep (R) at 5341, 10682, 15259 on the parents effective in both branches (2g masks),
           against the predictions. Output: <out>/result.json.

Statistics per parent (2j). theta space: c_w = cos(dw, m_w), c_v = cos(dv, m_v), S_m = c_w c_v (invariant to
swapping the copy labels and to the sign of u_i); perp: each side minus its own trunk parent's [w, b] (input)
and v (output) direction, S_m_perp. Whitened (the metric of A_i): c_wy = cos(dw / k_l, u_w), c_vy = cos(dv / k_e,
u_v), S_m_y = c_wy c_vy. Unsigned |c| are inflated on true pairs by the parent-specific Adam preconditioner even
for curvature-free modes (Carbon R2j), so the statement uses the signed S_m_perp and S_m_y; the unsigned values,
a curvature-free baseline m_rand = K_i xi_i, the bias-free input cosine and the Liu baseline |cos(dw, s_i)| are
descriptive. Null: within each layer, parent j's observation against parent pi(j)'s prediction, pi a
derangement; 1,000 derangements from default_rng(0) per seed, branch and step, layers in order (layers with
fewer than two parents skipped); pooled median; one-sided p = share of permutation medians >= the observed one.
center_data (D, 2i) is evaluated the same way on the parents effective in A, R and D (descriptive).
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
from emergence import splitmode as sm  # noqa: E402

ROOT, GAINS = pd.ROOT, pd.GAINS
SEEDS, BRANCHES, STEPS, FINAL = pd.SEEDS, pd.BRANCHES, pd.STEPS, pd.FINAL
LANCZOS_K, N_LOW, LANCZOS_SEED = 160, 4, 0
RESID_TOL = 1e-3          # |A u - lambda u| / max(|lambda_low|, |lambda_high|): converged
CONVERGED_SHARE = 0.99    # per seed and layer, else that layer is not evaluable
N_PERM, RNG_SEED, ALPHA = 1000, 0, 0.01
BATCH, CHUNK = 16, 65536
SOURCES = ("scripts/p0b_direction.py", "scripts/p0b_gain_scores.py", "scripts/p0b_gain_stats.py",
           "src/emergence/splitmode.py", "src/emergence/model.py")
STATEMENT = {"yes": "分化方向与分裂时反对称曲率（含 Adam 预条件与权重衰减）的最不稳定模态一致（超出随机母体配对）",
             "partial": "部分统计量超出随机母体配对，未达登记判据",
             "no": "未见分化方向与最不稳定模态的超随机一致",
             "na": "不可评"}
PRED_STATS = ("S_m_perp", "S_m_y", "S_m", "abs_c_w", "abs_c_v", "abs_c_w_perp", "abs_c_v_perp", "abs_c_wy",
              "abs_c_vy", "abs_c_w_nobias", "abs_liu_w", "rand_abs_c_w", "rand_abs_c_v", "rand_S_m")
DECISION_STATS = ("S_m_perp", "S_m_y")
RAND_SEED = 1                 # curvature-free baseline xi ~ N(0, I), fresh default_rng(RAND_SEED) per seed


def provenance() -> dict:
    head, modified = pd.git_state()
    return dict(script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
                git_head=head, git_modified=modified, source_sha256={s: gs.sha256(REPO / s) for s in SOURCES},
                started_utc=pd._now(), slurm_job_id=pd.os.getenv("SLURM_JOB_ID"), python=sys.version,
                numpy=np.__version__, torch=torch.__version__)


# ----------------------------------------------------------------------------- modes (GPU)
def opt_states(ck: dict) -> dict:
    """Parameter name -> AdamW state of the checkpoint (one parameter per group, optim.build_optimizer)."""
    return {g["name"]: ck["opt"]["state"][g["params"][0]] for g in ck["opt"]["param_groups"]}


def grown_eps(root: Path, seed: int, signature: dict, trunk_layers: list) -> dict:
    """e0 per branch and layer, (n, d) float32, from the grown checkpoints; checks dw == 0 (2g)."""
    out = {}
    for br in BRANCHES:
        ck, _ = pd.load_checkpoint(root, seed, br, pd.grown_step(), signature)
        layers = pd.ffn_arrays(ck)
        out[br] = []
        for (w0, b0, v0), (w, b, v) in zip(trunk_layers, layers):
            n = len(w0)
            dv, dw = pd.copy_differences(w, b, v, n)
            if np.abs(dw).max() != 0.0:
                raise ValueError(f"{br}: input weights differ right after growth")
            out[br].append((dv / 2).astype(np.float32))
        del ck
    return out


def rel_resid(res: dict) -> np.ndarray:
    """|A u - lambda u| / max(|lambda_low|, |lambda_high|); 0 when both are 0 (operator identically 0)."""
    scale = np.maximum(np.abs(res["low"][:, 0]), np.abs(res["high"]))
    return np.divide(res["resid"], scale, out=np.zeros_like(res["resid"]), where=scale > 0)


def lanczos_np(res: dict) -> dict:
    return {k: (v.detach().cpu().numpy() if torch.is_tensor(v) else v) for k, v in res.items()}


def layer_modes(model, tok, layer: int, states: dict, oc: dict, eps0: dict, n_half_docs: int, per_doc: int,
                device) -> tuple:
    """All GPU work of one layer; returns (info, numpy arrays). Kept in a function so that the layer's
    LayerData (about 21 GB for 2,048 documents) and every view of it are released on return."""
    pre = f"blocks.{layer}.ffn."
    step = int(states[pre + "up_w.0"]["step"])
    k_l, k_e, lam_l, lam_e = (t.to(device) for t in sm.adam_preconditioner(
        states[pre + "up_w.0"]["exp_avg_sq"].float(), states[pre + "up_b.0"]["exp_avg_sq"].float(),
        states[pre + "down_w.0"]["exp_avg_sq"].float(), step, oc["beta2"], oc["eps"], oc["weight_decay"]))
    data, loss_sum = sm.collect_layer(model, tok, layer, BATCH)
    n, dl = data.D1.shape[1], data.X.shape[1]
    dim = dl + k_e.shape[1]
    rows = n_half_docs * per_doc
    info = dict(layer=layer, adam_step=step, mean_loss=loss_sum / (len(tok) * per_doc))
    full = lanczos_np(sm.lanczos(sm.adam_operator(data, k_l, k_e, lam_l, lam_e, CHUNK), n, dim, LANCZOS_K,
                                 device, seed=LANCZOS_SEED, n_low=N_LOW))
    half_vec, half_low = [], []
    for sl in (slice(0, rows), slice(rows, None)):   # G carries the full-sample scale: rescale to the half's mean
        h = data.rows(sl)
        r = lanczos_np(sm.lanczos(sm.adam_operator(h, k_l, k_e, lam_l, lam_e, CHUNK, h_scale=len(data.X) / len(h.X)),
                                  n, dim, LANCZOS_K, device, seed=LANCZOS_SEED, n_low=1))
        half_vec.append(r["vec_low"][0])
        half_low.append(r["low"][:, 0])
    liu = lanczos_np(sm.lanczos(lambda y: sm.s_mv(data, y, CHUNK), n, dl, LANCZOS_K, device,
                                seed=LANCZOS_SEED, n_low=1))
    resp = {}
    for br in BRANCHES:
        e0 = torch.as_tensor(eps0[br][layer], device=device)
        resp[br] = (-2.0 * (k_l ** 2) * sm.j_t_mv(data, e0, CHUNK)).cpu().numpy()
    rel, liu_rel = rel_resid(full), rel_resid(liu)
    info.update(resid_rel_max=float(rel.max()), converged_share=float((rel <= RESID_TOL).mean()),
                liu_converged_share=float((liu_rel <= RESID_TOL).mean()),
                neg_share=float((full["low"][:, 0] < 0).mean()),
                liu_neg_share=float((liu["low"][:, 0] < 0).mean()))
    vals = dict(A_low=full["low"], A_high=full["high"], A_resid_rel=rel, A_vec=full["vec_low"],
                A_half_vec=np.stack(half_vec), A_half_low=np.stack(half_low),
                S_low=liu["low"][:, 0], S_high=liu["high"], S_vec=liu["vec_low"][0],
                S_resid_rel=liu_rel, k_l=k_l.cpu().numpy(), k_e=k_e.cpu().numpy(),
                resp_center=resp["center"], resp_center_rep=resp["center_rep"])
    out = {}
    for key, val in vals.items():
        val = np.asarray(val)
        out[key] = val.astype(np.float32 if (val.dtype != np.float64 or key.endswith("vec")) else np.float64)
    return info, out


def run_modes(root: Path, gains: Path, out: Path, seed: int, device, docs: int | None = None) -> dict:
    start = time.monotonic()
    if pd.os.environ.get("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
        raise RuntimeError("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE=1 would enable TF32")
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.set_float32_matmul_precision("highest")
    folder = gains / f"seed{seed}"
    meta2e, z = gst.load_seed(folder, seed)
    tokens = z["tokens"]
    _, losses, _ = gst.load_step(folder, meta2e, pd.grown_step())
    signature = pd.data_signature(root, seed)
    out.mkdir(parents=True, exist_ok=False)
    ck, sha = pd.load_checkpoint(root, seed, "B", pd.grown_step(), signature)
    oc = ck["optim_cfg"]
    states = opt_states(ck)
    trunk_layers = pd.ffn_arrays(ck)
    model = pd.load_model(ck, device)
    fwd = pd.forward_check(model, tokens, losses["B"])
    del ck
    order = np.r_[np.arange(0, len(tokens), 2), np.arange(1, len(tokens), 2)]
    if docs:
        order = np.r_[np.arange(0, docs, 2), np.arange(1, docs, 2)]
    tok = tokens[order]
    n_half_docs = int((order % 2 == 0).sum())
    per_doc = tok.shape[1] - 1
    eps0 = grown_eps(root, seed, signature, trunk_layers)
    res = dict(kind="modes", version=1, seed=seed, n_docs=int(len(tok)), half_docs=[n_half_docs, len(tok) - n_half_docs],
               positions_per_doc=per_doc, lanczos_k=LANCZOS_K, n_low=N_LOW, lanczos_seed=LANCZOS_SEED,
               trunk_checkpoint=sha, forward_check=fwd, optim_cfg=oc, docs_sha256=meta2e["outputs"]["docs.npz"],
               device=torch.cuda.get_device_name(device) if device.type == "cuda" else "cpu",
               tf32=False, layers=[], seconds={}, **provenance())
    arrays = {}
    for layer in range(len(model.blocks)):
        t0 = time.monotonic()
        info, vals = layer_modes(model, tok, layer, states, oc, eps0, n_half_docs, per_doc, device)
        res["layers"].append(info)
        for key, val in vals.items():
            arrays.setdefault(key, []).append(val)
        if device.type == "cuda":
            torch.cuda.empty_cache()
        res["seconds"][str(layer)] = round(time.monotonic() - t0, 1)
        print(f"seed {seed} layer {layer}: {res['seconds'][str(layer)]}s {info}", flush=True)
    stacked = {k: np.stack(v) for k, v in arrays.items()}
    res["outputs"] = {"modes.npz": pd.write_npz(out / "modes.npz", stacked)}
    if device.type == "cuda":
        res["max_memory_allocated_gb"] = torch.cuda.max_memory_allocated(device) / 1e9
    res["elapsed_seconds"] = round(time.monotonic() - start, 1)
    res["ended_utc"] = pd._now()
    pd.write_json(out / "result.json", res)
    return res


# ----------------------------------------------------------------------------- analyze (CPU)
def unit(x: np.ndarray) -> np.ndarray:
    return pd.unit_rows(x.astype(np.float64))


def cos_matrix(obs: np.ndarray, pred: np.ndarray) -> np.ndarray:
    """(m, m) cosines: row j observation, column k prediction."""
    return unit(obs) @ unit(pred).T


def pair_matrices(obs: dict, pred: dict, trunk: tuple, idx: np.ndarray) -> dict:
    """Cosine matrices over the parents idx of one layer (row: observation of parent j, column: prediction of
    parent k). pred: w, v (theta space m = K u), uw, uv (u split into its input and output parts), kl, ke
    (preconditioner square roots), liu (s_i), rw, rv (curvature-free baseline K xi)."""
    w0, b0, v0 = trunk
    p0, q0 = np.c_[w0, b0][idx], v0[idx]
    dw, dv = obs["w"][idx], obs["v"][idx]
    P = {k: pred[k][idx] for k in ("w", "v", "uw", "uv", "kl", "ke", "liu", "rw", "rv")}
    cw, cv = cos_matrix(dw, P["w"]), cos_matrix(dv, P["v"])
    # perp: every vector minus its own trunk parent's direction (observation j: parent j; prediction k: parent k)
    cwp = cos_matrix(pd.project_out(dw, p0), pd.project_out(P["w"], p0))
    cvp = cos_matrix(pd.project_out(dv, q0), pd.project_out(P["v"], q0))
    # whitened: the observation in the metric of A_j (divided by its own K_j), against the raw u_k
    cwy, cvy = cos_matrix(dw / P["kl"], P["uw"]), cos_matrix(dv / P["ke"], P["uv"])
    rw, rv = cos_matrix(dw, P["rw"]), cos_matrix(dv, P["rv"])
    return dict(S_m_perp=cwp * cvp, S_m_y=cwy * cvy, S_m=cw * cv, abs_c_w=np.abs(cw), abs_c_v=np.abs(cv),
                abs_c_w_perp=np.abs(cwp), abs_c_v_perp=np.abs(cvp), abs_c_wy=np.abs(cwy), abs_c_vy=np.abs(cvy),
                abs_c_w_nobias=np.abs(cos_matrix(dw[:, :-1], P["w"][:, :-1])),
                abs_liu_w=np.abs(cos_matrix(dw, P["liu"])), rand_abs_c_w=np.abs(rw), rand_abs_c_v=np.abs(rv),
                rand_S_m=rw * rv)


def step_stats(trunk: list, obs_layers: list, preds: list, mask: np.ndarray, rng) -> dict | None:
    """Pooled observed medians and the derangement null for one seed, branch and step; layers with fewer than
    two parents in the mask are skipped (None when no layer is left)."""
    mats, perms, used = [], [], []
    for layer, (tr, ob, pr) in enumerate(zip(trunk, obs_layers, preds)):
        idx = np.flatnonzero(mask[layer])
        if len(idx) < 2:
            continue
        mats.append(pair_matrices(ob, pr, tr, idx))
        perms.append(pd.derangements(rng, len(idx), N_PERM))
        used.append(layer)
    if not mats:
        return None
    out = {"layers_used": used}
    for stat in PRED_STATS:
        observed = np.concatenate([np.diag(m[stat]) for m in mats])
        null = np.concatenate([m[stat][np.arange(p.shape[1])[None, :], p] for m, p in zip(mats, perms)], axis=1)
        summary, _ = pd.null_summary(observed, null)
        summary["layers"] = [pd._num(np.median(np.diag(m[stat]))) for m in mats]
        out[stat] = summary
    return out


def predictions(z: dict, layer: int, rng) -> dict:
    """Predicted directions of one layer: m = K u (lowest mode of A), u split, K, Liu's s, and the
    curvature-free baseline K xi (xi from rng)."""
    kl, ke = z["k_l"][layer].astype(np.float64), z["k_e"][layer].astype(np.float64)
    dl = kl.shape[1]
    u = z["A_vec"][layer, 0].astype(np.float64)
    xi = rng.standard_normal(u.shape)
    return {"w": kl * u[:, :dl], "v": ke * u[:, dl:], "uw": u[:, :dl], "uv": u[:, dl:], "kl": kl, "ke": ke,
            "liu": z["S_vec"][layer].astype(np.float64), "rw": kl * xi[:, :dl], "rv": ke * xi[:, dl:]}


def spearman(x: np.ndarray, y: np.ndarray):
    from scipy.stats import spearmanr
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3:
        return None
    return pd._num(spearmanr(x[ok], y[ok]).statistic)


def decide(per_seed: dict) -> str:
    """Registered statement (step 15259; both seeds, branches A and R)."""
    cells = [per_seed[s]["steps"][str(FINAL)][br] for s in SEEDS for br in BRANCHES]
    if any(c is None for c in cells):
        return "na"
    sig = lambda c, k: c[k]["p"] is not None and c[k]["p"] < ALPHA and c[k]["observed"] > 0
    if all(sig(c, k) for c in cells for k in DECISION_STATS):
        return "yes"
    if not any(sig(c, k) for c in cells for k in DECISION_STATS):
        return "no"
    return "partial"


def branch_obs(trunk: list, layers: list) -> list:
    out = []
    for (w0, _, _), (w, b, v) in zip(trunk, layers):
        dv, dw = pd.copy_differences(w, b, v, len(w0))
        out.append({"w": dw, "v": dv})
    return out


def effective_d(root: Path, seed: int, step: int, layers: list) -> tuple:
    """Effective parents of center_data at a step (its divergence file; |v| checked like 2g's masks)."""
    f = root / "runs/p0b" / f"seed{seed}" / "divergence" / f"center_data__step{step:06d}__{pd.PROBE}.npz"
    with np.load(f) as fh:
        z = {k: fh[k] for k in fh.files}
    norms = np.stack([np.linalg.norm(v, axis=1) for _, _, v in layers])
    n = norms.shape[1] // 2
    for key, want in (("vnorm_a", norms[:, :n]), ("vnorm_b", norms[:, n:])):
        if z[key].shape != want.shape or not np.allclose(z[key], want, rtol=pd.VNORM_RTOL, atol=0):
            raise ValueError(f"{f}: {key} does not match the checkpoint")
    return pd.analyze_p0b.effective(z), {str(f): gs.sha256(f)}


def half_reliability(z: dict, layer: int, mask: np.ndarray) -> dict:
    kl, ke = z["k_l"][layer], z["k_e"][layer]
    dl = kl.shape[1]
    h = [z["A_half_vec"][layer, i] for i in range(2)]          # stored (layer, half, n, dim)
    cw = pd.row_cos(kl * h[0][:, :dl], kl * h[1][:, :dl])[mask]
    cv = pd.row_cos(ke * h[0][:, dl:], ke * h[1][:, dl:])[mask]
    med = lambda x: pd._num(np.median(x)) if x.size else None
    return dict(abs_cos_m_w=med(np.abs(cw)), abs_cos_m_v=med(np.abs(cv)), S_m=med(cw * cv),
                abs_cos_u=med(np.abs(pd.row_cos(h[0], h[1])[mask])))


def run_analyze(root: Path, modes_dirs: list, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=False)
    res = dict(kind="analyze", version=2, steps=list(STEPS), n_perm=N_PERM, rng_seed=RNG_SEED, rand_seed=RAND_SEED,
               alpha=ALPHA, resid_tol=RESID_TOL, converged_share=CONVERGED_SHARE, seeds={}, **provenance())
    for d in modes_dirs:
        meta = pd.json.loads((d / "result.json").read_text())
        seed = meta["seed"]
        if str(seed) in res["seeds"]:
            raise ValueError(f"seed {seed} given twice")
        if gs.sha256(d / "modes.npz") != meta["outputs"]["modes.npz"]:
            raise ValueError(f"{d}: modes.npz hash mismatch")
        with np.load(d / "modes.npz") as fh:
            z = {k: fh[k] for k in fh.files}
        signature = pd.data_signature(root, seed)
        ck, sha = pd.load_checkpoint(root, seed, "B", pd.grown_step(), signature)
        if sha != meta["trunk_checkpoint"]:
            raise ValueError(f"{d}: trunk checkpoint differs from the one used by modes")
        trunk = pd.ffn_arrays(ck)
        del ck
        n_layers = len(trunk)
        evaluable = np.array([info["converged_share"] >= CONVERGED_SHARE for info in meta["layers"]])
        rng_rand = np.random.default_rng(RAND_SEED)
        preds = [predictions(z, layer, rng_rand) for layer in range(n_layers)]
        seed_res = dict(modes=str(d), evaluable_layers=evaluable.tolist(), layers=meta["layers"], steps={},
                        describe=dict(
                            lambda_min_quantiles=[np.quantile(z["A_low"][l, :, 0], [0.05, 0.5, 0.95]).tolist()
                                                  for l in range(n_layers)],
                            liu_lambda_min_quantiles=[np.quantile(z["S_low"][l], [0.05, 0.5, 0.95]).tolist()
                                                      for l in range(n_layers)],
                            neg_share=[float((z["A_low"][l, :, 0] < 0).mean()) for l in range(n_layers)],
                            liu_neg_share=[float((z["S_low"][l] < 0).mean()) for l in range(n_layers)],
                            eigengap_rel_median=[pd._num(np.median(
                                (z["A_low"][l, :, 1] - z["A_low"][l, :, 0]) / np.abs(z["A_low"][l, :, 0])))
                                for l in range(n_layers)],
                            pred_bias_energy_median=[pd._num(np.median(
                                preds[l]["w"][:, -1] ** 2 / (preds[l]["w"] ** 2).sum(1))) for l in range(n_layers)]))
        for step in STEPS:
            layers = {}
            for br in (*BRANCHES, "center_data"):
                ck, _ = pd.load_checkpoint(root, seed, br, step, signature)
                layers[br] = pd.ffn_arrays(ck)
                del ck
            masks, files = pd.effective_masks(root, seed, step, {b: layers[b] for b in BRANCHES})
            eff_d, files_d = effective_d(root, seed, step, layers["center_data"])
            mask = masks["common"] & evaluable[:, None]
            mask_d = mask & eff_d
            cell = {"n_common": int(masks["common"].sum()), "n_used": int(mask.sum()), "n_used_D": int(mask_d.sum()),
                    "describe": {}, "divergence_files": files | files_d}
            for br in (*BRANCHES, "center_data"):
                m = mask_d if br == "center_data" else mask
                obs = branch_obs(trunk, layers[br])
                cell[br] = step_stats(trunk, obs, preds, m, np.random.default_rng(RNG_SEED))
                desc = dict(obs_bias_energy_median=[pd._num(np.median(o["w"][m[l], -1] ** 2 / (o["w"][m[l]] ** 2).sum(1)))
                                                    if m[l].any() else None for l, o in enumerate(obs)])
                if br in BRANCHES:
                    other = BRANCHES[1 - BRANCHES.index(br)]
                    own = np.concatenate([pd.row_cos(o["w"], z[f"resp_{br}"][l])[m[l]] for l, o in enumerate(obs)])
                    oth = np.concatenate([pd.row_cos(o["w"], z[f"resp_{other}"][l])[m[l]] for l, o in enumerate(obs)])
                    div = root / "runs/p0b" / f"seed{seed}" / "divergence" / f"{br}__step{step:06d}__{pd.PROBE}.npz"
                    with np.load(div) as fh:
                        D = fh["D"]
                    liu_norm = lambda l: z["S_low"][l] / (np.abs(z["S_low"][l]) + np.abs(z["S_high"][l]))
                    desc.update(
                        linear_response_own_median=pd._num(np.median(own)) if own.size else None,
                        linear_response_other_median=pd._num(np.median(oth)) if oth.size else None,
                        spearman_lambda_D=[spearman(z["A_low"][l, :, 0][m[l]], D[l][m[l]]) for l in range(n_layers)],
                        spearman_liu_norm_D=[spearman(liu_norm(l)[m[l]], D[l][m[l]]) for l in range(n_layers)],
                        spearman_liu_raw_D=[spearman(z["S_low"][l][m[l]], D[l][m[l]]) for l in range(n_layers)])
                cell["describe"][br] = desc
            cell["half_reliability"] = [half_reliability(z, l, mask[l]) for l in range(n_layers)]
            seed_res["steps"][str(step)] = cell
            print(f"seed {seed} step {step}: done", flush=True)
        res["seeds"][str(seed)] = seed_res
    if all(str(s) in res["seeds"] for s in SEEDS):
        key = decide({s: res["seeds"][str(s)] for s in SEEDS})
        res["decision"] = dict(key=key, statement=STATEMENT[key])
    res["ended_utc"] = pd._now()
    pd.write_json(out / "result.json", res)
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("modes")
    a.add_argument("--root", type=Path, default=ROOT)
    a.add_argument("--gains", type=Path, default=GAINS)
    a.add_argument("--seed", type=int, required=True, choices=SEEDS)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--docs", type=int, default=None, help="dry runs only: first DOCS documents")
    b = sub.add_parser("analyze")
    b.add_argument("--root", type=Path, default=ROOT)
    b.add_argument("--modes", type=Path, nargs="+", required=True)
    b.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    if args.cmd == "modes":
        dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        run_modes(args.root, args.gains, args.out, args.seed, dev, args.docs)
    else:
        run_analyze(args.root, args.modes, args.out)


if __name__ == "__main__":
    main()
