#!/usr/bin/env python
"""Cross-seed Rosetta matching between two GPT-NeoX checkpoints (all neurons, all layers).

Pass 1 computes per-neuron moments of both models on the probe set. Each later pass takes
a block of model-A layers, accumulates the (A-block x all-B) Pearson correlation matrix in
fp32 (full-precision matmul; --tf32 opts in to TF32, which flipped 3 of 6,204 near-tie pairs
in a 200k-token test), and updates global top-2 partners in both directions.
Rosetta pairs are mutual global top-1 partners with corr >= --min-corr (reference default
0.0); dead neurons (std < 1e-6) never match.

Outputs in --out:
  summary.json  counts per layer, config, timings
  matches.npz   moments of both models; top-2 partners both ways; mutual pairs (a, b, corr)
Global neuron index = layer * d_ff + channel.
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
from emergence.neuron_stats import (ColumnTopTwo, MLPActivationCapture, NeuronMoments,  # noqa: E402
                                    TopTwo, mutual_best, row_top_two, standardize)
from transformers import GPTNeoXForCausalLM  # noqa: E402


def load_model(path: Path, device: torch.device):
    model = GPTNeoXForCausalLM.from_pretrained(str(path), dtype=torch.bfloat16)
    return model.eval().to(device)


def probe_batches(probe: dict, num_tokens: int, batch_size: int, device: torch.device):
    """Yield (input_ids (B, T) int64, token_mask (B, T) bool) covering the first num_tokens real tokens."""
    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)
    for start in range(0, n_seq, batch_size):
        lens = torch.from_numpy(lengths[start:start + batch_size].astype(np.int64))
        t_max = int(lens.max())
        ids = torch.from_numpy(probe["tokens"][start:start + batch_size, :t_max].astype(np.int64))
        mask = torch.arange(t_max)[None, :] < lens[:, None]
        yield ids.to(device, non_blocking=True), mask.to(device, non_blocking=True)


@torch.inference_mode()
def capture(model, ids: torch.Tensor, mask: torch.Tensor) -> MLPActivationCapture:
    with MLPActivationCapture(model.gpt_neox.layers) as cap:
        model.gpt_neox(input_ids=ids, attention_mask=mask.long())
    return cap


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model-a", type=Path, required=True)
    ap.add_argument("--model-b", type=Path, required=True)
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--a-block-layers", type=int, default=12)
    ap.add_argument("--min-corr", type=float, default=0.0)
    ap.add_argument("--tf32", action="store_true", help="allow TF32 matmul (faster, flips near-tie pairs)")
    args = ap.parse_args()
    if (args.out / "summary.json").exists():
        raise SystemExit(f"refusing to overwrite {args.out}")
    args.out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = args.tf32
    dev = torch.device("cuda")
    t0 = time.time()

    probe = dict(np.load(args.probe))
    model_a, model_b = load_model(args.model_a, dev), load_model(args.model_b, dev)
    la, d_ff = model_a.config.num_hidden_layers, model_a.config.intermediate_size
    lb, d_ff_b = model_b.config.num_hidden_layers, model_b.config.intermediate_size
    n_a, n_b = la * d_ff, lb * d_ff_b

    mom_a, mom_b = NeuronMoments(n_a, dev), NeuronMoments(n_b, dev)
    for ids, mask in probe_batches(probe, args.num_tokens, args.batch_size, dev):
        mom_a.update(capture(model_a, ids, mask).gather(mask))
        mom_b.update(capture(model_b, ids, mask).gather(mask))
    st_a, st_b = mom_a.finalize(), mom_b.finalize()
    n_tok = mom_a.n
    t_stats = time.time() - t0

    cols = ColumnTopTwo(n_b, dev)
    row_parts: list[TopTwo] = []
    for blk_start in range(0, la, args.a_block_layers):
        layer_ids = list(range(blk_start, min(blk_start + args.a_block_layers, la)))
        c0, c1 = layer_ids[0] * d_ff, (layer_ids[-1] + 1) * d_ff
        acc = torch.zeros(c1 - c0, n_b, device=dev)
        for ids, mask in probe_batches(probe, args.num_tokens, args.batch_size, dev):
            za = standardize(capture(model_a, ids, mask).gather(mask, layer_ids), st_a, slice(c0, c1))
            zb = standardize(capture(model_b, ids, mask).gather(mask), st_b)
            acc.addmm_(za.T, zb)
            del za, zb
        corr = acc.div_(n_tok)
        corr[st_a["dead"][c0:c1]] = float("-inf")
        corr[:, st_b["dead"]] = float("-inf")
        row_parts.append(row_top_two(corr))
        cols.update(corr, c0)
        del acc, corr
        torch.cuda.empty_cache()

    rows = TopTwo(*[torch.cat([getattr(p, f) for p in row_parts]) for f in ("best_val", "best_idx", "second_val")])
    col_res = cols.result()
    pairs = mutual_best(rows, col_res, args.min_corr)
    pair_corr = rows.best_val[pairs[:, 0]]

    def np_(t: torch.Tensor) -> np.ndarray:
        return t.detach().cpu().numpy()

    np.savez(args.out / "matches.npz",
             a_mean=np_(st_a["mean"]), a_std=np_(st_a["std"]), a_frac_pos=np_(st_a["frac_pos"]),
             b_mean=np_(st_b["mean"]), b_std=np_(st_b["std"]), b_frac_pos=np_(st_b["frac_pos"]),
             a_best_val=np_(rows.best_val), a_best_idx=np_(rows.best_idx), a_second_val=np_(rows.second_val),
             b_best_val=np_(col_res.best_val), b_best_idx=np_(col_res.best_idx), b_second_val=np_(col_res.second_val),
             pairs=np_(pairs), pair_corr=np_(pair_corr))
    pa = np_(pairs[:, 0]) // d_ff
    summary = {
        "n_rosetta": int(pairs.shape[0]),
        "n_tokens": int(n_tok),
        "n_neurons_a": n_a, "n_neurons_b": n_b,
        "dead_a": int(st_a["dead"].sum()), "dead_b": int(st_b["dead"].sum()),
        "rosetta_per_layer_a": np.bincount(pa, minlength=la).tolist(),
        "pair_corr_median": float(np.median(np_(pair_corr))) if pairs.shape[0] else None,
        "seconds_stats": round(t_stats, 1), "seconds_total": round(time.time() - t0, 1),
        "gpu": torch.cuda.get_device_name(dev),
        "args": {k: str(v) for k, v in vars(args).items()},
    }
    (args.out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
