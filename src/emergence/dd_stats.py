"""Deterministic statistics for two-domain dissociation analysis.

Domains 0 and 1 are independent samples; within each domain, intervention
and baseline losses are aligned on the same documents.
"""

import numpy as np
from scipy.stats import t

__all__ = [
    "select",
    "test_pair",
    "holm",
    "stratified",
    "effective_pairs",
    "matched_controls",
    "bootstrap_delta",
]

_CHUNK = 1 << 22  # max elements materialized per bootstrap block


def _finite(a, name, ndim):
    """Convert to a float64 array, requiring the given ndim and finite values."""
    arr = np.asarray(a, dtype=np.float64)
    if arr.ndim != ndim:
        raise ValueError(f"{name} must be {ndim}-D, got ndim={arr.ndim}")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"{name} contains non-finite values")
    return arr


def _posint(v, name):
    """Return v as int, requiring a positive integer (bool rejected)."""
    if isinstance(v, (bool, np.bool_)) or not isinstance(v, (int, np.integer)) or v < 1:
        raise ValueError(f"{name} must be a positive integer")
    return int(v)


def _indices(a, n, name, unique):
    """Validate a 1-D integer index array with values in [0, n)."""
    arr = np.asarray(a)
    if arr.ndim != 1:
        raise ValueError(f"{name} must be 1-D")
    if arr.size == 0:
        return np.empty(0, dtype=np.int64)
    if arr.dtype.kind not in "iu":
        raise TypeError(f"{name} must contain integers")
    if arr.min() < 0 or arr.max() >= n:
        raise ValueError(f"{name} has indices outside [0, {n})")
    arr = arr.astype(np.int64)
    if unique and np.unique(arr).size != arr.size:
        raise ValueError(f"{name} contains duplicates")
    return arr


def _pair_arrays(first, child, min_n, name="parent"):
    """Validate a [2, N] array and a matching [2, N, 3] child array."""
    p = _finite(first, name, 2)
    c = _finite(child, "child", 3)
    if p.shape[0] != 2 or p.shape[1] < min_n:
        raise ValueError(f"{name} must have shape [2, N] with N >= {min_n}")
    if c.shape != (2, p.shape[1], 3):
        raise ValueError("child must have shape [2, N, 3] matching N")
    return p, c


def _direction_score(parent, cx, cy):
    """Min-margin score for one direction; cx, cy are [2, W] (rows = domains)."""
    d0x, d1x = cx
    d0y, d1y = cy
    terms = np.stack([
        parent[0],
        parent[1],
        d0x,
        d1y,
        d0x - d0y,
        d1y - d1x,
        d0x - 2.0 * np.abs(d1x),
        d1y - 2.0 * np.abs(d0y),
    ])
    return terms.min(axis=0)


def select(parent, child, k=12, fixed=None):
    """Score parent units and pick the better x/y child direction for each.

    parent: [2, W] calibration proxy; child: [2, 2W], unit j pairs with j + W.
    x is the domain-0-preferring child unit, y the domain-1-preferring one.
    Ties between directions keep x = j.

    Returns (ids[K], xy[K, 2], score[K]). Without `fixed`, the top-k by score
    (descending, ties by ascending j; negatives kept). With `fixed`, all given
    unique parent ids in their original order.
    """
    p = _finite(parent, "parent", 2)
    c = _finite(child, "child", 2)
    if p.shape[0] != 2 or p.shape[1] < 1:
        raise ValueError("parent must have shape [2, W] with W >= 1")
    w = p.shape[1]
    if c.shape != (2, 2 * w):
        raise ValueError("child must have shape [2, 2W]")

    first, second = c[:, :w], c[:, w:]
    s_a = _direction_score(p, first, second)  # x = j, y = j + W
    s_b = _direction_score(p, second, first)  # x = j + W, y = j
    flip = s_b > s_a
    j = np.arange(w, dtype=np.int64)
    xy_all = np.stack([np.where(flip, j + w, j), np.where(flip, j, j + w)], axis=1)
    score_all = np.where(flip, s_b, s_a).astype(np.float64)

    if fixed is None:
        k = _posint(k, "k")
        if k > w:
            raise ValueError(f"k={k} exceeds number of parent units W={w}")
        ids = np.argsort(-score_all, kind="stable")[:k].astype(np.int64)
    else:
        ids = _indices(fixed, w, "fixed", unique=True)
        if ids.size == 0:
            raise ValueError("fixed must be non-empty")
    return ids, xy_all[ids].astype(np.int64), score_all[ids]


def _var(a):
    """Sample variance (ddof=1); exactly 0 for constant samples."""
    return 0.0 if a.max() == a.min() else float(a.var(ddof=1))


def _one(a):
    """One-sided one-sample t test of mean > 0. Returns (mean, p)."""
    m = float(a.mean())
    se = float(np.sqrt(_var(a) / a.size))
    if se == 0.0:
        return m, 1.0
    return m, float(t.sf(m / se, a.size - 1))


def _welch(a, b):
    """One-sided Welch test of mean(a) + mean(b) > 0.

    b already carries the signed contrast coefficient. Satterthwaite df.
    Returns (effect, p).
    """
    ua = _var(a) / a.size
    ub = _var(b) / b.size
    m = float(a.mean() + b.mean())
    s = ua + ub
    if s == 0.0:
        return m, 1.0
    ra, rb = ua / s, ub / s  # scale-free df to avoid underflow
    df = 1.0 / (ra * ra / (a.size - 1) + rb * rb / (b.size - 1))
    return m, float(t.sf(m / np.sqrt(s), df))


def test_pair(parent, child):
    """Run the 12 one-sided tests for one confirmed candidate.

    parent: [2, N] parent damage per domain; child: [2, N, 3] loss increases
    for interventions (x, y, both). N >= 2.
    """
    p, c = _pair_arrays(parent, child, 2)
    x0, y0, b0 = c[0].T
    x1, y1, b1 = c[1].T
    tests = {
        "p0": _one(p[0]),
        "p1": _one(p[1]),
        "x0": _one(x0),
        "y1": _one(y1),
        "x0-y0": _one(x0 - y0),
        "y1-x1": _one(y1 - x1),
        "x0-2x1": _welch(x0, -2.0 * x1),
        "x0+2x1": _welch(x0, 2.0 * x1),
        "y1-2y0": _welch(y1, -2.0 * y0),
        "y1+2y0": _welch(y1, 2.0 * y0),
        "b0": _one(b0),
        "b1": _one(b1),
    }
    effects = {name: v[0] for name, v in tests.items()}
    pvals = {name: v[1] for name, v in tests.items()}
    matrix = c.mean(axis=1).tolist()
    parent_means = p.mean(axis=1).tolist()

    flat = list(effects.values()) + list(pvals.values()) + parent_means
    flat += [v for row in matrix for v in row]
    if not np.all(np.isfinite(flat)):
        raise ValueError("non-finite result")
    return {
        "effects": effects,
        "pvals": pvals,
        "p": float(max(pvals.values())),
        "matrix": matrix,
        "parent": parent_means,
    }


def holm(p):
    """Holm step-down adjusted p-values, returned in the original order."""
    arr = np.asarray(p, dtype=np.float64)
    if arr.ndim != 1:
        raise ValueError("p must be 1-D")
    if not np.all(np.isfinite(arr)) or np.any((arr < 0.0) | (arr > 1.0)):
        raise ValueError("p must be finite and within [0, 1]")
    m = arr.size
    order = np.argsort(arr, kind="stable")
    adj = np.maximum.accumulate((m - np.arange(m)) * arr[order])
    out = np.empty(m, dtype=np.float64)
    out[order] = np.minimum(adj, 1.0)
    return out


def stratified(cal_strength, strength, child):
    """Strength-stratified descriptive standardization.

    Bins use pooled q25/q50/q75 of cal_strength [2, Nc] (searchsorted,
    side='right'). strength: [2, N]; child: [2, N, 3].
    Returns {"counts": 2x4 list, "matrix": 2x3 list or None}; matrix is None
    if any cell is empty, else per-domain equal-weight mean of bin means.
    """
    cal = _finite(cal_strength, "cal_strength", 2)
    if cal.shape[0] != 2 or cal.shape[1] < 1:
        raise ValueError("cal_strength must have shape [2, Nc] with Nc >= 1")
    s, c = _pair_arrays(strength, child, 1, name="strength")

    edges = np.quantile(cal.ravel(), [0.25, 0.5, 0.75])
    bins = np.searchsorted(edges, s, side="right")
    counts = [[int(np.sum(bins[d] == b)) for b in range(4)] for d in range(2)]
    if min(min(row) for row in counts) == 0:
        return {"counts": counts, "matrix": None}
    matrix = [
        np.mean([c[d, bins[d] == b].mean(axis=0) for b in range(4)], axis=0).tolist()
        for d in range(2)
    ]
    return {"counts": counts, "matrix": matrix}


def effective_pairs(freq, std, norm):
    """Bool [W]: pair (j, j + W) has both units std > 0 and freq >= 0.01, and
    min(sA, sB) / (sA + sB) >= 0.2 with s = std * norm and sA + sB > 0."""
    f = _finite(freq, "freq", 1)
    s = _finite(std, "std", 1)
    m = _finite(norm, "norm", 1)
    n = f.size
    if n == 0 or n % 2 or s.size != n or m.size != n:
        raise ValueError("freq, std, norm need one non-empty even length")
    if (f < 0).any() or (f > 1).any() or (s < 0).any() or (m < 0).any():
        raise ValueError("need 0 <= freq <= 1, std >= 0, norm >= 0")
    w = n // 2
    unit = (s > 0) & (f >= 0.01)
    a, b = s[:w] * m[:w], s[w:] * m[w:]
    tot = a + b
    frac = np.divide(np.minimum(a, b), tot, out=np.zeros(w), where=tot > 0)
    return unit[:w] & unit[w:] & (tot > 0) & (frac >= 0.2)


def matched_controls(chosen, rms, forbidden):
    """Optimal unique controls minimising sum |rms[chosen] - rms[control]|.

    Controls exclude ``chosen`` and ``forbidden``; rows and columns reach the
    solver sorted by parent id (ties follow the solver); output keeps chosen order.
    """
    from scipy.optimize import linear_sum_assignment
    r = _finite(rms, "rms", 1)
    if (r < 0).any():
        raise ValueError("rms must be >= 0")
    c = _indices(chosen, r.size, "chosen", True)
    f = _indices(forbidden, r.size, "forbidden", False)
    if c.size == 0:
        return np.zeros(0, dtype=np.int64)
    avail = np.ones(r.size, dtype=bool)
    avail[c] = False
    avail[f] = False
    pool = np.flatnonzero(avail)
    if pool.size < c.size:
        raise ValueError(f"need {c.size} controls, only {pool.size} available")
    order = np.argsort(c, kind="stable")
    ri, ci = linear_sum_assignment(np.abs(r[c[order]][:, None] - r[pool][None, :]))
    out = np.empty(c.size, dtype=np.int64)
    out[order[ri]] = pool[ci]
    return out


def bootstrap_delta(x, seed=0, reps=5000):
    """Document-level paired bootstrap of column means.

    x: [N, M] per-document contrasts; rows are resampled jointly.
    Returns (point[M], lo[M], hi[M]) with percentile 95% two-sided bounds.
    """
    a = _finite(x, "x", 2)
    n, m = a.shape
    if n < 1 or m < 1:
        raise ValueError("x must have shape [N, M] with N, M >= 1")
    reps = _posint(reps, "reps")
    rng = np.random.default_rng(seed)

    boot = np.empty((reps, m), dtype=np.float64)
    step = max(1, _CHUNK // (n * m))
    for start in range(0, reps, step):
        b = min(step, reps - start)
        idx = rng.integers(0, n, size=(b, n))
        boot[start:start + b] = a[idx].mean(axis=1)
    lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
    return a.mean(axis=0), lo, hi
