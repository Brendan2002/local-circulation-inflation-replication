"""Estimation helpers: WLS with state FE (dummies), CR1 cluster SEs, two-way clustering, Conley (uniform kernel),
restricted wild-cluster bootstrap (Rademacher), 2SLS, TOST, Holm, Oster delta."""
import numpy as np, pandas as pd
from scipy import stats

def design(D, y, expo, ctrls, fe="state", extra_fe=None):
    X = D[[expo] + ctrls].astype(float).copy()
    dums = pd.get_dummies(D[fe], prefix="fe", drop_first=True, dtype=float)
    X = pd.concat([pd.Series(1.0, index=D.index, name="const"), X, dums], axis=1)
    X = X.loc[:, X.std() > 0].copy() if X.shape[1] > 1 else X
    if "const" not in X: X.insert(0, "const", 1.0)
    return D[y].astype(float).values, X

def _fit(y, X, w):
    sw = np.sqrt(w); Xw = X * sw[:, None]; yw = y * sw
    XtX = Xw.T @ Xw; Binv = np.linalg.pinv(XtX)
    b = Binv @ (Xw.T @ yw); e = y - X @ b
    return b, e, Binv

def cluster_meat(X, w, e, g):
    U = X * (w * e)[:, None]
    codes, inv = np.unique(g, return_inverse=True)
    S = np.zeros((len(codes), X.shape[1])); np.add.at(S, inv, U)
    return S.T @ S, len(codes)

def vcov_cluster(X, w, e, Binv, g):
    n, k = X.shape; M, G = cluster_meat(X, w, e, g)
    c = G / (G - 1) * (n - 1) / (n - k)
    return c * Binv @ M @ Binv, G

def ols(D, y, expo, ctrls, weight=None, cluster="state", fe="state"):
    """Returns dict with beta (on expo), se (CR1 by cluster), p (t with G-1 df), ci95, ci90, n, G, r2, and internals."""
    yv, X = design(D, y, expo, ctrls, fe=fe)
    w = np.ones(len(yv)) if weight is None else D[weight].astype(float).values
    w = w / w.mean()
    Xv = X.values; b, e, Binv = _fit(yv, Xv, w)
    V, G = vcov_cluster(Xv, w, e, Binv, D[cluster].values)
    j = list(X.columns).index(expo); se = np.sqrt(V[j, j]); t = b[j] / se; df = G - 1
    ybar = np.average(yv, weights=w); r2 = 1 - np.sum(w * e ** 2) / np.sum(w * (yv - ybar) ** 2)
    q95, q90 = stats.t.ppf(0.975, df), stats.t.ppf(0.95, df)
    return dict(beta=b[j], se=se, t=t, p=2 * stats.t.sf(abs(t), df), ci95=(b[j] - q95 * se, b[j] + q95 * se),
                ci90=(b[j] - q90 * se, b[j] + q90 * se), n=len(yv), G=G, df=df, r2=r2,
                _X=Xv, _y=yv, _w=w, _e=e, _Binv=Binv, _j=j, _cols=list(X.columns), _b=b)

def se_twoway(r, D, g1="state", g2="cz2000"):
    X, w, e, Binv, j = r["_X"], r["_w"], r["_e"], r["_Binv"], r["_j"]
    V1, G1 = vcov_cluster(X, w, e, Binv, D[g1].values)
    V2, G2 = vcov_cluster(X, w, e, Binv, D[g2].astype(str).values)
    V12, _ = vcov_cluster(X, w, e, Binv, (D[g1].astype(str) + "_" + D[g2].astype(str)).values)
    v = V1[j, j] + V2[j, j] - V12[j, j]
    if v <= 0: v = max(V1[j, j], V2[j, j])
    return np.sqrt(v), min(G1, G2)

def se_conley(r, D, km):
    X, w, e, Binv, j = r["_X"], r["_w"], r["_e"], r["_Binv"], r["_j"]
    lat, lon = np.radians(D.lat.values), np.radians(D.lon.values)
    dlat = lat[:, None] - lat[None, :]; dlon = lon[:, None] - lon[None, :]
    a = np.sin(dlat / 2) ** 2 + np.cos(lat)[:, None] * np.cos(lat)[None, :] * np.sin(dlon / 2) ** 2
    dist = 2 * 6371 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))
    K = (dist <= km).astype(float)
    U = X * (w * e)[:, None]
    M = U.T @ (K @ U)
    n, k = X.shape; V = n / (n - k) * Binv @ M @ Binv
    return np.sqrt(V[j, j])

def wild_boot_p(D, y, expo, ctrls, weight, cluster="state", B=9999, seed=20261207):
    """Restricted (null beta=0) wild cluster bootstrap-t, Rademacher weights, CR1 t-stats."""
    r = ols(D, y, expo, ctrls, weight, cluster)
    X, w, j = r["_X"], r["_w"], r["_j"]
    Xr = np.delete(X, j, axis=1); br, er, _ = _fit(r["_y"], Xr, w); yhat_r = Xr @ br
    g = D[cluster].values; codes, inv = np.unique(g, return_inverse=True); G = len(codes)
    sw = np.sqrt(w); Xw = X * sw[:, None]; Binv = r["_Binv"]; A = Binv @ Xw.T  # b = A @ (y*sw)
    n, k = X.shape; c = G / (G - 1) * (n - 1) / (n - k)
    rng = np.random.default_rng(seed); tb = []
    for start in range(0, B, 500):
        m = min(500, B - start)
        V = rng.choice([-1.0, 1.0], size=(G, m))
        Ys = yhat_r[:, None] + er[:, None] * V[inv, :]
        Bs = A @ (Ys * sw[:, None]); Es = Ys - X @ Bs
        # cluster scores for coefficient j: row j of Binv @ X' W e, by cluster
        h = (Binv[j] @ (X * w[:, None]).T)  # n-vector: influence weights
        S = np.zeros((G, m)); np.add.at(S, inv, h[:, None] * Es)
        se = np.sqrt(c * (S ** 2).sum(0)); tb.append(Bs[j] / se)
    tb = np.concatenate(tb)
    return float((np.abs(tb) >= abs(r["t"])).mean()), r["t"]

def tsls(D, y, expo, ctrls, endog, inst, weight=None, cluster="state"):
    """2SLS: endog instrumented by inst, others exogenous (incl. state FE). Cluster SE by state."""
    yv, X = design(D, y, expo, ctrls + [endog])
    _, Z = design(D, y, expo, ctrls + [inst])
    w = np.ones(len(yv)) if weight is None else D[weight].astype(float).values; w = w / w.mean()
    sw = np.sqrt(w); Xv, Zv = X.values, Z.values
    Zw, Xw, yw = Zv * sw[:, None], Xv * sw[:, None], yv * sw
    PZ = Zw @ np.linalg.pinv(Zw.T @ Zw) @ Zw.T
    Xh = PZ @ Xw; Binv = np.linalg.pinv(Xh.T @ Xw); b = Binv @ (Xh.T @ yw)
    e = yv - Xv @ b
    U = Xh * (sw * e)[:, None]; g = D[cluster].values; codes, inv = np.unique(g, return_inverse=True)
    S = np.zeros((len(codes), U.shape[1])); np.add.at(S, inv, U); G = len(codes); n, k = Xv.shape
    V = G / (G - 1) * (n - 1) / (n - k) * Binv @ (S.T @ S) @ Binv.T
    j = list(X.columns).index(expo); se = np.sqrt(V[j, j]); df = G - 1; t = b[j] / se
    # first stage F (cluster-robust Wald on instrument)
    fs = ols(D, endog, inst, [expo] + ctrls, weight, cluster)
    q95, q90 = stats.t.ppf(0.975, df), stats.t.ppf(0.95, df)
    return dict(beta=b[j], se=se, p=2 * stats.t.sf(abs(t), df), ci95=(b[j] - q95 * se, b[j] + q95 * se),
                ci90=(b[j] - q90 * se, b[j] + q90 * se), n=n, G=G, fs_F=(fs["beta"] / fs["se"]) ** 2)

def tost(r, margin):
    """Equivalence if the 90% CI lies within (-margin, margin). p_TOST = max of the two one-sided p-values."""
    df = r["df"]; b, se = r["beta"], r["se"]
    p_lo = stats.t.sf((b + margin) / se, df); p_hi = stats.t.cdf((b - margin) / se, df)
    return dict(margin=margin, p_tost=max(p_lo, p_hi), equivalent=bool(r["ci90"][0] > -margin and r["ci90"][1] < margin))

def holm(ps):
    ps = np.asarray(ps, float); m = len(ps); order = np.argsort(ps); adj = np.empty(m); run = 0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * ps[i]); adj[i] = min(1.0, run)
    return adj

def oster(r_full, r_min, rmax_mult=1.3):
    bt, Rt = r_full["beta"], r_full["r2"]; bd, Rd = r_min["beta"], r_min["r2"]
    Rmax = min(1.0, rmax_mult * Rt)
    denom = (bd - bt) * (Rmax - Rt)
    delta0 = np.nan if denom == 0 else bt * (Rt - Rd) / denom
    bstar = bt - (bd - bt) * (Rmax - Rt) / (Rt - Rd) if Rt != Rd else np.nan
    return dict(beta_tilde=bt, R_tilde=Rt, beta_dot=bd, R_dot=Rd, Rmax=Rmax, delta_for_beta0=delta0, beta_star_delta1=bstar)
