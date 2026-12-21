"""Phase 0b: dependence on the copies' differential outputs (PLAN 2h). One GPU, one fresh output directory.

The clone-split models A (center) and R (center_rep) are intervened on the effective copy pairs (j, j + n)
of each step and branch (PLAN 2c: runs/p0b/seed*/divergence, analyze_p0b.effective); atrophied pairs are
left alone. Each condition acts in one FFN layer, or in all layers at once, and the layers after it are
recomputed. All four are written in subtractive form inside the FFN, so the down-projection bias stays:
with z the pre-activations, a = GELU(z), y = FFN(x) and the difference term T = (a1 - a2)(v1 - v2) / 2,
  a  difference removal     y - T
  b  input-side merge       y - [a1 v1 + a2 v2 - GELU((z1 + z2) / 2)(v1 + v2)]: one unit with the mean
                            input weights and bias and output v1 + v2, not refitted
  c  resampled difference   y - T + T', T' the same pair's term at the same position of another document,
                            taken from that document's clean forward. The other document is a seeded
                            cyclic order inside each fixed batch of the 2e order (no fixed point)
  d  random direction       y - T + |T| u, u uniform on the unit sphere of the residual (seeded per
                            layer and batch, shared by the one-layer and all-layer runs)
The forward follows p0b_gain_scores.score (fp32, no TF32, no autocast, the 2e documents: 2048 x 512
tokens, batches of 32, per-position NLL of targets 1..511). Statistics use targets 128..511. Before any
step, the growth checkpoints (all pairs, copies still identical) must give a mean absolute NLL change
<= 1e-6 under every condition, else the run stops. Per-position NLL (float32) goes to
<out>/seed<s>/<branch>_step<step>.npz, the summary to <out>/result.json.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
from analyze_p0b import effective  # noqa: E402
from p0b_divergence import split_parent_width  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402

GAINS = gs.ROOT / "runs/p0b_gains_20261220_226OT3"
BRANCHES = ("center", "center_rep")
STEPS = (15259, 10682, 5341)
PROBE = "probe_fineweb_edu_10M"
KINDS = ("a", "b", "c", "d")
CONTRASTS = ("a-c", "a-d")
FIRST_TARGET = 128
ZERO_TOL = 1e-6
REPRO_TOL = gst.JUMP_TOL          # clean forward against the stored 2e NLL of the same checkpoint
BATCH, HEAD_ROWS = 32, 2048       # as in p0b_gain_scores.score
RESAMPLE_SEED, DIRECTION_SEED = 0, 1
VNORM_RTOL = 1e-5                 # divergence-file |v| against the checkpoint, as in p0b_direction.py


class Pairs:
    """Effective copy pairs (j, j + n) of one split FFN layer and the output columns they use."""

    def __init__(self, ffn, n, mask, device):
        w2 = ffn.weights()[2]
        if w2.shape[1] != 2 * n or mask.shape != (n,):
            raise ValueError(f"FFN width {w2.shape[1]} and mask {mask.shape} do not fit parent width {n}")
        self.n = n
        self.idx = torch.as_tensor(np.flatnonzero(mask), dtype=torch.long, device=device)
        self.cols = torch.cat([self.idx, self.idx + n])
        self.half_dv = ((w2[:, self.idx] - w2[:, self.idx + n]) * 0.5).t().contiguous()   # (v1 - v2) / 2, [k, d]
        self.v_cols = w2[:, self.cols].t().contiguous()                                 # [v1; v2], [2k, d]

    def diff(self, h):
        return h[..., self.idx] - h[..., self.idx + self.n]


def intervene(kind, z, h, y, pairs, d_src=None, u=None):
    """FFN output after the intervention and the difference term T it acts on (both [..., d])."""
    removed = pairs.diff(h) @ pairs.half_dv
    if kind == "a":
        return y - removed, removed
    if kind == "b":
        # GELU of the full-width tensor, so that unchanged units see exactly the same computation
        zm = z.clone()
        mean = (z[..., pairs.idx] + z[..., pairs.idx + pairs.n]) * 0.5
        zm[..., pairs.idx] = mean
        zm[..., pairs.idx + pairs.n] = mean
        return y - (h - F.gelu(zm))[..., pairs.cols] @ pairs.v_cols, removed
    if kind == "c":
        return y - removed + d_src @ pairs.half_dv, removed
    if kind == "d":
        return y - removed + removed.norm(dim=-1, keepdim=True) * u, removed
    raise ValueError(f"unknown intervention {kind!r}")


def forward(model, x, start, pairs, kind=None, layers=(), d_src=None, noise=None, cache=None, acc=None):
    """Blocks start.. from the residual x entering block start; intervene at layers.

    Same operations as Block.forward and FFN.forward. cache collects each block's input residual and the
    pairs' activation differences; acc(layer, y, new, removed) sees every intervened FFN output."""
    for layer in range(start, len(model.blocks)):
        blk = model.blocks[layer]
        if cache is not None:
            cache["x"].append(x)
        x = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
        w1, b1, w2 = blk.ffn.weights()
        z = F.linear(blk.ln2(x), w1, b1)
        h = F.gelu(z)
        y = F.linear(h, w2, blk.ffn.down_b)
        if cache is not None:
            cache["d"].append(pairs[layer].diff(h))
        if layer in layers:
            new, removed = intervene(kind, z, h, y, pairs[layer], None if d_src is None else d_src[layer],
                                     None if noise is None else noise[layer])
            if acc is not None:
                acc(layer, y, new, removed)
            y = new
        x = x + y
    return x


def head_nll(model, x, labels):
    """Per-position NLL as in p0b_gain_scores.score: final LayerNorm, tied head over row chunks."""
    hidden = model.ln_f(x).flatten(0, 1)
    flat = labels.reshape(-1)
    loss = torch.empty(flat.shape, dtype=torch.float32, device=x.device)
    for i in range(0, len(flat), HEAD_ROWS):
        rows = slice(i, i + HEAD_ROWS)
        logits = F.linear(hidden[rows], model.embed.weight)
        loss[rows] = F.cross_entropy(logits, flat[rows], reduction="none")
        del logits
    return loss.view(labels.shape)


def batch_derangement(n_docs, batch, seed=RESAMPLE_SEED):
    """Source document of each document: a seeded cyclic order inside each fixed batch, no fixed point."""
    source = np.empty(n_docs, dtype=np.int64)
    for b, start in enumerate(range(0, n_docs, batch)):
        m = min(batch, n_docs - start)
        if m < 2:
            raise ValueError("a batch of one document has no other document to resample from")
        order = np.random.default_rng([seed, b]).permutation(m)
        source[start + order] = start + np.roll(order, -1)
    return source


def unit_noise(shape, layer, batch_index, device, seed=DIRECTION_SEED):
    """One direction per position, uniform on the unit sphere of the last dimension."""
    g = torch.Generator(device=device)
    g.manual_seed(int(np.random.SeedSequence([seed, layer, batch_index]).generate_state(1)[0]))
    u = torch.randn(shape, generator=g, device=device, dtype=torch.float32)
    return u / u.norm(dim=-1, keepdim=True)


def layer_sets(n_layers):
    return {f"L{l}": (l,) for l in range(n_layers)} | {"all": tuple(range(n_layers))}


@torch.no_grad()
def score_conditions(model, tokens, masks, n, device, batch=BATCH):
    """Per-position NLL [N, L - 1] of the clean model and of every condition, plus per-layer sums over
    the positions whose prediction is a target >= FIRST_TARGET: |y|^2, |T|^2, |change of y|^2, count."""
    model.eval()
    if (model.embed.weight.dtype != torch.float32 or torch.is_autocast_enabled()
            or tokens.min() < 0 or tokens.max() >= len(model.embed.weight)):
        raise ValueError("need fp32 weights, no autocast and valid token IDs")
    n_docs, length = tokens.shape
    pairs = [Pairs(blk.ffn, n, masks[l], device) for l, blk in enumerate(model.blocks)]
    sets = layer_sets(len(model.blocks))
    names = [f"{k}_{s}" for k in KINDS for s in sets]
    nll = {name: np.empty((n_docs, length - 1), dtype=np.float32) for name in ("clean", *names)}
    sums = {name: np.zeros((len(model.blocks), 4)) for name in names}
    source = batch_derangement(n_docs, batch)
    first = FIRST_TARGET - 1
    for b, start in enumerate(range(0, n_docs, batch)):
        sl = slice(start, start + batch)
        ids = torch.as_tensor(tokens[sl], dtype=torch.long, device=device)
        labels = ids[:, 1:]
        cache = {"x": [], "d": []}
        x = forward(model, model.embed(ids[:, :-1]), 0, pairs, cache=cache)
        nll["clean"][sl] = head_nll(model, x, labels).cpu().numpy()
        src = torch.as_tensor(source[sl] - start, device=device)
        d_src = [d[src] for d in cache["d"]]
        noise = [unit_noise(x.shape, l, b, device) for l in range(len(model.blocks))]
        for kind in KINDS:
            for s, layers in sets.items():
                name = f"{kind}_{s}"

                def acc(layer, y, new, removed, out=sums[name]):
                    for col, v in enumerate((y, removed, new - y)):
                        out[layer, col] += float(v[:, first:].double().square().sum())
                    out[layer, 3] += y[:, first:, 0].numel()

                x = forward(model, cache["x"][layers[0]], layers[0], pairs, kind, layers, d_src, noise, acc=acc)
                nll[name][sl] = head_nll(model, x, labels).cpu().numpy()
    for name, x in nll.items():
        if not np.isfinite(x).all():
            raise FloatingPointError(f"non-finite NLL under {name}")
    return nll, sums, source


def group_labels(tokens, freq):
    """2e distance groups (3) and training-frequency groups (4) of targets FIRST_TARGET.."""
    ppm = (freq * 1e6 / freq.sum())[tokens[:, 1:]]
    frequency = np.searchsorted([10, 100, 1000], ppm, side="right")
    k = FIRST_TARGET - 1
    return gst.distance_bins(tokens)[:, k:], frequency[:, k:]


def summarize(values, distance, frequency, weights):
    """Mean overall and per group, document-bootstrap intervals (Exp(1) weights), each group's share."""
    n_docs, total = len(values), float(values.sum())
    out = {}
    for field, labels, names in (("all", np.zeros_like(distance), ("all",)),
                                 ("distances", distance, gst.DISTANCES),
                                 ("frequencies", frequency, gst.FREQUENCIES)):
        size = len(names)
        key = (np.arange(n_docs)[:, None] * size + labels).ravel()
        counts = np.bincount(key, minlength=n_docs * size).reshape(n_docs, size)
        sums = np.bincount(key, weights=values.ravel(), minlength=n_docs * size).reshape(n_docs, size)
        with np.errstate(invalid="ignore", divide="ignore"):
            boot = (weights @ sums) / (weights @ counts)
        rows = []
        for g, name in enumerate(names):
            n, s = int(counts[:, g].sum()), float(sums[:, g].sum())
            rows.append(dict(group=name, n=n, share=n / values.size, mean=s / n if n else None,
                             contribution=s / values.size, damage_share=s / total if total else None,
                             ci=gst.interval(boot[:, g], gst.ALPHA) if n else None))
        out[field] = rows[0] if field == "all" else rows
    return out


def rms_ratios(sums, sets):
    """Per intervened layer: RMS of T and of the change of y, each over the RMS of the FFN output (and that
    RMS itself, per position over the d_model components' squared sum)."""
    out = {}
    for name, s in sums.items():
        layers = sets[name.split("_", 1)[1]]
        out[name] = {str(l): dict(diff=float(np.sqrt(s[l, 1] / s[l, 0])), change=float(np.sqrt(s[l, 2] / s[l, 0])),
                                  ffn_rms=float(np.sqrt(s[l, 0] / s[l, 3])), n_positions=int(s[l, 3]))
                     for l in layers}
    return out


def summarize_step(nll, sums, distance, frequency, weights, n_layers):
    k = FIRST_TARGET - 1
    clean = nll["clean"][:, k:].astype(np.float64)
    sets = layer_sets(n_layers)
    rms = rms_ratios(sums, sets)
    conditions = {name: dict(loss=float(x[:, k:].astype(np.float64).mean()),
                             damage=summarize(x[:, k:].astype(np.float64) - clean, distance, frequency, weights),
                             rms=rms[name])
                  for name, x in nll.items() if name != "clean"}
    contrasts = {}
    for c in CONTRASTS:
        left, right = c.split("-")
        contrasts[c] = {s: summarize(nll[f"{left}_{s}"][:, k:].astype(np.float64)
                                     - nll[f"{right}_{s}"][:, k:].astype(np.float64), distance, frequency, weights)
                        for s in sets}
    return dict(clean_loss=float(clean.mean()), conditions=conditions, contrasts=contrasts)


def zero_check(nll):
    """Mean |NLL change| over all targets and over targets FIRST_TARGET.., per condition."""
    k = FIRST_TARGET - 1
    clean = nll["clean"].astype(np.float64)
    out = {}
    for name, x in nll.items():
        if name != "clean":
            d = np.abs(x.astype(np.float64) - clean)
            out[name] = dict(mean_abs=float(d.mean()), mean_abs_targets=float(d[:, k:].mean()), max_abs=float(d.max()))
    return out, all(max(v["mean_abs"], v["mean_abs_targets"]) <= ZERO_TOL for v in out.values())


def divergence_path(root, seed, branch, step):
    return root / "runs/p0b" / f"seed{seed}" / "divergence" / f"{branch}__step{step:06d}__{PROBE}.npz"


def load_masks(path, ckpt, n_layers, n, norms):
    """Effective pairs (2c) of one branch and step. These files carry no checkpoint hash, so they must be
    newer than the checkpoint (the rule p0b_divergence.py applies to such outputs), and their output-weight
    norms vnorm_a / vnorm_b must match the checkpoint's |v| (norms: [n_layers, 2n]), as p0b_direction.py
    checks: the divergence file of another checkpoint would give another mask."""
    if path.stat().st_mtime < ckpt.stat().st_mtime:
        raise ValueError(f"{path} is older than {ckpt}")
    with np.load(path) as f:
        stats = {k: f[k] for k in f.files}
    if stats["D"].shape != (n_layers, n):
        raise ValueError(f"{path}: D has shape {stats['D'].shape}, expected {(n_layers, n)}")
    for key, want in (("vnorm_a", norms[:, :n]), ("vnorm_b", norms[:, n:])):
        if stats[key].shape != want.shape or not np.allclose(stats[key], want, rtol=VNORM_RTOL, atol=0):
            raise ValueError(f"{path}: {key} does not match the checkpoint {ckpt}")
    return effective(stats), int(stats["n_tokens"])


def load_model(root, seed, branch, step, signature, device):
    path = gs.checkpoint_path(root, seed, branch, step)
    ck = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
    gs.check_checkpoint(ck, root, seed, branch, step, signature)
    n = split_parent_width(ck, path)
    model = Transformer(ModelConfig(**ck["model_cfg"]))
    model.load_state_dict(ck["model"])
    del ck
    return model.to(device).eval().requires_grad_(False), n, path


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout.strip()


def write_json(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=1, allow_nan=False) + "\n")
    tmp.replace(path)


def run(root, gains, out, seeds, steps, device):
    start = time.monotonic()
    units = [(s, b, t) for s in seeds for t in (gs.STEPS[0], *steps) for b in BRANCHES]
    missing = [str(p) for s, b, t in units for p in
               (gs.checkpoint_path(root, s, b, t), *(() if t == gs.STEPS[0] else (divergence_path(root, s, b, t),)))
               if not p.is_file()]
    missing += [str(gains / f"seed{s}" / "meta.json") for s in seeds if not (gains / f"seed{s}" / "meta.json").is_file()]
    if missing:
        raise FileNotFoundError(f"missing inputs: {missing}")
    out.mkdir(parents=True, exist_ok=False)
    data = root / "data/fineweb_edu_neox"
    files = sorted((data / "train").glob("*.bin"))
    deps = ("p0b_gain_scores.py", "p0b_gain_stats.py", "analyze_p0b.py", "p0b_divergence.py")
    result = dict(
        version=1, complete=False, status="running", seeds=[*map(str, seeds)], steps=[*steps], branches=[*BRANCHES],
        grown_step=gs.STEPS[0], kinds=[*KINDS], contrasts=[*CONTRASTS],
        settings=dict(first_target=FIRST_TARGET, zero_tol=ZERO_TOL, repro_tol=REPRO_TOL, batch=BATCH,
                      head_rows=HEAD_ROWS, resample_seed=RESAMPLE_SEED, direction_seed=DIRECTION_SEED,
                      bootstrap_reps=gst.REPLICATES, bootstrap_seed=gst.RNG_SEED, alpha=gst.ALPHA,
                      probe=PROBE, grown_pairs="all"),
        script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
        git_head=git("rev-parse", "HEAD"), git_status=git("status", "--porcelain").splitlines(),
        dependency_sha256={d: gs.sha256(REPO / "scripts" / d) for d in deps}
        | {"model.py": gs.sha256(REPO / "src/emergence/model.py")},
        gains=str(gains.resolve()), started_utc=datetime.now(timezone.utc).isoformat(),
        slurm_job_id=os.getenv("SLURM_JOB_ID"), python=sys.version, torch=torch.__version__, numpy=np.__version__,
        cuda=torch.version.cuda, device=torch.cuda.get_device_name() if device.type == "cuda" else "cpu",
        dtype="float32", tf32=False, outputs={}, sources={}, grown={}, results={})

    inputs, reference = {}, None
    for seed in seeds:
        meta, docs = gst.load_seed(gains / f"seed{seed}", seed)
        if reference is not None and any(not np.array_equal(x, reference[k]) for k, x in docs.items()):
            raise ValueError("2e documents differ between seeds")
        reference = docs
        signature = dict(data_seed=100 + seed, batch=64, micro_batch=16, deterministic=True,
                         files=[[f.name, f.stat().st_size] for f in files])
        inputs[seed] = meta, signature
        result["sources"][str(seed)] = dict(gains_meta=dict((k, meta[k]) for k in ("script_sha256", "plan_sha256",
                                                                                     "probe_sha256", "device")),
                                            docs_sha256=meta["outputs"]["docs.npz"], checkpoints={}, divergence={})
    tokens = reference["tokens"]
    weights = np.random.default_rng(gst.RNG_SEED).exponential(size=(gst.REPLICATES, len(tokens)))

    def save(seed, name, arrays):
        path = out / f"seed{seed}" / name
        path.parent.mkdir(exist_ok=True)
        np.savez(path, **arrays)
        result["outputs"][f"seed{seed}/{name}"] = gs.sha256(path)

    def score(seed, branch, step):
        meta, signature = inputs[seed]
        model, n, path = load_model(root, seed, branch, step, signature, device)
        digest = gs.sha256(path)
        if meta["checkpoints"].get(str(path), {}).get("sha256") != digest:
            raise ValueError(f"{path}: not the checkpoint scored in {gains}")
        result["sources"][str(seed)]["checkpoints"][str(path)] = digest
        if step == gs.STEPS[0]:
            masks = np.ones((len(model.blocks), n), dtype=bool)   # copies identical: every pair
        else:
            div = divergence_path(root, seed, branch, step)
            norms = np.stack([blk.ffn.weights()[2].detach().float().norm(dim=0).cpu().numpy() for blk in model.blocks])
            masks, n_tokens = load_masks(div, path, len(model.blocks), n, norms)
            result["sources"][str(seed)]["divergence"][str(div)] = dict(sha256=gs.sha256(div), n_tokens=n_tokens)
        print(f"seed {seed}, {branch} {step}: {masks.sum(axis=1).tolist()} pairs, "
              f"elapsed {time.monotonic() - start:.1f}s", flush=True)
        nll, sums, source = score_conditions(model, tokens, masks, n, device)
        _, losses, _ = gst.load_step(gains / f"seed{seed}", meta, step)
        d = np.abs(nll["clean"].astype(np.float64) - losses[branch])
        repro = dict(mean_abs=float(d.mean()), max_abs=float(d.max()))
        if repro["mean_abs"] > REPRO_TOL:
            raise RuntimeError(f"seed {seed} {branch} {step}: clean NLL differs from 2e by {repro}")
        tag = "grown_" if step == gs.STEPS[0] else ""
        save(seed, f"{branch}_{tag}step{step:06d}.npz", nll | dict(source=source, masks=masks))
        return nll, sums, repro, masks, len(model.blocks)

    for seed in seeds:
        for branch in BRANCHES:
            nll, _, repro, masks, _ = score(seed, branch, gs.STEPS[0])
            check, passed = zero_check(nll)
            result["grown"].setdefault(str(seed), {})[branch] = dict(
                checks=check, passed=passed, repro_2e=repro, n_pairs=masks.sum(axis=1).tolist())
            write_json(out / "result.json", result)
            if not passed:
                result["status"] = "stopped: growth-step zero check failed"
                write_json(out / "result.json", result)
                raise SystemExit(f"seed {seed} {branch}: growth-step check failed, see {out / 'result.json'}")

    for seed in seeds:
        meta, _ = inputs[seed]
        for step in steps:
            freq, _, _ = gst.load_step(gains / f"seed{seed}", meta, step)
            distance, frequency = group_labels(tokens, freq)
            for branch in BRANCHES:
                nll, sums, repro, masks, n_layers = score(seed, branch, step)
                block = summarize_step(nll, sums, distance, frequency, weights, n_layers)
                block |= dict(repro_2e=repro, n_pairs=masks.shape[1], n_effective=masks.sum(axis=1).tolist())
                result["results"].setdefault(str(seed), {}).setdefault(str(step), {})[branch] = block
                write_json(out / "result.json", result)
    result.update(complete=True, status="complete", elapsed_seconds=time.monotonic() - start,
                  ended_utc=datetime.now(timezone.utc).isoformat(),
                  max_memory_bytes=torch.cuda.max_memory_allocated() if device.type == "cuda" else None)
    write_json(out / "result.json", result)
    print(f"complete in {result['elapsed_seconds']:.1f}s", flush=True)
    return result


def parse_steps(text):
    try:
        steps = tuple(int(s) for s in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a comma-separated list of integers: {text!r}") from None
    if len(set(steps)) != len(steps) or not set(steps) <= set(STEPS):
        raise argparse.ArgumentTypeError(f"steps must be distinct members of {STEPS}: {text!r}")
    return steps


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=gs.ROOT)
    ap.add_argument("--gains", type=Path, default=GAINS, help="2e output directory (seed0/, seed1/)")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--seeds", type=int, nargs="+", choices=(0, 1), default=[0, 1])
    ap.add_argument("--steps", type=parse_steps, default=STEPS,
                    help="comma-separated steps after the growth check, in this order (default: %(default)s)")
    args = ap.parse_args()
    if len(set(args.seeds)) != len(args.seeds):
        ap.error("duplicate seeds")
    if not torch.cuda.is_available() or os.getenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
        raise RuntimeError("need CUDA without a TF32 override")
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    run(args.root.resolve(), args.gains, args.out, args.seeds, args.steps, torch.device("cuda"))


if __name__ == "__main__":
    main()
