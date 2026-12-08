"""Pre-registered pass-through test: does small-business revenue (Womply) track resident card spending (Affinity)
more closely in high-local-circulation counties?  County x month, Jan 2020 - Feb 2022."""
import numpy as np, pandas as pd
from linearmodels.iv.absorbing import AbsorbingLS
from statsmodels.stats.multitest import multipletests
from pathlib import Path
B = Path(__file__).resolve().parents[1]; R = B/"raw"/"oi"
w = pd.read_csv(R/"Womply - County - Weekly.csv", na_values=".")
w = w.groupby(["countyfips", "year", "month"], as_index=False).revenue_all.mean()
a = pd.read_csv(R/"Affinity - County - Monthly.csv", na_values=".")[["countyfips", "year", "month", "spend_all"]]
p = w.merge(a, on=["countyfips", "year", "month"], how="inner")
p["ym"] = p.year*100 + p.month
p = p[(p.ym >= 202001) & (p.ym <= 202202)]
p["fips"] = p.countyfips.astype(int).astype(str).str.zfill(5)
df = pd.read_csv(B/"clean"/"study3_analysis_frame.csv", dtype={"fips": str, "state_fips": str})
PROX = ["p_retail_local", "p_small_emp", "p_comm_bank", "p_nonemp", "p_neg_dollar", "p_neg_supercenter", "composite"]
p = p.merge(df[["fips", "state_fips"] + PROX], on="fips", how="inner")
# Convert from fraction to percent
p["rev"] = 100*p.revenue_all; p["spend"] = 100*p.spend_all
p = p.dropna(subset=["rev", "spend"])
print("panel:", p.shape, "counties:", p.fips.nunique(), "months:", p.ym.nunique())
rows = []
def run(d, pr, label):
    d = d.dropna(subset=[pr]).copy()
    zc = d.drop_duplicates("fips")[pr]; d["pz"] = (d[pr] - zc.mean())/zc.std()
    d["spend_x"] = d.spend*d.pz
    d["stm"] = d.state_fips + "_" + d.ym.astype(str)
    d = d.set_index(["fips", "ym"], drop=False)
    m = AbsorbingLS(d.rev, d[["spend", "spend_x"]], absorb=pd.DataFrame({"c": d.fips.astype("category"), "sm": d.stm.astype("category")}))
    r = m.fit(cov_type="clustered", clusters=d.state_fips.astype("category").cat.codes.to_numpy())
    rows.append(dict(spec=label, proxy=pr, beta_spend=r.params["spend"], se_spend=r.std_errors["spend"],
                     gamma=r.params["spend_x"], se=r.std_errors["spend_x"], p=r.pvalues["spend_x"],
                     ci_lo=r.conf_int().loc["spend_x", "lower"], ci_hi=r.conf_int().loc["spend_x", "upper"],
                     n=int(r.nobs), n_counties=d.fips.nunique(), n_states=d.state_fips.nunique()))
for pr in PROX: run(p, pr, "main")
# Pre-specified caveat check (descriptive, not tested): main-effect-only slope
est = pd.DataFrame(rows)
m = (est.spec == "main") & (est.proxy != "composite")
est.loc[m, "p_holm"] = multipletests(est.loc[m, "p"], method="holm")[1]
est.to_csv(B/"output"/"passthrough_estimates.csv", index=False)
p.to_csv(B/"clean"/"passthrough_panel.csv", index=False)
print(est.round(4).to_string())
