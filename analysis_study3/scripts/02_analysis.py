"""Pre-registered Study 3 cross-sectional analysis (see ../PREREGISTRATION.md)."""
import numpy as np, pandas as pd, statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
from pathlib import Path
B = Path(__file__).resolve().parents[1]
OUT = B/"output"; OUT.mkdir(exist_ok=True)
df = pd.read_csv(B/"clean"/"study3_dataset.csv", dtype={"fips": str, "state_fips": str, "cbsa": str})
df["p_retail_local"] = df.retail_local_share
df["p_small_emp"] = df.small_emp_share
df["p_comm_bank"] = df.comm_bank_dep_share
df["p_nonemp"] = df.nonemp_per1k
df["p_neg_dollar"] = -df.dollar_per10k
df["p_neg_supercenter"] = -df.supercenter_per100k
PROXIES = ["p_retail_local", "p_small_emp", "p_comm_bank", "p_nonemp", "p_neg_dollar", "p_neg_supercenter"]
CONTROLS = ["log_mhi", "pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
OUTCOMES = {"g_wk_priv_21_23": "PRIMARY", "g_wk_ret_21_23": "S1", "g_wk_food_21_23": "S2", "g_wk_priv_19_23": "S3",
            "g_pcpi_19_23": "S4", "d_nfpi_19_23": "S5", "d_nfpi_21_23": "S5b", "g_bill_priv_21_23": "S6",
            "g_wk_priv_17_19": "P0"}
z = lambda s: (s - s.mean())/s.std()
df["composite"] = df[PROXIES].apply(z).mean(axis=1, skipna=False)

def fit(y, xvars, data, fe=True, weights=None, extra=None, controls=True):
    C = CONTROLS if controls else []
    cols = [y] + xvars + C + (extra or []) + ["state_fips", "rucc"] + ([weights] if weights else [])
    d = data[cols].replace([np.inf, -np.inf], np.nan).dropna().copy()
    for v in xvars: d[v] = z(d[v])
    X = d[xvars + C + (extra or [])].astype(float)
    if controls: X = X.join(pd.get_dummies(d.rucc.astype(int), prefix="rucc", drop_first=True).astype(float))
    if fe: X = X.join(pd.get_dummies(d.state_fips, prefix="st", drop_first=True).astype(float))
    X = sm.add_constant(X)
    m = sm.WLS(d[y], X, weights=d[weights]) if weights else sm.OLS(d[y], X)
    return m.fit(cov_type="cluster", cov_kwds={"groups": d.state_fips.astype(int)}), d

rows = []
def rec(y, spec, p, r, d, var=None):
    var = var or p; ci = r.conf_int().loc[var]
    rows.append(dict(outcome=y, role=OUTCOMES.get(y, y), spec=spec, proxy=p, beta=r.params[var], se=r.bse[var],
                     ci_lo=ci[0], ci_hi=ci[1], p=r.pvalues[var], n=int(r.nobs), n_states=d.state_fips.nunique(),
                     y_mean=d[y].mean(), y_sd=d[y].std(), r2=r.rsquared))

for y in OUTCOMES:
    for p in PROXIES + ["composite"]:
        r, d = fit(y, [p], df); rec(y, "main", p, r, d)

P = "g_wk_priv_21_23"
df["big"] = (df.emp_priv_2021 >= 1000)
for p in PROXIES + ["composite"]:
    r, d = fit(P, [p], df, controls=False); rec(P, "R1_no_controls", p, r, d)
    r, d = fit(P, [p], df, fe=False); rec(P, "R2_no_stateFE", p, r, d)
    r, d = fit(P, [p], df, extra=["g_emp_priv_21_23"]); rec(P, "R3_emp_growth_ctrl", p, r, d)
    r, d = fit(P, [p], df, weights="emp_priv_2021"); rec(P, "R4_emp_weighted", p, r, d)
    r, d = fit(P, [p], df[df.big]); rec(P, "R5_drop_lt1000jobs", p, r, d)
    met = df[df.rg_wk_priv_21_23.notna()]
    r, d = fit("rg_wk_priv_21_23", [p], met); rec("rg_wk_priv_21_23", "R7_metro_real", p, r, d)
    r, d = fit(P, [p], met); rec(P, "R7_metro_nominal_same_sample", p, r, d)
    r, d = fit("rg_pcpi_19_23", [p], df[df.rg_pcpi_19_23.notna()]); rec("rg_pcpi_19_23", "R7_metro_real", p, r, d)
    r, d = fit("g_pcpi_19_23", [p], df[df.rg_pcpi_19_23.notna()]); rec("g_pcpi_19_23", "R7_metro_nominal_same_sample", p, r, d)
r, d = fit(P, PROXIES, df)
for p in PROXIES: rec(P, "R6_joint", p, r, d)
# Exploratory: placebo-differenced (surge minus pre-trend), labeled exploratory
df["dd_wk_priv"] = df.g_wk_priv_21_23 - df.g_wk_priv_17_19
for p in PROXIES + ["composite"]:
    r, d = fit("dd_wk_priv", [p], df); rec("dd_wk_priv", "EXPLORATORY_surge_minus_pretrend", p, r, d)

est = pd.DataFrame(rows)
est["p_holm"] = np.nan
for (o, s), g in est[est.proxy != "composite"].groupby(["outcome", "spec"]):
    est.loc[g.index, "p_holm"] = multipletests(g.p, method="holm")[1]
est.to_csv(OUT/"all_estimates.csv", index=False)
pd.set_option("display.width", 220)
print(est[est.spec == "main"][["role", "proxy", "beta", "se", "p", "p_holm", "n", "y_sd"]].round(3).to_string())
print(est[est.spec != "main"][["outcome", "spec", "proxy", "beta", "p", "p_holm", "n"]].round(3).to_string())
df.to_csv(B/"clean"/"study3_analysis_frame.csv", index=False)
