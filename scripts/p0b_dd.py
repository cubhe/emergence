"""P0b two-domain double dissociation screen and aggregate (single GPU, seeds 0 and 1).

Deterministic driver around emergence.dd_core / emergence.dd_stats. Writes only
machine-readable outputs into --out: seed{s}.npz, seed{s}.json, result.json.
"""
import argparse
import gc
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import numpy as np  # noqa: E402
import scipy  # noqa: E402
import torch  # noqa: E402
from emergence import dd_core, dd_stats  # noqa: E402
from emergence.model import Transformer, ModelConfig  # noqa: E402
from emergence.dd_core import calibrate, measure, collapse  # noqa: E402
from emergence.dd_stats import (  # noqa: E402
    select, test_pair, holm, stratified, effective_pairs, matched_controls, bootstrap_delta)

SEEDS = (0, 1)
BRANCHES = ("center", "center_rep", "E")
STEPS = {"trunk": 4578, "center": 15259, "center_rep": 15259, "E": 15259}
GROW = {"trunk": "none", "center": "split", "center_rep": "split", "E": "expand"}
LAST_BLOCKS = {"trunk": [2048], "center": [4096], "center_rep": [4096], "E": [2048, 2048]}
NOISE = {"center": 1000, "center_rep": 2000, "E": 1000}
PILE = ("PubMed Abstracts", "Github")
FW = "FineWeb-Edu"
L, PER, NCAL, NCONF, NFW, K, ALPHA = 128, 1280, 384, 512, 768, 12, 0.05
AGG_KEYS = ("gap", "after", "target", "control", "extra")
DEFAULT_ROOT = Path("/global/scratch/users/cubhe/emergence")


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def say(msg):
    print(f"[{_now()}] {msg}", flush=True)


def _gc():
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def sha256(path):
    """Hex SHA256 digest of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _f(x, shape, what):
    """float64 array with exact shape and only finite values, else ValueError."""
    a = np.asarray(x, dtype=np.float64)
    if a.shape != tuple(shape) or not np.isfinite(a).all():
        raise ValueError(f"{what}: need finite shape {tuple(shape)}, got {a.shape}")
    return a


def _i(x, shape, what):
    """int64 array with exact shape from an integer array, else ValueError."""
    a = np.asarray(x)
    if a.shape != tuple(shape) or not np.issubdtype(a.dtype, np.integer):
        raise ValueError(f"{what}: need int shape {tuple(shape)}, got {a.dtype}{a.shape}")
    return a.astype(np.int64)


def _jsonable(o):
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, np.generic):
        return o.item()
    if isinstance(o, Path):
        return str(o)
    raise TypeError(f"not JSON serializable: {type(o).__name__}")


def _save_json(path, obj):
    """Strict finite-only JSON, written to a temp file then atomically replaced."""
    text = json.dumps(obj, allow_nan=False, default=_jsonable, indent=1)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def _save_npz(path, arrs):
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as f:
        np.savez(f, **{k: np.asarray(v) for k, v in arrs.items()})
    os.replace(tmp, path)


def ckpt_path(root, seed, br):
    return Path(root) / "runs" / "p0b" / f"seed{seed}" / br / f"step{STEPS[br]:06d}.pt"


def load_ckpt(root, seed, br, device):
    """Load and validate one P0b checkpoint; return a frozen eval model on device."""
    if br not in STEPS:
        raise ValueError(f"unknown branch {br!r}")
    path = ckpt_path(root, seed, br)
    if not path.is_file():
        raise ValueError(f"missing checkpoint {path}")
    ck = torch.load(path, map_location="cpu", weights_only=False, mmap=True)
    if not isinstance(ck, dict) or not {"step", "model_cfg", "model", "args"} <= set(ck):
        raise ValueError(f"{path}: malformed checkpoint")
    if int(ck["step"]) != STEPS[br]:
        raise ValueError(f"{path}: step {ck['step']} != {STEPS[br]}")
    if not isinstance(ck["args"], dict) or not isinstance(ck["model_cfg"], dict):
        raise ValueError(f"{path}: args/model_cfg must be dicts")
    a, cfg = ck["args"], dict(ck["model_cfg"])
    want = {"init_seed": str(seed), "data_seed": str(100 + seed), "grow": GROW[br]}
    if br in NOISE:
        want["noise_seed"] = str(NOISE[br] + seed)
    bad = {k: (a.get(k), v) for k, v in want.items() if a.get(k) != v}
    if bad:
        raise ValueError(f"{path}: args mismatch (got, want) {bad}")
    blocks = cfg.get("ffn_blocks")  # per-layer block widths; check the last layer
    last = list(blocks[-1]) if isinstance(blocks, (list, tuple)) and blocks else None
    if last != LAST_BLOCKS[br]:
        raise ValueError(f"{path}: last-layer blocks {last} != {LAST_BLOCKS[br]}")
    if br != "trunk":
        src = a.get("init_from")
        if not src or Path(src).resolve() != ckpt_path(root, seed, "trunk").resolve():
            raise ValueError(f"{path}: init_from {src!r} is not the seed{seed} trunk")
    model = Transformer(ModelConfig(**cfg))
    model.load_state_dict(ck["model"])
    del ck
    return model.eval().requires_grad_(False).to(device)


def _npz(path, keys):
    """Load named arrays from an .npz without pickle; ValueError if absent."""
    if not path.is_file():
        raise ValueError(f"missing probe file {path}")
    with np.load(path, allow_pickle=False) as z:
        miss = [k for k in keys if k not in z.files]
        if miss:
            raise ValueError(f"{path}: missing keys {miss}")
        return [z[k] for k in keys]


def _unique(path, tokens, lengths, n_rows, seen, eligible=None):
    """Yield (row, int64 L-prefix) in row order for length>=L rows with unseen prefixes."""
    lengths = np.asarray(lengths).astype(np.int64)
    if lengths.shape != (n_rows,):
        raise ValueError(f"{path}: lengths shape {lengths.shape} != ({n_rows},)")
    if tokens.ndim == 2 and tokens.shape[0] == n_rows:
        get = lambda i: tokens[i, :L]  # noqa: E731
    elif tokens.ndim == 1 and tokens.size == int(lengths.sum()):
        off = np.concatenate([[0], np.cumsum(lengths)])
        get = lambda i: tokens[off[i]:off[i] + L]  # noqa: E731
    else:
        raise ValueError(f"{path}: unsupported token layout {tokens.shape}")
    for i in np.flatnonzero(lengths >= L):
        if eligible is not None and not eligible(i):
            continue
        p = np.asarray(get(i), dtype=np.int64)
        if p.shape != (L,):
            raise ValueError(f"{path}: row {i} has fewer than {L} tokens")
        key = p.tobytes()
        if key not in seen:
            seen.add(key)
            yield int(i), p


def read_docs(root):
    """Deterministic probe split. Returns (cal, confirm, agg, meta); no text/tokens in meta."""
    root = Path(root)
    pp = root / "data" / "probe_pile_val_10M.npz"
    fp = root / "data" / "fineweb_edu_neox" / "probe_fineweb_edu_10M.npz"
    tok, lens, dom, dix = _npz(pp, ("tokens", "lengths", "pile_set", "doc_index"))
    if dom.ndim != 1 or dom.shape != dix.shape:
        raise ValueError(f"{pp}: pile_set/doc_index shape mismatch")
    seen, picked = set(), {d: [] for d in PILE}
    def eligible(i):
        d = str(dom[i])
        return d in picked and len(picked[d]) < PER

    for i, p in _unique(pp, tok, lens, dom.size, seen, eligible):
        picked[str(dom[i])].append((dix[i].item(), p))
    for d in PILE:
        if len(picked[d]) < PER:
            raise ValueError(f"{pp}: only {len(picked[d])} usable {d!r} docs (< {PER})")
    flat = [i for d in PILE for i, _ in picked[d]]
    if len(set(flat)) != len(flat):
        raise ValueError(f"{pp}: duplicate doc_index among selected docs")
    tok, lens, did = _npz(fp, ("tokens", "lengths", "doc_id"))
    if did.ndim != 1:
        raise ValueError(f"{fp}: doc_id must be 1-D")
    fw = []
    for i, p in _unique(fp, tok, lens, did.size, seen):
        fw.append((did[i].item(), p))
        if len(fw) == NFW:
            break
    if len(fw) < NFW:
        raise ValueError(f"{fp}: only {len(fw)} usable docs (< {NFW})")
    if len({i for i, _ in fw}) != NFW:
        raise ValueError(f"{fp}: duplicate doc_id among selected docs")
    a, b = NCAL, NCAL + NCONF
    arr = {d: np.stack([p for _, p in picked[d]]) for d in PILE}
    ids = {d: [i for i, _ in picked[d]] for d in PILE}
    cal = [arr[d][:a] for d in PILE]
    confirm = [arr[d][a:b] for d in PILE]
    agg = {**{d: arr[d][b:] for d in PILE}, FW: np.stack([p for _, p in fw])}
    meta = {"probe_paths": {"pile": str(pp), "fineweb": str(fp)},
            "probe_sha256": {"pile": sha256(pp), "fineweb": sha256(fp)},
            "doc_ids": {"cal": {d: ids[d][:a] for d in PILE},
                        "confirm": {d: ids[d][a:b] for d in PILE},
                        "agg": {**{d: ids[d][b:] for d in PILE}, FW: [i for i, _ in fw]}}}
    return cal, confirm, agg, meta


def _calib(model, cal, device, what):
    """Check all streaming summaries against the actual last-layer width."""
    c = calibrate(model, cal, device)
    w = model.blocks[-1].ffn.width
    shapes = {"proxy": (2, w), "rms": (w // 2,)}
    return {key: _f(c[key], shapes.get(key, (w,)), f"{what} {key}")
            for key in ("mean", "proxy", "rms", "freq", "std", "norm")}


def _meas2(model, docsets, groups, mean, device, what):
    """measure() on both domains, validated and stacked to [2,N], [2,N,G], [2,N,G]."""
    rs = []
    for j, docs in enumerate(docsets):
        n, g, tag = len(docs), len(groups), f"{what} dom{j}"
        b, d, s = measure(model, docs, groups, mean, device)
        rs.append((_f(b, (n,), tag), _f(d, (n, g), tag), _f(s, (n, g), tag)))
    return tuple(np.stack(x) for x in zip(*rs))


def screen_seed(root, seed, cal, confirm, device, out):
    """Calibrate, select, confirm and test all 36 candidates of one seed.

    Writes out/seed{seed}.npz (summary arrays, no activations) and out/seed{seed}.json.
    Returns (candidate dicts in branch/rank order, center calibration summaries).
    """
    out = Path(out)
    if len(cal) != 2 or len(confirm) != 2 or any(d.ndim != 2 or d.shape[1] != L for d in (*cal, *confirm)):
        raise ValueError("cal/confirm must be two N x 128 arrays each")
    say(f"seed{seed}: calibrate trunk")
    trunk = load_ckpt(root, seed, "trunk", device)
    cals = {"trunk": _calib(trunk, cal, device, f"seed{seed} trunk")}
    for br in BRANCHES:
        say(f"seed{seed}: calibrate {br}")
        model = load_ckpt(root, seed, br, device)
        cals[br] = _calib(model, cal, device, f"seed{seed} {br}")
        del model
        _gc()
    sel = {}
    for br in ("center", "E", "center_rep"):
        fixed = sel["center"][0] if br == "center_rep" else None
        ids, xy, sc = select(cals["trunk"]["proxy"], cals[br]["proxy"], k=K, fixed=fixed)
        tag = f"seed{seed} {br} select"
        sel[br] = (_i(ids, (K,), tag), _i(xy, (K, 2), tag), _f(sc, (K,), tag))
        if len(set(sel[br][0].tolist())) != K:
            raise ValueError(f"{tag}: duplicate ids")
    if not np.array_equal(sel["center_rep"][0], sel["center"][0]):
        raise ValueError(f"seed{seed}: center_rep ids differ from fixed center ids")
    parents = list(dict.fromkeys(int(j) for br in BRANCHES for j in sel[br][0]))
    pos = {j: m for m, j in enumerate(parents)}
    say(f"seed{seed}: trunk ablations on {len(parents)} parents")
    single = [(j,) for j in parents]
    t_cal = _meas2(trunk, cal, single, cals["trunk"]["mean"], device, "trunk cal")
    t_conf = _meas2(trunk, confirm, single, cals["trunk"]["mean"], device, "trunk confirm")
    del trunk
    _gc()
    cal_strength, parent, strength = t_cal[2], t_conf[1], t_conf[2]
    arrs = {"parents": np.array(parents, dtype=np.int64), "cal_strength": cal_strength,
            "trunk_cal_baseline": t_cal[0], "trunk_cal_deltas": t_cal[1],
            "trunk_baseline": t_conf[0], "parent": parent, "strength": strength}
    child = {}
    for br in BRANCHES:
        say(f"seed{seed}: confirm {br}")
        model = load_ckpt(root, seed, br, device)
        groups = [g for x, y in sel[br][1].tolist() for g in ((x,), (y,), (x, y))]
        base, dl, st = _meas2(model, confirm, groups, cals[br]["mean"], device, f"{br} confirm")
        del model
        _gc()
        n = dl.shape[1]
        child[br] = dl.reshape(2, n, K, 3)
        arrs.update({f"{br}_baseline": base, f"{br}_child": child[br],
                     f"{br}_child_strength": st.reshape(2, n, K, 3)})
    cands = []
    for br in BRANCHES:
        ids, xy, sc = sel[br]
        for k in range(K):
            j, c = pos[int(ids[k])], child[br][:, :, k, :]
            p = dict(test_pair(parent[:, :, j], c))
            miss = {"effects", "pvals", "p", "matrix", "parent"} - set(p)
            if miss:
                raise ValueError(f"seed{seed} {br}: test_pair missing {sorted(miss)}")
            _f(p["p"], (), f"seed{seed} {br} id{int(ids[k])} p")
            p["stratified"] = stratified(cal_strength[:, :, j], strength[:, :, j], c)
            p.update(seed=int(seed), branch=br, id=int(ids[k]),
                     xy=[int(v) for v in xy[k]], score=float(sc[k]))
            cands.append(p)
    for br in ("trunk",) + BRANCHES:
        for key, values in cals[br].items():
            arrs[f"{br}_{key}"] = values
    for br in BRANCHES:
        arrs[f"{br}_ids"], arrs[f"{br}_xy"], arrs[f"{br}_score"] = sel[br]
    _save_npz(out / f"seed{seed}.npz", arrs)
    _save_json(out / f"seed{seed}.json", {"seed": int(seed), "parents": parents, "candidates": cands})
    say(f"seed{seed}: wrote {len(cands)} candidates")
    return cands, cals["center"]


def aggregate_seed(root, seed, cands, center_cal, agg, device):
    """Collapse passed center targets vs matched controls on agg corpora; None if none passed."""
    center = [p for p in cands if p["seed"] == seed and p["branch"] == "center"]
    chosen = [int(p["id"]) for p in center if p["passed"]]  # center rank order
    if not chosen:
        say(f"seed{seed}: no passed center candidate; aggregate=null")
        return None
    center_rms = center_cal["rms"]
    eligible = effective_pairs(center_cal["freq"], center_cal["std"], center_cal["norm"])
    forbidden = [int(p["id"]) for p in center] + np.flatnonzero(~eligible).tolist()
    controls = [int(c) for c in matched_controls(chosen, center_rms, forbidden=forbidden)]
    if len(controls) != len(chosen) or len(set(controls)) != len(controls) or set(controls) & set(forbidden):
        raise ValueError(f"seed{seed}: invalid matched controls {controls}")
    say(f"seed{seed}: aggregate targets {chosen} controls {controls}")
    nll = {}
    for br, groups, width in (("center", [chosen, controls], 3), ("E", [], 1)):
        model = load_ckpt(root, seed, br, device)
        for name, docs in agg.items():
            nll[br, name] = _f(collapse(model, docs, groups, device), (len(docs), width),
                               f"seed{seed} {br} collapse {name}")
        del model
        _gc()
    corpora = {}
    for name in agg:
        (a, at, ac), e = nll["center", name].T, nll["E", name][:, 0]
        x = np.stack([e - a, e - at, at - a, ac - a, at - ac], axis=1)
        tag = f"seed{seed} bootstrap {name}"
        mean, lo, hi = (_f(v, (len(AGG_KEYS),), tag) for v in bootstrap_delta(x, seed=0, reps=5000))
        corpora[name] = {key: [float(mean[c]), float(lo[c]), float(hi[c])] for c, key in enumerate(AGG_KEYS)}
    rms = np.asarray(center_rms, dtype=np.float64)
    return {"ids": chosen, "controls": controls, "target_rms": rms[chosen].tolist(),
            "control_rms": rms[controls].tolist(), "corpora": corpora}


def main(argv=None):
    ap = argparse.ArgumentParser(description="P0b DD screen + aggregate (single CUDA GPU).")
    ap.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    out = args.out
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise SystemExit(f"--out must be a new or empty directory: {out}")
    if not torch.cuda.is_available():
        raise SystemExit("CUDA is required for the formal run")
    out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    device, started = torch.device("cuda"), _now()
    say(f"read probe docs under {args.root}")
    cal, confirm, agg, meta = read_docs(args.root)
    meta.update(plan_sha256=sha256(SRC.parent / "docs" / "PLAN.md"),
                steps=STEPS, anchor_width=LAST_BLOCKS["trunk"][0], n_pred=dd_core.N_PRED,
                prefix_tokens=L, domains=list(PILE), job_id=os.environ.get("SLURM_JOB_ID"),
                intervention="zero", scipy=scipy.__version__, numpy=np.__version__,
                checkpoints={f"seed{s}/{br}": str(ckpt_path(args.root, s, br))
                             for s in SEEDS for br in STEPS})
    cands, center_cal = [], {}
    for s in SEEDS:
        got, center_cal[s] = screen_seed(args.root, s, cal, confirm, device, out)
        cands += got
    n_exp = len(SEEDS) * len(BRANCHES) * K
    if len(cands) != n_exp:
        raise ValueError(f"expected {n_exp} candidates, got {len(cands)}")
    say(f"holm over {len(cands)} candidates")
    pv = _f(np.array([p["p"] for p in cands]), (len(cands),), "p")
    adj = _f(holm(pv), pv.shape, "holm p_adj")
    for p, a in zip(cands, adj):
        p.update(p_adj=float(a), passed=bool(a <= ALPHA))
    aggregate = {str(s): aggregate_seed(args.root, s, cands, center_cal[s], agg, device) for s in SEEDS}
    meta.update(root=str(args.root), out=str(out.resolve()), seeds=list(SEEDS), k=K,
                started=started, finished=_now(), torch=torch.__version__,
                source_sha256={"scripts/p0b_dd.py": sha256(__file__),
                               "emergence/model.py": sha256(SRC / "emergence" / "model.py"),
                               "emergence/dd_core.py": sha256(dd_core.__file__),
                               "emergence/dd_stats.py": sha256(dd_stats.__file__)})
    _save_json(out / "result.json", {"meta": meta, "candidates": cands, "aggregate": aggregate,
                                     "alpha": ALPHA, "device": torch.cuda.get_device_name(device)})
    say(f"wrote {out / 'result.json'}")


if __name__ == "__main__":
    main()
