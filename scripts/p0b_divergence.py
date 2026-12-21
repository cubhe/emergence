#!/usr/bin/env python
"""Phase 0b: per-copy-pair statistics of split checkpoints on a probe set (PLAN v2.4 2c, 0b analysis definitions).

For every checkpoint given, each FFN layer must be a single block of width 2n made by split(): neuron j
and j + n are the two copies of parent j. This is read from the checkpoint's split record (args.grow ==
"split", model_cfg.d_ff = n), not inferred from an even width. Over the probe tokens (every row from its
first token; rows of even / odd index form the two halves) it accumulates, per pair, the five shifted sums
of the two copies' post-GELU activations (src/emergence/divergence.py) on the whole probe and on each half,
and reads the output-weight norms |v_j|, |v_{j+n}| from the checkpoint. Output:
<out>/<ckpt stem>__<probe stem>.npz with arrays of shape (n_layers, n): D, D_half0, D_half1, freq_a, freq_b,
std_a, std_b, vnorm_a, vnorm_b, and n_tokens, plus the identity of the probe and checkpoint it came from
(probe_* / ckpt_*: path, size, sha256; ckpt_step). An existing output is reused only if that identity and
the token count match; older outputs without the identity fields are reused only if their token count
matches and they are newer than the checkpoint and the probe. Forward passes use bf16 autocast on CUDA, as in
training.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.divergence import CopyPairMoments  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402


def split_parent_width(ck: dict, where: Path) -> int:
    """Parent FFN width n of a clone-split checkpoint, from its metadata; SystemExit without a split record.

    An even single-block width is not enough: B (grow none, width 2048) has it too, and its neurons j and
    j + 1024 are unrelated. train.py saves args (values as strings) and model_cfg; split() rewrites only
    ffn_blocks, so d_ff stays the trunk (parent) width. A second split (width 4 d_ff) is refused as well."""
    args, cfg = ck.get("args") or {}, ck.get("model_cfg") or {}
    n, blocks = cfg.get("d_ff"), cfg.get("ffn_blocks")
    if args.get("grow") != "split" or not isinstance(n, int) or n <= 0 or blocks is None:
        raise SystemExit(f"{where}: no split record (args.grow={args.get('grow')!r}, model_cfg.d_ff={n!r}); "
                         "copy pairs j, j + n are defined only for checkpoints made by split()")
    if len(blocks) != cfg.get("n_layers") or any(list(b) != [2 * n] for b in blocks):
        raise SystemExit(f"{where}: split record with parent width {n} but FFN blocks {blocks}; "
                         f"expects one block of width {2 * n} per layer")
    return n


def file_identity(path: Path, prefix: str) -> dict:
    """Path, size and sha256 of a file; the hash is what identifies it (a rerun can rewrite a checkpoint
    at the same path with the same size)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 24), b""):
            h.update(chunk)
    return {prefix + "path": str(path.resolve()), prefix + "size": path.stat().st_size,
            prefix + "sha256": h.hexdigest()}


def probe_rows(lengths: np.ndarray, num_tokens: int) -> int:
    """Rows read from the probe: whole rows from the first, up to the row that reaches num_tokens."""
    return min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)


# arrays measure() writes, and the identity fields written with them; an output without one of them is incomplete
OUTPUT_KEYS = ("D", "D_half0", "D_half1", "freq_a", "freq_b", "std_a", "std_b", "vnorm_a", "vnorm_b", "n_tokens")
IDENTITY_KEYS = ("probe_size", "probe_sha256", "ckpt_size", "ckpt_sha256", "ckpt_step")


def check_existing(f: Path, ck: Path, ck_ident, probe_ident: dict, want_tokens: int) -> None:
    """Refuse to reuse f unless it was computed from this probe, token count and checkpoint. ck_ident is
    called only when needed: hashing ~0.5 GB per checkpoint is wasted on older outputs, which have no hash.
    A damaged or incomplete f (e.g. an older output cut short by a killed job) is refused the same way, with a
    message instead of a zip or key error."""
    try:
        with np.load(f) as z:             # closed on return: only the scalars below are read
            files = set(z.files)
            got = {k: z[k].item() for k in ("n_tokens", "probe_path", "ckpt_path") + IDENTITY_KEYS if k in files}
    except Exception as e:
        raise SystemExit(f"{f}: unreadable ({type(e).__name__}: {e}); delete it to recompute") from None
    need = OUTPUT_KEYS + (IDENTITY_KEYS + ("probe_path", "ckpt_path") if "ckpt_sha256" in files else ())
    missing = [k for k in need if k not in files]
    if missing:
        raise SystemExit(f"{f}: incomplete, no {', '.join(missing)}; delete it to recompute")
    if int(got["n_tokens"]) != want_tokens:
        raise SystemExit(f"{f}: n_tokens {int(got['n_tokens'])} but this probe and --num-tokens give {want_tokens}; "
                         "delete it to recompute")
    if "ckpt_sha256" not in files:
        # written before identities were stored: the token count is all it records; a checkpoint or a probe
        # rewritten after the output was made (same path, same token count) would make the output stale
        for what, src in (("checkpoint", ck), ("probe", Path(probe_ident["probe_path"]))):
            if f.stat().st_mtime < src.stat().st_mtime:
                raise SystemExit(f"{f}: older than its {what} {src} and has no identity record; delete it to recompute")
        print(json.dumps({"reused_unverified_legacy": str(f)}), flush=True)
        return
    want = {**probe_ident, **ck_ident()}
    for k in IDENTITY_KEYS:
        if got[k] != want[k]:
            raise SystemExit(f"{f}: {k} {got[k]!r} differs from {want[k]!r} ({got['probe_path']}, "
                             f"{got['ckpt_path']}); delete it to recompute")


def load_model(path: Path, device: torch.device) -> Transformer:
    ck = torch.load(path, map_location="cpu", weights_only=False)
    model = Transformer(ModelConfig(**ck["model_cfg"]))
    model.load_state_dict(ck["model"])
    return model.to(device).eval()


@torch.no_grad()
def hidden_activations(model: Transformer, ids: torch.Tensor, use_amp: bool) -> list[torch.Tensor]:
    """Post-GELU FFN activations of every layer, each (B, T, width); the LM head is not evaluated."""
    for blk in model.blocks:
        blk.ffn.capture = []
    with torch.autocast(ids.device.type, dtype=torch.bfloat16, enabled=use_amp):
        x = model.embed(ids)
        for blk in model.blocks:
            x = blk(x, model.rope_cos, model.rope_sin)
    acts = [blk.ffn.capture[0] for blk in model.blocks]
    for blk in model.blocks:
        blk.ffn.capture = None
    return acts


def measure(model: Transformer, probe: dict, num_tokens: int, batch_size: int, device: torch.device,
            n: int) -> dict:
    """n: parent width from the checkpoint's split record (split_parent_width), never from the width alone."""
    if any([w.shape[0] for w in blk.ffn.up_w] != [2 * n] for blk in model.blocks):
        raise SystemExit(f"expects one FFN block of width {2 * n} per layer (a split checkpoint)")
    acc = {k: [CopyPairMoments(n, device) for _ in model.blocks] for k in ("all", 0, 1)}
    lengths = probe["lengths"]
    n_seq = probe_rows(lengths, num_tokens)
    use_amp = device.type == "cuda"
    for start in range(0, n_seq, batch_size):
        rows = np.arange(start, min(start + batch_size, n_seq))
        lens = torch.from_numpy(lengths[rows].astype(np.int64))
        t_max = int(lens.max())
        ids = torch.from_numpy(probe["tokens"][rows, :t_max].astype(np.int64)).to(device)
        mask = (torch.arange(t_max)[None, :] < lens[:, None]).to(device)
        half = torch.from_numpy(rows % 2).to(device)[:, None].expand(-1, t_max)[mask]
        for layer, h in enumerate(hidden_activations(model, ids, use_amp)):
            h = h[mask].float()
            a, b = h[:, :n], h[:, n:]
            acc["all"][layer].update(a, b)
            for k in (0, 1):
                sel = half == k
                if sel.any():
                    acc[k][layer].update(a[sel], b[sel])
    out = {}
    fin = {k: [m.finalize() for m in v] for k, v in acc.items()}
    st = lambda k, key: np.stack([f[key].cpu().numpy() for f in fin[k]])
    out["D"], out["D_half0"], out["D_half1"] = st("all", "D"), st(0, "D"), st(1, "D")
    out["freq_a"], out["freq_b"] = st("all", "freq_a"), st("all", "freq_b")
    out["std_a"], out["std_b"] = np.sqrt(st("all", "var_a")), np.sqrt(st("all", "var_b"))
    v = [blk.ffn.down_w[0].detach().float().norm(dim=0).cpu().numpy() for blk in model.blocks]
    out["vnorm_a"] = np.stack([x[:n] for x in v])
    out["vnorm_b"] = np.stack([x[n:] for x in v])
    out["n_tokens"] = np.array(int(fin["all"][0]["n"]))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ckpts", type=Path, nargs="+", required=True)
    ap.add_argument("--probes", type=Path, nargs="+", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--device", default=None)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    dev = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    probes = {p.stem: dict(np.load(p)) for p in args.probes}
    probe_ids = {p.stem: file_identity(p, "probe_") for p in args.probes}
    for ck in args.ckpts:
        if not ck.exists():
            print(json.dumps({"missing": str(ck)}), flush=True)
            continue
        # metadata only (mmap): the split record is checked before any output is reused or written
        meta = torch.load(ck, map_location="cpu", weights_only=False, mmap=True)
        n, step = split_parent_width(meta, ck), int(meta["step"])
        del meta
        ck_id: dict = {}

        def ck_ident(ck=ck, step=step, ck_id=ck_id) -> dict:
            if not ck_id:
                ck_id.update(file_identity(ck, "ckpt_"), ckpt_step=step)
            return ck_id

        model = None
        for pname, probe in probes.items():
            f = args.out / f"{ck.parent.name}__{ck.stem}__{pname}.npz"
            want_tokens = int(probe["lengths"][:probe_rows(probe["lengths"], args.num_tokens)].sum())
            if f.exists():
                check_existing(f, ck, ck_ident, probe_ids[pname], want_tokens)
                continue
            model = model or load_model(ck, dev)
            t0 = time.time()
            res = measure(model, probe, args.num_tokens, args.batch_size, dev, n)
            # write then rename: a job killed mid-write must not leave a file that a rerun would take as done
            tmp = f.with_suffix(".tmp.npz")
            np.savez(tmp, **res, **probe_ids[pname], **ck_ident())
            tmp.replace(f)
            print(json.dumps({"ckpt": str(ck), "probe": pname, "n_tokens": int(res["n_tokens"]),
                              "median_D": float(np.nanmedian(res["D"])), "seconds": round(time.time() - t0, 1)}),
                  flush=True)


if __name__ == "__main__":
    main()
