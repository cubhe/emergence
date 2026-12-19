#!/usr/bin/env python
"""Phase 0a item 1c: why do Rosetta neurons of step 1000 stop being Rosetta neurons by step 10000?

Two streaming measurements over the probe set, per neuron of model a (seed 0). Groups (G1, G0, ...)
and the registered readings are computed afterwards by scripts/analyze_p0a_mechanism.py.

  token  For each --models checkpoint: cross-fitted R^2 of predicting each neuron's activation by its
         token-ID conditional mean (R^2_tok) and by its in-document position mean (R^2_pos; every probe
         row starts at its document's first token, so the row position is the document position).
         Means are fitted on one document-parity half with pseudo-count --k shrinkage toward the half
         mean and evaluated on the other half; both directions are averaged.
         Output: <out>/token_<run>_<step>.npz (e.g. token_pythia-410m_step1000.npz) with r2_tok, r2_pos,
         std, frac_pos, dead (all neurons).

  ridge  Target: activation of each neuron of --model-target (a at step 1000), all 4096 per layer.
         Features: all neurons of the same layer of each --model-features checkpoint (a and b at step
         10000), standardised on the fit folds. Folds = probe row (document) index mod 4. For split s,
         selection folds S_0 = {0, 1}, S_1 = {2, 3} and evaluation folds E_s = the other two. The script
         stores, for every lambda in --lambdas:
           inner[s, l, i]  mean R^2 of fitting on one selection fold and evaluating on the other
                           (both directions), used to choose lambda per neuron;
           outer[s, l, i]  R^2 of the fit on S_s evaluated on E_s;
         with and without the same-index feature (r2 / r2_excl; the exclusion matters only when the
         features come from the target's own run), and the best single feature's eval rho^2 (chosen
         by |corr| on S_s). Output: <out>/ridge_<features run>_<step>.npz.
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
from emergence.neuron_stats import MLPActivationCapture, NeuronMoments  # noqa: E402
from emergence.probes import FoldMoments, ridge_r2  # noqa: E402
from emergence.token_stats import TokenConditionalSums  # noqa: E402
from transformers import GPTNeoXForCausalLM  # noqa: E402

SPLITS = (([0, 1], [2, 3]), ([2, 3], [0, 1]))


def load_model(path: Path, device: torch.device):
    model = GPTNeoXForCausalLM.from_pretrained(str(path), dtype=torch.bfloat16)
    return model.eval().to(device)


def tag(path: Path) -> str:
    """'pythia-410m-seed1_step10000' for .../pythia-410m-seed1/step10000."""
    return f"{path.parent.name}_{path.name}"


def batches(probe: dict, num_tokens: int, batch_size: int, device: torch.device):
    """Yield (ids (B, T), mask (B, T), row (B,)) over the first rows holding num_tokens real tokens."""
    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)
    for start in range(0, n_seq, batch_size):
        rows = np.arange(start, min(start + batch_size, n_seq))
        lens = torch.from_numpy(lengths[rows].astype(np.int64))
        t_max = int(lens.max())
        ids = torch.from_numpy(probe["tokens"][rows, :t_max].astype(np.int64))
        mask = torch.arange(t_max)[None, :] < lens[:, None]
        yield ids.to(device), mask.to(device), torch.from_numpy(rows).to(device)


@torch.inference_mode()
def capture(model, ids: torch.Tensor, mask: torch.Tensor) -> MLPActivationCapture:
    with MLPActivationCapture(model.gpt_neox.layers) as cap:
        model.gpt_neox(input_ids=ids, attention_mask=mask.long())
    return cap


def per_token(rows: torch.Tensor, mask: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """Row index and in-row position of each valid token, in MLPActivationCapture.gather order."""
    r = rows[:, None].expand_as(mask)[mask]
    pos = torch.arange(mask.shape[1], device=mask.device)[None, :].expand_as(mask)[mask]
    return r, pos


def run_token(args, probe: dict, dev: torch.device) -> None:
    for path in args.models:
        out_file = args.out / f"token_{tag(path)}.npz"
        if out_file.exists():
            print(f"skip existing {out_file}")
            continue
        t0 = time.time()
        model = load_model(path, dev)
        n_layers, d_ff = model.config.num_hidden_layers, model.config.intermediate_size
        vocab = model.config.vocab_size
        res = {k: np.full(n_layers * d_ff, np.nan) for k in ("r2_tok", "r2_pos", "std", "frac_pos")}
        res["dead"] = np.zeros(n_layers * d_ff, dtype=bool)
        n_tok = 0
        for blk in range(0, n_layers, args.block_layers):
            layer_ids = list(range(blk, min(blk + args.block_layers, n_layers)))
            c0, c1 = layer_ids[0] * d_ff, (layer_ids[-1] + 1) * d_ff
            tok = TokenConditionalSums(vocab, c1 - c0, dev)
            pos = TokenConditionalSums(probe["tokens"].shape[1], c1 - c0, dev)
            mom = NeuronMoments(c1 - c0, dev)
            for ids, mask, rows in batches(probe, args.num_tokens, args.batch_size, dev):
                x = capture(model, ids, mask).gather(mask, layer_ids)
                r, p = per_token(rows, mask)
                half = r % 2
                tok.update(ids[mask], half, x)
                pos.update(p, half, x)
                mom.update(x)
                del x
            st = mom.finalize()
            n_tok = mom.n
            dead = st["dead"].cpu().numpy()
            for name, acc in (("r2_tok", tok), ("r2_pos", pos)):
                v = acc.crossfit_r2(k=args.k).cpu().numpy()
                v[dead] = np.nan
                res[name][c0:c1] = v
            res["std"][c0:c1] = st["std"].cpu().numpy()
            res["frac_pos"][c0:c1] = st["frac_pos"].cpu().numpy()
            res["dead"][c0:c1] = dead
            del tok, pos, mom
            torch.cuda.empty_cache()
            print(f"{path.name} layers {layer_ids[0]}-{layer_ids[-1]} done at {time.time() - t0:.0f} s", flush=True)
        np.savez(out_file, **res, n_tokens=n_tok, k=args.k)
        print(json.dumps({"model": str(path), "n_tokens": int(n_tok), "seconds": round(time.time() - t0, 1),
                          "median_r2_tok": float(np.nanmedian(res["r2_tok"])),
                          "median_r2_pos": float(np.nanmedian(res["r2_pos"]))}), flush=True)
        del model
        torch.cuda.empty_cache()


def run_ridge(args, probe: dict, dev: torch.device) -> None:
    model_t = load_model(args.model_target, dev)
    n_layers, d_ff = model_t.config.num_hidden_layers, model_t.config.intermediate_size
    lambdas = args.lambdas
    same_index = torch.arange(d_ff, device=dev)
    for path in args.model_features:
        out_file = args.out / f"ridge_{tag(path)}.npz"
        if out_file.exists():
            print(f"skip existing {out_file}")
            continue
        t0 = time.time()
        model_f = load_model(path, dev)
        assert model_f.config.intermediate_size == d_ff and model_f.config.num_hidden_layers == n_layers
        fms = [FoldMoments(4, d_ff, d_ff, dev, total_device="cpu", flush_every=args.flush_every)
               for _ in range(n_layers)]
        for ids, mask, rows in batches(probe, args.num_tokens, args.batch_size, dev):
            cap_t, cap_f = capture(model_t, ids, mask), capture(model_f, ids, mask)
            fold = per_token(rows, mask)[0] % 4
            for layer in range(n_layers):
                fms[layer].update(cap_f.gather(mask, [layer]), cap_t.gather(mask, [layer]), fold)
            del cap_t, cap_f
        t_pass = time.time() - t0
        shape = (2, len(lambdas), n_layers * d_ff)
        # float64: neighbouring lambdas can differ by less than float32 resolution (lambda choice, boundary share)
        res = {k: np.full(shape, np.nan) for k in ("inner_r2", "inner_r2_excl", "outer_r2", "outer_r2_excl")}
        res |= {k: np.full((2, n_layers * d_ff), np.nan) for k in ("rho2", "rho2_excl")}
        singular, projected = [], []      # projected rows: layer, split, fit (0, 1 inner; 2 outer), lambda, min_eig
        n_fold = None
        for layer, fm in enumerate(fms):
            sl = slice(layer * d_ff, (layer + 1) * d_ff)
            n_fold = fm.n.cpu().numpy()
            for s, (sel, ev) in enumerate(SPLITS):
                inner = [ridge_r2(fm.pooled([a], dev), fm.pooled([b], dev), lambdas, same_index)
                         for a, b in ((sel[0], sel[1]), (sel[1], sel[0]))]
                outer = ridge_r2(fm.pooled(sel, dev), fm.pooled(ev, dev), lambdas, same_index)
                for key in ("r2", "r2_excl"):
                    res[f"inner_{key}"][s, :, sl] = (0.5 * (inner[0][key] + inner[1][key])).cpu().numpy()
                    res[f"outer_{key}"][s, :, sl] = outer[key].cpu().numpy()
                res["rho2"][s, sl] = outer["rho2"].cpu().numpy()
                res["rho2_excl"][s, sl] = outer["rho2_excl"].cpu().numpy()
                if any(x["singular_lambda0"] for x in inner + [outer]):
                    singular.append([layer, s])
                for part, x in enumerate(inner + [outer]):
                    projected += [[layer, s, part, lam, x["min_eig"]] for lam in x["psd_projected"]]
            fms[layer] = None    # free host memory of finished layers
            print(f"{path.name} layer {layer} solved at {time.time() - t0:.0f} s", flush=True)
        np.savez(out_file, **res, lambdas=np.array(lambdas), n_tokens_per_fold=n_fold,
                 splits=np.array(SPLITS), singular_lambda0=np.array(singular, dtype=np.int64).reshape(-1, 2),
                 psd_projected=np.array(projected, dtype=np.float64).reshape(-1, 5))
        print(json.dumps({"target": str(args.model_target), "features": str(path),
                          "seconds_pass": round(t_pass, 1), "seconds_total": round(time.time() - t0, 1)}),
              flush=True)
        del model_f, fms
        torch.cuda.empty_cache()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    for name in ("token", "ridge"):
        p = sub.add_parser(name)
        p.add_argument("--probe", type=Path, required=True)
        p.add_argument("--out", type=Path, required=True)
        p.add_argument("--num-tokens", type=int, default=10_000_000)
        p.add_argument("--batch-size", type=int, default=8)
        if name == "token":
            p.add_argument("--models", type=Path, nargs="+", required=True)
            p.add_argument("--k", type=float, default=20.0, help="pseudo-count of the shrunk conditional means")
            p.add_argument("--block-layers", type=int, default=12, help="layers per pass (GPU memory)")
        else:
            p.add_argument("--model-target", type=Path, required=True)
            p.add_argument("--model-features", type=Path, nargs="+", required=True)
            p.add_argument("--lambdas", type=float, nargs="+", default=[0.0, 1e-6, 1e-4, 1e-2, 1.0, 10.0])
            p.add_argument("--flush-every", type=int, default=64)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = False
    dev = torch.device("cuda")
    probe = dict(np.load(args.probe))
    (args.out / f"args_{args.mode}.json").write_text(json.dumps({k: str(v) for k, v in vars(args).items()}, indent=1))
    if args.mode == "token":
        run_token(args, probe, dev)
    else:
        run_ridge(args, probe, dev)


if __name__ == "__main__":
    main()
