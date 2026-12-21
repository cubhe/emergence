"""Streaming ridge regression from fold-wise moments (PLAN v2.4, item 1c).

FoldMoments accumulates, for each of n_folds folds, sums over tokens of a feature block X (p columns)
and a target block Y (q columns): n, sum x, sum y, sum x x^T, sum x y^T, sum y^2, all of values minus
a per-column shift (the first batch's mean). The large sums (x x^T, x y^T) are accumulated in float32
on the GPU and flushed every flush_every updates into float64 totals on total_device (host memory by
default), so a long stream does not accumulate float32 rounding and the totals need no GPU memory.

ridge_r2() fits ridge regression on standardised features using the fit folds' moments and returns
the out-of-sample R^2 on evaluation moments for each target and each lambda, both with all features
and with feature exclude[j] removed for target j (e.g. the same neuron index). The removal is exact,
via the block-inverse identity w_(-i) = w - A^-1[:, i] w[i] / A^-1[i, i], with A = R + lambda I.
That identity needs A invertible; for a singular R at lambda = 0 see _ols_rank_deficient().
"""
from __future__ import annotations

import torch
from scipy.linalg import lapack


class FoldMoments:
    def __init__(self, n_folds: int, p: int, q: int, device, total_device="cpu", flush_every: int = 64):
        f32 = dict(dtype=torch.float32, device=device)
        self.parts = {"sxx": torch.zeros(n_folds, p, p, **f32), "sxy": torch.zeros(n_folds, p, q, **f32)}
        self.tot = {k: torch.zeros(v.shape, dtype=torch.float64, device=total_device)
                    for k, v in self.parts.items()}
        f64 = dict(dtype=torch.float64, device=device)
        self.n = torch.zeros(n_folds, **f64)
        self.sx = torch.zeros(n_folds, p, **f64)
        self.sy = torch.zeros(n_folds, q, **f64)
        self.syy = torch.zeros(n_folds, q, **f64)
        self.shift_x: torch.Tensor | None = None
        self.shift_y: torch.Tensor | None = None
        self.flush_every, self._since = flush_every, 0

    def update(self, x: torch.Tensor, y: torch.Tensor, fold: torch.Tensor) -> None:
        """x: (N, p), y: (N, q) float32; fold: (N,) int64 in [0, n_folds)."""
        if self.shift_x is None:
            self.shift_x, self.shift_y = x.mean(0), y.mean(0)
        dx, dy = x - self.shift_x, y - self.shift_y
        for f in range(self.n.shape[0]):
            rows = fold == f
            if not rows.any():
                continue
            xf, yf = dx[rows], dy[rows]
            self.n[f] += xf.shape[0]
            self.sx[f] += xf.sum(0).double()
            self.sy[f] += yf.sum(0).double()
            self.syy[f] += yf.square().sum(0).double()
            self.parts["sxx"][f].addmm_(xf.T, xf)
            self.parts["sxy"][f].addmm_(xf.T, yf)
        self._since += 1
        if self._since >= self.flush_every:
            self.flush()

    def flush(self) -> None:
        for k, part in self.parts.items():
            for f in range(part.shape[0]):      # one fold at a time keeps the float64 temporary small
                self.tot[k][f] += part[f].to(self.tot[k].device, torch.float64)
            part.zero_()
        self._since = 0

    def pooled(self, folds: list[int], device=None) -> dict[str, torch.Tensor]:
        """Means and central second moments over the union of folds (float64, on device)."""
        self.flush()
        device = self.n.device if device is None else device
        n = self.n[folds].sum().to(device)
        mx = (self.sx[folds].sum(0) / self.n[folds].sum()).to(device)
        my = (self.sy[folds].sum(0) / self.n[folds].sum()).to(device)
        cxx = self.tot["sxx"][folds].sum(0).to(device) / n - torch.outer(mx, mx)
        cxy = self.tot["sxy"][folds].sum(0).to(device) / n - torch.outer(mx, my)
        vy = self.syy[folds].sum(0).to(device) / n - my.square()
        return {"n": n, "mx": mx, "my": my, "cxx": cxx, "cxy": cxy, "vy": vy}


def ridge_r2(fit: dict, ev: dict, lambdas: list[float], exclude: torch.Tensor | None = None
             ) -> dict[str, torch.Tensor]:
    """Out-of-sample R^2 on the eval moments of ridge fits on the fit moments.

    Returns r2 (len(lambdas), q) with all features, rho2 (q,) the squared eval-set correlation of the
    single feature with the largest |corr| on the fit set, and, when exclude (q,) int64 is given
    (-1 = nothing to exclude), r2_excl and rho2_excl with feature exclude[j] removed for target j.
    Features are standardised with the fit set's std; dead features (std < 1e-12) are dropped.
    lambda = 0 is ordinary least squares via a Cholesky inverse of the live features' correlation
    matrix; if that matrix is singular (Cholesky fails, or succeeds only with a pivot L_kk^2 <= tol, i.e.
    a feature whose residual variance given the others is below what float32-accumulated moments resolve;
    the full-rank path, unchanged from before, needs every pivot above tol) singular_lambda0 is set and
    linearly dependent features are dropped first (_ols_rank_deficient), so that r2 and r2_excl equal a
    refit without them, and r2_excl a refit without feature exclude[j] as well.
    For lambda > 0, if R + lambda I is not positive definite (float32 partial sums of the moments can leave
    R with eigenvalues slightly below 0), R is first projected onto the positive semidefinite cone
    (eigenvalues clamped at 0); psd_projected lists those lambdas and min_eig gives R's smallest eigenvalue.
    At lambda = 0 the same projection precedes _ols_rank_deficient when the Cholesky fails and R has a
    negative eigenvalue (psd_projected then contains 0.0).
    """
    sd = fit["cxx"].diagonal().clamp_min(0).sqrt()
    live = sd > 1e-12
    inv_sd = torch.where(live, 1 / sd.clamp_min(1e-12), torch.zeros_like(sd))
    R = fit["cxx"] * inv_sd[:, None] * inv_sd[None, :]
    r = fit["cxy"] * inv_sd[:, None]                                      # (p, q)
    dmx, dmy = ev["mx"] - fit["mx"], ev["my"] - fit["my"]
    ezz = ev["cxx"] + torch.outer(dmx, dmx)                               # E_ev[(x - mx_fit)(x - mx_fit)^T]
    ezy = ev["cxy"] + torch.outer(dmx, dmy)                               # E_ev[(x - mx_fit)(y - my_fit)]
    eyy = ev["vy"] + dmy.square()
    vy_ev = ev["vy"].clamp_min(1e-30)
    p, q = r.shape
    lv = torch.nonzero(live).squeeze(1)
    # rank tolerance for lambda = 0 on residual variances (R_l's diagonal is ~1). Not LAPACK's n * eps: R is
    # formed from moments, so an exactly dependent feature keeps a residual variance of a few n * eps
    # (seen: 3e-15 against 1.6e-15 for 7 features from 1,500 float64 rows) and would stay in the basis with
    # a rounding-noise inverse. sqrt(eps) ~ 1.5e-8 is far above that rounding and only flags features whose
    # correlation with the span of the others exceeds 1 - 7.5e-9.
    tol0 = torch.finfo(R.dtype).eps ** 0.5 * float(R.diagonal()[lv].max()) if len(lv) else 0.0
    pos = torch.full((p,), -1, dtype=torch.long, device=R.device)
    pos[lv] = torch.arange(len(lv), device=R.device)
    R_l, r_l = R[lv][:, lv], r[lv]
    eye = torch.eye(len(lv), dtype=R.dtype, device=R.device)
    js = i = None
    if exclude is not None:
        js = torch.nonzero(exclude >= 0).squeeze(1)
        js = js[pos[exclude[js]] >= 0]                                    # excluding a dead feature changes nothing
        i = pos[exclude[js]]                                              # position among live features

    def score(w_l: torch.Tensor) -> torch.Tensor:
        u = torch.zeros(p, q, dtype=R.dtype, device=R.device)
        u[lv] = w_l * inv_sd[lv, None]                                    # raw-space weights
        mse = eyy - 2 * (u * ezy).sum(0) + (u * (ezz @ u)).sum(0)
        return 1 - mse / vy_ev

    out = {"r2": torch.empty(len(lambdas), q, dtype=R.dtype, device=R.device), "singular_lambda0": False,
           "psd_projected": [], "min_eig": None}
    eig = None
    if exclude is not None:
        out["r2_excl"] = torch.empty_like(out["r2"])
    for li, lam in enumerate(lambdas):
        A = R_l + lam * eye if lam > 0 else R_l
        L, info = torch.linalg.cholesky_ex(A)
        # a Cholesky of a singular R can succeed through rounding with a pivot near 0; its inverse is then
        # rounding noise, so at lambda = 0 such a pivot counts as singular too (lambda > 0: unchanged)
        singular0 = lam <= 0 and len(lv) > 0 and (int(info) != 0 or float(L.diagonal().min()) ** 2 <= tol0)
        if int(info) == 0 and not singular0:
            A_inv = torch.cholesky_inverse(L)
        elif lam > 0:
            if eig is None:
                eig = torch.linalg.eigh(R_l)
                out["min_eig"] = float(eig.eigenvalues.min())
            A_inv = (eig.eigenvectors / (eig.eigenvalues.clamp_min(0) + lam)) @ eig.eigenvectors.T
            out["psd_projected"].append(lam)
        else:
            # not the pseudo-inverse: with it the removal identity below is not a refit without feature
            # i (two identical features: it zeroes both, R^2 = 0 instead of 1)
            out["singular_lambda0"] = True
            R0 = R_l
            if int(info) != 0:
                # pstrf assumes a positive semidefinite matrix. A failed Cholesky can mean R is indefinite
                # (float32 partial sums, as for lambda > 0); residual variances given the basis then come out
                # negative, so a feature that should replace an excluded one is missed or joins with a pivot
                # shrunk towards 0. Project as for lambda > 0: the result is the exact one for the projected R.
                # (A Cholesky that succeeded with a small pivot leaves R positive definite up to rounding.)
                if eig is None:
                    eig = torch.linalg.eigh(R_l)
                    out["min_eig"] = float(eig.eigenvalues.min())
                if out["min_eig"] < 0:
                    R0 = (eig.eigenvectors * eig.eigenvalues.clamp_min(0)) @ eig.eigenvectors.T
                    out["psd_projected"].append(lam)
            w, w_ex = _ols_rank_deficient(R0, r_l, tol0, i, js)
            out["r2"][li] = score(w)
            if exclude is not None:
                w[:, js] = w_ex
                out["r2_excl"][li] = score(w)
            continue
        w = A_inv @ r_l                                                   # (p_live, q), standardised space
        out["r2"][li] = score(w)
        if exclude is not None:
            w[:, js] -= A_inv[:, i] * (w[i, js] / A_inv[i, i])[None, :]
            w[i, js] = 0.0
            out["r2_excl"][li] = score(w)
        del A_inv, w

    corr_fit = r / fit["vy"].clamp_min(1e-30).sqrt()[None, :]
    ev_sd = ev["cxx"].diagonal().clamp_min(1e-30).sqrt()
    cols = torch.arange(q, device=R.device)

    def best_single(c: torch.Tensor) -> torch.Tensor:
        best = c.abs().argmax(0)
        return (ev["cxy"][best, cols] / (ev_sd[best] * vy_ev.sqrt())).square()

    out["rho2"] = best_single(corr_fit)
    if exclude is not None:
        corr_fit[lv[i], js] = 0.0
        out["rho2_excl"] = best_single(corr_fit)
    return out


def _ols_rank_deficient(R_l: torch.Tensor, r_l: torch.Tensor, tol: float, i: torch.Tensor | None,
                        js: torch.Tensor | None) -> tuple[torch.Tensor, torch.Tensor | None]:
    """Least squares (lambda = 0) in standardised space for a singular correlation matrix R_l (p_live^2).

    R_l must be positive semidefinite (ridge_r2 projects it first when it is not): with a negative eigenvalue
    the residual variances below can be negative.

    A pivoted Cholesky (LAPACK pstrf, rank-revealing for positive semidefinite matrices) keeps a basis B:
    at each step the feature with the largest residual variance given those already kept, until that
    variance is <= tol. The other features (D) are linearly dependent on B and get weight 0; the fit on
    B is exact, through the Cholesky inverse of R_BB. It equals any refit on all features on the fit set,
    and on the eval set too wherever the dependencies hold there.
    Removing feature i for target j equals refitting without i: if i is in D, B is unchanged (pstrf never
    picked i), so the weights are unchanged. If i is in B, it is removed with the block-inverse identity on
    R_BB^-1, which is exact because R_BB is invertible; then, if a feature d in D has residual variance
    > tol given B without i (it depended on i, e.g. a duplicate of i), the one with the largest (pstrf's rule)
    joins the basis by the partitioned-regression update. All in closed form, vectorised over targets.
    Returns w (p_live, q) and, when js is given, the weights with feature i[t] removed for target js[t]
    (p_live, len(js)).
    """
    n, q = r_l.shape
    dev, dt = R_l.device, R_l.dtype
    c, piv, rank, info = lapack.dpstrf(R_l.cpu().numpy(), tol=tol, lower=1)
    if info < 0:                                                           # > 0 only reports rank < n
        raise ValueError(f"dpstrf: illegal argument {-info}")
    piv = torch.from_numpy(piv).to(dev, torch.long) - 1                    # LAPACK pivots are 1-based
    B, D = piv[:rank], piv[rank:]
    # leading rank x rank block of the factor is the Cholesky factor of R_BB (pstrf leaves the upper triangle)
    A_inv = torch.cholesky_inverse(torch.tril(torch.from_numpy(c[:rank, :rank].copy())).to(dev, dt))
    w = torch.zeros(n, q, dtype=dt, device=dev)
    w[B] = A_inv @ r_l[B]
    if js is None:
        return w, None
    w_ex = w[:, js].clone()                                                # i in D: unchanged
    kb = torch.full((n,), -1, dtype=torch.long, device=dev)
    kb[B] = torch.arange(rank, device=dev)
    sel = torch.nonzero(kb[i] >= 0).squeeze(1)                             # targets whose i is in B
    if len(sel) == 0:
        return w, w_ex
    k, cols = kb[i[sel]], torch.arange(len(sel), device=dev)
    a_k, a_kk = A_inv[:, k], A_inv[k, k]
    W = w[B][:, js[sel]]
    W = W - a_k * (W[k, cols] / a_kk)[None, :]                             # OLS on B \ {i}
    W[k, cols] = 0.0
    if len(D):
        R_BD = R_l[B][:, D]
        C = A_inv @ R_BD                                                   # D regressed on B
        e = R_l[D, D] - (R_BD * C).sum(0)                                  # residual variance given B
        # residual variance given B \ {i}: e + C[i]^2 / R_BB^-1[i, i] (Schur complement)
        s, dstar = (e[None, :] + C[k].square() / a_kk[:, None]).max(1)
        h = C[:, dstar] - a_k * (C[k, dstar] / a_kk)[None, :]              # (R_{B\i})^-1 R_{B\i, d}
        h[k, cols] = 0.0
        add = s > tol
        beta = (r_l[D[dstar], js[sel]] - (R_l[D[dstar]][:, B] * W.T).sum(1)) / torch.where(add, s, 1.0)
        beta = torch.where(add, beta, 0.0)
        W = W - h * beta[None, :]
        w_ex[D[dstar], sel] = beta
    w_ex[B[:, None], sel[None, :]] = W
    return w, w_ex
