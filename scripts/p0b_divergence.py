#!/usr/bin/env python
"""Phase 0b: per-copy-pair statistics of split checkpoints on a probe set (PLAN v2.4 2c, 0b analysis definitions).

For every checkpoint given, each FFN layer must be a single block of width 2n made by split(): neuron j
and j + n are the two copies of parent j. Over the probe tokens (every row from its first token; rows of
even / odd index form the two halves) it accumulates, per pair, the five shifted sums of the two copies'
post-GELU activations (src/emergence/divergence.py) on the whole probe and on each half, and reads the
output-weight norms |v_j|, |v_{j+n}| from the checkpoint. Output: <out>/<ckpt stem>__<probe stem>.npz with
arrays of shape (n_layers, n): D, D_half0, D_half1, freq_a, freq_b, std_a, std_b, vnorm_a, vnorm_b, and
n_tokens. Forward passes use bf16 autocast on CUDA, as in training.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.divergence import CopyPairMoments  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402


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


def measure(model: Transformer, probe: dict, num_tokens: int, batch_size: int, device: torch.device) -> dict:
    widths = [blk.ffn.width for blk in model.blocks]
    if any(len(blk.ffn.up_w) != 1 or w % 2 for blk, w in zip(model.blocks, widths)):
        raise SystemExit("expects one FFN block of even width per layer (a split checkpoint)")
    n = widths[0] // 2
    acc = {k: [CopyPairMoments(n, device) for _ in model.blocks] for k in ("all", 0, 1)}
    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)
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
    for ck in args.ckpts:
        if not ck.exists():
            print(json.dumps({"missing": str(ck)}), flush=True)
            continue
        model = None
        for pname, probe in probes.items():
            f = args.out / f"{ck.parent.name}__{ck.stem}__{pname}.npz"
            if f.exists():
                continue
            model = model or load_model(ck, dev)
            t0 = time.time()
            res = measure(model, probe, args.num_tokens, args.batch_size, dev)
            np.savez(f, **res)
            print(json.dumps({"ckpt": str(ck), "probe": pname, "n_tokens": int(res["n_tokens"]),
                              "median_D": float(np.nanmedian(res["D"])), "seconds": round(time.time() - t0, 1)}),
                  flush=True)


if __name__ == "__main__":
    main()
