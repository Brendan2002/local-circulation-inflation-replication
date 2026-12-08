"""EXPLORATORY (optional item 5): Walmart first-entry event study, BEA CAINC4 1969-2005, Holmes opening dates."""
import numpy as np, pandas as pd
from linearmodels.iv.absorbing import AbsorbingLS
from pathlib import Path
B = Path(__file__).resolve().parents[1]
bea = pd.read_csv(B/"clean"/"bea_cainc4_long.csv", dtype={"fips": str, "LineCode": str})
yrs = [str(y) for y in range(1969, 2006)]
L = bea.melt(id_vars=["fips", "LineCode"], value_vars=yrs, var_name="year").pivot_table(index=["fips", "year"], columns="LineCode", values="value").reset_index()
L["year"] = L.year.astype(int)
L["ln_nfpi_pc"] = np.log(1000*L["72"]/L["20"]).where(L["72"] > 0)
L["ln_wage_pc"] = np.log(1000*L["50"]/L["20"])
L["ln_pop"] = np.log(L["20"])
df = pd.read_csv(B/"clean"/"study3_analysis_frame.csv", dtype={"fips": str, "state_fips": str})
df["fw"] = pd.to_datetime(df.first_walmart).dt.year
L = L.merge(df[["fips", "state_fips", "fw"]], on="fips", how="inner")
L = L[~(L.fw < 1975)]                      # drop counties treated before outcome window allows 5 pre-years
L.loc[L.fw > 2005, "fw"] = np.nan          # Holmes data end 2005: treat as never-treated in-window
L["treated"] = L.fw.between(1975, 2000)
L = L[L.treated | L.fw.isna()]             # treated 1975-2000 + never-treated-by-2005 controls
L["et"] = (L.year - L.fw).clip(-5, 10)
ks = [k for k in range(-5, 11) if k != -1]
for k in ks:
    L[f"e{k}"] = ((L.et == k) & L.treated).astype(float)
L["sy"] = L.state_fips + "_" + L.year.astype(str)
rows = []
for y in ["ln_nfpi_pc", "ln_wage_pc", "ln_pop"]:
    d = L.dropna(subset=[y]).set_index(["fips", "year"], drop=False)
    X = d[[f"e{k}" for k in ks]]
    r = AbsorbingLS(100*d[y], X, absorb=pd.DataFrame({"c": d.fips.astype("category"), "sy": d.sy.astype("category")})).fit(
        cov_type="clustered", clusters=d.state_fips.astype("category").cat.codes.to_numpy())
    for k in ks:
        v = f"e{k}"; rows.append(dict(outcome=y, k=k, b=r.params[v], se=r.std_errors[v], p=r.pvalues[v]))
    rows.append(dict(outcome=y, k=-1, b=0, se=0, p=np.nan))
    print(y, "n=", int(r.nobs), "treated counties=", d[d.treated].fips.nunique(), "controls=", d[~d.treated].fips.nunique())
est = pd.DataFrame(rows).sort_values(["outcome", "k"])
est.to_csv(B/"output"/"walmart_event_study.csv", index=False)
print(est.round(3).to_string())
