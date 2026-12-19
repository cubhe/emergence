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
"""
from __future__ import annotations

import torch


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
    matrix; if that matrix is singular the pseudo-inverse is used and singular_lambda0 is set.
    For lambda > 0, if R + lambda I is not positive definite (float32 partial sums of the moments can leave
    R with eigenvalues slightly below 0), R is first projected onto the positive semidefinite cone
    (eigenvalues clamped at 0); psd_projected lists those lambdas and min_eig gives R's smallest eigenvalue.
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
        if int(info) == 0:
            A_inv = torch.cholesky_inverse(L)
        elif lam > 0:
            if eig is None:
                eig = torch.linalg.eigh(R_l)
                out["min_eig"] = float(eig.eigenvalues.min())
            A_inv = (eig.eigenvectors / (eig.eigenvalues.clamp_min(0) + lam)) @ eig.eigenvectors.T
            out["psd_projected"].append(lam)
        else:
            A_inv = torch.linalg.pinv(A, hermitian=True)
            out["singular_lambda0"] = True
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
