"""Paper 2 data-scoping feasibility pass (no estimation).
Builds county-level 2007 (baseline) and 2022 (end) values for candidate exposures, outcomes and
confounders, harmonizes to 2007-vintage county FIPS, and counts complete cases.
Run from paper2/:  python3 feasibility.py   -> output/feasibility_counts.csv, output/coverage_by_var.csv
"""
import glob, io, os, re, warnings, zipfile
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
R = "raw"; OUT = "output"; os.makedirs(OUT, exist_ok=True)
S3 = "../analysis_study3/raw"; S2 = "../analysis_county/raw"

# FIPS changes 2007 -> 2022, mapped back to the 2007 vintage
RECODE = {"46102": "46113", "02158": "02270", "02063": "02261", "02066": "02261", "51515": "51019"}
def fx(s): s = str(s).strip().strip('"').zfill(5); return RECODE.get(s, s)
def agg(df, col="fips"):  # sum counts after recode (Valdez-Cordova split, Bedford city merge)
    df = df.copy(); df[col] = df[col].map(fx); return df.groupby(col, as_index=False).sum(numeric_only=True, min_count=1)  # all-missing stays missing

# ---------- universe: 2007 CBP counties (50 states + DC) ----------
cbp07 = pd.read_csv(zipfile.ZipFile(f"{R}/cbp07co.zip").open("Cbp07co.txt"), dtype=str)
cbp07 = cbp07[cbp07.naics == "------"]
cbp07["fips"] = cbp07.fipstate + cbp07.fipscty
cbp07 = cbp07[~cbp07.fipscty.isin(["999"]) & (cbp07.fipstate.astype(int) <= 56)]
small = ["n1_4", "n5_9", "n10_19"]
for c in small + ["est"]: cbp07[c] = pd.to_numeric(cbp07[c])
c07 = agg(cbp07[["fips", "est"] + small])
c07["cbp_small20_share_07"] = 100 * c07[small].sum(1) / c07.est
U = pd.DataFrame({"fips": sorted(set(c07.fips))})

cbp22 = pd.read_csv(zipfile.ZipFile(f"{R}/cbp22co.zip").open("cbp22co.txt"), dtype=str)
cbp22 = cbp22[(cbp22.naics == "------") & (cbp22.fipscty != "999")]
cbp22["fips"] = cbp22.fipstate + cbp22.fipscty
s22 = ["n<5", "n5_9", "n10_19"]
for c in s22 + ["est"]: cbp22[c] = pd.to_numeric(cbp22[c], errors="coerce")  # "N" = not available
c22 = agg(cbp22[["fips", "est"] + s22].dropna()); c22["cbp_small20_share_22"] = 100 * c22[s22].sum(1) / c22.est

# ---------- SUSB 2008 county totals by enterprise size (<500 vs 500+) ----------
s = pd.read_excel(f"{R}/susb_county_totals_2008.xls", header=None, skiprows=6)
s = s[[0, 2, 4, 6]].dropna(); s.columns = ["st", "cty", "size", "estab"]
s["fips"] = s.st.astype(str).str.zfill(2) + s.cty.astype(float).astype(int).astype(str).str.zfill(3)
s = s[~s.fips.str.endswith("000")]
s["size"] = s["size"].astype(str).str.extract(r"(Total|< 500|500 \+)")[0]
sp = s.pivot_table(index="fips", columns="size", values="estab", aggfunc="sum").reset_index()
sp = agg(sp); sp["susb_lt500_estab_share_08"] = 100 * sp["< 500"] / sp["Total"]

# ---------- Nonemployer statistics ----------
def nes(y):
    n = pd.read_csv(zipfile.ZipFile(f"{R}/nonemp{y}co.zip").open(f"nonemp{y}co.txt"), dtype=str)
    n = n[n.NAICS == "00"]; n["fips"] = n.ST + n.CTY; n["ESTAB"] = pd.to_numeric(n.ESTAB)
    return agg(n[["fips", "ESTAB"]]).rename(columns={"ESTAB": f"nes_estab_{y}"})
n07, n22 = nes("07"), nes("22")

# ---------- BEA: population, PCPI, nonfarm proprietors' income (CAINC4); proprietors employment (CAEMP25N) ----------
b = pd.concat([pd.read_csv(f, encoding="latin1", dtype=str) for f in glob.glob(f"{S3}/bea/cainc4/CAINC4_*_1969_2025.csv") if "ALL_AREAS" not in f])
b["fips"] = b.GeoFIPS.str.strip().str.strip('"').str.strip()
b = b[~b.fips.str.endswith("000")]
def bea(line, y): 
    x = b[b.LineCode.astype(str).str.strip() == line][["fips", y]].copy(); x[y] = pd.to_numeric(x[y], errors="coerce"); return x.set_index("fips")[y]
bea_df = pd.DataFrame({"pop07": bea("20", "2007"), "pop22": bea("20", "2022"), "pcpi07": bea("30", "2007"),
                       "nfpi07": bea("72", "2007"), "nfpi22": bea("72", "2022"),
                       "dir07": bea("46", "2007"), "dir22": bea("46", "2022")}).reset_index()
e = pd.read_csv(f"{R}/caemp/CAEMP25N__ALL_AREAS_2001_2022.csv", encoding="latin1", dtype=str)
e["fips"] = e.GeoFIPS.str.strip().str.strip('"').str.strip(); e = e[~e.fips.str.endswith("000")]
def emp(line, y):
    x = e[e.LineCode.astype(str).str.strip() == line][["fips", y]].copy(); x[y] = pd.to_numeric(x[y], errors="coerce"); return x.set_index("fips")[y]
emp_df = pd.DataFrame({"nfpe07": emp("60", "2007"), "nfpe22": emp("60", "2022"), "totemp07": emp("10", "2007"), "totemp22": emp("10", "2022")}).reset_index()

# ---------- ACS 5-year: homeownership (B25003) and median value (B25077) ----------
def acs09():
    rows = []
    for g in glob.glob(f"{R}/acs09/g_*.txt"):
        ab = re.search(r"g_(\w\w)\.txt", g).group(1)
        geo = {}
        for line in open(g, encoding="latin1"):
            if line[8:11] == "050" and line[11:13] == "00":
                geo[line[13:20]] = line[25:27] + line[27:30]
        def seq(q):
            z = zipfile.ZipFile(f"{R}/acs09/{ab}_{q}.zip"); nm = [n for n in z.namelist() if n.startswith("e")][0]
            return pd.read_csv(z.open(nm), header=None, dtype=str)
        a, v = seq("0096"), seq("0100")
        a = a[a[5].isin(geo)]; v = v[v[5].isin(geo)]
        d = pd.DataFrame({"fips": a[5].map(geo), "occ09": pd.to_numeric(a[10], errors="coerce"), "own09": pd.to_numeric(a[11], errors="coerce")})
        d = d.merge(pd.DataFrame({"fips": v[5].map(geo), "medval09": pd.to_numeric(v[82], errors="coerce")}), on="fips")
        rows.append(d)
    return pd.concat(rows)
def acs_tb(y):
    a = pd.read_csv(f"{R}/acs{y}_b25003.dat", sep="|", dtype=str); v = pd.read_csv(f"{R}/acs{y}_b25077.dat", sep="|", dtype=str)
    a = a[a.GEO_ID.str.startswith("0500000US")]; v = v[v.GEO_ID.str.startswith("0500000US")]
    d = pd.DataFrame({"fips": a.GEO_ID.str[-5:], f"occ{y}": pd.to_numeric(a.B25003_E001), f"own{y}": pd.to_numeric(a.B25003_E002)})
    return d.merge(pd.DataFrame({"fips": v.GEO_ID.str[-5:], f"medval{y}": pd.to_numeric(v.B25077_E001, errors="coerce")}), on="fips")
A09 = acs09(); A22 = acs_tb("22")
for d, y in [(A09, "09"), (A22, "22")]:
    d[f"homeown{y}"] = 100 * d[f"own{y}"] / d[f"occ{y}"]
    d.loc[d[f"medval{y}"] <= 0, f"medval{y}"] = np.nan  # ACS annotation codes are negative
A09["fips"] = A09.fips.map(fx); A22["fips"] = A22.fips.map(fx)
A09 = A09.drop_duplicates("fips", keep=False); A22 = A22.drop_duplicates("fips", keep=False)  # medians are not summable across recoded pairs

# ---------- BDS (establishment exits), BFS (business applications) ----------
bds = pd.read_csv(f"{R}/bds2022_st_cty.csv", dtype=str); bds["fips"] = bds.st + bds.cty
def bdsy(y, cols): x = bds[bds.year == y][["fips"] + cols].copy(); x[cols] = x[cols].apply(pd.to_numeric, errors="coerce"); return agg(x)
bd07 = bdsy("2007", ["estabs", "estabs_exit"]).rename(columns={"estabs": "bds_estabs07", "estabs_exit": "bds_exit07"})
bd22 = bdsy("2022", ["estabs", "estabs_exit"]).rename(columns={"estabs": "bds_estabs22", "estabs_exit": "bds_exit22"})
bf = pd.read_excel(f"{R}/bfs_county_apps_annual.xlsx", header=2, dtype={"County Code": str})
bf = bf[["County Code", "BA2007", "BA2022"]].rename(columns={"County Code": "fips"})
bf[["BA2007", "BA2022"]] = bf[["BA2007", "BA2022"]].apply(pd.to_numeric, errors="coerce"); bf = agg(bf.dropna(subset=["fips"]))

# ---------- IRS SOI county income: dividends + interest per return ----------
r7 = []
for f in glob.glob(f"{R}/irs07/CI07/07xls/*07ci.xls"):
    x = pd.read_excel(f, header=None, skiprows=8)
    x = x[[1, 2, 4, 8, 9]].dropna(subset=[2]); x.columns = ["st", "cty", "n", "div", "int"]
    x = x[pd.to_numeric(x.cty, errors="coerce") > 0]
    x["fips"] = x.st.astype(str).str.zfill(2) + x.cty.astype(float).astype(int).astype(str).str.zfill(3)
    r7.append(x[["fips", "n", "div", "int"]].apply(lambda c: pd.to_numeric(c, errors="coerce") if c.name != "fips" else c))
r7 = agg(pd.concat(r7)); r7["divint_per_ret07"] = 1000 * (r7["div"] + r7["int"]) / r7.n
r2 = pd.read_csv(f"{R}/irs_22incyallagi.csv", encoding="latin1", dtype={"STATEFIPS": str, "COUNTYFIPS": str})
r2 = r2[(r2.COUNTYFIPS != "000") & (r2.agi_stub == 0) if (r2.agi_stub == 0).any() else (r2.COUNTYFIPS != "000")]
r2["fips"] = r2.STATEFIPS.str.zfill(2) + r2.COUNTYFIPS.str.zfill(3)
r2 = agg(r2[["fips", "N1", "A00300", "A00400", "A00600"]])
r2["divint_per_ret22"] = 1000 * (r2.A00300 + r2.A00400 + r2.A00600) / r2.N1

# ---------- confounders: RUCC 2003, BA share 2000, PCPI 2007 ----------
ru = pd.read_excel(f"{R}/rucc2003.xls", dtype=str); ru = ru.rename(columns={ru.columns[0]: "fips"})
rcol = [c for c in ru.columns if "2003" in str(c) and "ode" in str(c)][0]
ru = ru[["fips", rcol]].rename(columns={rcol: "rucc03"}); ru["fips"] = ru.fips.map(fx); ru = ru.drop_duplicates("fips")
ed = pd.read_csv(f"{S2}/ers_education.csv", encoding="latin1", dtype={"FIPS Code": str})
ed = ed[ed.Attribute == "Percent of adults with a bachelor's degree or higher, 2000"][["FIPS Code", "Value"]]
ed.columns = ["fips", "ba00"]; ed["fips"] = ed.fips.str.zfill(5).map(fx); ed = ed.drop_duplicates("fips")

# ---------- existing Study 2 exposure (SUSB 2019 retail) ----------
s2 = pd.read_csv("../analysis_county/clean/county_analysis_dataset.csv", dtype={"fips": str}) if os.path.exists("../analysis_county/clean/county_analysis_dataset.csv") else None

# ---------- merge ----------
D = U.copy()
for x in [c07[["fips", "cbp_small20_share_07"]], c22[["fips", "cbp_small20_share_22"]], sp[["fips", "susb_lt500_estab_share_08"]],
          n07, n22, bea_df, emp_df, A09[["fips", "homeown09", "medval09"]], A22[["fips", "homeown22", "medval22"]],
          bd07, bd22, bf, r7[["fips", "divint_per_ret07"]], r2[["fips", "divint_per_ret22"]], ru, ed]:
    D = D.merge(x, on="fips", how="left")
if s2 is not None and "retail_local_share" in s2: D = D.merge(s2[["fips", "retail_local_share"]], on="fips", how="left")
D["nes_per1k_07"] = 1000 * D.nes_estab_07 / D.pop07
D["d_homeown"] = D.homeown22 - D.homeown09
D["d_lnmedval"] = 100 * np.log(D.medval22 / D.medval09)
D["d_ln_nfpi"] = 100 * np.log(D.nfpi22.where(D.nfpi22 > 0) / D.nfpi07.where(D.nfpi07 > 0))
D["d_nfpe_share"] = 100 * (D.nfpe22 / D.totemp22 - D.nfpe07 / D.totemp07)
D["d_exit_rate"] = 100 * (D.bds_exit22 / D.bds_estabs22 - D.bds_exit07 / D.bds_estabs07)
D["d_ln_ba"] = 100 * np.log(D.BA2022.where(D.BA2022 > 0) / D.BA2007.where(D.BA2007 > 0))
D["d_ln_divint"] = 100 * np.log(D.divint_per_ret22 / D.divint_per_ret07)
D = D.replace([np.inf, -np.inf], np.nan)
for c in ["divint_per_ret07", "divint_per_ret22"]: D.loc[D[c] <= 0, c] = np.nan  # zero = suppressed/implausible
D["d_ln_divint"] = 100 * np.log(D.divint_per_ret22 / D.divint_per_ret07)
assert D.fips.is_unique, "duplicate fips after merge"
D.to_csv(f"{OUT}/feasibility_frame.csv", index=False)

EXPO = {"E1 SUSB 2008 share of estabs in firms <500": "susb_lt500_estab_share_08",
        "E2 CBP 2007 share of estabs <20 employees": "cbp_small20_share_07",
        "E3 Nonemployers per 1,000 pop, 2007": "nes_per1k_07",
        "E0 Study 2 retail local share (SUSB 2019; post-baseline)": "retail_local_share"}
OUTC = {"Δ homeownership rate, ACS 2005-09 → 2018-22 (pp)": "d_homeown",
        "Δ ln median home value, ACS 2005-09 → 2018-22": "d_lnmedval",
        "Δ ln nonfarm proprietors' income, BEA 2007→2022": "d_ln_nfpi",
        "Δ nonfarm proprietors' emp share, BEA 2007→2022": "d_nfpe_share",
        "Δ establishment exit rate, BDS 2007→2022": "d_exit_rate",
        "Δ ln business applications, BFS 2007→2022": "d_ln_ba",
        "Δ ln dividends+interest per return, IRS SOI 2007→2022": "d_ln_divint"}
CONF = ["rucc03", "ba00", "pcpi07"]
cov = [(k, v, int(D[v].notna().sum())) for k, v in {**EXPO, **OUTC, **{c: c for c in CONF}}.items() if v in D]
pd.DataFrame(cov, columns=["variable", "column", "n_nonmissing"]).to_csv(f"{OUT}/coverage_by_var.csv", index=False)
rows = []
for ek, ev in EXPO.items():
    if ev not in D: continue
    for ok, ov in OUTC.items():
        m = D[[ev, ov] + CONF].notna().all(1)
        rows.append([ek, ok, int(m.sum()), int((m & D.fips.str.startswith("09")).sum()), int((m & D.fips.str.startswith("25")).sum())])
F = pd.DataFrame(rows, columns=["exposure", "outcome", "n_complete_with_confounders", "n_CT", "n_MA"])
allm = D[[v for v in EXPO.values() if v in D and v != "retail_local_share"] + list(OUTC.values()) + CONF].notna().all(1)
F.to_csv(f"{OUT}/feasibility_counts.csv", index=False)
print("Universe (2007 CBP counties):", len(U))
print(pd.DataFrame(cov, columns=["variable", "column", "n"]).to_string(index=False))
print(F.pivot(index="outcome", columns="exposure", values="n_complete_with_confounders").to_string())
print("All E1-E3 + all 7 outcomes + confounders:", int(allm.sum()))
print("CT counties in universe:", int(D.fips.str.startswith("09").sum()), "| CT with homeown22:", int(D[D.fips.str.startswith('09')].homeown22.notna().sum()))
print("sanity CT/MA:", D[D.fips.isin(["09003", "25013", "25015"])][["fips", "homeown09", "homeown22", "medval09", "medval22", "divint_per_ret07", "divint_per_ret22", "susb_lt500_estab_share_08"]].to_string())

# ---------- Add-on (recession, extractive businesses, drugs/crime, informal): coverage counts only ----------
# Kept in a separate module because it reads ~1.5 GB of QCEW/CBP files; run after this script.
if __name__ == "__main__" and os.environ.get("RUN_ADDON", "1") == "1":
    import runpy; runpy.run_path("feasibility_addon.py", run_name="__main__")
