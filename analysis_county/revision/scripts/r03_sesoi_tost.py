"""POST-HOC (referee 3.4a): theory-derived smallest effect size of interest (SESOI) and TOST equivalence tests.
Uses cluster-robust estimates from r01 (Study 2 delinquency) and Study 3 primary income outcome."""
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
from pathlib import Path
RV = Path(__file__).resolve().parents[1]; C = RV.parent; L = C.parent; O = RV/"output"
df = pd.read_csv(C/"clean"/"county_analysis_dataset.csv", dtype={"fips": str, "state_fips": str})
# ---------------- SESOI derivation (all inputs explicit) ----------------
r_loc, r_chain = 0.48, 0.14          # advocacy retention shares (AMIBA summary of Civic Economics studies) - generous upper bound
sd_share = df.retail_local_share.std()/100   # 1 SD of local-retail establishment share (fraction)
r_bar = r_chain + (df.retail_local_share.mean()/100)*(r_loc - r_chain)
dr = sd_share*(r_loc - r_chain)       # change in blended retention per SD, assuming estab. share = spending share (generous)
dk = dr/(1 - r_bar)**2                # d/dr of local income generated per $ beyond first round, r/(1-r)
cpi = pd.read_csv(L/"analysis"/"raw"/"fred"/"CPIAUCSL.csv"); cpi.columns = ["d", "v"]; a = cpi.groupby(cpi.d.str[:4]).v.mean()
infl = 100*np.log(a["2023"]/a["2021"])  # 2021->2023 CPI-U, log points
SHARES = {"low (0.25)": .25, "central (0.35)": .35, "high (0.50)": .50}  # share of household income spent at local-retail-type establishments (assumption)
cush = {k: s*infl*dk for k, s in SHARES.items()}   # real-income cushion per SD, log points x100
# semi-elasticity of delinquency to income: within-state cross-section of Feb-2022 CC delinquency level on log MHI (+ controls)
CTRL = ["pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
d = df[["cc_2202", "log_mhi", "state_fips", "rucc"] + CTRL].dropna()
X = sm.add_constant(d[["log_mhi"] + CTRL].join(pd.get_dummies(d.state_fips, prefix="s", drop_first=True).astype(float)).join(pd.get_dummies(d.rucc.astype(int), prefix="r", drop_first=True).astype(float)).astype(float))
semi = sm.OLS(d.cc_2202, X).fit(cov_type="cluster", cov_kwds={"groups": d.state_fips.astype(int)})
semi_b = semi.params["log_mhi"]/100   # pp delinquency per 1 log point (x100) of income
sd_y = df.d_cc.std()
ses = {"conventional: 0.1 SD of outcome": 0.1*sd_y, "conventional: 0.2 SD of outcome": 0.2*sd_y}
for k, c in cush.items(): ses[f"theory chain, spend share {k}"] = abs(c*semi_b)
info = dict(r_loc=r_loc, r_chain=r_chain, sd_local_share=sd_share, r_bar=r_bar, d_retention_per_SD=dr, d_local_income_per_dollar_per_SD=dk,
            cpi_logpts_2021_23=infl, **{f"cushion_logpts_{k}": v for k, v in cush.items()}, semi_elast_pp_per_logpt=semi_b,
            semi_elast_se=semi.bse["log_mhi"]/100, sd_dcc=sd_y, **{f"SESOI_dcc_{k}": v for k, v in ses.items()})
pd.Series(info).to_csv(O/"rev_sesoi_derivation.csv"); print(pd.Series(info).round(4))

def tost(b, se, G, bound):
    dfree = G - 1; t = stats.t
    p = max(t.sf((b + bound)/se, dfree), t.cdf((b - bound)/se, dfree))
    return p, b - t.ppf(.95, dfree)*se, b + t.ppf(.95, dfree)*se
inf = pd.read_csv(O/"rev_inference_dcc.csv")
rows = []
for _, r in inf[inf.proxy.isin(["p_retail_local", "composite", "p_retail_local_emp", "p_retail_local_exfr"])].iterrows():
    for sn, bnd in ses.items():
        p, lo, hi = tost(r.beta, r.se_cluster, r.G, bnd)
        rows.append(dict(study="Study 2: Δ CC delinquency (pp)", sample=r["sample"], proxy=r.proxy, beta=r.beta, se=r.se_cluster, ci90_lo=lo, ci90_hi=hi,
                         sesoi_label=sn, sesoi=bnd, p_tost=p, equivalent=p < .05,
                         note="protective (H1) effect is negative; equivalence requires 90% CI inside ±SESOI"))
# Study 3 primary (income), SESOI directly in log points
s3 = pd.read_csv(L/"analysis_study3"/"output"/"all_estimates.csv")
for spec, lab in [("main", "main (unweighted, all)"), ("R4_emp_weighted", "R4 employment-weighted"), ("R5_drop_lt1000jobs", "R5 >= 1,000 private jobs")]:
    for p in ["p_retail_local", "composite"]:
        r = s3[(s3.outcome == "g_wk_priv_21_23") & (s3.spec == spec) & (s3.proxy == p)].iloc[0]
        for k, c in cush.items():
            pt, lo, hi = tost(r.beta, r.se, r.n_states, c)
            rows.append(dict(study="Study 3: private wage growth 21→23 (log pts ×100)", sample=lab, proxy=p, beta=r.beta, se=r.se, ci90_lo=lo, ci90_hi=hi,
                             sesoi_label=f"theory cushion, spend share {k}", sesoi=c, p_tost=pt, equivalent=pt < .05,
                             note="H3 effect is positive; also report whether CI excludes 0"))
out = pd.DataFrame(rows); out.to_csv(O/"rev_tost.csv", index=False)
print(out.round(4).to_string())
