"""Phase 0b next-token prediction gains. One GPU and one fresh output directory per seed."""
import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig  # noqa: E402

ROOT = Path("/global/scratch/users/cubhe/emergence")
STEPS = (4578, 5341, 10682, 15259)
BRANCHES = ("center", "center_rep", "B", "E", "E_prime")
N_DOCS, PREFIX_LEN = 2048, 512
CFG = ModelConfig()
PROBE_SHA256 = "ef1260762ee2768d0bbee57d7163ec32a631f6c0dd15f7e5c2691fe849090c19"


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def select_docs(tokens, lengths, doc_id, n_docs, prefix_len):
    """In probe order, keep the first occurrence of each eligible token prefix."""
    if (tokens.ndim != 2 or lengths.shape != (len(tokens),) or doc_id.shape != lengths.shape
            or tokens.dtype != np.int32 or lengths.dtype != np.int32 or doc_id.dtype.kind != "U"
            or lengths.min() < 1 or lengths.max() > tokens.shape[1]):
        raise ValueError("invalid probe layout")
    seen, rows = set(), []
    for i in np.flatnonzero(lengths >= prefix_len):
        key = tokens[i, :prefix_len].tobytes()
        if key not in seen:
            seen.add(key)
            rows.append(i)
            if len(rows) == n_docs:
                break
    if len(rows) != n_docs or len(set(doc_id[rows])) != n_docs:
        raise ValueError("insufficient distinct prefixes or duplicate doc_id")
    return dict(tokens=tokens[rows, :prefix_len], lengths=lengths[rows], doc_id=doc_id[rows])


def training_frequencies(paths, steps, seed, batch, ctx, vocab_size, read_rows=8192):
    """Invert ChunkData's permutation once, then read and hash each shard sequentially."""
    if list(paths) != sorted(set(paths)) or list(steps) != sorted(set(steps)) or not steps or steps[0] < 1:
        raise ValueError("need sorted unique paths and increasing positive steps")
    row_bytes = 2 * (ctx + 1)
    sizes = [p.stat().st_size for p in paths]
    n_chunks = sum(size // row_bytes for size in sizes)
    if any(size % 2 for size in sizes) or steps[-1] * batch > n_chunks:
        raise ValueError("odd uint16 file size or insufficient training chunks")
    perm = np.random.default_rng(seed).permutation(n_chunks)
    interval = np.full(n_chunks, -1, dtype=np.int32)
    start = 0
    for k, step in enumerate(steps):
        interval[perm[start:step * batch]] = k
        start = step * batch
    del perm

    counts = np.zeros((len(steps), vocab_size), dtype=np.int64)
    hashes, offset = {}, 0
    for path, size in zip(paths, sizes):
        digest = hashlib.sha256()
        with path.open("rb") as f:
            remaining = size // row_bytes
            while remaining:
                n = min(read_rows, remaining)
                raw = f.read(n * row_bytes)
                if len(raw) != n * row_bytes:
                    raise OSError(f"short read of {path}")
                digest.update(raw)
                rows = np.frombuffer(raw, dtype=np.uint16).reshape(n, ctx + 1)
                groups = interval[offset:offset + n]
                for k in range(len(steps)):
                    chosen = rows[groups == k]
                    if chosen.size and chosen.max() >= vocab_size:
                        raise ValueError(f"{path}: training token outside vocabulary")
                    counts[k] += np.bincount(chosen[:, 1:].ravel(), minlength=vocab_size)
                remaining -= n
                offset += n
            tail = f.read()
            if len(tail) != size % row_bytes:
                raise OSError(f"file size changed: {path}")
            digest.update(tail)
        hashes[str(path)] = digest.hexdigest()
    freq = counts.cumsum(axis=0)
    if not np.array_equal(freq.sum(axis=1), np.asarray(steps) * batch * ctx):
        raise RuntimeError("incorrect cumulative target counts")
    return freq, hashes


def checkpoint_path(root, seed, branch, step):
    # STEPS[0] is the growth step of the training recipe, not "the first scored step": it stays
    # fixed when --steps scores other saved steps, so only step 4578 maps to the grown/trunk files.
    run = root / "runs/p0b" / f"seed{seed}"
    name = f"step{step:06d}.pt"
    if step == STEPS[0]:
        return run / "trunk" / name if branch == "B" else run / branch / f"grown_{name}"
    return run / branch / name


def check_checkpoint(ck, root, seed, branch, step, signature):
    """Match the recorded training CLI, actual chunk layout, optimizer and growth recipe."""
    path = checkpoint_path(root, seed, branch, step)
    trunk = checkpoint_path(root, seed, "B", STEPS[0])
    grow = "none" if branch == "B" else "split" if branch.startswith("center") else "expand"
    widths = {"none": [CFG.d_ff], "split": [2 * CFG.d_ff], "expand": [CFG.d_ff, CFG.d_ff]}
    cfg = CFG.to_dict() | {"ffn_blocks": [widths[grow]] * CFG.n_layers}
    oc = OptimConfig(lr=0.002).to_dict()
    if (ck["step"] != step or ck["model_cfg"] != cfg or ck["optim_cfg"] != oc
            or ck["extra"]["data"] != signature):
        raise ValueError(f"{path}: step, model, optimizer or data signature mismatch")
    want = dict(out=path.parent, train_data=root / "data/fineweb_edu_neox/train",
                init_from=None if path == trunk else trunk, init_seed=seed, grow=grow,
                split_mode="perp", split_eps=0.05, split_delta=0.0, reset_moments=False,
                noise_seed=1 if branch == "B" else seed + (2000 if branch == "center_rep" else 1000),
                new_warmup_frac=0.01, expand_keep_old_lr=branch == "E_prime", width_mult=1.0)
    want.update({k: cfg[k] for k in ("vocab_size", "d_model", "n_layers", "n_heads", "ctx", "d_ff")})
    want.update({k: v for k, v in signature.items() if k != "files"})
    for key, value in (want | oc).items():
        if ck["args"].get(key) != str(value):
            raise ValueError(f"{path}: training argument mismatch for {key}")
    if any(t.dtype != torch.float32 for t in ck["model"].values()):
        raise ValueError(f"{path}: expected fp32 weights")


@torch.no_grad()
def score(model, tokens, batch=32, head_rows=2048):
    """Exact teacher forcing. Chunk only the prediction positions, never the vocabulary."""
    model.eval()
    weight = model.embed.weight
    if weight.dtype != torch.float32 or tokens.min() < 0 or tokens.max() >= len(weight):
        raise ValueError("invalid model precision or token IDs")
    loss = torch.empty((len(tokens), tokens.shape[1] - 1), dtype=torch.float32, device=weight.device)
    hit = torch.empty_like(loss, dtype=torch.bool)
    for start in range(0, len(tokens), batch):
        sl = slice(start, start + batch)
        ids = torch.as_tensor(tokens[sl], dtype=torch.long, device=weight.device)
        x = model.embed(ids[:, :-1])
        for block in model.blocks:
            x = block(x, model.rope_cos, model.rope_sin)
        hidden = model.ln_f(x).flatten(0, 1)
        labels = ids[:, 1:].reshape(-1)
        for i in range(0, len(labels), head_rows):
            rows = slice(i, i + head_rows)
            logits = F.linear(hidden[rows], weight)
            loss[sl].view(-1)[rows] = F.cross_entropy(logits, labels[rows], reduction="none")
            hit[sl].view(-1)[rows] = logits.argmax(-1) == labels[rows]
            del logits
    if not torch.isfinite(loss).all():
        raise FloatingPointError("non-finite next-token loss")
    return loss.cpu().numpy(), hit.cpu().numpy()


def run(root, out, seed, device, steps=None):
    # Resolve the default at call time (not as a default argument) so the scored steps follow STEPS.
    steps = STEPS if steps is None else tuple(steps)
    # the rule of training_frequencies, checked before out exists: there it runs only after docs.npz is written,
    # and the partial out it leaves blocks a rerun (mkdir exist_ok=False); parse_steps covers only the CLI
    if not steps or list(steps) != sorted(set(steps)) or steps[0] < 1:
        raise ValueError(f"steps must be positive and strictly increasing: {steps}")
    start = time.monotonic()
    # A mistyped --steps would otherwise fail only after the training-shard pass and leave a
    # partial `out` behind, which blocks re-running with the same --out.
    missing = [str(p) for p in (checkpoint_path(root, seed, b, s) for s in steps for b in BRANCHES)
               if not p.is_file()]
    if missing:
        raise FileNotFoundError(f"missing checkpoints: {missing}")
    out.mkdir(parents=True, exist_ok=False)
    data = root / "data/fineweb_edu_neox"
    probe = data / "probe_fineweb_edu_10M.npz"
    files = sorted((data / "train").glob("*.bin"))
    signature = dict(data_seed=100 + seed, batch=64, micro_batch=16, deterministic=True,
                     files=[[f.name, f.stat().st_size] for f in files])
    meta = dict(version=1, seed=seed, data_seed=100 + seed, n_docs=N_DOCS, prefix_len=PREFIX_LEN,
                vocab_size=CFG.vocab_size, steps=steps, branches=BRANCHES, data_signature=signature,
                started_utc=datetime.now(timezone.utc).isoformat(), slurm_job_id=os.getenv("SLURM_JOB_ID"),
                python=sys.version, torch=torch.__version__, numpy=np.__version__, cuda=torch.version.cuda,
                device=torch.cuda.get_device_name() if device.type == "cuda" else "cpu",
                dtype="float32", tf32=False, script_sha256=sha256(Path(__file__)),
                plan_sha256=sha256(REPO / "docs/PLAN.md"), probe_sha256=sha256(probe), probe=str(probe),
                model_sha256=sha256(REPO / "src/emergence/model.py"), outputs={}, checkpoints={})
    if meta["probe_sha256"] != PROBE_SHA256:
        raise ValueError("FineWeb-Edu probe sha256 mismatch")
    with np.load(probe, allow_pickle=False) as z:
        docs = select_docs(z["tokens"], z["lengths"], z["doc_id"], N_DOCS, PREFIX_LEN)

    def save(name, arrays):
        np.savez(out / name, **arrays)
        meta["outputs"][name] = sha256(out / name)

    save("docs.npz", docs)
    print(f"seed {seed}: counting targets and hashing {len(files)} training shards", flush=True)
    freq, meta["train_sha256"] = training_frequencies(
        files, steps, signature["data_seed"], signature["batch"], CFG.ctx, CFG.vocab_size)
    meta["targets_seen"] = dict(zip(map(str, steps), freq.sum(axis=1).tolist()))
    print(f"seed {seed}: cumulative counts {meta['targets_seen']}", flush=True)
    for step, counts in zip(steps, freq):
        arrays = dict(freq=counts)
        for branch in BRANCHES:
            path = checkpoint_path(root, seed, branch, step)
            print(f"seed {seed}, {step} {branch}, elapsed {time.monotonic() - start:.1f}s", flush=True)
            ck = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
            check_checkpoint(ck, root, seed, branch, step, signature)
            meta["checkpoints"][str(path)] = dict(sha256=sha256(path), config=ck["model_cfg"],
                                                  step=step, branch=branch)
            model = Transformer(ModelConfig(**ck["model_cfg"]))
            model.load_state_dict(ck["model"])
            del ck
            model.to(device)
            arrays[f"{branch}_loss"], arrays[f"{branch}_hit"] = score(model, docs["tokens"])
            del model
        save(f"step{step:06d}.npz", arrays)
    meta["elapsed_seconds"] = time.monotonic() - start
    meta["ended_utc"] = datetime.now(timezone.utc).isoformat()
    tmp = out / "meta.tmp"
    tmp.write_text(json.dumps(meta, indent=2, allow_nan=False) + "\n")
    tmp.rename(out / "meta.json")
    print(f"seed {seed}: complete in {meta['elapsed_seconds']:.1f}s", flush=True)


def parse_steps(text):
    """Comma-separated, strictly increasing positive steps (training_frequencies needs that order)."""
    try:
        steps = tuple(int(s) for s in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a comma-separated list of integers: {text!r}") from None
    if steps[0] < 1 or any(a >= b for a, b in zip(steps, steps[1:])):
        raise argparse.ArgumentTypeError(f"steps must be positive and strictly increasing: {text!r}")
    return steps


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--seed", required=True, type=int, choices=(0, 1))
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--steps", type=parse_steps, default=STEPS,
                    help="comma-separated saved steps to score (default: %(default)s)")
    args = ap.parse_args()
    if not torch.cuda.is_available() or os.getenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
        raise RuntimeError("need CUDA without a TF32 override")
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    run(args.root.resolve(), args.out, args.seed, torch.device("cuda"), args.steps)


if __name__ == "__main__":
    main()
