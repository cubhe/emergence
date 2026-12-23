#!/usr/bin/env python
"""Phase 0b 2k (docs/PLAN.md): the loss cost of merging a pair of FFN neurons into one (Q2 / P1 calibration).

Subcommands
  run      (GPU, one seed) For the pairs of PLAN 2k, fit the merged neuron (src/emergence/merge.py) on the
           screening fold (rho_screen) and, independently, on the fitting fold (the merged unit used below and
           rho_fit), then on the evaluation documents replace the pair by the merged unit (merge) or by the two
           neurons' mean activations (ablate) in its layer, rerun the later blocks and the head, and record the
           per-document mean NLL change over targets 1..511. fp32, no TF32. Output: <out>/pairs.npz, <out>/result.json.
  analyze  (CPU) Statistics and the registered statements of 2k from the run directories of both seeds.

Documents: the 2e documents (2048 x 512 tokens, held out from every training stream). Fold of document i: i mod 3
(0 screening, 1 fitting, 2 evaluation); evaluation uses the first N_EVAL documents of fold 2. Every input
position 0..510 of the screening and fitting folds enters the fits.

Pair sets (layer-wise; parents j are trunk neurons, copies j and j + n in the split models):
  sib    center (A) at 15259: copies (j, j + n) of N_MAIN parents per layer drawn without replacement from the
         effective pairs (2c, FineWeb-Edu divergence file) with default_rng([seed, 15259, layer]).
  nnA    A at 15259, for the same parents: (j, k), k the neuron of the same layer with the largest activation
         correlation with copy j on the screening fold, k not in {j, j + n}, the pair (j, k) valid.
  randA  A at 15259, first N_SIDE sampled parents: (j, k), k uniform over the same candidates as nnA.
  nnE    E at 15259, same parents: old unit j and its nearest valid neuron k != j (old or new units); parents
         whose unit j is not active (activation rate < 1%) in E are skipped.
  sibR   center_rep (R) at 15259: copies of the first N_SIDE sampled parents that are also effective in R.
  sib10682, sib5341   A at that step: copies of the first N_SIDE sampled parents effective at that step.
  zero   A at the growth step (4578, copies identical): copies of the first N_ZERO sampled parents. Check: rho_fit
         <= ZERO_RHO and |merge cost| <= ZERO_TOL for every pair, else the run stops.
A control pair (j, k) is valid when both activation rates are >= 1% and min(s_j, s_k) / (s_j + s_k) >= 0.2, s = |v|
std(a), all on the screening fold (the 2c effectiveness rule).
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
from p0b_diffdep import divergence_path, head_nll, load_masks  # noqa: E402
from emergence import merge as mg  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402

ROOT, GAINS = pd.ROOT, pd.GAINS
SEEDS, FINAL, GROWN = (0, 1), 15259, 4578
EARLY = (10682, 5341)
N_EVAL, N_MAIN, N_SIDE, N_ZERO = 128, 128, 64, 16    # 2026-12-23: 256 / 256 cut before the full run (PLAN 2k)
FREQ_MIN, SECONDARY_MIN = 0.01, 0.2
ZERO_RHO, ZERO_TOL = 1e-5, 1e-6
FORWARD_TOL = 1e-4             # evaluation documents: clean NLL against the stored 2e NLL of the same checkpoint
BATCH = 32
SOURCES = ("scripts/p0b_direction.py", "scripts/p0b_gain_scores.py", "scripts/p0b_gain_stats.py",
           "scripts/p0b_diffdep.py", "scripts/analyze_p0b.py", "src/emergence/merge.py", "src/emergence/model.py")


def provenance() -> dict:
    head, modified = pd.git_state()
    return dict(script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
                git_head=head, git_modified=modified, source_sha256={s: gs.sha256(REPO / s) for s in SOURCES},
                started_utc=pd._now(), slurm_job_id=pd.os.getenv("SLURM_JOB_ID"), python=sys.version,
                numpy=np.__version__, torch=torch.__version__)


def folds(n_docs: int, n_eval: int) -> dict:
    idx = np.arange(n_docs)
    ev = idx[idx % 3 == 2][:n_eval]
    if len(ev) != n_eval:
        raise ValueError("not enough evaluation documents")
    return dict(screen=idx[idx % 3 == 0], fit=idx[idx % 3 == 1], eval=ev)


def load_model(root, seed, branch, step, signature, device):
    ck, digest = pd.load_checkpoint(root, seed, branch, step, signature)
    model = Transformer(ModelConfig(**ck["model_cfg"]))
    model.load_state_dict(ck["model"])
    del ck
    return model.to(device).eval().requires_grad_(False), digest


def ffn_weights(model, layer):
    """Input weights with bias (m, d + 1) and output weights (m, d) of every neuron of a layer."""
    w1, b1, w2 = model.blocks[layer].ffn.weights()
    return torch.cat([w1, b1[:, None]], 1), w2.T.contiguous()


@torch.no_grad()
def ffn_inputs(model, tokens: np.ndarray, device, batch: int = BATCH) -> list:
    """Per layer, [LN2(x), 1] at every input position (N * (L - 1), d + 1) of the documents."""
    out = [[] for _ in model.blocks]
    for start in range(0, len(tokens), batch):
        ids = torch.as_tensor(tokens[start:start + batch], dtype=torch.long, device=device)
        x = model.embed(ids[:, :-1])
        for layer, blk in enumerate(model.blocks):
            x = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
            xn = blk.ln2(x)
            out[layer].append(mg.with_bias(xn).flatten(0, 1))
            x = x + blk.ffn(xn)
    return [torch.cat(o) for o in out]


@torch.no_grad()
def unit_stats(x: torch.Tensor, u: torch.Tensor, v: torch.Tensor, chunk: int = 65536) -> dict:
    """Activation rate, std, s = |v| std and the correlation matrix of all neurons of a layer on tokens x. Two
    passes: the mean, then the covariance of centred activations (no cancellation of large means)."""
    m = u.shape[0]
    s1 = torch.zeros(m, dtype=torch.float64, device=x.device)
    s2 = torch.zeros(m, m, dtype=torch.float64, device=x.device)
    pos = torch.zeros(m, dtype=torch.float64, device=x.device)
    for i in range(0, len(x), chunk):
        a = F.gelu(x[i:i + chunk] @ u.T)
        s1 += a.sum(0, dtype=torch.float64)
        pos += (a > 0).double().sum(0)
    n = len(x)
    mean = s1 / n
    mean32 = mean.float()
    for i in range(0, len(x), chunk):
        a = F.gelu(x[i:i + chunk] @ u.T) - mean32
        s2 += (a.T @ a).double()
    cov = s2 / n
    std = cov.diagonal().clamp_min(0).sqrt()
    corr = (cov / torch.outer(std, std)).clamp(-1, 1)
    s = v.double().norm(dim=1) * std
    return dict(freq=(pos / n).cpu().numpy(), std=std.cpu().numpy(), s=s.cpu().numpy(), corr=corr.cpu().numpy())


def valid_partner(st: dict, j: int) -> np.ndarray:
    s = st["s"]
    with np.errstate(invalid="ignore", divide="ignore"):
        secondary = np.minimum(s[j], s) / (s[j] + s)
    return (st["freq"] >= FREQ_MIN) & (st["freq"][j] >= FREQ_MIN) & (secondary >= SECONDARY_MIN) & np.isfinite(st["corr"][j])


def nearest(st: dict, j: int, exclude) -> int:
    ok = valid_partner(st, j)
    ok[list(exclude)] = False
    if not ok.any():
        return -1
    c = np.where(ok, st["corr"][j], -np.inf)
    return int(np.argmax(c))


def sample_parents(masks: np.ndarray, seed: int, k: int) -> list:
    out = []
    for layer, m in enumerate(masks):
        idx = np.flatnonzero(m)
        out.append(np.random.default_rng([seed, FINAL, layer]).permutation(idx)[:k])
    return out


def shift_terms(dz: torch.Tensor, p: torch.Tensor, labels: torch.Tensor) -> tuple:
    """NLL change and KL(p || p') for logits shifted by -dz (z' = z - dz), from the clean probabilities p (rows,
    V) and dz (rows, V). With m = E_p[dz], u = dz - m and f(u) = expm1(-u) + u >= 0,
        KL = log1p(E_p[f(u)]),  NLL' - NLL = dz_y - m + KL
    (E_p[u] = 0, so E_p[expm1(-u)] = E_p[f(u)]). f is evaluated by its series u^2 (1/2 - u/6 + u^2/24) for
    |u| < 1e-2, so the sum has no cancellation and keeps relative precision in float32 when dz is tiny.
    Returns float64 per row."""
    p = p / p.sum(-1, keepdim=True)
    m = (p * dz).sum(-1)
    u = dz - m[:, None]
    small = u.abs() < 1e-2
    f = torch.where(small, u * u * (0.5 - u / 6 + u * u / 24), torch.expm1(-u) + u)
    kl = torch.log1p((p * f).sum(-1).double())
    return dz.gather(1, labels[:, None])[:, 0].double() - m.double() + kl, kl


@torch.no_grad()
def eval_costs(model, tokens: np.ndarray, merges: list, reference: np.ndarray, device, batch: int = BATCH,
               head_rows: int = 2048):
    """Per-document mean NLL change and mean KL(clean || changed) (each merges x documents) of each replacement;
    merges: dicts with layer and kind ('merge': up, uq, vp, vq, us, vs, c; 'ablate': up, uq, vp, vq, mean_p,
    mean_q), tensors on device. Also the clean-forward check against the stored 2e NLL."""
    by_layer = {}
    for i, m in enumerate(merges):
        by_layer.setdefault(m["layer"], []).append(i)
    d_nll = np.zeros((len(merges), len(tokens)))
    d_kl = np.zeros((len(merges), len(tokens)))
    check = []
    weight = model.embed.weight
    for start in range(0, len(tokens), batch):
        sl = slice(start, start + batch)
        ids = torch.as_tensor(tokens[sl], dtype=torch.long, device=device)
        labels = ids[:, 1:]
        flat = labels.reshape(-1)
        x = model.embed(ids[:, :-1])
        cache = []
        for blk in model.blocks:
            x = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
            xn = blk.ln2(x)
            y = blk.ffn(xn)
            cache.append((x, mg.with_bias(xn), y))
            x = x + y
        clean = head_nll(model, x, labels)
        check.append(np.abs(clean.cpu().numpy().astype(np.float64) - reference[sl]))
        hid = model.ln_f(x).flatten(0, 1)
        probs = torch.empty((len(flat), len(weight)), device=device)
        for i in range(0, len(flat), head_rows):
            probs[i:i + head_rows] = torch.softmax(F.linear(hid[i:i + head_rows], weight), -1)
        shape = labels.shape
        for layer, items in by_layer.items():
            xm, xt, y = cache[layer]
            for i in items:
                m = merges[i]
                if m["kind"] == "merge":
                    dy = mg.merge_delta(xt, m["up"], m["uq"], m["vp"], m["vq"], m["us"], m["vs"], m["c"])
                else:
                    dy = mg.ablate_delta(xt, m["up"], m["uq"], m["vp"], m["vq"], m["mean_p"], m["mean_q"])
                h = xm + y + dy
                for blk in model.blocks[layer + 1:]:
                    h = blk(h, model.rope_cos, model.rope_sin)
                dh = hid - model.ln_f(h).flatten(0, 1)            # z' = z - W dh
                nll = torch.empty(len(flat), dtype=torch.float64, device=device)
                kl = torch.empty_like(nll)
                for r in range(0, len(flat), head_rows):
                    rows = slice(r, r + head_rows)
                    nll[rows], kl[rows] = shift_terms(F.linear(dh[rows], weight), probs[rows], flat[rows])
                d_nll[i, sl] = nll.view(shape).mean(1).cpu().numpy()
                d_kl[i, sl] = kl.view(shape).mean(1).cpu().numpy()
    d = np.concatenate(check)
    return d_nll, d_kl, dict(mean_abs=float(d.mean()), max_abs=float(d.max()))


def build_set(name, layer_pairs, model, xs_screen, xs_fit, iters):
    """Fit every pair of a set on both folds; layer_pairs: per layer list of (parent, p, q)."""
    rows, merges = [], []
    for layer, pairs in enumerate(layer_pairs):
        if not len(pairs):
            continue
        u, v = ffn_weights(model, layer)
        p = torch.as_tensor([pq[1] for pq in pairs], device=u.device)
        q = torch.as_tensor([pq[2] for pq in pairs], device=u.device)
        batch = mg.PairBatch(u[p], u[q], v[p], v[q])
        scr = mg.fit(xs_screen[layer], batch, iters=iters)
        fit = mg.fit(xs_fit[layer], batch, iters=iters)
        for i, (parent, pp, qq) in enumerate(pairs):
            sec = float(scr["secondary"][i])
            valid = bool(min(float(scr["freq_p"][i]), float(scr["freq_q"][i])) >= FREQ_MIN and sec >= SECONDARY_MIN)
            rows.append(dict(set=name, layer=layer, parent=int(parent), p=int(pp), q=int(qq),
                             rho_screen=float(scr["rho"][i]), rho_screen_start=float(scr["rho_start"][i]),
                             rho_fit=float(fit["rho"][i]), rho_fit_start=float(fit["rho_start"][i]),
                             start=int(fit["start"][i]), corr_screen=pd._num(scr["corr"][i]),
                             secondary_screen=pd._num(sec), valid_screen=valid, cos_v=pd._num(scr["cos_v"][i]),
                             rho_svd_screen=pd._num(scr["rho_svd"][i]), rho_svd_fit=pd._num(fit["rho_svd"][i]),
                             tr_cov_fit=pd._num(fit["tr_cov"][i])))
            common = dict(layer=layer, up=batch.up[i], uq=batch.uq[i], vp=batch.vp[i], vq=batch.vq[i])
            merges.append(common | dict(kind="merge", us=fit["u"][i], vs=fit["v"][i], c=fit["c"][i]))
            merges.append(common | dict(kind="ablate", mean_p=fit["mean_p"][i], mean_q=fit["mean_q"][i]))
    return rows, merges


PARTS = ("A1", "A2", "A3", "R", "E", "early")


def run(root, gains, out, seed, device, part, n_eval=N_EVAL, n_main=N_MAIN, n_side=N_SIDE, iters=mg.ITERS):
    """One part of one seed: A1 (sib), A2 (nnA), A3 (randA), R (sibR), E (nnE) or early (sib10682, sib5341,
    zero)."""
    if part not in PARTS:
        raise ValueError(f"unknown part {part!r}")
    t0 = time.monotonic()
    out.mkdir(parents=True, exist_ok=False)
    result = dict(version=2, complete=False, seed=seed, part=part, settings=dict(
        n_eval=n_eval, n_main=n_main, n_side=n_side, n_zero=N_ZERO, iters=iters, lr=mg.LR, chunk=mg.CHUNK,
        freq_min=FREQ_MIN, secondary_min=SECONDARY_MIN, zero_rho=ZERO_RHO, zero_tol=ZERO_TOL,
        forward_tol=FORWARD_TOL, dtype="float32", tf32=False), provenance=provenance(), checkpoints={},
        forward_checks={}, sets={})
    meta, docs = gst.load_seed(gains / f"seed{seed}", seed)
    tokens = docs["tokens"]
    fo = folds(len(tokens), n_eval)
    signature = pd.data_signature(root, seed)
    rows, arrays = [], {}

    def log(msg):
        print(f"seed {seed} {part} {time.monotonic() - t0:7.1f}s {msg}", flush=True)

    def model_at(branch, step):
        model, dig = load_model(root, seed, branch, step, signature, device)
        result["checkpoints"][f"{branch}_{step}"] = dig
        return model

    def evaluate(model, branch, step, merges, tag):
        _, losses, _ = gst.load_step(gains / f"seed{seed}", meta, step)
        costs, kls, check = eval_costs(model, tokens[fo["eval"]], merges, losses[branch][fo["eval"]], device)
        result["forward_checks"][f"{branch}_{step}_{tag}"] = check
        if check["mean_abs"] > FORWARD_TOL:
            raise RuntimeError(f"{branch} {step}: clean NLL differs from 2e: {check}")
        return costs, kls

    def do_set(name, layer_pairs, model, branch, step, xs, xf):
        set_rows, merges = build_set(name, layer_pairs, model, xs, xf, iters)
        log(f"{name}: fitted {len(set_rows)} pairs")
        costs, kls = evaluate(model, branch, step, merges, name)
        if costs.shape[0] != 2 * len(set_rows):
            raise RuntimeError("merge / ablate rows do not match the pairs")
        arrays[f"{name}_merge"], arrays[f"{name}_ablate"] = costs[0::2], costs[1::2]
        arrays[f"{name}_merge_kl"], arrays[f"{name}_ablate_kl"] = kls[0::2], kls[1::2]
        rows.extend(set_rows)
        result["sets"][name] = dict(n=len(set_rows), per_layer=np.bincount(
            [r["layer"] for r in set_rows], minlength=len(model.blocks)).tolist())
        pd.write_json(out / "result.json", result | dict(rows=rows))
        log(f"{name}: {len(set_rows)} pairs")
        return (costs, kls), set_rows

    def inputs(model):
        return ffn_inputs(model, tokens[fo["screen"]], device), ffn_inputs(model, tokens[fo["fit"]], device)

    # effective masks and the sampled parents (every part draws the same parents). Each divergence file must be
    # newer than its checkpoint and carry the checkpoint's |v| for both copies (p0b_diffdep.load_masks).
    result["divergence_files"] = {}

    def divergence(branch, step):
        ck = gs.checkpoint_path(root, seed, branch, step)
        lay = pd.ffn_arrays(torch.load(ck, map_location="cpu", weights_only=True, mmap=True))
        norms = np.stack([np.linalg.norm(v, axis=1) for _, _, v in lay])
        nn = norms.shape[1] // 2
        path = divergence_path(root, seed, branch, step)
        eff, _ = load_masks(path, ck, len(lay), nn, norms)
        with np.load(path) as fh:
            d = fh["D"]
        result["divergence_files"][f"{branch}_{step}"] = dict(path=str(path), sha256=gs.sha256(path))
        return eff, d, nn

    masks = {}
    masks["center"], arrays["D_center_15259"], n = divergence("center", FINAL)
    masks["center_rep"], _, n_rep = divergence("center_rep", FINAL)
    if n_rep != n:
        raise ValueError("center and center_rep differ in width")
    parents = sample_parents(masks["center"], seed, n_main)
    n_layers = len(parents)
    arrays["eff_center_15259"], arrays["eff_center_rep_15259"] = masks["center"], masks["center_rep"]
    arrays["parents_main"] = np.stack(parents) if len({len(p) for p in parents}) == 1 else np.zeros(0)

    if part in ("A1", "A2", "A3"):
        model = model_at("center", FINAL)
        xs, xf = inputs(model)
        log("A inputs")
        sib, nna, rnd = [], [], []
        for layer in range(n_layers):
            u, v = ffn_weights(model, layer)
            st = unit_stats(xs[layer], u, v)
            rng = np.random.default_rng([seed, FINAL, layer, 1])
            sib.append([(j, j, j + n) for j in parents[layer]])
            nna.append([])
            for j in parents[layer]:
                k = nearest(st, j, (j, j + n))
                if k >= 0:
                    nna[-1].append((j, j, k))
            rnd.append([])
            for j in parents[layer][:n_side]:
                ok = valid_partner(st, j)
                ok[[j, j + n]] = False
                if ok.any():
                    k = int(rng.choice(np.flatnonzero(ok)))
                    rnd[-1].append((j, j, k))
        if part == "A1":
            do_set("sib", sib, model, "center", FINAL, xs, xf)
        elif part == "A2":
            do_set("nnA", nna, model, "center", FINAL, xs, xf)
        else:
            do_set("randA", rnd, model, "center", FINAL, xs, xf)

    elif part == "R":
        model = model_at("center_rep", FINAL)
        xs, xf = inputs(model)
        lp = [[(j, j, j + n) for j in parents[l][masks["center_rep"][l][parents[l]]][:n_side]] for l in range(n_layers)]
        do_set("sibR", lp, model, "center_rep", FINAL, xs, xf)

    elif part == "E":
        model = model_at("E", FINAL)
        xs, xf = inputs(model)
        lp = []
        for layer in range(n_layers):
            u, v = ffn_weights(model, layer)
            st = unit_stats(xs[layer], u, v)
            lp.append([])
            for j in parents[layer]:
                if st["freq"][j] < FREQ_MIN:
                    continue
                k = nearest(st, j, (j,))
                if k >= 0:
                    lp[-1].append((j, j, k))
        do_set("nnE", lp, model, "E", FINAL, xs, xf)

    else:
        for step in EARLY:
            model = model_at("center", step)
            eff, arrays[f"D_center_{step}"], _ = divergence("center", step)
            xs, xf = inputs(model)
            lp = [[(j, j, j + n) for j in parents[l][eff[l][parents[l]]][:n_side]] for l in range(n_layers)]
            do_set(f"sib{step}", lp, model, "center", step, xs, xf)
            del model, xs, xf
            torch.cuda.empty_cache()
        model = model_at("center", GROWN)
        xs, xf = inputs(model)
        lp = [[(j, j, j + n) for j in parents[l][:N_ZERO]] for l in range(n_layers)]
        (costs, kls), set_rows = do_set("zero", lp, model, "center", GROWN, xs, xf)
        rho_max = max(abs(r["rho_fit"]) for r in set_rows)
        cost_max = float(np.abs(costs[0::2].mean(1)).max())
        kl_max = float(np.abs(kls[0::2].mean(1)).max())
        result["zero_check"] = dict(rho_fit_abs_max=rho_max, merge_cost_abs_max=cost_max, merge_kl_abs_max=kl_max,
                                    passed=bool(rho_max <= ZERO_RHO and cost_max <= ZERO_TOL and kl_max <= ZERO_TOL))
        pd.write_json(out / "result.json", result | dict(rows=rows))
        if not result["zero_check"]["passed"]:
            raise SystemExit(f"growth-step zero check failed: {result['zero_check']}")

    keys = ("layer", "parent", "p", "q", "rho_screen", "rho_screen_start", "rho_fit", "rho_fit_start", "start",
            "corr_screen", "secondary_screen", "valid_screen", "cos_v", "rho_svd_screen", "rho_svd_fit", "tr_cov_fit")
    arrays["row_set"] = np.array([r["set"] for r in rows])
    ints = ("layer", "parent", "p", "q", "start")
    for k in keys:
        if k in ints:
            arrays[f"row_{k}"] = np.array([r[k] for r in rows], dtype=np.int64)
        elif k == "valid_screen":
            arrays[f"row_{k}"] = np.array([r[k] for r in rows], dtype=bool)
        else:
            arrays[f"row_{k}"] = np.array([np.nan if r[k] is None else r[k] for r in rows], dtype=np.float64)
    arrays["eval_docs"] = fo["eval"]
    result["outputs"] = {"pairs.npz": pd.write_npz(out / "pairs.npz", arrays)}
    result.update(complete=True, elapsed_seconds=time.monotonic() - t0, ended_utc=pd._now(),
                  max_memory_bytes=torch.cuda.max_memory_allocated() if device.type == "cuda" else None)
    pd.write_json(out / "result.json", result | dict(rows=rows))
    log("complete")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("run")
    a.add_argument("--root", type=Path, default=ROOT)
    a.add_argument("--gains", type=Path, default=GAINS)
    a.add_argument("--seed", type=int, required=True, choices=SEEDS)
    a.add_argument("--part", required=True, choices=PARTS)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--n-eval", type=int, default=N_EVAL, help="dry runs only")
    a.add_argument("--n-main", type=int, default=N_MAIN, help="dry runs only")
    a.add_argument("--n-side", type=int, default=N_SIDE, help="dry runs only")
    a.add_argument("--iters", type=int, default=mg.ITERS, help="dry runs only")
    b = sub.add_parser("analyze")
    b.add_argument("--runs", type=Path, nargs="+", required=True)
    b.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    if args.cmd == "run":
        if not torch.cuda.is_available() or pd.os.getenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
            raise RuntimeError("need CUDA without a TF32 override")
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        torch.set_float32_matmul_precision("highest")
        run(args.root, args.gains, args.out, args.seed, torch.device("cuda"), args.part, args.n_eval,
            args.n_main, args.n_side, args.iters)
    else:
        import p0b_merge_analyze as ma
        ma.run_analyze(args.runs, args.out)


if __name__ == "__main__":
    main()
