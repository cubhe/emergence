"""Deterministic last-layer FFN intervention core (src/emergence/dd_core.py).

Each document is one row of 128 token ids. The model reads tokens 0..126 and is scored on the 64
predictions made at positions 63..126 (targets: tokens 64..127); there is no padding.
All quantities refer to the final residual stream before ``ln_f`` (``x``, shape [T, d]) and to the
post-GELU activations of the last block's FFN (``h``, shape [T, W]), where T = batch * 64. The FFN
down-projection is ``V = model.blocks[-1].ffn.weights()[2]`` with shape [d, W] (all neuron blocks
concatenated). Pair j couples units j and j + W/2.

Model computations run in fp32 without autocast; statistics are accumulated in fp64.
The model must be in eval() mode with fp32 parameters that have ``requires_grad=False``.
"""
from __future__ import annotations

from collections.abc import Iterator

import numpy as np
import torch
import torch.nn.functional as F

__all__ = ["batches", "features", "nll", "calibrate", "measure", "collapse"]

DOC_LEN = 128                     # tokens per document
N_PRED = 64                       # scored predictions per document
IN_LEN = DOC_LEN - 1              # 127 input tokens
POS0 = DOC_LEN - N_PRED - 1       # 63, first scored position


# ----------------------------------------------------------------------------- validation helpers

def _check_docs(docs) -> np.ndarray:
    """Validate a docs array: numpy, integer dtype, shape [N >= 1, 128], non-negative ids."""
    if not isinstance(docs, np.ndarray):
        raise TypeError(f"docs must be a numpy.ndarray, got {type(docs).__name__}")
    if docs.ndim != 2 or docs.shape[1] != DOC_LEN:
        raise ValueError(f"docs must have shape [N, {DOC_LEN}], got {docs.shape}")
    if docs.shape[0] < 1:
        raise ValueError("docs must contain at least one document")
    if not np.issubdtype(docs.dtype, np.integer):
        raise TypeError(f"docs must have an integer dtype, got {docs.dtype}")
    if docs.min() < 0:
        raise ValueError("docs contain negative token ids")
    return docs


def _check_pos_int(value, name: str) -> int:
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, (int, np.integer)) or value < 1:
        raise ValueError(f"{name} must be a positive integer, got {value!r}")
    return int(value)


def _check_model(model) -> None:
    """Require eval() mode and frozen fp32 parameters."""
    if any(m.training for m in model.modules()):
        raise ValueError("model must be in eval() mode")
    for name, p in model.named_parameters():
        if p.requires_grad:
            raise ValueError(f"parameter {name!r} must have requires_grad=False")
        if p.dtype != torch.float32:
            raise ValueError(f"parameter {name!r} must be float32, got {p.dtype}")


def _check_mean(mean, width: int) -> np.ndarray:
    if not isinstance(mean, np.ndarray):
        raise TypeError(f"mean must be a numpy.ndarray, got {type(mean).__name__}")
    if mean.shape != (width,):
        raise ValueError(f"mean must have shape [{width}], got {mean.shape}")
    if not np.issubdtype(mean.dtype, np.floating):
        raise TypeError(f"mean must have a floating dtype, got {mean.dtype}")
    out = mean.astype(np.float64, copy=False)
    if not np.all(np.isfinite(out)):
        raise ValueError("mean contains non-finite values")
    return out


def _index_list(seq, upper: int, what: str) -> list[int]:
    """Convert a sequence of distinct indices in [0, upper) to a list of Python ints."""
    if isinstance(seq, np.ndarray):
        if seq.ndim != 1 or not (seq.size == 0 or np.issubdtype(seq.dtype, np.integer)):
            raise TypeError(f"{what} must be a 1-D integer array, got shape {seq.shape} dtype {seq.dtype}")
        vals = [int(v) for v in seq.tolist()]
    elif isinstance(seq, (list, tuple, range)):
        vals = []
        for v in seq:
            if isinstance(v, (bool, np.bool_)) or not isinstance(v, (int, np.integer)):
                raise TypeError(f"{what} must contain integers, got {type(v).__name__}")
            vals.append(int(v))
    else:
        raise TypeError(f"{what} must be a list, tuple, range or 1-D integer array, got {type(seq).__name__}")
    for v in vals:
        if not 0 <= v < upper:
            raise ValueError(f"{what}: index {v} out of range [0, {upper})")
    if len(set(vals)) != len(vals):
        raise ValueError(f"{what} contains duplicate indices: {vals}")
    return vals


def _group_arrays(groups, width: int) -> tuple[np.ndarray, np.ndarray]:
    """Pack 1- or 2-unit groups as units [G, 2] (single groups repeat the unit) and a mask [G, 2]."""
    if not isinstance(groups, (list, tuple)):
        raise TypeError(f"groups must be a list or tuple of index tuples, got {type(groups).__name__}")
    units = np.zeros((len(groups), 2), dtype=np.int64)
    mask = np.zeros((len(groups), 2), dtype=np.float32)
    for i, grp in enumerate(groups):
        ids = _index_list(grp, width, f"groups[{i}]")
        if len(ids) not in (1, 2):
            raise ValueError(f"groups[{i}] must hold one or two distinct units, got {len(ids)}")
        units[i] = (ids[0], ids[-1])
        mask[i, : len(ids)] = 1.0
    return units, mask


def _pair_half(width: int) -> int:
    if width % 2:
        raise ValueError(f"last-layer FFN width must be even for pairing, got {width}")
    return width // 2


def _down(model) -> torch.Tensor:
    """Detached down-projection V [d, W] of the last FFN (call under no_grad)."""
    v = model.blocks[-1].ffn.weights()[2].detach()
    if v.ndim != 2:
        raise RuntimeError(f"unexpected down-projection shape {tuple(v.shape)}")
    return v


# ----------------------------------------------------------------------------- core passes

def _iter_batches(docs: np.ndarray, device, batch_size: int) -> Iterator[tuple[torch.Tensor, torch.Tensor]]:
    for i in range(0, docs.shape[0], batch_size):
        arr = np.asarray(docs[i : i + batch_size], dtype=np.int64)
        t = torch.tensor(arr, dtype=torch.long, device=device)
        yield t[:, :IN_LEN], t[:, DOC_LEN - N_PRED :]


def batches(docs, device, batch_size=8) -> Iterator[tuple[torch.Tensor, torch.Tensor]]:
    """Yield consecutive (input [B, 127], target [B, 64]) long tensors on ``device``.

    Inputs are tokens 0..126 and targets tokens 64..127, i.e. predictions at positions 63..126.
    The last batch may be smaller. Arguments are validated eagerly.
    """
    docs = _check_docs(docs)
    bs = _check_pos_int(batch_size, "batch_size")
    return _iter_batches(docs, device, bs)


@torch.no_grad()
def _features(model, ids: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    if not torch.is_tensor(ids) or ids.dtype != torch.long or ids.ndim != 2 or ids.shape[1] != IN_LEN:
        raise ValueError(f"ids must be a long tensor of shape [B, {IN_LEN}]")
    if ids.shape[0] < 1:
        raise ValueError("ids must contain at least one row")
    ffn = model.blocks[-1].ffn
    prev = ffn.capture
    cap: list[torch.Tensor] = []
    ffn.capture = cap
    try:
        x = model.embed(ids)
        for blk in model.blocks:
            x = blk(x, model.rope_cos, model.rope_sin)
    finally:
        ffn.capture = prev
    if len(cap) != 1:
        raise RuntimeError(f"expected one captured activation from the last FFN, got {len(cap)}")
    h = cap[0]
    if x.dtype != torch.float32 or h.dtype != torch.float32:
        raise RuntimeError("activations are not fp32 (autocast must be disabled)")
    sl = slice(POS0, POS0 + N_PRED)
    return x[:, sl].reshape(-1, x.shape[-1]), h[:, sl].reshape(-1, h.shape[-1])


@torch.no_grad()
def features(model, ids: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """Return (final residual before ln_f [B*64, d], last-layer post-GELU [B*64, W]) at positions 63..126.

    Only the last block's ``ffn.capture`` is used; its previous value is always restored.
    """
    _check_model(model)
    return _features(model, ids)


def _nll(model, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    if not torch.is_tensor(x) or x.ndim not in (2, 3) or x.dtype != torch.float32:
        raise ValueError("x must be a float32 tensor of shape [T, d] or [C, T, d]")
    if not torch.is_tensor(y) or y.ndim != 2 or y.shape[1] != N_PRED or y.dtype != torch.long:
        raise ValueError(f"y must be a long tensor of shape [B, {N_PRED}]")
    if y.shape[0] * N_PRED != x.shape[-2]:
        raise ValueError(f"x has {x.shape[-2]} rows per intervention, expected {y.shape[0] * N_PRED}")
    tgt = y.reshape(-1)
    if x.ndim == 3:
        tgt = tgt.repeat(x.shape[0])
    logits = F.linear(model.ln_f(x), model.embed.weight)
    if logits.dtype != torch.float32:
        raise RuntimeError("logits are not fp32 (autocast must be disabled)")
    loss = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), tgt, reduction="none")
    return loss.view(x.shape[:-1])


def nll(model, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    """Per-token NLL of residuals ``x`` ([T, d] or [C, T, d]) against targets ``y`` [B, 64].

    Targets are repeated over the C interventions. Returns a tensor of shape ``x.shape[:-1]``;
    the result stays differentiable with respect to ``x``.
    """
    _check_model(model)
    return _nll(model, x, y)


# ----------------------------------------------------------------------------- statistics

@torch.no_grad()
def calibrate(model, domains, device, batch_size=8) -> dict[str, np.ndarray]:
    """Single pass over two equally sized domains; returns fp64 numpy arrays.

    'mean'  [W]     pooled mean of h over both domains.
    'proxy' [2, W]  per domain E[-h * g], g = dNLL_token/dx @ V (zero-ablation proxy).
    'freq', 'std', 'norm' [W] positive fraction, pooled std of h and output-column norm.
    'rms'   [W/2]   sqrt(E_pooled[(h_j - h_{j+W/2})^2]) * ||v_j - v_{j+W/2}|| / 2.
    """
    _check_model(model)
    if not isinstance(domains, (list, tuple)) or len(domains) != 2:
        raise ValueError("domains must be a list of exactly two docs arrays")
    domains = [_check_docs(d) for d in domains]
    if domains[0].shape[0] != domains[1].shape[0]:
        raise ValueError(f"domains must have equal length, got {domains[0].shape[0]} and {domains[1].shape[0]}")
    bs = _check_pos_int(batch_size, "batch_size")
    v = _down(model)
    width = v.shape[1]
    half = _pair_half(width)

    acc = dict(dtype=torch.float64, device=device)
    s_h = torch.zeros((2, width), **acc)
    positive = torch.zeros(width, **acc)
    second = torch.zeros(width, **acc)
    s_gh = torch.zeros((2, width), **acc)
    s_sq = torch.zeros((2, half), **acc)
    counts = [0, 0]

    for k, docs in enumerate(domains):
        for inp, tgt in _iter_batches(docs, device, bs):
            x, h = _features(model, inp)
            if h.shape[1] != width:
                raise RuntimeError(f"activation width {h.shape[1]} != down-projection width {width}")
            x = x.detach().requires_grad_(True)
            with torch.enable_grad():
                (gx,) = torch.autograd.grad(_nll(model, x, tgt).sum(), x)
            g = (gx @ v).double()                     # dNLL/dh per token, [T, W]
            h64 = h.double()
            s_h[k] += h64.sum(0)
            positive += (h > 0).sum(0)
            second += h64.square().sum(0)
            s_gh[k] += g.mul_(h64).sum(0)            # in place: g becomes g * h
            s_sq[k] += h64[:, :half].sub_(h64[:, half:]).square_().sum(0)
            counts[k] += h.shape[0]

    n0, n1 = counts
    mean = (s_h[0] + s_h[1]) / (n0 + n1)
    n = torch.tensor([[n0], [n1]], **acc)
    proxy = -s_gh / n
    std = (second / (n0 + n1) - mean.square()).clamp_min(0).sqrt()
    v64 = v.double()
    dv_norm = (v64[:, :half] - v64[:, half:]).norm(dim=0)
    rms = torch.sqrt((s_sq[0] + s_sq[1]) / (n0 + n1)) * dv_norm / 2
    return {
        "mean": mean.cpu().numpy(),
        "proxy": proxy.cpu().numpy(),
        "rms": rms.cpu().numpy(),
        "freq": (positive / (n0 + n1)).cpu().numpy(),
        "std": std.cpu().numpy(),
        "norm": v64.norm(dim=0).cpu().numpy(),
    }


@torch.no_grad()
def measure(model, docs, groups, mean, device, batch_size=8, chunk=4) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Zero unit groups of the last FFN and measure per-document NLL changes.

    Returns fp64 numpy arrays (baseline [N], deltas [N, G], strengths [N, G]): baseline is the mean
    NLL over the 64 predictions, deltas the ablated mean NLL minus baseline, strengths the mean
    |h - mean| of each group's first unit. The pooled mean is used ONLY for strength.
    Intervene via x - sum_j h_j * v_j, at most chunk * batch * 64 rows per NLL call.
    """
    _check_model(model)
    docs = _check_docs(docs)
    bs = _check_pos_int(batch_size, "batch_size")
    ck = _check_pos_int(chunk, "chunk")
    v = _down(model)
    width = v.shape[1]
    mean_np = _check_mean(mean, width)
    units_np, mask_np = _group_arrays(groups, width)
    n_grp = units_np.shape[0]

    units = torch.as_tensor(units_np, device=device)                             # [G, 2]
    firsts = units[:, 0].contiguous()                                            # [G]
    mean_first = torch.as_tensor(mean_np, dtype=torch.float64, device=device)[firsts]
    mask = torch.as_tensor(mask_np, device=device)
    v_u = v.t()[units] * mask[..., None]                                         # [G, 2, d], padding zeroed

    n_docs = docs.shape[0]
    baseline = np.empty(n_docs, dtype=np.float64)
    deltas = np.empty((n_docs, n_grp), dtype=np.float64)
    strengths = np.empty((n_docs, n_grp), dtype=np.float64)
    buf = torch.empty((bs, 1 + 2 * n_grp), dtype=torch.float64, device=device)  # [base | deltas | strengths]

    i0 = 0
    for inp, tgt in _iter_batches(docs, device, bs):
        b = inp.shape[0]
        x, h = _features(model, inp)
        if h.shape[1] != width:
            raise RuntimeError(f"activation width {h.shape[1]} != down-projection width {width}")
        nt = x.shape[0]
        out = buf[:b]
        base = _nll(model, x, tgt).double().view(b, N_PRED).mean(1)
        out[:, 0] = base
        hf = h.index_select(1, firsts).double().sub_(mean_first).abs_()          # [T, G]
        out[:, 1 + n_grp :] = hf.view(b, N_PRED, n_grp).mean(1)
        for g0 in range(0, n_grp, ck):
            g1 = min(g0 + ck, n_grp)
            c = g1 - g0
            hu = h.index_select(1, units[g0:g1].reshape(-1)).view(nt, c, 2)
            hs = hu.permute(1, 0, 2)                                             # [c, T, 2]
            xs = torch.baddbmm(x.unsqueeze(0), hs, v_u[g0:g1], alpha=-1.0)       # [c, T, d]
            loss = _nll(model, xs, tgt).double().view(c, b, N_PRED).mean(2)     # [c, B]
            out[:, 1 + g0 : 1 + g1] = (loss - base).t()
        arr = out.cpu().numpy()
        i1 = i0 + b
        baseline[i0:i1] = arr[:, 0]
        deltas[i0:i1] = arr[:, 1 : 1 + n_grp]
        strengths[i0:i1] = arr[:, 1 + n_grp :]
        i0 = i1
    return baseline, deltas, strengths


@torch.no_grad()
def collapse(model, docs, pair_sets, device, batch_size=8) -> np.ndarray:
    """Jointly collapse sets of unit pairs and return per-document mean NLL, fp64 [N, 1 + S].

    Column 0 is the baseline; column 1 + s uses x - sum_{j in set s} (h_j - h_{j+W/2}) * (v_j - v_{j+W/2}) / 2.
    Empty sets reproduce the baseline column exactly.
    """
    _check_model(model)
    docs = _check_docs(docs)
    bs = _check_pos_int(batch_size, "batch_size")
    v = _down(model)
    half = _pair_half(v.shape[1])
    if not isinstance(pair_sets, (list, tuple)):
        raise TypeError(f"pair_sets must be a list or tuple, got {type(pair_sets).__name__}")

    vt = v.t()
    dv = (vt[:half] - vt[half:]).mul_(0.5)                                       # (v1 - v2) / 2, [W/2, d]
    sets: list[tuple[torch.Tensor, torch.Tensor] | None] = []
    for i, s in enumerate(pair_sets):
        ids = _index_list(s, half, f"pair_sets[{i}]")
        if ids:
            idx = torch.tensor(ids, dtype=torch.long, device=device)
            sets.append((idx, dv.index_select(0, idx)))
        else:
            sets.append(None)
    need_hd = any(s is not None for s in sets)

    n_docs = docs.shape[0]
    res = np.empty((n_docs, 1 + len(sets)), dtype=np.float64)
    buf = torch.empty((bs, 1 + len(sets)), dtype=torch.float64, device=device)

    i0 = 0
    for inp, tgt in _iter_batches(docs, device, bs):
        b = inp.shape[0]
        x, h = _features(model, inp)
        if h.shape[1] != 2 * half:
            raise RuntimeError(f"activation width {h.shape[1]} != down-projection width {2 * half}")
        hd = h[:, :half] - h[:, half:] if need_hd else None                     # h1 - h2, [T, W/2]
        out = buf[:b]
        base = _nll(model, x, tgt).double().view(b, N_PRED).mean(1)
        out[:, 0] = base
        for k, s in enumerate(sets, start=1):
            if s is None:
                out[:, k] = base
                continue
            idx, dv_s = s
            xs = torch.addmm(x, hd.index_select(1, idx), dv_s, alpha=-1.0)      # [T, d]
            out[:, k] = _nll(model, xs, tgt).double().view(b, N_PRED).mean(1)
        res[i0 : i0 + b] = out.cpu().numpy()
        i0 += b
    return res
