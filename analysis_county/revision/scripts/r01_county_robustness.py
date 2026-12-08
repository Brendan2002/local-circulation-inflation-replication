"""POST-HOC robustness for Study 2 (referee report comments 3.4-3.6, 3.2a, 3.1d). NOT pre-specified.
(a) SESOI + TOST; (b) wild-cluster bootstrap (WCR, Webb weights) + Conley SEs; (c) Romano-Wolf stepdown + composite/PCA;
(d) employment-weighted and franchise-excluded retail-ownership proxies; (f) within-state variation in metro deflator."""
import numpy as np, pandas as pd, geopandas as gpd, statsmodels.api as sm
from scipy import stats
from pathlib import Path
rng = np.random.default_rng(20261207)
C = Path(__file__).resolve().parents[2]; RV = C/"revision"; O = RV/"output"
df = pd.read_csv(C/"clean"/"county_analysis_dataset.csv", dtype={"fips": str, "state_fips": str, "cbsa": str})
df["fips"] = df.fips.str.zfill(5)
df["p_retail_local"] = df.retail_local_share; df["p_small_emp"] = df.small_emp_share; df["p_comm_bank"] = df.comm_bank_dep_share
df["p_nonemp"] = df.nonemp_per1k; df["p_neg_dollar"] = -df.dollar_per10k; df["p_neg_supercenter"] = -df.supercenter_per100k
PROX = ["p_retail_local", "p_small_emp", "p_comm_bank", "p_nonemp", "p_neg_dollar", "p_neg_supercenter"]
CTRL = ["log_mhi", "pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
z = lambda s: (s - s.mean())/s.std()
df["composite"] = df[PROX].apply(z).mean(axis=1, skipna=False)

# ---- (d) alternative retail-ownership proxies from SUSB 2019
su = pd.read_excel(C/"raw"/"susb_county_3digitnaics_2019.xlsx", header=2, dtype=str)
su["fips"] = su.State + su.County
for c in ["Establishments", "Employment"]: su[c] = pd.to_numeric(su[c], errors="coerce")
def get(naics, size, col):
    x = su[(su.NAICS == naics) & su["Enterprise Size"].str.startswith(size)]
    return x.set_index("fips")[col]
tot_e = get("44-45", "1:", "Establishments"); big_e = get("44-45", "5:", "Establishments").reindex(tot_e.index).fillna(0)
tot_m = get("44-45", "1:", "Employment"); big_m = get("44-45", "5:", "Employment").reindex(tot_m.index).fillna(0)
ex_tot = tot_e.copy(); ex_big = big_e.copy()
for n in ["441", "447"]:  # franchise-heavy: motor-vehicle dealers (franchised dealerships), gasoline stations/convenience
    t = get(n, "1:", "Establishments").reindex(tot_e.index).fillna(0); b = get(n, "5:", "Establishments").reindex(tot_e.index).fillna(0)
    ex_tot = ex_tot - t; ex_big = ex_big - b
alt = pd.DataFrame({"p_retail_local_emp": 100*(1 - big_m/tot_m), "p_retail_local_exfr": 100*(1 - ex_big/ex_tot.where(ex_tot > 0))})
alt["p_retail_local_emp_exfr"] = np.nan
mt = tot_m.copy(); mb = big_m.copy()
for n in ["441", "447"]:
    mt = mt - get(n, "1:", "Employment").reindex(tot_m.index).fillna(0); mb = mb - get(n, "5:", "Employment").reindex(tot_m.index).fillna(0)
alt["p_retail_local_emp_exfr"] = 100*(1 - mb/mt.where(mt > 0))
df = df.merge(alt, left_on="fips", right_index=True, how="left")
ALT = ["p_retail_local_emp", "p_retail_local_exfr", "p_retail_local_emp_exfr"]
print("alt proxy corr with original:\n", df[["p_retail_local"] + ALT].corr().round(3))

# ---- centroids for Conley
shp = gpd.read_file(f"zip://{C}/raw/cb_2019_us_county_500k.zip").to_crs(5070)
cen = shp.geometry.centroid
df = df.merge(pd.DataFrame({"fips": shp.GEOID, "cx": cen.x/1000, "cy": cen.y/1000}), on="fips", how="left")

def design(d, proxies, weights=None, extra=None):
    W = d[CTRL + (extra or [])].astype(float)
    W = W.join(pd.get_dummies(d.rucc.astype(int), prefix="r", drop_first=True).astype(float)).join(pd.get_dummies(d.state_fips, prefix="s", drop_first=True).astype(float))
    W = sm.add_constant(W).to_numpy(float); X = d[proxies].to_numpy(float); y = d["_y"].to_numpy(float)
    if weights is not None:
        sw = np.sqrt(d[weights].to_numpy(float)); W, X, y = W*sw[:, None], X*sw[:, None], y*sw
    Q, _ = np.linalg.qr(W)
    M = lambda a: a - Q @ (Q.T @ a)
    return y, X, W, Q, M

def cluster_se(xt, e, g):
    # xt: n x k residualized regressors; e residuals; CR1
    G = np.unique(g); n, k = xt.shape; kW = None
    A = np.linalg.inv(xt.T @ xt); meat = np.zeros((k, k))
    for c in G:
        s = (xt[g == c] * e[g == c, None]).sum(0); meat += np.outer(s, s)
    return A, meat

def prep(y, proxies, data, weights=None, extra=None):
    cols = [y] + proxies + CTRL + (extra or []) + ["state_fips", "rucc", "cx", "cy"] + ([weights] if weights else [])
    d = data[cols].replace([np.inf, -np.inf], np.nan).dropna().copy()
    for p in proxies: d[p] = z(d[p])
    d["_y"] = d[y]; return d

def estimate(d, proxies, weights=None, extra=None, B=9999, conley_km=(100, 200)):
    y, X, W, Q, M = design(d, proxies, weights, extra)
    g = d.state_fips.to_numpy(); n = len(y); G = len(np.unique(g)); kfull = W.shape[1] + X.shape[1]
    yt, Xt = M(y), M(X); A = np.linalg.inv(Xt.T @ Xt); b = A @ Xt.T @ yt; e = yt - Xt @ b
    adj = G/(G-1)*(n-1)/(n-kfull)
    _, meat = cluster_se(Xt, e, g); V = adj * A @ meat @ A; se = np.sqrt(np.diag(V))
    out = {"beta": b, "se": se, "p": 2*stats.t.sf(np.abs(b/se), G-1), "n": n, "G": G}
    # Conley (uniform kernel) on residualized scores
    xy = d[["cx", "cy"]].to_numpy(); D = np.sqrt(((xy[:, None, :] - xy[None, :, :])**2).sum(-1))
    S = Xt * e[:, None]
    for km in conley_km:
        K = (D <= km).astype(float); Vc = A @ (S.T @ K @ S) @ A * n/(n-kfull)
        out[f"se_conley{km}"] = np.sqrt(np.diag(Vc))
    # Wild cluster restricted bootstrap (per coefficient), Webb 6-point weights
    webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
    gi = pd.factorize(g)[0]
    pw = []
    for j in range(X.shape[1]):
        others = [i for i in range(X.shape[1]) if i != j]
        Xo = Xt[:, others]
        if len(others):
            br = np.linalg.lstsq(Xo, yt, rcond=None)[0]; ur = yt - Xo @ br
        else:
            ur = yt.copy()
        # bootstrap: y* = fitted_restricted + w_g*u_r ; residualize (u_r already orthogonal to W but w breaks that)
        Wb = webb[rng.integers(0, 6, size=(B, G))][:, gi]  # B x n
        tstar = np.empty(B)
        for bi in range(B):
            ys = M(Wb[bi]*ur) + (yt - ur)
            bs = A @ Xt.T @ ys; es = ys - Xt @ bs
            _, mt = cluster_se(Xt, es, g); sej = np.sqrt(adj*(A @ mt @ A)[j, j]); tstar[bi] = bs[j]/sej
        t0 = b[j]/se[j]; pw.append((np.abs(tstar) >= abs(t0)).mean())
    out["p_wcb"] = np.array(pw)
    return out

def tost(b, se, df_, bound):
    p_lo = stats.t.sf((b + bound)/se, df_)   # H0: beta <= -bound
    p_hi = stats.t.cdf((b - bound)/se, df_)  # H0: beta >= +bound
    return max(p_lo, p_hi), b - stats.t.ppf(.95, df_)*se, b + stats.t.ppf(.95, df_)*se

rows = []
SAMPLES = {"main (unweighted, all)": (df, None), "R4 population-weighted": (df, "pop2019"), "R5 pop >= 10,000": (df[df.pop2019 >= 10000], None)}
y = "d_cc"; SD_Y = df[y].std()
B = 1999
for sname, (data, w) in SAMPLES.items():
    for p in ["p_retail_local", "composite"] + ALT + [q for q in PROX if q != "p_retail_local"]:
        d = prep(y, [p], data, weights=w)
        r = estimate(d, [p], weights=w, B=B)
        rows.append(dict(sample=sname, proxy=p, n=r["n"], G=r["G"], beta=r["beta"][0], se_cluster=r["se"][0], p_cluster=r["p"][0],
                         p_wcb=r["p_wcb"][0], se_conley100=r["se_conley100"][0], se_conley200=r["se_conley200"][0],
                         p_conley100=2*stats.norm.sf(abs(r["beta"][0]/r["se_conley100"][0])), p_conley200=2*stats.norm.sf(abs(r["beta"][0]/r["se_conley200"][0]))))
        print(sname, p, {k: (np.round(v, 4) if not isinstance(v, (int, np.integer)) else v) for k, v in rows[-1].items() if k not in ("sample", "proxy")}, flush=True)
res = pd.DataFrame(rows); res["sd_y"] = SD_Y
res.to_csv(O/"rev_inference_dcc.csv", index=False)

# ---- (c) Romano-Wolf stepdown across the 6 proxies (common sample), wild cluster bootstrap (unrestricted, Webb)
def romano_wolf(data, w=None, B=4999):
    d0 = prep(y, PROX, data, weights=w)
    g = d0.state_fips.to_numpy(); gi = pd.factorize(g)[0]; G = gi.max()+1
    webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
    Wb = webb[rng.integers(0, 6, size=(B, G))][:, gi]
    pre = []
    for p in PROX:
        yv, X, W, Q, M = design(d0, [p], w)
        yt, xt = M(yv), M(X)[:, 0]; n = len(yv); kfull = W.shape[1]+1; adj = G/(G-1)*(n-1)/(n-kfull)
        b = xt @ yt/(xt @ xt); e = yt - xt*b
        se = lambda ee: np.sqrt(adj*sum(((xt*ee)[g == c].sum())**2 for c in np.unique(g)))/(xt @ xt)
        s0 = se(e); pre.append((p, xt, yt, e, b, s0, se))
    T0 = np.array([abs(b/s0) for _, _, _, _, b, s0, _ in pre])
    Tb = np.zeros((B, len(PROX)))
    for k, (p, xt, yt, e, b, s0, sef) in enumerate(pre):
        yv, X, W, Q, M = design(d0, [p], w)
        for bi in range(B):
            ys = xt*b + M(Wb[bi]*e)  # unrestricted wild bootstrap around fitted; residualized
            bs = xt @ ys/(xt @ xt); es = ys - xt*bs
            Tb[bi, k] = abs((bs - b)/sef(es))
    order = np.argsort(-T0); padj = np.zeros(len(PROX)); prev = 0
    for i, k in enumerate(order):
        rem = order[i:]; mx = Tb[:, rem].max(1)
        pk = max((mx >= T0[k]).mean(), prev); padj[k] = pk; prev = pk
    praw = [2*stats.t.sf(t, G-1) for t in T0]
    return pd.DataFrame({"proxy": PROX, "beta": [q[4] for q in pre], "se": [q[5] for q in pre], "abs_t": T0, "p_raw": praw, "p_romano_wolf": padj, "n": len(d0)})
rw = []
for sname, (data, w) in SAMPLES.items():
    t = romano_wolf(data, w, B=1999); t.insert(0, "sample", sname); rw.append(t); print(t.round(4))
rw = pd.concat(rw); rw.to_csv(O/"rev_romano_wolf_dcc.csv", index=False)

# PCA / correlation (referee 3.2e) and effective number of tests
cm = df[PROX].dropna().apply(z).corr(); ev = np.linalg.eigvalsh(cm.to_numpy())[::-1]
vecs = np.linalg.eigh(cm.to_numpy())[1][:, ::-1]
meff_nyholt = 1 + (len(ev)-1)*(1 - np.var(ev, ddof=1)/len(ev))
meff_liji = sum((e >= 1) + (e - np.floor(e)) for e in np.abs(ev))
pd.DataFrame({"proxy": PROX, "PC1_loading": vecs[:, 0], "PC2_loading": vecs[:, 1]}).to_csv(O/"rev_pca_loadings.csv", index=False)
cm.round(3).to_csv(O/"rev_proxy_correlations.csv")
pd.DataFrame({"eigenvalue": ev, "share": ev/ev.sum()}).to_csv(O/"rev_pca_eigen.csv", index=False)
print("eigen", ev.round(3), "Meff Nyholt", round(meff_nyholt, 2), "Li-Ji", round(meff_liji, 2))
open(O/"rev_meff.txt", "w").write(f"Nyholt Meff={meff_nyholt:.2f}; Li-Ji Meff={meff_liji:.2f}; eigenvalues={ev.round(3).tolist()}\n")

# ---- (f) within-state variation in metro deflator growth (county sample)
m = df[df.metro & df.irpd_g_21_23.notna()].copy()
within = m.irpd_g_21_23 - m.groupby("state_fips").irpd_g_21_23.transform("mean")
ns = m.groupby("state_fips").cbsa.nunique()
fx = {"n_metro_counties": len(m), "n_cbsas": m.cbsa.nunique(), "sd_total": m.irpd_g_21_23.std(), "sd_within_state": within.std(),
      "share_var_within": within.var()/m.irpd_g_21_23.var(), "states_with_1_cbsa": int((ns == 1).sum()), "states": len(ns),
      "median_cbsas_per_state": ns.median()}
# correlation of within-state IRPD with within-state proxies (residualized on controls + FE)
for p in PROX:
    d = prep("irpd_g_21_23", [p], m); yv, X, W, Q, M = design(d, [p])
    fx[f"partial_corr_irpd_{p}"] = np.corrcoef(M(yv), M(X)[:, 0])[0, 1]
d = prep("d_cc", ["irpd_g_21_23"], m); d["irpd_g_21_23"] = m.loc[d.index, "irpd_g_21_23"]  # unstandardized
yv, X, W, Q, M = design(d, ["irpd_g_21_23"])
xt = M(X)[:, 0]; yt = M(yv); b = xt @ yt/(xt @ xt); e = yt - xt*b; g = d.state_fips.to_numpy(); G = len(np.unique(g))
se = np.sqrt(G/(G-1)*sum(((xt*e)[g == c].sum())**2 for c in np.unique(g)))/(xt @ xt)
fx.update({"irpd_coef_per_pp": b, "irpd_se": se, "irpd_mde80_per_pp": 2.8*se, "sd_residualized_irpd": xt.std(),
           "mde80_per_withinSD": 2.8*se*xt.std()})
pd.Series(fx).to_csv(O/"rev_h3_within_state_irpd.csv")
print(pd.Series(fx).round(4))
df[["fips"] + ALT].to_csv(RV/"output"/"rev_alt_proxies.csv", index=False)
