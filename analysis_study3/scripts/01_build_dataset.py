"""Build Study 3 county dataset: QCEW wage outcomes + BEA CAINC4 income outcomes merged to Study 2 proxies/controls."""
import numpy as np, pandas as pd, glob
from pathlib import Path
B = Path(__file__).resolve().parents[1]
log = open(B/"clean"/"build_log.txt", "w")
def L(*a):
    s = " ".join(str(x) for x in a); print(s); log.write(s+"\n")

base = pd.read_csv(B.parents[0]/"analysis_county"/"clean"/"county_analysis_dataset.csv",
                   dtype={"fips": str, "state_fips": str, "cbsa": str})
base["fips"] = base.fips.str.zfill(5)
L("Study 2 base:", base.shape)

# ---- QCEW
q = pd.read_csv(B/"clean"/"qcew_county.csv", dtype={"area_fips": str, "industry_code": str, "disclosure_code": str})
q["fips"] = q.area_fips.str.zfill(5)
supp = q.disclosure_code.eq("N")
for c in ["annual_avg_emplvl", "total_annual_wages", "annual_avg_wkly_wage"]:
    q.loc[supp | (q[c] <= 0), c] = np.nan
ind = {"10": "priv", "44-45": "ret", "72": "food"}
q["ind"] = q.industry_code.map(ind)
w = q.pivot_table(index="fips", columns=["ind", "year"],
                  values=["annual_avg_wkly_wage", "annual_avg_emplvl", "total_annual_wages"], aggfunc="first")
w.columns = [f"{ {'annual_avg_wkly_wage':'wk','annual_avg_emplvl':'emp','total_annual_wages':'bill'}[a]}_{i}_{y}" for a, i, y in w.columns]
w = w.reset_index()
lg = lambda a, b: 100*(np.log(w[a]) - np.log(w[b]))
w["g_wk_priv_21_23"] = lg("wk_priv_2023", "wk_priv_2021")   # PRIMARY
w["g_wk_ret_21_23"] = lg("wk_ret_2023", "wk_ret_2021")      # S1
w["g_wk_food_21_23"] = lg("wk_food_2023", "wk_food_2021")   # S2
w["g_wk_priv_19_23"] = lg("wk_priv_2023", "wk_priv_2019")   # S3
w["g_bill_priv_21_23"] = lg("bill_priv_2023", "bill_priv_2021")  # S6
w["g_wk_priv_17_19"] = lg("wk_priv_2019", "wk_priv_2017")   # P0
w["g_emp_priv_21_23"] = lg("emp_priv_2023", "emp_priv_2021")  # R3 control
w["emp_priv_2021"] = w["emp_priv_2021"]
L("QCEW counties:", len(w), "suppressed rows:", int(supp.sum()))

# ---- BEA CAINC4
fr = []
for f in sorted(glob.glob(str(B/"raw"/"bea"/"cainc4"/"CAINC4_*_1969_2025.csv"))):
    if "ALL_AREAS" in f: continue
    d = pd.read_csv(f, dtype=str, encoding="latin1")
    d = d[d.LineCode.isin(["10", "20", "30", "50", "70", "72"])]
    fr.append(d)
bea = pd.concat(fr)
bea["fips"] = bea.GeoFIPS.str.strip().str.strip('"').str.strip()
bea = bea[~bea.fips.str.endswith("000")]
yrs = [str(y) for y in range(1969, 2026)]
for y in yrs:
    bea[y] = pd.to_numeric(bea[y].str.strip(), errors="coerce")
bea[["fips", "LineCode"] + yrs].to_csv(B/"clean"/"bea_cainc4_long.csv", index=False)
b = bea.pivot_table(index="fips", columns="LineCode", values=["2019", "2021", "2023"], aggfunc="first")
b.columns = [f"bea{l}_{y}" for y, l in b.columns]
b = b.reset_index()
b["g_pcpi_19_23"] = 100*(np.log(b.bea30_2023) - np.log(b.bea30_2019))                  # S4
b["d_nfpi_19_23"] = 100*(b.bea72_2023 - b.bea72_2019)/b.bea10_2019                      # S5
b["d_nfpi_21_23"] = 100*(b.bea72_2023 - b.bea72_2021)/b.bea10_2019                      # S5b
b["nfpi_share_2019"] = 100*b.bea72_2019/b.bea10_2019
L("BEA counties:", len(b))

df = base.merge(w, on="fips", how="left").merge(b, on="fips", how="left")
# metro real versions
df["rg_wk_priv_21_23"] = df.g_wk_priv_21_23 - 100*np.log(1 + df.irpd_g_21_23/100)
df["rg_pcpi_19_23"] = df.g_pcpi_19_23 - 100*np.log(1 + df.irpd_g_19_23/100)
for c in ["g_wk_priv_21_23", "g_wk_ret_21_23", "g_wk_food_21_23", "g_wk_priv_19_23", "g_bill_priv_21_23",
          "g_wk_priv_17_19", "g_pcpi_19_23", "d_nfpi_19_23", "d_nfpi_21_23", "rg_wk_priv_21_23", "rg_pcpi_19_23"]:
    s = df[c]
    L(f"{c:20s} n={s.notna().sum():5d} mean={s.mean():7.2f} sd={s.std():6.2f} p1={s.quantile(.01):7.2f} p99={s.quantile(.99):7.2f}")
L("irpd_g_21_23 summary (check units %):", df.irpd_g_21_23.describe().round(2).to_dict())
df.to_csv(B/"clean"/"study3_dataset.csv", index=False)
L("final:", df.shape)
