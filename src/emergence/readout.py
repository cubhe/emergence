"""Single-neuron and linear read-out of token-level labels (PLAN 2l).

AUC of every neuron (Mann-Whitney, ties averaged), the best single neuron chosen on a calibration set and scored
on an evaluation set (oriented by the calibration AUC), size-matched best-of-subset selection, an L2-regularised
logistic probe, and a weighted AUC for document-bootstrap replicates.
"""
from __future__ import annotations

import numpy as np
import torch

LAMBDAS = (1e-4, 1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0)     # Carbon R2l item 3: the grid reaches strong penalties
LBFGS_ITERS, LBFGS_MAX_EVAL = 200, 500


def average_ranks(x: torch.Tensor) -> torch.Tensor:
    """Ranks 1..n along dim 0 with ties averaged; x (n, m)."""
    n = x.shape[0]
    v, idx = torch.sort(x, dim=0)
    new = torch.ones_like(v, dtype=torch.bool)
    new[1:] = v[1:] != v[:-1]
    gid = torch.cumsum(new.long(), dim=0) - 1                      # group id per sorted row, per column
    pos = torch.arange(1, n + 1, device=x.device, dtype=torch.float64)[:, None].expand_as(v)
    m = x.shape[1]
    flat = gid + torch.arange(m, device=x.device)[None, :] * n      # unique group index per column
    sums = torch.zeros(n * m, dtype=torch.float64, device=x.device).scatter_add_(0, flat.reshape(-1), pos.reshape(-1))
    cnts = torch.zeros(n * m, dtype=torch.float64, device=x.device).scatter_add_(
        0, flat.reshape(-1), torch.ones_like(pos).reshape(-1))
    avg = (sums / cnts.clamp_min(1))[flat]                          # (n, m) average rank in sorted order
    ranks = torch.empty_like(avg)
    ranks.scatter_(0, idx, avg)
    return ranks


def auc(x: torch.Tensor, y: torch.Tensor, chunk: int = 1024) -> torch.Tensor:
    """AUC of each column of x (n, m) for binary labels y (n,), P(x_pos > x_neg) + P(=) / 2, float64."""
    y = y.bool()
    n_pos, n_neg = int(y.sum()), int((~y).sum())
    if n_pos == 0 or n_neg == 0:
        raise ValueError("need both classes")
    out = []
    for i in range(0, x.shape[1], chunk):
        r = average_ranks(x[:, i:i + chunk])
        out.append((r[y].sum(0) - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg))
    return torch.cat(out)


def pick(auc_cal: torch.Tensor, subset: torch.Tensor | None = None) -> tuple[int, int]:
    """Neuron with the largest |AUC - 1/2| on the calibration set (within subset) and its sign (+1 / -1)."""
    dev = (auc_cal - 0.5).abs()
    if subset is not None:
        mask = torch.full_like(dev, -1.0)
        mask[subset] = dev[subset]
        dev = mask
    j = int(torch.argmax(dev))
    return j, (1 if float(auc_cal[j]) >= 0.5 else -1)


def logistic_probe(xc: torch.Tensor, yc: torch.Tensor, fold: torch.Tensor, xe: torch.Tensor,
                   lambdas=LAMBDAS, iters: int = LBFGS_ITERS, max_eval: int = LBFGS_MAX_EVAL) -> dict:
    """L2 logistic regression on standardised features (mean / std of the rows it is fitted on), in float64.
    Loss: mean binary cross-entropy + lam * |w|^2 (bias not penalised). The penalty is chosen by two-fold
    cross-validated AUC on the calibration set (fold: 0 / 1 per calibration row; each fold standardised on its
    own training rows), then refitted on the whole calibration set. Returns the evaluation scores (float64), the
    chosen penalty and the cross-validated AUCs."""
    xc, xe = xc.double(), xe.double()
    if not (torch.isfinite(xc).all() and torch.isfinite(xe).all()):
        raise ValueError("non-finite features")
    y = yc.double()

    def standardise(x_fit, *others):
        mu, sd = x_fit.mean(0), x_fit.std(0).clamp_min(1e-6)
        return [(x - mu) / sd for x in (x_fit, *others)]

    def fit(z, t, lam):
        w = torch.zeros(z.shape[1] + 1, device=z.device, dtype=torch.float64, requires_grad=True)
        opt = torch.optim.LBFGS([w], lr=1, max_iter=iters, max_eval=max_eval, history_size=20,
                                line_search_fn="strong_wolfe")

        def closure():
            opt.zero_grad()
            s = z @ w[:-1] + w[-1]
            loss = torch.nn.functional.binary_cross_entropy_with_logits(s, t) + lam * w[:-1].square().sum()
            loss.backward()
            return loss
        opt.step(closure)
        return w.detach()

    folds = [standardise(xc[fold != f], xc[fold == f]) for f in (0, 1)]
    cv = []
    for lam in lambdas:
        score = []
        for f in (0, 1):
            ztr, zte = folds[f]
            w = fit(ztr, y[fold != f], lam)
            s = zte @ w[:-1] + w[-1]
            score.append(float(auc(s[:, None], yc[fold == f])[0]))
        cv.append(float(np.mean(score)))
    lam = lambdas[int(np.argmax(cv))]
    zc, ze = standardise(xc, xe)
    w = fit(zc, y, lam)
    scores = ze @ w[:-1] + w[-1]
    if not torch.isfinite(scores).all():
        raise ValueError("non-finite probe scores")
    return dict(scores=scores, lam=lam, cv=cv)


def weighted_auc(score: np.ndarray, y: np.ndarray, w: np.ndarray) -> np.ndarray:
    """AUC with row weights, for many weight vectors at once: score, y (n,), w (reps, n); ties count 1/2."""
    order = np.argsort(score, kind="stable")
    s, yy, ww = score[order], y[order].astype(bool), w[:, order]
    # groups of tied scores
    new = np.ones(len(s), dtype=bool)
    new[1:] = s[1:] != s[:-1]
    gid = np.cumsum(new) - 1
    ng = gid[-1] + 1
    wneg = np.where(~yy, ww, 0.0)
    wpos = np.where(yy, ww, 0.0)
    gneg = np.zeros((w.shape[0], ng))
    gpos = np.zeros((w.shape[0], ng))
    np.add.at(gneg.T, gid, wneg.T)
    np.add.at(gpos.T, gid, wpos.T)
    below = np.cumsum(gneg, axis=1) - gneg                         # negative weight strictly below each group
    num = (gpos * (below + 0.5 * gneg)).sum(1)
    return num / (gpos.sum(1) * gneg.sum(1))
