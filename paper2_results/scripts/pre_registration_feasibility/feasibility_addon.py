"""Paper 2 add-on feasibility pass (scoping only, NO estimation).
Recession resilience inputs, extractive vs. wealth-building business mix, drugs/crime, informal-economy proxies.
Only counts coverage (non-missing / est>0 counties, national totals). Run from paper2/:  python3 feasibility_addon.py
-> output/feasibility_addon_counts.csv, output/addon_cbp_naics_counts.csv, output/addon_frame.csv
"""
import io, json, os, zipfile, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
R = "raw"; OUT = "output"; os.makedirs(OUT, exist_ok=True)
RECODE = {"46102": "46113", "02158": "02270", "02063": "02261", "02066": "02261", "51515": "51019"}  # same as feasibility.py
def fx(s): s = str(s).strip().strip('"').zfill(5); return RECODE.get(s, s)
def agg(df, col="fips"):
    df = df.copy(); df[col] = df[col].map(fx); return df.groupby(col, as_index=False).sum(numeric_only=True, min_count=1)
def is_county(f): return (~f.str.endswith("000")) & (f.str[:2].astype(int) <= 56) & (~f.str.endswith("999"))

base = pd.read_csv(f"{OUT}/feasibility_frame.csv", dtype={"fips": str}); U = base[["fips"]]
rows = []  # (block, item, n_counties, note)
def add(block, item, n, note=""): rows.append((block, item, int(n), note))

# ===== 1. Great Recession: employment 2007 / 2010 / 2014 =====
q = {}
for y in (2007, 2010, 2014):
    z = zipfile.ZipFile(f"{R}/qcew_{y}.zip"); fn = z.namelist()[0]
    d = pd.read_csv(z.open(fn), dtype=str, usecols=["area_fips", "own_code", "industry_code", "agglvl_code", "disclosure_code", "annual_avg_emplvl"])
    d = d[d.area_fips.str.match(r"^\d{5}$")]; d = d[is_county(d.area_fips)]
    for lab, oc, al in (("tot", "0", "70"), ("priv", "5", "71")):
        x = d[(d.own_code == oc) & (d.agglvl_code == al) & (d.industry_code == "10")].copy()
        add("recession", f"QCEW {lab} covered emp {y}: county rows", len(x))
        add("recession", f"QCEW {lab} covered emp {y}: suppressed (disclosure N)", (x.disclosure_code == "N").sum())
        x["v"] = pd.to_numeric(x.annual_avg_emplvl, errors="coerce"); x.loc[x.disclosure_code == "N", "v"] = np.nan
        q[f"qcew_{lab}_{y}"] = agg(x.rename(columns={"area_fips": "fips"})[["fips", "v"]]).set_index("fips").v
Q = pd.DataFrame(q).reset_index()
e = pd.read_csv(f"{R}/caemp/CAEMP25N__ALL_AREAS_2001_2022.csv", encoding="latin1", dtype=str)
e["fips"] = e.GeoFIPS.str.strip().str.strip('"').str.strip(); e = e[e.fips.str.match(r"^\d{5}$")]; e = e[~e.fips.str.endswith("000")]
e = e[e.LineCode.astype(str).str.strip() == "10"]
B = pd.DataFrame({"fips": e.fips})
for y in ("2007", "2010", "2014"): B[f"bea_totemp_{y}"] = pd.to_numeric(e[y], errors="coerce").values  # "(D)" -> NaN
B = agg(B)
# LAUS via USDA-ERS county unemployment file (ERS redistributes BLS LAUS; bls.gov returned 403 to scripts)
ers = pd.read_csv("../analysis_county/raw/ers_unemp.csv", dtype={"FIPS_Code": str})
ers["fips"] = ers.FIPS_Code.str.zfill(5); ers = ers[ers.fips.str.match(r"^\d{5}$") & ~ers.fips.str.endswith("000")]
L = ers[ers.Attribute.isin([f"Employed_{y}" for y in (2007, 2010, 2014)])].pivot_table(index="fips", columns="Attribute", values="Value", aggfunc="first")
L.columns = [c.replace("Employed_", "laus_employed_") for c in L.columns]; L = agg(L.reset_index())

# ===== home prices =====
h = pd.read_excel(f"{R}/fhfa_hpi_at_county.xlsx", header=5, dtype=str); h.columns = [c.strip() for c in h.columns]
fcol = [c for c in h.columns if "FIPS" in c.upper()][0]; h["fips"] = h[fcol].str.zfill(5); h["Year"] = h["Year"].astype(int)
h["HPI"] = pd.to_numeric(h["HPI"], errors="coerce")
H = h[h.Year.isin([2006, 2009])].pivot_table(index="fips", columns="Year", values="HPI").rename(columns={2006: "fhfa_hpi_2006", 2009: "fhfa_hpi_2009"}).reset_index()
H = H.groupby(H.fips.map(fx), as_index=False).mean(numeric_only=True)  # index, not count: average (no recoded county has HPI)
add("home prices", "FHFA county HPI: first year in file", h.Year.min()); add("home prices", "FHFA county HPI: last year in file", h.Year.max())
z = pd.read_csv(f"{R}/zillow_county_zhvi.csv", dtype={"StateCodeFIPS": str, "MunicipalCodeFIPS": str})
z["fips"] = z.StateCodeFIPS.str.zfill(2) + z.MunicipalCodeFIPS.str.zfill(3)
mcols = [c for c in z.columns if c[:4] in ("2006", "2009")]
Z = pd.DataFrame({"fips": z.fips, "zhvi_2006": z[[c for c in mcols if c.startswith("2006")]].mean(1, skipna=False),
                  "zhvi_2009": z[[c for c in mcols if c.startswith("2009")]].mean(1, skipna=False)})
Z = Z.groupby(Z.fips.map(fx), as_index=False).mean(numeric_only=True)
add("home prices", "Zillow ZHVI county rows in file", len(z))
c = pd.read_csv(f"{R}/cfpb_county_90plus.csv", dtype=str); c = c[c.RegionType == "County"]
add("mortgage distress", "CFPB MPT 90+ day delinquency: counties", c.shape[0], f"first month column = {[x for x in c.columns if x[:2] in ('19','20')][0]}")
fcfpb = [x for x in c.columns if x.upper() in ("FIPSCODE", "FIPS", "FIPS_CODE")]
C = pd.DataFrame({"fips": c[fcfpb[0]].str.strip("'").str.zfill(5) if fcfpb else np.nan, "cfpb_any": 1.0})  # FIPS stored as '01003'

# ===== 2. CBP business mix by NAICS =====
# NOTE: the CBP 2022 county file is coded in NAICS 2017 (zero rows for 445320/459991/522299/459510) -> no 2022 code break inside CBP 2007-2022.
codes = ["445310", "445320", "722410", "713210", "713290", "522390", "522291", "522298", "522299", "532210",
         "532310", "532281", "532289", "532299", "453991", "459991", "453310", "459510", "522110", "522130"]
cb = []; cbw = {}
for y, fn in (("2007", "Cbp07co.txt"), ("2012", "cbp12co.txt"), ("2017", "cbp17co.txt"), ("2022", "cbp22co.txt")):
    d = pd.read_csv(zipfile.ZipFile(f"{R}/cbp{y[2:]}co.zip").open(fn), dtype=str, usecols=lambda k: k.lower() in ("fipstate", "fipscty", "naics", "est"))
    d.columns = [k.lower() for k in d.columns]; d = d[d.naics.isin(codes)]
    d["fips"] = d.fipstate + d.fipscty; d = d[(d.fipscty != "999") & (d.fipstate.astype(int) <= 56)]; d["est"] = pd.to_numeric(d.est)
    for k in codes:
        x = d[d.naics == k]
        cb.append((y, k, int((x.est > 0).sum()), int((x.est >= 3).sum()), int(x.est.sum()) if len(x) else 0))  # >=3: CBP 2017+ drops cells with <3 estabs
        if k in ("445310", "445320", "722410", "713210", "713290", "522390", "522298", "522299", "453991", "459991", "522110", "522130"):
            cbw[f"cbp_{k}_{y}"] = agg(x[["fips", "est"]]).set_index("fips").est
CB = pd.DataFrame(cb, columns=["year", "naics", "n_counties_est_gt0", "n_counties_est_ge3", "county_sum_est"]); CB.to_csv(f"{OUT}/addon_cbp_naics_counts.csv", index=False)
CBW = pd.DataFrame(cbw).reset_index().rename(columns={"index": "fips"})

# FDIC SOD branches by county (API pulled by raw/fdic/dl.py)
F = None
for y in (2007, 2022):
    s = pd.DataFrame(json.load(open(f"{R}/fdic/sod_{y}.json"))); s["fips"] = s.STCNTYBR.astype(str).str.zfill(5)
    add("wealth-building", f"FDIC SOD {y}: branches nationwide (all records)", len(s))
    s = s[s.fips.str.match(r"^\d{5}$") & (s.fips.str[:2].astype(int) <= 56)]
    g = agg(s.assign(n=1)[["fips", "n"]]).rename(columns={"n": f"sod_branches_{y}"})
    F = g if F is None else F.merge(g, on="fips", how="outer")

# ===== 3. Vera Incarceration Trends =====
v = pd.read_csv(f"{R}/vera_county.csv", usecols=["year", "county_fips", "total_jail_pop", "total_prison_pop"], dtype={"county_fips": str})
v["fips"] = v.county_fips.str.zfill(5)
add("drugs/crime", "Vera county file: year range", v.year.min(), f"to {v.year.max()}")
for y in (2007, 2010, 2014, 2019, 2022):
    vy = v[v.year == y]
    add("drugs/crime", f"Vera {y}: counties with total_jail_pop", vy.total_jail_pop.notna().sum())
    add("drugs/crime", f"Vera {y}: counties with total_prison_pop", vy.total_prison_pop.notna().sum())
V = v[v.year.isin([2007, 2022])].pivot_table(index="fips", columns="year", values="total_jail_pop").rename(columns={2007: "vera_jail_2007", 2022: "vera_jail_2022"}).reset_index()
V = agg(V)

# ===== 4. Informal-economy proxies (reported self-employment / low-wage work, NOT informal economy) =====
I = {}
for y, fn in (("2011", "irs_11incyallagi.csv"), ("2022", "irs_22incyallagi.csv")):
    d = pd.read_csv(f"{R}/{fn}", encoding="latin1", dtype=str); d.columns = [k.upper() for k in d.columns]
    d["fips"] = d.STATEFIPS.str.zfill(2) + d.COUNTYFIPS.str.zfill(3); d = d[(d.COUNTYFIPS.astype(int) != 0) & (d.STATEFIPS.astype(int) <= 56)]
    for k in ("N1", "N59660", "N00900", "N09400"):
        if k in d.columns: d[k] = pd.to_numeric(d[k], errors="coerce")
    d = d[d.AGI_STUB == "0"] if "0" in set(d.AGI_STUB) else d  # 2022 has no all-AGI row -> sum stubs
    keep = [k for k in ("N1", "N59660", "N00900", "N09400") if k in d.columns]
    g = agg(d[["fips"] + keep]); add("informal", f"IRS SOI county {y}: items present", len(keep), ",".join(keep))
    for k in keep: I[f"irs_{k}_{y}"] = g.set_index("fips")[k]
IR = pd.DataFrame(I).reset_index().rename(columns={"index": "fips"})
def nes(y):
    n = pd.read_csv(zipfile.ZipFile(f"{R}/nonemp{y}co.zip").open(f"nonemp{y}co.txt"), dtype=str); n = n[n.NAICS == "00"]
    n["fips"] = n.ST + n.CTY; n[f"nes_rcptot_{y}"] = pd.to_numeric(n.RCPTOT, errors="coerce"); return agg(n[["fips", f"nes_rcptot_{y}"]])
NR = nes("07").merge(nes("22"), on="fips", how="outer")

# ===== merge onto the 3,138-county 2007 universe and count =====
A = base[["fips", "susb_lt500_estab_share_08", "d_homeown"]].copy()  # primary E1 + outcome from feasibility.py
for t in (Q, B, L, H, Z, CBW, F, V, IR, NR): A = A.merge(t, on="fips", how="left")
if fcfpb: A = A.merge(C.groupby(C.fips.map(fx), as_index=False).max(), on="fips", how="left")
A.to_csv(f"{OUT}/addon_frame.csv", index=False)
cnt = lambda cols: int(A[cols].notna().all(1).sum())
add("merged", "universe (CBP 2007 counties)", len(A))
for lab, cols in [("QCEW total emp 2007+2010+2014 (unsuppressed)", ["qcew_tot_2007", "qcew_tot_2010", "qcew_tot_2014"]),
                  ("QCEW private emp 2007+2010+2014 (unsuppressed)", ["qcew_priv_2007", "qcew_priv_2010", "qcew_priv_2014"]),
                  ("BEA total emp 2007+2010+2014", ["bea_totemp_2007", "bea_totemp_2010", "bea_totemp_2014"]),
                  ("LAUS (via ERS) employed 2007+2010+2014", ["laus_employed_2007", "laus_employed_2010", "laus_employed_2014"]),
                  ("FHFA HPI 2006+2009", ["fhfa_hpi_2006", "fhfa_hpi_2009"]), ("Zillow ZHVI 2006+2009 (all 12 months)", ["zhvi_2006", "zhvi_2009"]),
                  ("CFPB MPT county present", ["cfpb_any"]) if fcfpb else ("CFPB MPT county present (no FIPS col)", ["fips"]),
                  ("FDIC SOD branches 2007 (>=1)", ["sod_branches_2007"]), ("FDIC SOD branches 2022 (>=1)", ["sod_branches_2022"]),
                  ("FDIC SOD branches both years", ["sod_branches_2007", "sod_branches_2022"]),
                  ("Vera jail pop 2007+2022", ["vera_jail_2007", "vera_jail_2022"]),
                  ("IRS EITC returns 2011+2022", ["irs_N59660_2011", "irs_N59660_2022"]),
                  ("Nonemployer receipts 2007+2022", ["nes_rcptot_07", "nes_rcptot_22"]),
                  ("PRIMARY (E1 + d_homeown) + QCEW tot 07/10/14 + FHFA 06/09", ["susb_lt500_estab_share_08", "d_homeown", "qcew_tot_2007", "qcew_tot_2010", "qcew_tot_2014", "fhfa_hpi_2006", "fhfa_hpi_2009"]),
                  ("PRIMARY + BEA emp 07/10/14 + FHFA 06/09", ["susb_lt500_estab_share_08", "d_homeown", "bea_totemp_2007", "bea_totemp_2010", "bea_totemp_2014", "fhfa_hpi_2006", "fhfa_hpi_2009"])]:
    if all(k in A.columns for k in cols): add("merged", lab, cnt(cols))
for k in [c for c in A.columns if c.startswith("cbp_")]: add("merged", f"{k}: counties with est>0", (A[k] > 0).sum())
pd.DataFrame(rows, columns=["block", "item", "n", "note"]).to_csv(f"{OUT}/feasibility_addon_counts.csv", index=False)
print(pd.DataFrame(rows, columns=["block", "item", "n", "note"]).to_string()); print(CB.pivot(index="naics", columns="year", values=["n_counties_est_gt0", "n_counties_est_ge3", "county_sum_est"]).to_string())
