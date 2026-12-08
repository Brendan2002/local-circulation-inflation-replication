"""Build county analysis dataset. All inputs in ../raw (see raw/SOURCES.md)."""
import json, glob, zipfile, io
import numpy as np, pandas as pd, geopandas as gpd
from pathlib import Path

R = Path(__file__).resolve().parents[1] / "raw"
OUT = Path(__file__).resolve().parents[1] / "clean"
OUT.mkdir(exist_ok=True)
log = []
def note(s):
    print(s); log.append(s)

def f5(x):
    return pd.Series(x).astype(str).str.replace(r"\.0$", "", regex=True).str.zfill(5).values

# ---------------- Outcomes ----------------
def dia(fname, tag):
    d = pd.read_excel(R / "urban" / fname)
    d["fips"] = f5(d["County FIPS"])
    m = {"Credit card debt delinquency rate, All": f"cc_{tag}",
         "Auto/retail loan delinquency rate, All": f"auto_{tag}",
         "Share with any debt in collections, All": f"coll_{tag}",
         "Share with medical debt in collections, All": f"med_{tag}"}
    d = d[["fips"] + list(m)].rename(columns=m)
    for c in m.values():
        d[c] = pd.to_numeric(d[c], errors="coerce") * 100  # fractions -> percent
    return d

o22 = dia("dia_lbls_all_overall_county_2022_02_14Sep2023.xlsx", "2202")
o23 = dia("dia_lbls_all_overall_county_2023_1Jul2024.xlsx", "2308")
extra = pd.read_excel(R / "urban" / "dia_lbls_all_overall_county_2022_02_14Sep2023.xlsx")
extra = pd.DataFrame({"fips": f5(extra["County FIPS"]), "county_name": extra["County Name"],
                      "state_name": extra["State Name"],
                      "poc_share": pd.to_numeric(extra["Share of people of color"], errors="coerce") * 100})

cov = {}
for sh in ["County 2020_02", "County 2021_08"]:
    d = pd.read_excel(R / "urban" / "covidcredithealth_county.xlsx", sheet_name=sh)
    t = sh[-7:].replace("_", "")[2:]  # 2002 / 2108
    d = pd.DataFrame({"fips": f5(d["county"]),
                      f"cc30_{t}": pd.to_numeric(d["Credit Card Delinquency Rate (30+), All"], errors="coerce"),
                      f"autoC_{t}": pd.to_numeric(d["Auto/Retail Loan Delinquency Rate (60+), All"], errors="coerce"),
                      f"score_{t}": pd.to_numeric(d["Median Credit Score, All"], errors="coerce")})
    cov[t] = d

v2 = pd.read_csv(R / "urban" / "county-delinquencies-v2.csv")
v2 = pd.DataFrame({"fips": f5(v2["FIPS"]),
                   "cc_2024": pd.to_numeric(v2["Credit Card Delinquency Rate, 2024"], errors="coerce"),
                   "cc_pct_chg_22_24": pd.to_numeric(v2["Percent Change in Credit Card Delinquency Rate, 2022 to 2024"], errors="coerce")})
v2["cc_2022_v2"] = v2["cc_2024"] / (1 + v2["cc_pct_chg_22_24"] / 100)
v2.loc[(v2["cc_pct_chg_22_24"] <= -100) | ~np.isfinite(v2["cc_2022_v2"]), "cc_2022_v2"] = np.nan  # impossible % changes

# SNAP (FNS-388A project areas). Code = 5-digit state+county + 2-digit sub-area.
def snap(fname, tag):
    d = pd.read_excel(R / "snap" / fname, header=3)
    d = d.rename(columns={d.columns[0]: "area", "Calc: SNAP Total PA and Non-PA People": "persons"})
    d = d[d["area"].astype(str).str.match(r"^\d{7} ")].copy()
    d["code"] = d["area"].str[:7]
    d["fips"] = d["code"].str[:5]
    d["persons"] = pd.to_numeric(d["persons"], errors="coerce")
    d = d[d["persons"] > 0]
    g = d.groupby("fips").agg(persons=("persons", "sum"), n_areas=("code", "nunique"))
    return g.rename(columns={"persons": f"snap_{tag}", "n_areas": f"snap_nareas_{tag}"}).reset_index()
s19 = snap("JUL 2019.xls", "1907"); s23 = snap("JUL 2023.xlsx", "2307")

# ---------------- Population / controls ----------------
pe = pd.read_csv(R / "coest2019.csv", encoding="latin-1", dtype={"STATE": str, "COUNTY": str})
pe = pe[pe.SUMLEV == 50]
pop = pd.DataFrame({"fips": pe.STATE + pe.COUNTY, "pop2019": pe.POPESTIMATE2019,
                    "pop2023_dummy": np.nan})[["fips", "pop2019"]]

ages = []
for f in glob.glob(str(R / "agesex" / "*.csv")):
    a = pd.read_csv(f, encoding="latin-1", dtype={"STATE": str, "COUNTY": str})
    a = a[a.YEAR == 12]  # 7/1/2019 estimate
    ages.append(pd.DataFrame({"fips": a.STATE + a.COUNTY, "pct65": 100 * a.AGE65PLUS_TOT / a.POPESTIMATE}))
ages = pd.concat(ages)

sa = pd.read_excel(R / "saipe19.xls", header=3, dtype={"State FIPS Code": str, "County FIPS Code": str})
sa = sa[sa["County FIPS Code"] != "000"]
saipe = pd.DataFrame({"fips": sa["State FIPS Code"] + sa["County FIPS Code"],
                      "pov2019": pd.to_numeric(sa["Poverty Percent, All Ages"], errors="coerce"),
                      "mhi2019": pd.to_numeric(sa["Median Household Income"], errors="coerce")})

un = pd.read_csv(R / "ers_unemp.csv", encoding="latin-1")
un = un[un.Attribute == "Unemployment_rate_2019"]
unemp = pd.DataFrame({"fips": f5(un.FIPS_Code), "unemp2019": pd.to_numeric(un.Value, errors="coerce")})

ru = pd.read_excel(R / "rucc2013.xls")
rucc = pd.DataFrame({"fips": f5(ru.FIPS), "rucc": ru.RUCC_2013})

def acs(table):
    d = pd.read_csv(R / "acs" / f"acsdt5y2019-{table}.dat", sep="|", dtype=str)
    d = d[d.GEO_ID.str.startswith("0500000US")].copy()
    d["fips"] = d.GEO_ID.str[-5:]
    return d
b15 = acs("b15003")
e = lambda d, i, t: pd.to_numeric(d[f"{t}_E{i:03d}"], errors="coerce")
tot = e(b15, 1, "B15003")
lths = sum(e(b15, i, "B15003") for i in range(2, 17))
ba = sum(e(b15, i, "B15003") for i in range(22, 26))
educ = pd.DataFrame({"fips": b15.fips, "pct_ba": 100 * ba / tot, "pct_lths": 100 * lths / tot})
b25 = acs("b25106")
burd = sum(e(b25, i, "B25106") for i in [6, 10, 14, 18, 22, 28, 32, 36, 40, 44])
housing = pd.DataFrame({"fips": b25.fips, "pct_burden30": 100 * burd / e(b25, 1, "B25106")})

shp = gpd.read_file(f"zip://{R}/cb_2019_us_county_500k.zip")
land = pd.DataFrame({"fips": shp.GEOID, "aland_km2": shp.ALAND / 1e6})

# ---------------- Proxies ----------------
# SUSB 2019
su = pd.read_excel(R / "susb_county_3digitnaics_2019.xlsx", header=2, dtype=str)
su["fips"] = su.State + su.County
for c in ["Firms", "Establishments", "Employment"]:
    su[c] = pd.to_numeric(su[c], errors="coerce")
def susb_share(naics, size_lbl, col):
    x = su[su.NAICS == naics]
    tot = x[x["Enterprise Size"].str.startswith("1:")].set_index("fips")[col]
    part = x[x["Enterprise Size"].str.startswith(size_lbl)].set_index("fips")[col]
    part = part.reindex(tot.index).fillna(0)  # absent size row = zero in that class
    return part, tot
big_ret, tot_ret = susb_share("44-45", "5:", "Establishments")
small_emp, tot_emp = susb_share("--", "2:", "Employment")
susb = pd.DataFrame({"retail_estabs": tot_ret, "retail_local_share": 100 * (1 - big_ret / tot_ret)}).join(
    pd.DataFrame({"small_emp_share": 100 * small_emp / tot_emp}), how="outer").reset_index()

# FDIC SOD 2019
rows = []
for f in glob.glob(str(R / "fdic" / "*.json")):
    rows += [r["data"] for r in json.load(open(f))["data"]]
sod = pd.DataFrame(rows).drop_duplicates("ID")
sod["fips"] = f5(sod.STCNTYBR)
sod["dep"] = pd.to_numeric(sod.DEPSUMBR, errors="coerce").fillna(0)
sod["community"] = pd.to_numeric(sod.ASSET, errors="coerce") < 10_000_000  # $ thousands -> < $10B
g = sod.groupby("fips")
fdic = pd.DataFrame({"dep_total": g.dep.sum(),
                     "comm_bank_dep_share": 100 * sod[sod.community].groupby("fips").dep.sum().reindex(g.dep.sum().index).fillna(0) / g.dep.sum(),
                     "n_branches": g.size()}).reset_index()
fdic.loc[fdic.dep_total <= 0, "comm_bank_dep_share"] = np.nan
note(f"FDIC SOD 2019 rows: {len(sod)}; counties with branches: {len(fdic)}")

# Nonemployer 2019
ne = pd.read_csv(zipfile.ZipFile(R / "nonemp19co.zip").open("nonemp19co.txt"), dtype={"ST": str, "CTY": str, "NAICS": str})
ne = ne[ne.NAICS == "00"]
nonemp = pd.DataFrame({"fips": ne.ST + ne.CTY, "nonemp_estab": pd.to_numeric(ne.ESTAB, errors="coerce")})

# Dollar stores (AllThePlaces Nov 2026) -> spatial join to counties
pts = []
for s in ["dollar_general", "dollar_tree_us", "family_dollar_us"]:
    gj = json.load(open(R / "osm" / f"atp_{s}.geojson"))
    for ft in gj["features"]:
        if ft.get("geometry") and ft["geometry"]["type"] == "Point":
            x, y = ft["geometry"]["coordinates"][:2]
            pts.append((s, x, y))
pts = pd.DataFrame(pts, columns=["chain", "lon", "lat"]).drop_duplicates()
gp = gpd.GeoDataFrame(pts, geometry=gpd.points_from_xy(pts.lon, pts.lat), crs="EPSG:4326").to_crs(shp.crs)
j = gpd.sjoin(gp, shp[["GEOID", "geometry"]], predicate="within", how="left")
note(f"Dollar-store points: {len(pts)} ({pts.chain.value_counts().to_dict()}); unmatched to a county: {j.GEOID.isna().sum()}")
dollar = j.groupby("GEOID").size().rename("n_dollar").reset_index().rename(columns={"GEOID": "fips"})

# Holmes Walmart supercenters (as of Jan 2006)
wm = pd.read_csv(R / "holmes_store_openings.csv", dtype={"st": str, "county": str})
wm["fips"] = wm.st.str.zfill(2) + wm.county.str.zfill(3)
wm["date_super"] = pd.to_datetime(wm.date_super.str.strip(), errors="coerce")
wm["opendate"] = pd.to_datetime(wm.OPENDATE.str.strip(), errors="coerce")
sc = wm[wm.date_super.notna()].groupby("fips").size().rename("n_supercenter2006")
anywm = wm.groupby("fips").agg(n_walmart2006=("storenum", "size"), first_walmart=("opendate", "min"))
walmart = pd.concat([sc, anywm], axis=1).reset_index().rename(columns={"index": "fips"})
note(f"Holmes stores: {len(wm)}; supercenters: {wm.date_super.notna().sum()}")

# Metro deflator growth (BEA MAIRPD) via 2020 CBSA delineation
mi = pd.read_csv(R / "bea" / "MAIRPD_MSA_2008_2024.csv", dtype=str, encoding="latin-1")
mi["cbsa"] = mi.GeoFIPS.str.replace('"', "").str.strip()
mi = mi[mi.LineCode.astype(str).str.strip() == "1"]
mi["irpd_g_21_23"] = 100 * (pd.to_numeric(mi["2023"], errors="coerce") / pd.to_numeric(mi["2021"], errors="coerce") - 1)
mi["irpd_g_19_23"] = 100 * (pd.to_numeric(mi["2023"], errors="coerce") / pd.to_numeric(mi["2019"], errors="coerce") - 1)
cb = pd.read_excel(R / "cbsa_list1_2020.xls", header=2, dtype=str).dropna(subset=["FIPS County Code"])
cb["fips"] = cb["FIPS State Code"].str.zfill(2) + cb["FIPS County Code"].str.zfill(3)
cb = cb[cb["Metropolitan/Micropolitan Statistical Area"].str.startswith("Metro")]
metro = cb[["fips", "CBSA Code", "CBSA Title"]].rename(columns={"CBSA Code": "cbsa", "CBSA Title": "cbsa_title"})
metro = metro.merge(mi[["cbsa", "irpd_g_21_23", "irpd_g_19_23"]], on="cbsa", how="left")

# ---------------- Merge ----------------
df = pop
for d in [extra, o22, o23, cov["2002"], cov["2108"], v2, s19, s23, ages, saipe, unemp, rucc, educ, housing,
          land, susb, fdic, nonemp, dollar, walmart, metro]:
    df = df.merge(d, on="fips", how="left")
df["state_fips"] = df.fips.str[:2]
df = df[df.state_fips.astype(int) <= 56]
df["n_dollar"] = df.n_dollar.fillna(0)
for c in ["n_supercenter2006", "n_walmart2006"]:
    df[c] = df[c].fillna(0)
df.loc[df.state_fips.isin(["02", "15"]), ["n_supercenter2006", "n_walmart2006"]] = np.nan  # not covered by Holmes
df["dollar_per10k"] = 1e4 * df.n_dollar / df.pop2019
df["supercenter_per100k"] = 1e5 * df.n_supercenter2006 / df.pop2019
df["nonemp_per1k"] = 1e3 * df.nonemp_estab / df.pop2019
df["log_mhi"] = np.log(df.mhi2019)
df["log_density"] = np.log(df.pop2019 / df.aland_km2)
df["metro"] = df.rucc <= 3

# outcome changes (percentage points)
df["d_cc"] = df.cc_2308 - df.cc_2202
df["d_auto"] = df.auto_2308 - df.auto_2202
df["d_coll"] = df.coll_2308 - df.coll_2202
df["d_cc_22_24"] = df.cc_2024 - df.cc_2022_v2
df["d_auto_20_23"] = df.auto_2308 - df.autoC_2002
df["d_cc30_placebo"] = df.cc30_2108 - df.cc30_2002
df["snap_rate_1907"] = 100 * df.snap_1907 / df.pop2019
df["snap_rate_2307"] = 100 * df.snap_2307 / df.pop2019
df["d_snap"] = df.snap_rate_2307 - df.snap_rate_1907
bad_snap = (df.snap_rate_1907 > 60) | (df.snap_rate_2307 > 60) | df.snap_1907.isna() | df.snap_2307.isna()
df.loc[bad_snap, "d_snap"] = np.nan
note(f"SNAP: counties with usable 1:1 county codes in both years: {df.d_snap.notna().sum()}")

# consistency check: DIA Feb-2022 CC level vs v2 backed-out 2022 level
note(f"v2 file: rows with % change <= -100 (impossible, set missing): {(v2.cc_pct_chg_22_24 <= -100).sum()}")
ok = df[["cc_2202", "cc_2022_v2"]].dropna()
note(f"Corr(DIA Feb2022 CC rate, v2-implied 2022 CC rate) = {ok.corr().iloc[0,1]:.3f}, n={len(ok)}; "
     f"means {ok.mean().round(2).to_dict()}")
ok = df[["autoC_2002", "auto_2202"]].dropna()
note(f"Corr(auto 60+ Feb2020 [COVID file], Feb2022 [DIA]) = {ok.corr().iloc[0,1]:.3f}; means {ok.mean().round(2).to_dict()}")

df.to_csv(OUT / "county_analysis_dataset.csv", index=False)
(OUT / "build_log.txt").write_text("\n".join(log))
note(f"Saved {df.shape}")
print(df.describe().T.to_string())
