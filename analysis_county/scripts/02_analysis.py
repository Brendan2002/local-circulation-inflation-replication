"""Pre-registered county analysis (see ../PREREGISTRATION.md). Writes ../output/*.csv"""
import numpy as np, pandas as pd, statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
from pathlib import Path

B = Path(__file__).resolve().parents[1]
OUT = B / "output"; OUT.mkdir(exist_ok=True)
df = pd.read_csv(B / "clean" / "county_analysis_dataset.csv", dtype={"fips": str, "state_fips": str, "cbsa": str})

# signed so higher = more local circulation
df["p_retail_local"] = df.retail_local_share
df["p_small_emp"] = df.small_emp_share
df["p_comm_bank"] = df.comm_bank_dep_share
df["p_nonemp"] = df.nonemp_per1k
df["p_neg_dollar"] = -df.dollar_per10k
df["p_neg_supercenter"] = -df.supercenter_per100k
PROXIES = ["p_retail_local", "p_small_emp", "p_comm_bank", "p_nonemp", "p_neg_dollar", "p_neg_supercenter"]
LABEL = {"p_retail_local": "Local retail ownership (SUSB) [PRIMARY]",
         "p_small_emp": "Small-enterprise (<20) employment share",
         "p_comm_bank": "Community-bank (<$10B) deposit share",
         "p_nonemp": "Nonemployer firms per 1,000",
         "p_neg_dollar": "Dollar-store density (reversed)",
         "p_neg_supercenter": "Walmart supercenter density 2006 (reversed)",
         "composite": "Composite (mean of 6, re-standardized)"}
CONTROLS = ["log_mhi", "pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
OUTCOMES = {"d_cc": "PRIMARY: Δ credit-card delinq. 60+ (pp), Feb22→Aug23",
            "d_auto": "S1: Δ auto/retail delinq. 60+ (pp), Feb22→Aug23",
            "d_coll": "S2: Δ any debt in collections (pp), Feb22→Aug23",
            "d_cc_22_24": "S3: Δ credit-card delinq. (pp), 2022→2024 (v2 file)",
            "d_auto_20_23": "S4: Δ auto/retail delinq. 60+ (pp), Feb20→Aug23",
            "d_snap": "S5: Δ SNAP participants per 100 (pp), Jul19→Jul23",
            "d_cc30_placebo": "P0 placebo: Δ credit-card delinq. 30+ (pp), Feb20→Aug21",
            "irpd_g_21_23": "Measured inflation: metro IRPD growth 2021→23 (%)"}

z = lambda s: (s - s.mean()) / s.std()

def fit(y, xvars, data, fe=True, weights=None, extra=None, rucc=True):
    cols = [y] + xvars + CONTROLS + (extra or []) + ["state_fips", "rucc"] + ([weights] if weights else [])
    d = data[cols].replace([np.inf, -np.inf], np.nan).dropna().copy()
    for v in xvars:
        d[v] = z(d[v])
    X = d[xvars + CONTROLS + (extra or [])].astype(float)
    if rucc:
        X = X.join(pd.get_dummies(d.rucc.astype(int), prefix="rucc", drop_first=True).astype(float))
    if fe:
        X = X.join(pd.get_dummies(d.state_fips, prefix="st", drop_first=True).astype(float))
    X = sm.add_constant(X)
    if weights:
        m = sm.WLS(d[y], X, weights=d[weights])
    else:
        m = sm.OLS(d[y], X)
    r = m.fit(cov_type="cluster", cov_kwds={"groups": d.state_fips.astype(int)})
    return r, d

rows = []
def record(outcome, spec, proxy, r, d, var=None):
    var = var or proxy
    ci = r.conf_int().loc[var]
    rows.append(dict(outcome=outcome, spec=spec, proxy=proxy, beta=r.params[var], se=r.bse[var],
                     ci_lo=ci[0], ci_hi=ci[1], p=r.pvalues[var], n=int(r.nobs),
                     n_states=d.state_fips.nunique(), y_mean=d[outcome].mean(), y_sd=d[outcome].std(),
                     r2=r.rsquared))

# composite
tmp = df[PROXIES].apply(z)
df["composite"] = tmp.mean(axis=1, skipna=False)

# ---- Primary + secondary: each proxy separately, main spec
for y in OUTCOMES:
    for p in PROXIES + ["composite"]:
        if y == "irpd_g_21_23":
            r, d = fit(y, [p], df[df.metro & df.irpd_g_21_23.notna()], fe=True)
        elif y == "d_coll":
            r, d = fit(y, [p], df)
        else:
            r, d = fit(y, [p], df)
        record(y, "main", p, r, d)
    if y == "d_coll":  # pre-specified variant controlling for Feb-2022 medical collections share
        for p in PROXIES + ["composite"]:
            r, d = fit(y, [p], df, extra=["med_2202"]); record(y, "main+med2202", p, r, d)

# ---- Robustness for primary outcome
y = "d_cc"
df["w_pop"] = df.pop2019
for p in PROXIES + ["composite"]:
    # R1 no controls, state FE
    cols = [y, p, "state_fips"]
    dd = df[cols].replace([np.inf, -np.inf], np.nan).dropna().copy(); dd[p] = z(dd[p])
    X = sm.add_constant(dd[[p]].join(pd.get_dummies(dd.state_fips, prefix="st", drop_first=True).astype(float)))
    rr = sm.OLS(dd[y], X).fit(cov_type="cluster", cov_kwds={"groups": dd.state_fips.astype(int)})
    record(y, "R1 no controls, state FE", p, rr, dd)
    r, d = fit(y, [p], df, fe=False); record(y, "R2 controls, no state FE", p, r, d)
    r, d = fit(y, [p], df, extra=["cc_2202"]); record(y, "R3 + baseline CC level", p, r, d)
    r, d = fit(y, [p], df, weights="w_pop"); record(y, "R4 population-weighted", p, r, d)
    r, d = fit(y, [p], df[df.pop2019 >= 10000]); record(y, "R5 pop >= 10,000", p, r, d)
    r, d = fit(y, [p], df[df.metro & df.irpd_g_21_23.notna()], extra=["irpd_g_21_23"])
    record(y, "R8 metro + control IRPD growth 21-23", p, r, d)
    r, d = fit(y, [p], df[df.metro & df.irpd_g_21_23.notna()])
    record(y, "R8b metro, same sample, no IRPD control", p, r, d)
# R6 joint
r, d = fit(y, PROXIES, df)
for p in PROXIES:
    record(y, "R6 all six jointly", p, r, d)
# same-inflation test: does IRPD growth itself predict hardship within state?
r, d = fit(y, ["irpd_g_21_23"], df[df.metro & df.irpd_g_21_23.notna()])
record(y, "IRPD growth as predictor (metro)", "irpd_g_21_23", r, d)
r, d = fit("d_cc30_placebo", PROXIES, df)
for p in PROXIES:
    record("d_cc30_placebo", "R6 all six jointly", p, r, d)

res = pd.DataFrame(rows)
# Holm within (outcome, spec) across the 6 proxies (composite excluded from the family)
res["p_holm"] = np.nan
for (o, s), g in res[res.proxy.isin(PROXIES)].groupby(["outcome", "spec"]):
    if len(g) == 6:
        res.loc[g.index, "p_holm"] = multipletests(g.p, method="holm")[1]
res["outcome_label"] = res.outcome.map(OUTCOMES)
res["proxy_label"] = res.proxy.map(LABEL).fillna(res.proxy)
# effect relative to outcome mean change
res.to_csv(OUT / "all_estimates.csv", index=False)

# descriptives & correlations
desc_vars = ["d_cc", "d_auto", "d_coll", "d_cc_22_24", "d_auto_20_23", "d_snap", "d_cc30_placebo", "irpd_g_21_23",
             "cc_2202", "cc_2308"] + PROXIES + CONTROLS
df[desc_vars].describe().T.to_csv(OUT / "descriptives.csv")
df[PROXIES + CONTROLS].corr().round(3).to_csv(OUT / "proxy_control_correlations.csv")
print(res[res.spec == "main"][["outcome", "proxy", "beta", "se", "p", "p_holm", "n"]].round(4).to_string())
print(res[(res.outcome == "d_cc") & (res.spec != "main")][["spec", "proxy", "beta", "se", "p", "p_holm", "n"]].round(4).to_string())
