#!/usr/bin/env python
"""Phase 0b 2l (docs/PLAN.md): single-neuron and linear read-out of token-level labels after growth (Q3 / P2).

Subcommands
  run      (GPU, one seed) For the models trunk (B at 4578), B, center (A), E and E_prime at 15259, every FFN layer's
           post-GELU activations at the sampled positions of each task; per task and layer: every neuron's AUC on
           the calibration and evaluation samples, the best single neuron (chosen on calibration, oriented, scored
           on evaluation) over all neurons and, for models wider than the trunk, the mean over SUBSETS random
           subsets of the trunk width (size-matched) and, for A, the mean over SUBSETS lineage-matched subsets (one
           random copy per parent); an L2 logistic probe on all neurons and on one random subset of the trunk width. Document-bootstrap replicates (Exp(1) weights over evaluation documents, shared by every
           model, task and seed) of each evaluation AUC. fp32, no TF32. Output: <out>/probes.npz, <out>/result.json.
  analyze  (CPU) Task screening and the registered statement of 2l from the run directories of both seeds.

Data. FineWeb-Edu: the 2e documents (2048 x 512 tokens); calibration = even document index, evaluation = odd.
Pile (task code only): probe_pile_val_10M rows of length >= 512 whose first 512 tokens are not a repeat of an earlier
row's (first occurrence kept), the first 512 Github and the first 512 other such rows in file order, first 512
tokens; calibration / evaluation alternate within each list. Positions k = 1..510 of the
model input (tokens 0..510); labels are functions of tokens 0..k (the model's view at k).
Tasks (binary; undefined positions are left out):
  digit       current token contains a digit                          (token identity)
  capital     first letter of the current token is upper case        (identity; tokens with a letter only)
  word_start  current token starts with a space                       (identity)
  control     a fixed random bit per token ID (default_rng(7))       (identity; selectivity reference)
  sent_start  previous token ends with . ! or ? (not ..)              (previous token)
  line_start  previous token contains a newline                       (previous token)
  after_det   previous token is the / a / an (any case)               (previous token)
  paren       more ( than ) so far, through the current token          (context)
  quote       odd number of " so far, through the current token        (context)
  repeat      current token ID occurred earlier in the document        (context)
  near_repeat previous occurrence at distance <= 32 (repeated tokens at k > 32 only; at k <= 32 every repeat is
              near, so the class is undefined there)                  (context)
  code        the document is a Pile Github document                  (document)
Sampling: per task and split, up to N_CLASS positives and N_CLASS negatives without replacement,
default_rng([2, task index, split]) (independent of the training seed, so both seeds see the same positions).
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
from emergence import readout as ro  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402

ROOT, GAINS = pd.ROOT, pd.GAINS
SEEDS, FINAL, GROWN = (0, 1), 15259, 4578
MODELS = (("trunk", "B", GROWN), ("B", "B", FINAL), ("A", "center", FINAL), ("E", "E", FINAL),
          ("E_prime", "E_prime", FINAL))
TASKS = ("digit", "capital", "word_start", "control", "sent_start", "line_start", "after_det", "paren", "quote",
         "repeat", "near_repeat", "code")
N_CLASS, SUBSETS, SUBSET_SEED, N_REPS, BOOT_SEED, CONTROL_SEED = 5000, 20, 3, 1000, 0, 7
PILE = ROOT / "data/probe_pile_val_10M.npz"
TOKENIZER = ROOT / "models/pythia-410m/tokenizer/tokenizer.json"
N_PILE, LENGTH = 512, 512
BATCH = 32
SOURCES = ("scripts/p0b_direction.py", "scripts/p0b_gain_scores.py", "scripts/p0b_gain_stats.py",
           "src/emergence/readout.py", "src/emergence/model.py")


def provenance() -> dict:
    head, modified = pd.git_state()
    return dict(script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
                git_head=head, git_modified=modified, source_sha256={s: gs.sha256(REPO / s) for s in SOURCES},
                pile_sha256=gs.sha256(PILE), tokenizer_sha256=gs.sha256(TOKENIZER),
                started_utc=pd._now(), slurm_job_id=pd.os.getenv("SLURM_JOB_ID"), python=sys.version,
                numpy=np.__version__, torch=torch.__version__)


# ----------------------------------------------------------------------------- labels
def token_tables(vocab: int) -> dict:
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(str(TOKENIZER))
    strings = [tok.decode([i]) if i < tok.get_vocab_size() else "" for i in range(vocab)]
    first_alpha = [next((c for c in s if c.isalpha()), None) for s in strings]
    tab = dict(
        digit=np.array([any(c.isdigit() for c in s) for s in strings]),
        has_alpha=np.array([c is not None for c in first_alpha]),
        upper=np.array([c is not None and c.isupper() for c in first_alpha]),
        space=np.array([s.startswith(" ") for s in strings]),
        n_open=np.array([s.count("(") for s in strings]), n_close=np.array([s.count(")") for s in strings]),
        n_quote=np.array([s.count('"') for s in strings]),
        sent_end=np.array([s.rstrip().endswith((".", "!", "?")) and not s.rstrip().endswith("..") for s in strings]),
        newline=np.array(["\n" in s for s in strings]),
        det=np.array([s.strip().lower() in ("the", "a", "an") for s in strings]),
        control=np.random.default_rng(CONTROL_SEED).random(vocab) < 0.5)
    return tab


def task_labels(tokens: np.ndarray, tab: dict) -> dict:
    """Per task, int8 labels (n_docs, LENGTH - 1) over input positions 0..510: 1 / 0, -1 undefined
    (position 0 is undefined for every task)."""
    t = tokens[:, :LENGTH - 1]
    prev = np.concatenate([np.zeros_like(t[:, :1]), t[:, :-1]], 1)
    dist = np.concatenate([np.zeros_like(t[:, :1]), gst.previous_distance(tokens[:, :LENGTH])[:, :LENGTH - 2]], 1)
    lab = {}

    def put(name, value, defined=None):
        x = value.astype(np.int8)
        if defined is not None:
            x[~defined] = -1
        x[:, 0] = -1
        lab[name] = x

    put("digit", tab["digit"][t])
    put("capital", tab["upper"][t], tab["has_alpha"][t])
    put("word_start", tab["space"][t])
    put("control", tab["control"][t])
    put("sent_start", tab["sent_end"][prev])
    put("line_start", tab["newline"][prev])
    put("after_det", tab["det"][prev])
    put("paren", np.cumsum(tab["n_open"][t] - tab["n_close"][t], 1) > 0)
    put("quote", np.cumsum(tab["n_quote"][t], 1) % 2 == 1)
    put("repeat", dist > 0)
    late = np.arange(LENGTH - 1)[None, :] > 32
    put("near_repeat", (dist > 0) & (dist <= 32), (dist > 0) & late)
    return lab


def pile_docs() -> dict:
    with np.load(PILE, allow_pickle=False) as z:
        tokens, lengths, sets = z["tokens"], z["lengths"], z["pile_set"]
    ok = lengths >= LENGTH
    seen = set()
    for i in np.flatnonzero(ok):
        key = tokens[i, :LENGTH].tobytes()
        if key in seen:
            ok[i] = False
        seen.add(key)
    git = np.flatnonzero(ok & (sets == "Github"))[:N_PILE]
    other = np.flatnonzero(ok & (sets != "Github"))[:N_PILE]
    if len(git) < N_PILE or len(other) < N_PILE:
        raise ValueError("not enough Pile rows")
    rows = np.concatenate([git, other])
    split = np.concatenate([np.arange(N_PILE) % 2, np.arange(N_PILE) % 2])
    return dict(tokens=tokens[rows, :LENGTH].astype(np.int64), rows=rows, code=np.r_[np.ones(N_PILE), np.zeros(N_PILE)],
                split=split, sets=sets[rows])


def sample(labels: np.ndarray, docs_in_split: np.ndarray, rng, n_class: int = N_CLASS) -> tuple:
    """Positions (doc, k) of up to n_class positives and negatives among the given documents."""
    out = []
    for cls in (1, 0):
        d, k = np.nonzero(labels[docs_in_split] == cls)
        pick = rng.choice(len(d), size=min(n_class, len(d)), replace=False)
        out.append((docs_in_split[d[pick]], k[pick], np.full(len(pick), cls)))
    return tuple(np.concatenate(x) for x in zip(*out))


# ----------------------------------------------------------------------------- activations
@torch.no_grad()
def activations(model, tokens: np.ndarray, doc: np.ndarray, pos: np.ndarray, device) -> list:
    """Per layer, post-GELU activations (len(doc), width) at (doc, pos), input tokens 0..510."""
    width = model.blocks[0].ffn.width
    out = [torch.full((len(doc), width), float("nan"), device=device) for _ in model.blocks]
    docs = np.unique(doc)
    for start in range(0, len(docs), BATCH):
        chunk = docs[start:start + BATCH]
        ids = torch.as_tensor(tokens[chunk, :LENGTH - 1], dtype=torch.long, device=device)
        sel = np.flatnonzero(np.isin(doc, chunk))
        row = torch.as_tensor(np.searchsorted(chunk, doc[sel]), device=device)
        col = torch.as_tensor(pos[sel], device=device)
        x = model.embed(ids)
        for layer, blk in enumerate(model.blocks):
            x = x + blk.attn(blk.ln1(x), model.rope_cos, model.rope_sin)
            w1, b1, w2 = blk.ffn.weights()
            h = F.gelu(F.linear(blk.ln2(x), w1, b1))
            out[layer][torch.as_tensor(sel, device=device)] = h[row, col]
            x = x + F.linear(h, w2, blk.ffn.down_b)
    if not all(bool(torch.isfinite(o).all()) for o in out):
        raise RuntimeError("non-finite or unfilled activations")
    return out


# ----------------------------------------------------------------------------- bootstrap
def pair_matrix(score: torch.Tensor, y: torch.Tensor, doc: torch.Tensor, n_docs: int) -> tuple:
    """U[d, e] = sum over positives in d and negatives in e of [s_pos > s_neg] + [s_pos == s_neg] / 2;
    also the positive and negative counts per document. float64."""
    y = y.bool()
    halves = []
    for neg_first in (False, True):
        # ties ordered positives-first (strict count) or negatives-first (strict + ties); average = AUC rule
        first = torch.argsort((~y if not neg_first else y).to(torch.int8), stable=True)
        order = first[torch.argsort(score[first], stable=True)]
        yy, dd = y[order], doc[order]
        neg = torch.zeros((len(order), n_docs), dtype=torch.float64, device=score.device)
        neg[torch.arange(len(order), device=score.device)[~yy], dd[~yy]] = 1.0
        below = torch.cumsum(neg, 0) - neg
        pos_rows = below[yy]
        onehot = torch.zeros((int(yy.sum()), n_docs), dtype=torch.float64, device=score.device)
        onehot[torch.arange(len(pos_rows), device=score.device), dd[yy]] = 1.0
        halves.append(onehot.T @ pos_rows)
    u = 0.5 * (halves[0] + halves[1])
    n_pos = torch.bincount(doc[y], minlength=n_docs).double()
    n_neg = torch.bincount(doc[~y], minlength=n_docs).double()
    return u, n_pos, n_neg


def boot_auc(score: torch.Tensor, y: torch.Tensor, doc: torch.Tensor, n_docs: int, w: torch.Tensor) -> tuple:
    """Point AUC and replicates for document weights w (reps, n_docs)."""
    u, n_pos, n_neg = pair_matrix(score, y, doc, n_docs)
    point = float(u.sum() / (n_pos.sum() * n_neg.sum()))
    reps = ((w @ u) * w).sum(1) / ((w @ n_pos) * (w @ n_neg))
    return point, reps


# ----------------------------------------------------------------------------- run
def run(root, gains, out, seed, device, n_class=N_CLASS, models=None):
    models = [m for m in MODELS if models is None or m[0] in models]
    t0 = time.monotonic()
    out.mkdir(parents=True, exist_ok=False)
    result = dict(version=2, complete=False, seed=seed, settings=dict(
        n_class=n_class, models=[m[0] for m in models], subsets=SUBSETS, subset_seed=SUBSET_SEED, n_reps=N_REPS, boot_seed=BOOT_SEED,
        control_seed=CONTROL_SEED, lambdas=list(ro.LAMBDAS), lbfgs_iters=ro.LBFGS_ITERS,
        lbfgs_max_eval=ro.LBFGS_MAX_EVAL, n_pile=N_PILE, dtype="float32 activations, float64 probe", tf32=False), provenance=provenance(), checkpoints={}, tasks={})
    meta, docs = gst.load_seed(gains / f"seed{seed}", seed)
    fw = docs["tokens"].astype(np.int64)
    pile = pile_docs()
    vocab = ModelConfig().vocab_size
    tab = token_tables(vocab)
    labels = task_labels(fw, tab)
    fw_split = np.arange(len(fw)) % 2                     # 0 calibration, 1 evaluation
    samples = {}
    for ti, task in enumerate(TASKS):
        for split in (0, 1):
            rng = np.random.default_rng([2, ti, split])
            if task == "code":
                lab = np.repeat(pile["code"][:, None], LENGTH - 1, 1).astype(np.int8)
                lab[:, 0] = -1
                d, k, y = sample(lab, np.flatnonzero(pile["split"] == split), rng, n_class)
            else:
                d, k, y = sample(labels[task], np.flatnonzero(fw_split == split), rng, n_class)
            samples[(task, split)] = (d, k, y)
        result["tasks"][task] = dict(n_cal=int(len(samples[(task, 0)][2])), n_eval=int(len(samples[(task, 1)][2])),
                                     pos_cal=int(samples[(task, 0)][2].sum()), pos_eval=int(samples[(task, 1)][2].sum()))
    # union of positions per corpus
    union = {}
    for corpus in ("fw", "pile"):
        keys = [(d, k) for (task, split), (d, k, y) in samples.items() if (task == "code") == (corpus == "pile")]
        dk = np.unique(np.concatenate([d * LENGTH + k for d, k in keys]))
        union[corpus] = (dk // LENGTH, dk % LENGTH, dk)
    eval_docs = {"fw": np.flatnonzero(fw_split == 1), "pile": np.flatnonzero(pile["split"] == 1)}
    n_eval_docs = {c: len(v) for c, v in eval_docs.items()}
    w = {c: torch.as_tensor(np.random.default_rng([BOOT_SEED, i]).exponential(size=(N_REPS, n)), device=device)
         for i, (c, n) in enumerate(n_eval_docs.items())}
    signature = pd.data_signature(root, seed)
    arrays = {f"{t}_{s}_{f}": v for (t, s), vals in samples.items() for f, v in zip(("doc", "pos", "y"), vals)}
    stats = {}

    def log(msg):
        print(f"seed {seed} {time.monotonic() - t0:7.1f}s {msg}", flush=True)

    for name, branch, step in models:
        ck, digest = pd.load_checkpoint(root, seed, branch, step, signature)
        result["checkpoints"][f"{branch}_{step}"] = digest
        model = Transformer(ModelConfig(**ck["model_cfg"]))
        model.load_state_dict(ck["model"])
        del ck
        model = model.to(device).eval().requires_grad_(False)
        width = model.blocks[0].ffn.width
        trunk_width = ModelConfig().d_ff
        subsets = [torch.as_tensor(np.random.default_rng([SUBSET_SEED, s]).choice(width, trunk_width, replace=False),
                                   device=device) for s in range(SUBSETS)] if width > trunk_width else []
        # A: one random copy (j or j + n) per parent j (Carbon R2l item 1; unbiased when A equals B)
        lineage = [torch.as_tensor(np.arange(trunk_width) + trunk_width * np.random.default_rng([SUBSET_SEED, 100, s])
                                   .integers(0, 2, trunk_width), device=device) for s in range(SUBSETS)] \
            if name == "A" and width == 2 * trunk_width else []
        acts = {c: activations(model, fw if c == "fw" else pile["tokens"], union[c][0], union[c][1], device)
                for c in union}
        log(f"{name}: activations")
        for task in TASKS:
            c = "pile" if task == "code" else "fw"
            rows = {}
            for split in (0, 1):
                d, k, y = samples[(task, split)]
                doc_index = d if split == 0 else np.searchsorted(eval_docs[c], d)
                if split == 1 and not np.array_equal(eval_docs[c][doc_index], d):
                    raise RuntimeError("evaluation sample outside the evaluation documents")
                rows[split] = (torch.as_tensor(np.searchsorted(union[c][2], d * LENGTH + k), device=device),
                               torch.as_tensor(y, device=device).bool(), torch.as_tensor(doc_index, device=device))
            for layer in range(len(model.blocks)):
                xc, xe = acts[c][layer][rows[0][0]], acts[c][layer][rows[1][0]]
                yc, ye, de = rows[0][1], rows[1][1], rows[1][2]
                a_cal, a_eval = ro.auc(xc, yc), ro.auc(xe, ye)
                rec = {}
                j, sign = ro.pick(a_cal)
                p, reps = boot_auc(sign * xe[:, j].double(), ye, de, n_eval_docs[c], w[c])
                rec["single"] = (p, reps, j)
                pos_rate = float((xe[:, j] > 0).double().mean())
                if lineage:
                    ps, rs = [], []
                    for sub in lineage:
                        js, sg = ro.pick(a_cal, sub)
                        p_, r_ = boot_auc(sg * xe[:, js].double(), ye, de, n_eval_docs[c], w[c])
                        ps.append(p_)
                        rs.append(r_)
                    rec["single_lineage"] = (float(np.mean(ps)), torch.stack(rs).mean(0), -1)
                if subsets:
                    ps, rs = [], []
                    for sub in subsets:
                        js, sg = ro.pick(a_cal, sub)
                        p_, r_ = boot_auc(sg * xe[:, js].double(), ye, de, n_eval_docs[c], w[c])
                        ps.append(p_)
                        rs.append(r_)
                    rec["single_matched"] = (float(np.mean(ps)), torch.stack(rs).mean(0), -1)
                else:
                    rec["single_matched"] = rec["single"]
                fold = (rows[0][2] // 2) % 2
                lin = ro.logistic_probe(xc, yc, fold, xe)
                p, reps = boot_auc(lin["scores"].double(), ye, de, n_eval_docs[c], w[c])
                rec["linear"] = (p, reps, lin["lam"])
                if subsets:
                    lin = ro.logistic_probe(xc[:, subsets[0]], yc, fold, xe[:, subsets[0]])
                    p, reps = boot_auc(lin["scores"].double(), ye, de, n_eval_docs[c], w[c])
                    rec["linear_matched"] = (p, reps, lin["lam"])
                else:
                    rec["linear_matched"] = rec["linear"]
                for kind, (p, reps, extra) in rec.items():
                    stats[f"{name}|{task}|{layer}|{kind}"] = dict(auc=p, extra=float(extra))
                    arrays[f"reps|{name}|{task}|{layer}|{kind}"] = reps.cpu().numpy().astype(np.float64)
                stats[f"{name}|{task}|{layer}|single"]["pos_rate_eval"] = pos_rate
                arrays[f"auc_cal|{name}|{task}|{layer}"] = a_cal.cpu().numpy().astype(np.float32)
                arrays[f"auc_eval|{name}|{task}|{layer}"] = a_eval.cpu().numpy().astype(np.float32)
            log(f"{name} {task}")
        del model, acts
        torch.cuda.empty_cache()
        result["stats"] = stats
        pd.write_json(out / "result.json", result)
    result["outputs"] = {"probes.npz": pd.write_npz(out / "probes.npz", arrays)}
    result.update(complete=True, elapsed_seconds=time.monotonic() - t0, ended_utc=pd._now(),
                  max_memory_bytes=torch.cuda.max_memory_allocated() if device.type == "cuda" else None)
    pd.write_json(out / "result.json", result)
    log("complete")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("run")
    a.add_argument("--root", type=Path, default=ROOT)
    a.add_argument("--gains", type=Path, default=GAINS)
    a.add_argument("--seed", type=int, required=True, choices=SEEDS)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--n-class", type=int, default=N_CLASS, help="dry runs only")
    a.add_argument("--models", nargs="+", default=None, help="dry runs only")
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
        run(args.root, args.gains, args.out, args.seed, torch.device("cuda"), args.n_class, args.models)
    else:
        import p0b_probes_analyze as pa
        pa.run_analyze(args.runs, args.out)


if __name__ == "__main__":
    main()
