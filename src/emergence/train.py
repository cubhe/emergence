"""Training loop for Phase 0b (PLAN v2.4, steps 2b-2c): trunk, growth branches, exact resume.

Run as  PYTHONPATH=src python -m emergence.train --out RUN_DIR [options]

Data: uint16 token files (scripts/prepare_fineweb_edu.py, train split). Every file is cut into
consecutive non-overlapping chunks of ctx + 1 tokens; one permutation of all chunks (seeded by
--data-seed) fixes the order, and batch k holds chunks perm[k*B:(k+1)*B]. The data cursor is therefore
the step count: a run resumed at step t, and every branch started from a trunk checkpoint at step t,
reads the same batches t, t+1, ... (single pass, no repetition). --data-offset o shifts the cursor: step t
reads batch t + o, so that a branch (started at trunk step t: batches t+o, t+o+1, ...) can be given a data
stream disjoint from the trunk's and the other branches'. The offset is part of the run identity (a resume
cannot change it) but not of the data signature (a branch with an offset starts from an offset-0 trunk).

Checkpoints: <out>/ckpt_latest.pt (rolling, every --ckpt-every steps and at exit) and
<out>/step{t:06d}.pt for --save-steps. A run whose ckpt_latest.pt exists resumes from it. Otherwise
--init-from loads a checkpoint (e.g. the trunk at the growth step), applies --grow, saves
<out>/grown_step{t:06d}.pt, and trains on. Precision: bf16 autocast on CUDA, fp32 weights and optimizer.

Run identity: the first launch stores extra["identity"] (seeds, model size, growth method and all its
parameters, parent checkpoint path / step / size / SHA-256). A resume ignores --init-from and --grow and
continues from ckpt_latest.pt, so a changed identity argument would silently relabel the old weights; it is
refused instead. A branch's first launch also checks the model arguments, init_seed and width_mult against the
parent, and every resume checks the model arguments against the checkpoint's model_cfg. Fields that cannot be
verified (old checkpoints) are kept apart in extra["identity_unverified"] and reported at every launch.
Arguments that may change between launches (stop step, intervals, ...) are appended to
extra["resume_history"]. Log records carry statistics accumulated over every step since the previous
record (steps, clipped steps, max gradient norm, max / min loss); the accumulators live in
extra["clip_stats"] so that a resume continues them.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import torch

from .grow import expand, split
from .model import ModelConfig, Transformer
from .optim import OptimConfig, build_optimizer, clip_grad_weighted, set_lr


class ChunkData:
    """Deterministic batches of (ctx + 1)-token chunks from uint16 token files.

    Batch k is a function of (files, ctx, batch, seed, k) only. Rows are read with os.pread on a thread
    pool (pread releases the GIL; random 2 KB reads from GPFS are latency-bound, ~1.5 s per 64-row batch
    when done one at a time), and the next `ahead` batches are read in the background. workers=0 reads
    serially in the calling thread. get(k) returns batch k + offset (default 0)."""

    def __init__(self, files: list[Path], ctx: int, batch: int, seed: int, workers: int = 16, ahead: int = 2,
                 offset: int = 0):
        if offset < 0:
            raise ValueError(f"offset {offset} < 0")
        self.fds = [os.open(f, os.O_RDONLY) for f in files]
        counts = [os.fstat(fd).st_size // 2 // (ctx + 1) for fd in self.fds]
        self.file_of = np.repeat(np.arange(len(files), dtype=np.int32), counts)
        self.local = np.concatenate([np.arange(c, dtype=np.int64) for c in counts])
        self.perm = np.random.default_rng(seed).permutation(len(self.local))
        self.ctx, self.batch = ctx, batch
        self.rows = ThreadPoolExecutor(workers) if workers > 0 else None
        self.prefetch = ThreadPoolExecutor(1) if workers > 0 and ahead > 0 else None
        self.ahead, self.pending = ahead, {}
        self.offset = offset

    @property
    def n_batches(self) -> int:
        return len(self.perm) // self.batch

    def get(self, k: int) -> torch.Tensor:
        """(batch, ctx + 1) int64 tokens of batch k + offset."""
        k += self.offset                  # from here on k is the batch number (prefetch keys included)
        if k >= self.n_batches:
            raise IndexError(f"batch {k} beyond the single pass ({self.n_batches} batches)")
        fut = self.pending.pop(k, None)
        out = fut.result() if fut is not None else self._read(k)
        if self.prefetch is not None:
            want = range(k + 1, min(k + 1 + self.ahead, self.n_batches))
            for j in [j for j in self.pending if j not in want]:
                self.pending.pop(j).cancel()
            for j in want:
                if j not in self.pending:
                    self.pending[j] = self.prefetch.submit(self._read, j)
        return torch.from_numpy(out)

    def _row(self, i: int) -> np.ndarray:
        nbytes = 2 * (self.ctx + 1)
        buf = os.pread(self.fds[self.file_of[i]], nbytes, int(self.local[i]) * nbytes)
        if len(buf) != nbytes:
            raise IOError(f"short read of chunk {i}: {len(buf)} of {nbytes} bytes")
        return np.frombuffer(buf, dtype=np.uint16)

    def _read(self, k: int) -> np.ndarray:
        ids = self.perm[k * self.batch:(k + 1) * self.batch]
        rows = list(self.rows.map(self._row, ids)) if self.rows is not None else [self._row(i) for i in ids]
        return np.stack(rows).astype(np.int64)


def token_files(path: Path) -> list[Path]:
    files = sorted(path.glob("*.bin")) if path.is_dir() else [path]
    if not files:
        raise SystemExit(f"no .bin files in {path}")
    return files


# Arguments that fix what a run is: its starting weights, growth and data offset. Data and optimizer settings are
# checked separately (signature, optim_cfg; data_offset is not in the signature: a branch may differ from its parent).
# All growth parameters count even when --grow does not use them, so that the args saved in a checkpoint never
# disagree with the weights.
IDENTITY_ARGS = ("init_seed", "data_seed", "data_offset", "vocab_size", "d_model", "n_layers", "n_heads", "d_ff",
                 "width_mult", "ctx", "grow", "split_eps", "split_mode", "split_delta", "reset_moments", "noise_seed",
                 "new_warmup_frac", "expand_keep_old_lr")
PARENT_FIELDS = ("parent_step", "parent_size", "parent_sha256")
# Identity arguments added after checkpoints had been written: a checkpoint without one (in its identity or its saved
# args) ran with this value, which therefore counts as verified.
IDENTITY_DEFAULTS = {"data_offset": 0}
# Arguments a branch inherits with its parent's weights: growth changes only model_cfg.ffn_blocks, so the structure
# must equal the parent's model_cfg (and, on resume, the checkpoint's own); init_seed and width_mult must equal the
# parent's identity or saved args. Otherwise the recorded identity would contradict the weights.
STRUCTURE_ARGS = ("vocab_size", "d_model", "n_layers", "n_heads", "d_ff", "ctx")
INHERITED_ARGS = ("init_seed", "width_mult")
# Arguments that may legitimately change between launches of one run; recorded per launch, not checked.
RESUME_ARGS = ("out", "train_data", "eval_data", "eval_batches", "eval_every", "stop_step", "save_steps", "ckpt_every",
               "log_every", "device")


def parent_fingerprint(path: Path | None) -> dict:
    """Step, size and SHA-256 of the checkpoint a branch starts from; {} when that file no longer exists.

    The path alone does not identify the parent: a trunk re-run into the same directory has the same name
    (and, with the same shapes, the same size)."""
    if path is None:
        return dict.fromkeys(PARENT_FIELDS)
    if not path.exists():
        return {}
    # loaded before hashing, and refused with a message: a wrong --init-from (a token or probe file) would otherwise
    # be hashed in full and then fail with an unpickling traceback
    try:
        step = torch.load(path, map_location="cpu", weights_only=False, mmap=True)["step"]   # mmap: the pickle only
    except Exception as e:
        raise SystemExit(f"--init-from {path} is not a checkpoint of this script ({type(e).__name__}: {e})") from None
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for buf in iter(lambda: f.read(1 << 24), b""):
            h.update(buf)
    return {"parent_step": int(step), "parent_size": path.stat().st_size, "parent_sha256": h.hexdigest()}


def same_path(a: str | None, b: str | None) -> bool:
    """Paths equal as stored or after resolving symbolic links (abspath keeps links, so the same parent reached
    through a linked directory would otherwise count as another parent)."""
    return a == b or (a is not None and b is not None and os.path.realpath(a) == os.path.realpath(b))


def run_identity(args) -> dict:
    """Identity fields given by the command line (the parent fingerprint is added by the caller)."""
    ident = {k: getattr(args, k) for k in IDENTITY_ARGS}
    ident["init_from"] = None if args.init_from is None else os.path.abspath(args.init_from)
    return ident


def identity_from_args(saved_args: dict, now: dict) -> tuple[dict, list[str]]:
    """Identity of a checkpoint written before identities were stored, rebuilt from its saved args (all str, those
    of its latest launch; types taken from the current identity). Returns (identity, fields not rebuilt)."""
    ident, missing = {}, []
    for k, v in now.items():
        s = saved_args.get(k)
        if s is None and k in IDENTITY_DEFAULTS:
            ident[k] = IDENTITY_DEFAULTS[k]
        elif s is None:
            missing.append(k)
        elif k == "init_from":
            if s == "None":
                ident[k] = None
            elif os.path.isabs(s):
                ident[k] = os.path.abspath(s)
            else:                                    # relative to the cwd of a launch we cannot know: not rebuilt
                missing.append(k)
        elif isinstance(v, bool):                    # before int: bool is a subclass of int
            ident[k] = s == "True"
        else:
            try:
                ident[k] = type(v)(s)
            except (TypeError, ValueError):
                missing.append(k)
    if "init_from" in ident and ident["init_from"] is None:
        ident |= dict.fromkeys(PARENT_FIELDS)        # trained from scratch: no parent to identify
    else:
        missing += list(PARENT_FIELDS)               # step / size / hash of the parent were never saved
    return ident, missing


def new_window() -> dict:
    return {"steps": 0, "n_clipped": 0, "max_grad_norm": float("-inf"), "max_loss": float("-inf"),
            "min_loss": float("inf")}


def new_clip_stats(step: int) -> dict:
    """Accumulators since the last log record and since step (the launch that started counting)."""
    return {"since_log": new_window(), "total": new_window() | {"since_step": step}}


def accumulate(acc: dict, met: dict) -> None:
    """Add one step's metrics. NaN propagates into max / min (x != x) so that a diverged step stays visible."""
    g, loss = met["grad_norm"], met["loss"]
    acc["steps"] += 1
    acc["n_clipped"] += int(met["clipped"])
    if g != g or g > acc["max_grad_norm"]:
        acc["max_grad_norm"] = g
    if loss != loss or loss > acc["max_loss"]:
        acc["max_loss"] = loss
    if loss != loss or loss < acc["min_loss"]:
        acc["min_loss"] = loss


def save(path: Path, model, opt, step: int, oc: OptimConfig, args_dict: dict, extra: dict | None = None) -> None:
    tmp = path.with_suffix(".tmp")
    torch.save({"model": model.state_dict(), "model_cfg": model.cfg.to_dict(), "opt": opt.state_dict(),
                "step": step, "optim_cfg": oc.to_dict(), "args": args_dict, "extra": extra or {},
                "rng_cpu": torch.get_rng_state(),
                "rng_cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else None}, tmp)
    os.replace(tmp, path)


def load(path: Path, device: torch.device) -> tuple[Transformer, torch.optim.AdamW, int, OptimConfig, dict]:
    ck = torch.load(path, map_location="cpu", weights_only=False)
    cfg = ModelConfig(**ck["model_cfg"])
    oc = OptimConfig(**ck["optim_cfg"])
    model = Transformer(cfg).to(device)
    model.load_state_dict(ck["model"])
    opt = build_optimizer(model, oc)
    opt.load_state_dict(ck["opt"])          # restores group settings (lr_mult, eps, ...) and moments
    torch.set_rng_state(ck["rng_cpu"])
    if ck["rng_cuda"] is not None and torch.cuda.is_available():
        torch.cuda.set_rng_state_all(ck["rng_cuda"])
    return model, opt, ck["step"], oc, ck


def train_steps(model, opt, oc: OptimConfig, data: ChunkData, start: int, stop: int, device: torch.device,
                on_step=None, micro_batch: int = 16) -> int:
    """Train steps start..stop-1; on_step(step_done, metrics) is called after each update.

    Each step's batch is processed in micro-batches of micro_batch sequences whose gradients are
    accumulated (loss of each micro-batch weighted by its share of the batch's sequences); the update is
    the same as for one full batch up to floating-point summation order.
    """
    use_amp = device.type == "cuda"
    model.train()
    for step in range(start, stop):
        lr = set_lr(opt, step, oc)
        tok = data.get(step).to(device, non_blocking=True)
        total = 0.0
        for chunk in tok.split(micro_batch):
            with torch.autocast(device.type, dtype=torch.bfloat16, enabled=use_amp):
                _, loss = model(chunk[:, :-1], chunk[:, 1:])
            w = chunk.shape[0] / tok.shape[0]
            (loss * w).backward()
            total += float(loss.detach()) * w
        gnorm, plain = clip_grad_weighted(opt, oc.clip) if oc.clip > 0 else (float("nan"), float("nan"))
        opt.step()
        opt.zero_grad(set_to_none=True)
        if on_step is not None:
            on_step(step + 1, {"loss": total, "lr": lr, "grad_norm": gnorm, "grad_norm_plain": plain,
                               "clipped": bool(gnorm > oc.clip)})
    return stop


@torch.no_grad()
def evaluate(model, data: ChunkData, n_batches: int, device: torch.device, micro_batch: int = 16) -> float:
    """Mean next-token loss over the first n_batches batches of data (equal-length sequences)."""
    use_amp = device.type == "cuda"
    model.eval()
    tot, n = 0.0, 0
    for k in range(n_batches):
        for chunk in data.get(k).to(device).split(micro_batch):
            with torch.autocast(device.type, dtype=torch.bfloat16, enabled=use_amp):
                _, loss = model(chunk[:, :-1], chunk[:, 1:])
            tot += float(loss) * chunk.shape[0]
            n += chunk.shape[0]
    model.train()
    return tot / n


def apply_growth(args, model, opt, oc: OptimConfig, step: int):
    layers = list(range(model.cfg.n_layers))
    if args.grow == "split":
        return split(model, opt, oc, layers, eps_rel=args.split_eps, noise_seed=args.noise_seed,
                     mode=args.split_mode, delta_rel=args.split_delta, reset_moments=args.reset_moments)
    if args.grow == "expand":
        n_new = model.blocks[0].ffn.width
        warm = max(1, round(args.new_warmup_frac * (oc.total_steps - step)))
        return expand(model, opt, oc, layers, n_new=n_new, seed=args.noise_seed, step=step, warmup_len=warm,
                      mup_old=not args.expand_keep_old_lr)
    return opt


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--train-data", type=Path, required=True, help="directory of train .bin files (or one file)")
    ap.add_argument("--eval-data", type=Path, default=None)
    ap.add_argument("--eval-batches", type=int, default=64, help="fixed subset: the first batches of the eval stream")
    ap.add_argument("--eval-every", type=int, default=500)
    ap.add_argument("--init-seed", type=int, default=0)
    ap.add_argument("--data-seed", type=int, default=0)
    ap.add_argument("--data-offset", type=int, default=0, help="step t reads batch t + offset (disjoint branches)")
    ap.add_argument("--stop-step", type=int, default=None, help="exit after this many total steps (default: all)")
    ap.add_argument("--save-steps", type=int, nargs="*", default=[])
    ap.add_argument("--ckpt-every", type=int, default=500)
    ap.add_argument("--log-every", type=int, default=10)
    # model
    ap.add_argument("--vocab-size", type=int, default=50304)
    ap.add_argument("--d-model", type=int, default=512)
    ap.add_argument("--n-layers", type=int, default=4)
    ap.add_argument("--n-heads", type=int, default=8)
    ap.add_argument("--d-ff", type=int, default=2048)
    ap.add_argument("--width-mult", type=float, default=1.0, help="m of the FFN relative to the base width (group C: 2)")
    ap.add_argument("--ctx", type=int, default=1024)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--micro-batch", type=int, default=16, help="sequences per forward pass (gradient accumulation)")
    # optimizer
    for k, v in OptimConfig().to_dict().items():
        ap.add_argument("--" + k.replace("_", "-"), type=type(v), default=v)
    # growth
    ap.add_argument("--init-from", type=Path, default=None)
    ap.add_argument("--grow", choices=("none", "split", "expand"), default="none")
    ap.add_argument("--split-eps", type=float, default=0.05)
    ap.add_argument("--split-mode", choices=("perp", "parallel"), default="perp")
    ap.add_argument("--split-delta", type=float, default=0.0)
    ap.add_argument("--reset-moments", action="store_true")
    ap.add_argument("--noise-seed", type=int, default=1)
    ap.add_argument("--new-warmup-frac", type=float, default=0.01)
    ap.add_argument("--expand-keep-old-lr", action="store_true", help="group E': old columns keep eta, lambda")
    ap.add_argument("--deterministic", action="store_true")
    ap.add_argument("--device", default=None, help="default: cuda if available")
    args = ap.parse_args(argv)
    if args.data_offset < 0:
        ap.error("--data-offset must be >= 0")

    if args.deterministic:
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
        torch.use_deterministic_algorithms(True)
    device = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    args.out.mkdir(parents=True, exist_ok=True)
    args_dict = {k: str(v) for k, v in vars(args).items()}
    latest = args.out / "ckpt_latest.pt"
    files = token_files(args.train_data)
    # everything that fixes the data order and the per-step computation; checked on resume and branching
    signature = {"data_seed": args.data_seed, "batch": args.batch, "micro_batch": args.micro_batch,
                 "files": [[f.name, f.stat().st_size] for f in files], "deterministic": args.deterministic}

    cli_oc = OptimConfig(**{k: getattr(args, k) for k in OptimConfig().to_dict()})

    def check_signature(ck: dict, where: Path) -> None:
        saved = ck["extra"].get("data")
        if saved != signature:
            raise SystemExit(f"data/compute settings differ from {where}: saved {saved}, now {signature}")
        if ck["optim_cfg"] != cli_oc.to_dict():
            raise SystemExit(f"optimizer settings differ from {where}: saved {ck['optim_cfg']}, now {cli_oc.to_dict()}")

    identity = run_identity(args)
    launch = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "slurm_job_id": os.environ.get("SLURM_JOB_ID"),
              **{k: args_dict[k] for k in RESUME_ARGS}}

    def check_parent(ck: dict, where: Path) -> tuple[list[str], list[str]]:
        """First launch of a branch: refuse if an inherited argument differs from the parent (e.g. a branch of the
        seed-1 trunk launched without --init-seed 1 would be recorded as seed 0, and a later resume with the
        right seed refused). Returns (fields checked, fields the parent does not record)."""
        cfg, pid, pargs = ck["model_cfg"], ck["extra"].get("identity") or {}, ck.get("args") or {}
        have, missing = {k: cfg.get(k) for k in STRUCTURE_ARGS}, []
        for k in INHERITED_ARGS:          # the parent's verified identity first, else its saved args (strings)
            try:
                have[k] = pid[k] if k in pid else type(getattr(args, k))(pargs[k])
            except (KeyError, TypeError, ValueError):
                missing.append(k)
        diff = [k for k in have if have[k] != getattr(args, k)]
        if diff:
            raise SystemExit(f"branch arguments differ from the parent {where}: "
                             + "; ".join(f"{k}: parent {have[k]!r}, now {getattr(args, k)!r}" for k in diff))
        return sorted(have), missing

    def check_identity(ck: dict, where: Path, step: int) -> dict:
        """Refuse to resume under another identity; return the identity entries to keep saving.

        extra["identity"] keeps verified values only. A field that cannot be verified (rebuilt from an old
        checkpoint's args: its parent fingerprint, args it did not save, a relative --init-from) is listed in
        identity_meta["unchecked"], kept with this launch's value in extra["identity_unverified"] and reported at
        every launch; merged into the identity it would pass as checked from the second resume on."""
        saved = ck["extra"].get("identity")
        meta = dict(ck["extra"].get("identity_meta") or {})
        if saved is None:                 # written before identities were stored: rebuild, never refuse for that alone
            saved, unchecked = identity_from_args(ck.get("args") or {}, identity)
            meta = {"source": "rebuilt from saved args", "at_step": step}
        else:
            unchecked = list(meta.get("unchecked", []))
            if (meta.get("source") == "first launch" and saved.get("init_from") is not None
                    and "parent_checked" not in meta):
                # a branch started before check_parent existed: what it inherited was never compared with the parent
                unchecked += [k for k in INHERITED_ARGS if k not in unchecked]
            # identities saved by the previous version merged the unchecked values in: take them out again
            saved = {k: v for k, v in saved.items() if k not in unchecked}
            saved = IDENTITY_DEFAULTS | saved       # saved before these fields existed: the run used the default
        cfg = ck["model_cfg"]
        bad = [k for k in STRUCTURE_ARGS if cfg.get(k) != getattr(args, k)]
        if bad:
            raise SystemExit(f"model arguments differ from the weights in {where}: "
                             + "; ".join(f"{k}: model_cfg {cfg.get(k)!r}, now {getattr(args, k)!r}" for k in bad))
        # init_from before the fingerprint: a wrong --init-from is refused without hashing or loading it
        if "init_from" in saved and not same_path(saved["init_from"], identity["init_from"]):
            raise SystemExit(f"run identity differs from {where}: init_from: saved {saved['init_from']!r}, "
                             f"now {identity['init_from']!r} (resume with the original arguments, or use a new --out)")
        now = identity | parent_fingerprint(args.init_from)
        diff = [k for k in saved if k in now and k != "init_from" and saved[k] != now[k]]
        if diff:
            raise SystemExit(f"run identity differs from {where}: "
                             + "; ".join(f"{k}: saved {saved[k]!r}, now {now[k]!r}" for k in diff)
                             + " (resume with the original arguments, or use a new --out)")
        unchecked = sorted(set(unchecked) | (set(now) - set(saved)))
        stale = sorted(set(saved) - set(now))   # e.g. the parent file is gone: verified before, not re-checked now
        if unchecked or stale:
            never = f" (never verified, kept apart in identity_unverified: {', '.join(unchecked)})" if unchecked else ""
            print(f"warning: identity fields not checked against {where}: {', '.join(unchecked + stale)}{never}",
                  flush=True)
        out = {"identity": saved, "identity_meta": meta}
        if unchecked:
            meta["unchecked"] = unchecked
            out["identity_unverified"] = {k: now.get(k) for k in unchecked}
        return out

    extra = {"data": signature}
    if latest.exists():
        model, opt, step, oc, ck = load(latest, device)
        check_signature(ck, latest)
        extra |= check_identity(ck, latest, step)
        history = list(ck["extra"].get("resume_history", []))
        extra["resume_history"] = history + [launch | {"kind": "resume", "at_step": step}]
        # old checkpoints have no accumulators: count from here (total.since_step says from where)
        extra["clip_stats"] = ck["extra"].get("clip_stats") or new_clip_stats(step)
        print(f"resumed {latest} at step {step}", flush=True)
    elif args.init_from is not None:
        model, opt, step, oc, ck = load(args.init_from, device)
        check_signature(ck, args.init_from)
        checked, unchecked = check_parent(ck, args.init_from)
        ident = identity | parent_fingerprint(args.init_from)
        meta = {"source": "first launch", "at_step": step, "parent_checked": checked}
        extra |= {"identity": {k: v for k, v in ident.items() if k not in unchecked}, "identity_meta": meta,
                  "resume_history": [launch | {"kind": "branch", "at_step": step}], "clip_stats": new_clip_stats(step)}
        if unchecked:                     # the parent does not record them: same treatment as in check_identity
            meta["unchecked"] = unchecked
            extra["identity_unverified"] = {k: ident[k] for k in unchecked}
            print(f"warning: identity fields not checked against {args.init_from}: {', '.join(unchecked)} "
                  "(never verified, kept apart in identity_unverified)", flush=True)
        opt = apply_growth(args, model, opt, oc, step)
        save(args.out / f"grown_step{step:06d}.pt", model, opt, step, oc, args_dict, extra)
        save(latest, model, opt, step, oc, args_dict, extra)
        print(f"branch from {args.init_from} at step {step}, grow={args.grow}", flush=True)
    else:
        oc = cli_oc
        cfg = ModelConfig(vocab_size=args.vocab_size, d_model=args.d_model, n_layers=args.n_layers, n_heads=args.n_heads, d_ff=args.d_ff,
                          ctx=args.ctx)
        model = Transformer(cfg)
        model.init_weights(torch.Generator().manual_seed(args.init_seed))
        model.to(device)
        opt = build_optimizer(model, oc, width_mult=args.width_mult)
        step = 0
        extra |= {"identity": identity | parent_fingerprint(None),
                  "identity_meta": {"source": "first launch", "at_step": step},
                  "resume_history": [launch | {"kind": "start", "at_step": step}], "clip_stats": new_clip_stats(step)}
        save(latest, model, opt, step, oc, args_dict, extra)

    data = ChunkData(files, model.cfg.ctx, args.batch, args.data_seed, offset=args.data_offset)
    eval_data = ChunkData(token_files(args.eval_data), model.cfg.ctx, args.batch, 0) if args.eval_data else None
    stop = min(args.stop_step or oc.total_steps, oc.total_steps)
    log = open(args.out / "log.jsonl", "a")
    t0, last = time.time(), [time.time()]
    save_steps = set(args.save_steps)

    stats = extra["clip_stats"]

    def on_step(s: int, met: dict) -> None:
        # every step, not only logged ones: a spike or clipped step between two records would otherwise be lost
        accumulate(stats["since_log"], met)
        accumulate(stats["total"], met)
        if s % args.log_every == 0:
            now = time.time()
            w = stats["since_log"]
            rec = {"step": s, **met, "sec_per_step": (now - last[0]) / args.log_every,
                   "steps_since_log": w["steps"], "n_clipped_since_log": w["n_clipped"],
                   "max_grad_norm_since_log": w["max_grad_norm"], "max_loss_since_log": w["max_loss"],
                   "min_loss_since_log": w["min_loss"]}
            stats["since_log"] = new_window()
            last[0] = now
            if eval_data is not None and s % args.eval_every == 0:
                rec["eval_loss"] = evaluate(model, eval_data, args.eval_batches, device, args.micro_batch)
            log.write(json.dumps(rec) + "\n")
            log.flush()
        if s in save_steps:
            save(args.out / f"step{s:06d}.pt", model, opt, s, oc, args_dict, extra)
        if s % args.ckpt_every == 0 or s == stop:
            save(latest, model, opt, s, oc, args_dict, extra)

    train_steps(model, opt, oc, data, step, stop, device, on_step, args.micro_batch)
    log.close()
    print(json.dumps({"stopped_at": stop, "seconds": round(time.time() - t0, 1)}), flush=True)


if __name__ == "__main__":
    main()
