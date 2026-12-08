"""Build the county analysis frame for Paper 2 (Studies A and B), plan v3 FROZEN.
All count variables are built at the 2007-vintage county level (3,138 CBP 2007 counties, 50 states + DC),
then aggregated to the BEA county scheme (VA independent cities -> BEA combined areas; 15005 -> 15901).
Aggregation is strict: an aggregate is missing if any component is missing.
Run from paper2/:  python3 analysis/scripts/03_build_frame.py
Outputs: analysis/clean/frame_county2007.csv (unaggregated) and analysis/clean/frame_bea.csv (analysis scheme)."""
import glob, io, json, re, zipfile, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
R, R2, S3, S2, C = "raw", "raw2", "../analysis_study3/raw", "../analysis_county/raw", "analysis/clean"

RECODE = {"46102": "46113", "02158": "02270", "02063": "02261", "02066": "02261", "51515": "51019"}
def fx(s): s = str(s).strip().strip('"').zfill(5); return RECODE.get(s, s)
BEA = {"51901": ["51003", "51540"], "51903": ["51005", "51580", "51560"], "51907": ["51015", "51790", "51820"],
       "51911": ["51031", "51680"], "51913": ["51035", "51640"], "51918": ["51053", "51570", "51730"],
       "51919": ["51059", "51600", "51610"], "51921": ["51069", "51840"], "51923": ["51081", "51595"],
       "51929": ["51089", "51690"], "51931": ["51095", "51830"], "51933": ["51121", "51750"],
       "51939": ["51143", "51590"], "51941": ["51149", "51670"], "51942": ["51153", "51683", "51685"],
       "51944": ["51161", "51775"], "51945": ["51163", "51530", "51678"], "51947": ["51165", "51660"],
       "51949": ["51175", "51620"], "51951": ["51177", "51630"], "51953": ["51191", "51520"],
       "51955": ["51195", "51720"], "51958": ["51199", "51735"], "15901": ["15009", "15005"]}
TOBEA = {c: k for k, v in BEA.items() for c in v}
def num(s): return pd.to_numeric(s, errors="coerce")

# ---------------- universe ----------------
cbp07 = pd.read_csv(zipfile.ZipFile(f"{R}/cbp07co.zip").open("Cbp07co.txt"), dtype=str)
cbp07["fips"] = cbp07.fipstate + cbp07.fipscty
cbp07 = cbp07[(cbp07.fipscty != "999") & (cbp07.fipstate.astype(int) <= 56)]
cbp07["fips"] = cbp07.fips.map(fx)
U = sorted(cbp07[cbp07.naics == "------"].fips.unique())
F = pd.DataFrame({"fips": U}).set_index("fips")
def put(s, name): F[name] = s.reindex(F.index)
def sumfx(df, cols):  # sum after RECODE (Valdez-Cordova split, Bedford city), strict
    df = df.copy(); df["fips"] = df.fips.map(fx)
    return df.groupby("fips")[cols].sum(min_count=1)

# ---------------- CBP exposures (E2, retail, B3, Appendix C) ----------------
small = ["n1_4", "n5_9", "n10_19"]
def cbp_old(df, y):
    t = df[df.naics == "------"].copy()
    for c in small + ["est"]: t[c] = num(t[c])
    t = sumfx(t, small + ["est"])
    put(t[small].sum(1, min_count=3), f"cbp_lt20_{y}"); put(t.est, f"cbp_est_{y}")
cbp_old(cbp07, "07")
for y in ["05", "06"]:
    d = pd.read_csv(zipfile.ZipFile(f"{R2}/cbp{y}co.zip").open(f"cbp{y}co.txt"), dtype=str)
    d["fips"] = d.fipstate + d.fipscty; d = d[(d.fipscty != "999") & (d.fipstate.astype(int) <= 56)]
    cbp_old(d, y)
ret = cbp07[cbp07.naics == "44----"].copy(); ret["est"] = num(ret.est); put(sumfx(ret, ["est"]).est, "cbp_retail_est_07")
F["cbp_retail_est_07"] = F.cbp_retail_est_07.fillna(0)  # absent row = no retail establishments
APPC = {"522291": "consumer_lending", "522390": "other_credit_interm", "522298": "other_nondep_credit",
        "445310": "beer_wine_liquor", "722410": "drinking_places", "713290": "other_gambling",
        "522110": "commercial_banking", "522130": "credit_unions"}
def cbp_naics(df, y, codes):
    for k, nm in codes.items():
        x = df[df.naics == k].copy(); x["est"] = num(x.est)
        put(sumfx(x, ["est"]).est.reindex(F.index).fillna(0), f"cbp_{nm}_{y}")  # absent = 0 before truncation
cbp_naics(cbp07, "07", APPC)
cbp22 = pd.read_csv(zipfile.ZipFile(f"{R}/cbp22co.zip").open("cbp22co.txt"), dtype=str)
cbp22 = cbp22[(cbp22.fipscty != "999")]; cbp22["fips"] = cbp22.fipstate + cbp22.fipscty
cbp22 = cbp22[cbp22.fipstate.astype(int) <= 56]
APPC22 = {**APPC, "713290": "other_gambling"}
cbp_naics(cbp22, "22", APPC22)  # CT 2022 is planning regions -> not in 2007 frame (missing)
for c in [c for c in F if c.startswith("cbp_") and c.endswith("_22") and not c.startswith("cbp_lt20") and not c.startswith("cbp_est")]:
    F.loc[F.index.str.startswith("09"), c] = np.nan
t22 = cbp22[cbp22.naics == "------"].copy()
for c in ["n<5", "n5_9", "n10_19", "est"]: t22[c] = num(t22[c])
t22 = sumfx(t22, ["n<5", "n5_9", "n10_19", "est"])
put(t22[["n<5", "n5_9", "n10_19"]].sum(1, min_count=3), "cbp_lt20_22"); put(t22.est, "cbp_est_22")

# ---------------- SUSB county totals (E1 2008, E1-pre 2004-06, 2002, 2014) ----------------
def susb(path, y, skip):
    s = pd.read_excel(path, header=None, skiprows=skip, dtype=str)
    s = s[[0, 2, 4, 6]].dropna(); s.columns = ["st", "cty", "size", "estab"]
    s = s[s.st.str.strip().str.fullmatch(r"\d+") & s.cty.str.strip().str.fullmatch(r"\d+")]
    s["fips"] = s.st.str.strip().str.zfill(2) + s.cty.str.strip().str.zfill(3)
    s = s[~s.fips.str.endswith("000")]
    lab = s["size"].str.replace(r"\s+", "", regex=True)
    s["k"] = np.where(lab.str.contains("Total"), "tot", np.where(lab.str.contains("<500"), "lt500",
                       np.where(lab.str.contains(r"500\+"), "ge500", "other")))
    s["estab"] = num(s.estab)
    p = s[s.k != "other"].pivot_table(index="fips", columns="k", values="estab", aggfunc="sum")
    if "lt500" not in p: p["lt500"] = p.tot - p.ge500.fillna(0)
    p = sumfx(p.reset_index(), ["tot", "lt500"])
    put(p.lt500, f"susb_lt500_{y}"); put(p.tot, f"susb_tot_{y}")
susb(f"{R}/susb_county_totals_2008.xls", "08", 6)
for y in ["2002", "2004", "2005", "2006"]: susb(f"{R2}/susb_county_totals_{y}.xls", y[2:], 7)
susb(f"{R2}/susb_county_totals_2014.xlsx", "14", 8)
# SUSB 2015 county x 3-digit: Paper 1 retail measure (NAICS 44-45, 500+ vs total establishments)
su = pd.read_excel(f"{R2}/susb_county_3digitnaics_2015.xlsx", header=2, dtype=str)
su["fips"] = su.State + su.County; su["Establishments"] = num(su.Establishments)
r = su[su.NAICS == "44-45"]
tot = r[r["Enterprise Size"].str.startswith("1:")].groupby("fips").Establishments.sum()
big = r[r["Enterprise Size"].str.startswith("5:")].groupby("fips").Establishments.sum().reindex(tot.index).fillna(0)
p = sumfx(pd.DataFrame({"fips": tot.index, "ret15_tot": tot.values, "ret15_big": big.values}), ["ret15_tot", "ret15_big"])
put(p.ret15_tot, "susb15_ret_tot"); put(p.ret15_big, "susb15_ret_big")

# ---------------- Nonemployers 2007 ----------------
n = pd.read_csv(zipfile.ZipFile(f"{R}/nonemp07co.zip").open("nonemp07co.txt"), dtype=str)
n["fips"] = n.ST + n.CTY; n["ESTAB"] = num(n.ESTAB)
put(sumfx(n[n.NAICS == "00"], ["ESTAB"]).ESTAB, "nes_estab_07")
# gig robustness (plan): nonemployer counts excluding NAICS 4853 (taxi/limo) and 492 (couriers); absent row = 0
n22 = pd.read_csv(zipfile.ZipFile(f"{R}/nonemp22co.zip").open("nonemp22co.txt"), dtype=str)
n22["fips"] = n22.ST + n22.CTY; n22["ESTAB"] = num(n22.ESTAB)
for y, d in [("07", n), ("22", n22)]:
    tt = sumfx(d[d.NAICS == "00"], ["ESTAB"]).ESTAB
    gg = sumfx(d[d.NAICS.isin(["4853", "492"])], ["ESTAB"]).ESTAB.reindex(tt.index).fillna(0)
    put(tt - gg, f"nes_exgig_{y}")
F.loc[F.index.str.startswith("09"), "nes_exgig_22"] = np.nan

# ---------------- Population (Census intercensal 2000-10; 2020-22 vintage 2022) ----------------
pt = pd.read_csv(f"{R2}/co-est00int-tot.csv", dtype=str, encoding="latin1"); pt = pt[pt.SUMLEV == "50"]
pt["fips"] = pt.STATE.str.zfill(2) + pt.COUNTY.str.zfill(3)
for y in ["2000", "2006", "2007", "2008"]: pt[y] = num(pt[f"POPESTIMATE{y}"])
pt = sumfx(pt, ["2000", "2006", "2007", "2008"])
put(pt["2007"], "pop07"); put(pt["2000"], "pop00")
ag = pd.read_csv(f"{R2}/co-est00int-agesex-5yr.csv", dtype=str, encoding="latin1")
ag = ag[(ag.SUMLEV == "050") & (ag.SEX == "0")]; ag["fips"] = ag.STATE + ag.COUNTY; ag["p"] = num(ag.POPESTIMATE2007)
ag["AGEGRP"] = ag.AGEGRP.astype(int)
a65 = ag[ag.AGEGRP >= 14].groupby("fips").p.sum(); a0 = ag[ag.AGEGRP == 0].groupby("fips").p.sum()
a = sumfx(pd.DataFrame({"fips": a0.index, "p65_07": a65.reindex(a0.index).values, "pall_07": a0.values}), ["p65_07", "pall_07"])
put(a.p65_07, "p65_07"); put(a.pall_07, "pall_07")
c22 = pd.read_csv(f"{R2}/cc-est2022-agesex-all.csv", dtype=str, encoding="latin1")
c22 = c22[(c22.SUMLEV == "050") & (c22.YEAR == "4")]; c22["fips"] = c22.STATE + c22.COUNTY
c22["p65_22"] = num(c22.AGE65PLUS_TOT); c22["pall_22"] = num(c22.POPESTIMATE)
c22 = sumfx(c22, ["p65_22", "pall_22"]); put(c22.p65_22, "p65_22"); put(c22.pall_22, "pall_22")

# ---------------- Geography ----------------
gz = pd.read_csv(zipfile.ZipFile(f"{R2}/Gaz_counties_national_2010.zip").open("Gaz_counties_national.txt"), sep="\t", dtype=str, encoding="latin1")
gz.columns = [c.strip() for c in gz.columns]; gz["fips"] = gz.GEOID
for c in ["ALAND_SQMI", "INTPTLAT", "INTPTLONG"]: gz[c] = num(gz[c])
gzs = gz.copy(); gzs["fips"] = gzs.fips.map(fx)
# 02261 Valdez-Cordova existed in 2010; Bedford city 51515 existed in 2010 (merged 2013) -> summed by fx
put(gzs.groupby("fips").ALAND_SQMI.sum(), "aland_sqmi")
gz1 = gz.set_index("fips"); put(gz1.INTPTLAT, "lat"); put(gz1.INTPTLONG, "lon")
cz = pd.read_excel(f"{R2}/cz00_eqv_v1.xls", dtype=str); cz["fips"] = cz.FIPS.str.zfill(5).map(fx)
put(cz.drop_duplicates("fips").set_index("fips")["Commuting Zone ID, 2000"], "cz2000")
ru = pd.read_excel(f"{R}/rucc2003.xls", dtype=str); ru = ru.rename(columns={ru.columns[0]: "fips"})
rcol = [c for c in ru.columns if "2003" in str(c) and "ode" in str(c)][0]
ru["fips"] = ru.fips.map(fx); put(num(ru.drop_duplicates("fips").set_index("fips")[rcol]), "rucc03")
# 2007 CBSAs (Nov 2007 delineation)
cb = pd.read_excel(f"{R2}/cbsa_2007_list3.xls", header=3, dtype=str)
cb = cb[cb["Level of CBSA"].str.contains("Metropolitan", na=False)]
cb["fips"] = cb.FIPS.str.zfill(5).map(fx); put(cb.drop_duplicates("fips").set_index("fips")["CBSA Code"], "cbsa07")

# ---------------- Census 2000 SF1 (H004 tenure, H005 seasonal, P004 NH white) ----------------
geo = {}
with open(f"{R2}/sf1/usgeo.uf1", encoding="latin1") as fh:
    for line in fh:
        if line[8:11] == "050" and line[11:13] == "00": geo[line[18:25]] = line[29:31] + line[31:34]
def seg(fn, idx):
    out = {}
    with open(fn) as fh:
        for line in fh:
            f = line.rstrip("\n").split(",")
            if f[4] in geo: out[geo[f[4]]] = [float(f[i]) for i in idx]
    return pd.DataFrame.from_dict(out, orient="index")
s37 = seg(f"{R2}/sf1/us00037.uf1", [5, 15, 16, 22]); s37.columns = ["hu00", "occ00", "own00", "seasonal00"]
s01 = seg(f"{R2}/sf1/us00001.uf1", [5, 83, 87]); s01.columns = ["pop00_sf1", "p4tot00", "nhwhite00"]
sf = sumfx(s37.join(s01).reset_index().rename(columns={"index": "fips"}), ["hu00", "occ00", "own00", "seasonal00", "pop00_sf1", "p4tot00", "nhwhite00"])
for c in sf: put(sf[c], c)
# 1990 STF1C H003 tenure (owner H0030001, renter H0030002; occupied = H0020001)
from dbfread import DBF
rows = [(r["STATEFP"] + r["CNTY"], r["H0030001"], r["H0030002"]) for r in DBF(glob.glob(f"{R2}/stf1c/*.dbf")[0])
        if r["SUMLEV"] == "050" and r["GEOCOMP"] == "00"]
t90 = pd.DataFrame(rows, columns=["fips", "own90", "rent90"])
# 1990 -> 2007 FIPS: Dade 12025 -> 12086 (1997); Yellowstone NP 30113 -> Gallatin/Park (absorbed into 30031/30067, 1997; tiny);
# South Boston city 51780 -> Halifax 51083 (1995); Clifton Forge 51560 -> Alleghany 51005 (2001); Alaska 1990 boroughs differ.
t90["fips"] = t90.fips.replace({"12025": "12086", "51780": "51083", "51560": "51005", "30113": "30031"})
t90 = sumfx(t90, ["own90", "rent90"]); put(t90.own90, "own90"); put(t90.own90 + t90.rent90, "occ90")
F.loc[F.index.str.startswith("02"), ["own90", "occ90"]] = np.nan  # AK boroughs redrawn 1990-2007: not comparable
# ERS education 2000 (counts)
ed = pd.read_csv(f"{S2}/ers_education.csv", encoding="latin1", dtype={"FIPS Code": str})
ed["fips"] = ed["FIPS Code"].str.zfill(5); ed["Value"] = num(ed.Value)
cats = ["Less than high school graduate, 2000", "High school graduate (or equivalency), 2000",
        "Some college or associate degree, 2000", "Bachelor's degree or higher, 2000"]
e = ed[ed.Attribute.isin(cats)].pivot_table(index="fips", columns="Attribute", values="Value", aggfunc="first")
e = sumfx(pd.DataFrame({"fips": e.index, "ba00_n": e[cats[3]].values, "ad25_00": e[cats].sum(1, min_count=4).values}), ["ba00_n", "ad25_00"])
put(e.ba00_n, "ba00_n"); put(e.ad25_00, "ad25_00")

# ---------------- FHFA county HPI (annual) ----------------
h = pd.read_excel(f"{R}/fhfa_hpi_at_county.xlsx", header=5, dtype={"FIPS code": str})
h["fips"] = h["FIPS code"].str.zfill(5); h["HPI"] = num(h.HPI)
hp = h.pivot_table(index="fips", columns="Year", values="HPI", aggfunc="first")
for a_, b_ in [(2000, 2006), (2006, 2009)]:
    put(100 * (hp[b_] / hp[a_] - 1), f"hpi_g_{a_}_{b_}")
F.loc[F.index.str.startswith("09"), ["hpi_g_2000_2006", "hpi_g_2006_2009"]] = np.nan  # FHFA not used for CT

# ---------------- ACS 2005-09 (seq 0010 B01001, 0033 B11001, 0096 B25003/B25010, 0100 B25079) ----------------
def acs09():
    out = []
    for g in glob.glob(f"{R}/acs09/g_*.txt"):
        ab = re.search(r"g_(\w\w)\.txt", g).group(1); geo9 = {}
        for line in open(g, encoding="latin1"):
            if line[8:11] == "050" and line[11:13] == "00": geo9[line[13:20]] = line[25:30]
        def seq(q, kind, d):
            z = zipfile.ZipFile(f"{d}/{ab}_{q}.zip"); nm = [x for x in z.namelist() if x.startswith(kind)][0]
            t = pd.read_csv(z.open(nm), header=None, dtype=str); t = t[t[5].isin(geo9)]
            return t.set_index(t[5].map(geo9))
        e96, m96 = seq("0096", "e", f"{R}/acs09"), seq("0096", "m", f"{R}/acs09")
        e100 = seq("0100", "e", f"{R}/acs09"); e10 = seq("0010", "e", f"{R2}/acs09"); e33 = seq("0033", "e", f"{R2}/acs09")
        b = 6  # B01001 starts at position 7 -> column 6; cells 3-6 and 27-30 are under 18
        d = pd.DataFrame({"occ09": num(e96[10]), "own09": num(e96[11]), "occ09_moe": num(m96[10]), "own09_moe": num(m96[11]),
                          "hhsize09": num(e96[102]), "aggval09": num(e100[84]), "hh09": num(e33[6]),
                          "pop_acs09": num(e10[b]),
                          "u18_09": sum(num(e10[b + i - 1]) for i in [3, 4, 5, 6, 27, 28, 29, 30])})
        out.append(d)
    return pd.concat(out)
A9 = acs09(); A9.index.name = "fips"; A9 = A9.reset_index()
A9["hhpop09"] = A9.hhsize09 * A9.occ09  # household population, so that avg size aggregates
A9["adults09"] = A9.pop_acs09 - A9.u18_09; A9["own09_var"] = (A9.own09_moe / 1.645) ** 2; A9["occ09_var"] = (A9.occ09_moe / 1.645) ** 2
A9 = sumfx(A9, ["occ09", "own09", "own09_var", "occ09_var", "hhpop09", "aggval09", "hh09", "adults09"])
for c in A9: put(A9[c], c)
def tb(table, y=22, d=R2):
    t = pd.read_csv(f"{d}/acs{y}_{table}.dat", sep="|", dtype=str); t = t[t.GEO_ID.str.startswith("0500000US")]
    t["fips"] = t.GEO_ID.str[-5:]; return t
b3 = tb("b25003", 22, R); b3 = b3.assign(occ22=num(b3.B25003_E001), own22=num(b3.B25003_E002),
                                         occ22_var=(num(b3.B25003_M001) / 1.645) ** 2, own22_var=(num(b3.B25003_M002) / 1.645) ** 2)
b10 = tb("b25010"); b79 = tb("b25079"); b11 = tb("b11001"); b01 = tb("b01001")
u18 = sum(num(b01[f"B01001_E{i:03d}"]) for i in [3, 4, 5, 6, 27, 28, 29, 30])
A22 = b3[["fips", "occ22", "own22", "occ22_var", "own22_var"]].merge(
    pd.DataFrame({"fips": b10.fips, "hhsize22": num(b10.B25010_E001)}), on="fips", how="left").merge(
    pd.DataFrame({"fips": b79.fips, "aggval22": num(b79.B25079_E001)}), on="fips", how="left").merge(
    pd.DataFrame({"fips": b11.fips, "hh22": num(b11.B11001_E001)}), on="fips", how="left").merge(
    pd.DataFrame({"fips": b01.fips, "adults22": num(b01.B01001_E001) - u18}), on="fips", how="left")
A22["hhpop22"] = A22.hhsize22 * A22.occ22
A22 = sumfx(A22, ["occ22", "own22", "occ22_var", "own22_var", "aggval22", "hh22", "adults22", "hhpop22"])
for c in A22: put(A22[c], c)
b23 = tb("b25003", 23, R); b23 = sumfx(b23.assign(occ23=num(b23.B25003_E001), own23=num(b23.B25003_E002)), ["occ23", "own23"])
put(b23.occ23, "occ23"); put(b23.own23, "own23")
# ACS 2011-15 B25003 (seq 0103, start 11)
rows = []
for g in glob.glob(f"{R2}/acs15/g20155*.csv"):
    ab = re.search(r"g20155(\w\w)\.csv", g).group(1)
    gg = pd.read_csv(g, header=None, dtype=str, encoding="latin1")
    gg = gg[(gg[2] == "050") & (gg[3] == "00")]; m = dict(zip(gg[4], gg[9] + gg[10]))
    z = zipfile.ZipFile(f"{R2}/acs15/{ab}_0103.zip"); nm = [x for x in z.namelist() if x.startswith("e")][0]
    t = pd.read_csv(z.open(nm), header=None, dtype=str); t = t[t[5].isin(m)]
    rows.append(pd.DataFrame({"fips": t[5].map(m), "occ15": num(t[10]), "own15": num(t[11])}))
if rows:
    a15 = sumfx(pd.concat(rows), ["occ15", "own15"]); put(a15.occ15, "occ15"); put(a15.own15, "own15")
for c in ["occ22", "own22", "occ22_var", "own22_var", "aggval22", "hh22", "adults22", "hhpop22", "occ23", "own23"]:
    F.loc[F.index.str.startswith("09"), c] = np.nan  # 2022/2023 CT = planning regions (CT rebuilt separately)

# ---------------- BEA (CAINC4: pop, PCPI, nonfarm proprietors' income, div/int/rent; CAEMP25N) ----------------
b = pd.concat([pd.read_csv(f, encoding="latin1", dtype=str) for f in glob.glob(f"{S3}/bea/cainc4/CAINC4_*_1969_2025.csv") if "ALL_AREAS" not in f])
b["fips"] = b.GeoFIPS.str.strip().str.strip('"').str.strip(); b = b[~b.fips.str.endswith("000")]
b["LineCode"] = b.LineCode.astype(str).str.strip()
def bea(df, line, y): x = df[df.LineCode == line].drop_duplicates("fips").set_index("fips")[y]; return num(x)
BEAV = pd.DataFrame({"bea_pop07": bea(b, "20", "2007"), "bea_pop22": bea(b, "20", "2022"), "bea_pi07": bea(b, "10", "2007") if (b.LineCode == "10").any() else np.nan,
                     "pcpi07": bea(b, "30", "2007"), "nfpi07": bea(b, "72", "2007"), "nfpi22": bea(b, "72", "2022")})
e = pd.read_csv(f"{R}/caemp/CAEMP25N__ALL_AREAS_2001_2022.csv", encoding="latin1", dtype=str)
e["fips"] = e.GeoFIPS.str.strip().str.strip('"').str.strip(); e = e[~e.fips.str.endswith("000")]; e["LineCode"] = e.LineCode.astype(str).str.strip()
for y in ["2007", "2010", "2014", "2022"]:
    BEAV[f"totemp{y[2:]}"] = bea(e, "10", y); BEAV[f"nfpe{y[2:]}"] = bea(e, "60", y)

# ---------------- BDS, BFS ----------------
bds = pd.read_csv(f"{R}/bds2022_st_cty.csv", dtype=str); bds["fips"] = bds.st + bds.cty
for y in ["2006", "2007", "2018", "2019", "2021", "2022"]:
    x = bds[bds.year == y][["fips", "estabs", "estabs_exit", "estabs_exit_rate"]].copy()
    x[["estabs", "estabs_exit", "estabs_exit_rate"]] = x[["estabs", "estabs_exit", "estabs_exit_rate"]].apply(num)
    x = sumfx(x, ["estabs", "estabs_exit"]); put(x.estabs, f"bds_est_{y[2:]}"); put(x.estabs_exit, f"bds_exit_{y[2:]}")
F.loc[F.index.str.startswith("09"), ["bds_est_21", "bds_est_22", "bds_exit_22"]] = np.nan  # BDS 2022 CT = planning regions (verified: 09110...)
bf = pd.read_excel(f"{R}/bfs_county_apps_annual.xlsx", header=2, dtype={"County Code": str})
bf = bf[["County Code", "BA2007", "BA2022"]].rename(columns={"County Code": "fips"}).dropna(subset=["fips"])
bf[["BA2007", "BA2022"]] = bf[["BA2007", "BA2022"]].apply(num); bf = sumfx(bf, ["BA2007", "BA2022"])
put(bf.BA2007, "ba_apps07"); put(bf.BA2022, "ba_apps22"); F.loc[F.index.str.startswith("09"), "ba_apps22"] = np.nan

# ---------------- IRS SOI (descriptive) ----------------
r7 = []
for f in glob.glob(f"{R}/irs07/CI07/07xls/*07ci.xls"):
    x = pd.read_excel(f, header=None, skiprows=8)
    x = x[[1, 2, 4, 8, 9]].dropna(subset=[2]); x.columns = ["st", "cty", "n", "div", "int"]
    x = x[num(x.cty) > 0]; x["fips"] = x.st.astype(str).str.zfill(2) + x.cty.astype(float).astype(int).astype(str).str.zfill(3)
    for c in ["n", "div", "int"]: x[c] = num(x[c])
    r7.append(x[["fips", "n", "div", "int"]])
r7 = sumfx(pd.concat(r7), ["n", "div", "int"]); put(r7.n, "irs_n07"); put(r7["div"], "irs_div07"); put(r7["int"], "irs_int07")
r2 = pd.read_csv(f"{R}/irs_22incyallagi.csv", encoding="latin1", dtype={"STATEFIPS": str, "COUNTYFIPS": str})
r2 = r2[(r2.COUNTYFIPS != "000") & (r2.agi_stub == 0)] if (r2.agi_stub == 0).any() else r2[r2.COUNTYFIPS != "000"]
r2["fips"] = r2.STATEFIPS.str.zfill(2) + r2.COUNTYFIPS.str.zfill(3)
r2 = sumfx(r2, ["N1", "A00300", "A00400", "A00600"])
put(r2.N1, "irs_n22"); put(r2.A00600, "irs_div22"); put(r2.A00300 + r2.A00400, "irs_int22")
F.loc[F.index.str.startswith("09"), ["irs_n22", "irs_div22", "irs_int22"]] = np.nan

# ---------------- FDIC SOD 2007 + CB flag (financials REPDTE 2007-06-30) ----------------
fin = pd.DataFrame([r["data"] for f in sorted(glob.glob(f"{R2}/fdic_fin_20070630_*.json")) for r in json.load(open(f)).get("data", [])])
fin = fin.drop_duplicates("CERT"); fin["CB"] = fin.CB.astype(str)
sod = pd.DataFrame(json.load(open(f"{R}/fdic/sod_2007.json")))
sod["fips"] = sod.STCNTYBR.astype(int).astype(str).str.zfill(5)
sod = sod.merge(fin[["CERT", "CB", "ASSET"]], on="CERT", how="left", indicator=True)
merge_report = {"cb_branches": int((sod.CB == "1").sum()), "other_branches": int(((sod._merge == "both") & (sod.CB != "1")).sum()),
                "unmatched": int((sod._merge == "left_only").sum()), "n_fin": len(fin)}
sod["cb"] = (sod.CB == "1").astype(float); sod["noncb"] = ((sod._merge == "both") & (sod.CB != "1")).astype(float)
sod["lt10b"] = (num(sod.ASSET) < 10_000_000).astype(float); sod["all"] = 1.0
sb = sumfx(sod[["fips", "cb", "noncb", "lt10b", "all"]], ["cb", "noncb", "lt10b", "all"]).reindex(F.index).fillna(0)
for c in sb: put(sb[c], f"fdic_br_{c}_07")
sod22 = pd.DataFrame(json.load(open(f"{R}/fdic/sod_2022.json"))); sod22["fips"] = sod22.STCNTYBR.astype(int).astype(str).str.zfill(5)
sod22["all"] = 1.0; s22 = sumfx(sod22[["fips", "all"]], ["all"]).reindex(F.index).fillna(0)
put(s22["all"], "fdic_br_all_22"); F.loc[F.index.str.startswith("09"), "fdic_br_all_22"] = np.nan

# ---------------- QCEW (annual slices from 02_extract_qcew.py; quarterly county private totals) ----------------
q = pd.read_csv(f"{C}/qcew_annual_slices.csv", dtype={"area_fips": str, "industry_code": str, "agglvl_code": str, "disclosure_code": str})
q.loc[q.disclosure_code == "N", "annual_avg_emplvl"] = np.nan
cq = q[q.agglvl_code.isin(["71", "74", "75"]) & ~q.area_fips.str.startswith(("US", "C", "CS", "72", "78"))].copy()
cq = cq[~cq.area_fips.str.endswith("999") & cq.area_fips.str.fullmatch(r"\d{5}")]
cq["fips"] = cq.area_fips.map(fx)
tot = cq[cq.agglvl_code == "71"]
for y in [2002, 2006, 2007, 2008, 2009, 2010, 2014]:
    x = sumfx(tot[tot.year == y][["fips", "annual_avg_emplvl"]], ["annual_avg_emplvl"]).annual_avg_emplvl
    put(x, f"qcew_priv_{str(y)[2:]}")
sec = cq[cq.agglvl_code == "74"]
for k, nm in [("23", "constr"), ("31-33", "manuf"), ("21", "mining")]:
    x = sec[(sec.year == 2007) & (sec.industry_code == k)]
    disc = sumfx(x[["fips", "annual_avg_emplvl"]], ["annual_avg_emplvl"]).annual_avg_emplvl
    put(disc, f"qcew_{nm}_07")
    present = set(x.fips)
    F[f"qcew_{nm}_07_supp"] = (F.index.isin(present) & F[f"qcew_{nm}_07"].isna()).astype(float)
    F[f"qcew_{nm}_07"] = F[f"qcew_{nm}_07"].fillna(0)  # suppressed or absent -> 0, flagged (D16)
# yoy sector-swing data check (D17): a NAICS sector with |yoy| > 20% whose change is >= 5% of county private emp in t-1, 2007->08->09->10
sw = sec[sec.year.isin([2007, 2008, 2009, 2010])].pivot_table(index=["fips", "industry_code"], columns="year", values="annual_avg_emplvl", aggfunc="sum")
tp = tot.pivot_table(index="fips", columns="year", values="annual_avg_emplvl", aggfunc="sum")
flag = pd.Series(False, index=sw.index.get_level_values(0).unique())
for y in [2008, 2009, 2010]:
    base = tp[y - 1].reindex(sw.index.get_level_values(0)).values
    ch = (sw[y] / sw[y - 1] - 1).abs(); jump = (sw[y] - sw[y - 1]).abs() / base
    f_ = ((ch > 0.20) & (jump >= 0.05)).groupby(level=0).any(); flag = flag | f_.reindex(flag.index).fillna(False)
put(flag.groupby(level=0).any().astype(float) if flag.index.has_duplicates else flag.astype(float), "flag_sector_swing")
F["flag_sector_swing"] = F.flag_sector_swing.fillna(0)
# Bartik: normalized 2007 (2010) 3-digit shares x national leave-own-county-out 3-digit growth
d3 = cq[cq.agglvl_code == "75"]
nat = q[(q.area_fips == "US000") & (q.agglvl_code == "15")].pivot_table(index="industry_code", columns="year", values="annual_avg_emplvl", aggfunc="sum")
def bartik(y0, y1):
    a = d3[d3.year == y0].groupby(["fips", "industry_code"]).annual_avg_emplvl.sum(min_count=1).dropna()
    b_ = d3[d3.year == y1].groupby(["fips", "industry_code"]).annual_avg_emplvl.sum(min_count=1).reindex(a.index).fillna(0)
    ind = a.index.get_level_values(1)
    N0 = nat[y0].reindex(ind).values; N1 = nat[y1].reindex(ind).values
    g = 100 * ((N1 - b_.values) / (N0 - a.values) - 1)
    s = a / a.groupby(level=0).transform("sum")
    ok = np.isfinite(g)
    return (s[ok] * g[ok]).groupby(level=0).sum() / s[ok].groupby(level=0).sum()
put(bartik(2007, 2010), "bartik_07_10"); put(bartik(2010, 2014), "bartik_10_14"); put(bartik(2002, 2006), "bartik_02_06")  # last: window-matched analog for placebo P-B
# quarterly peak-to-trough
qq = pd.concat([pd.read_csv(f, dtype=str) for f in sorted(glob.glob(f"{R2}/qcewq/q20*_county_private.csv"))])
qq = qq[qq.area_fips.str.fullmatch(r"\d{5}") & ~qq.area_fips.str.endswith("999") & ~qq.area_fips.str.startswith(("72", "78"))]
for c in ["month1_emplvl", "month2_emplvl", "month3_emplvl"]: qq[c] = num(qq[c])
qq.loc[qq.disclosure_code == "N", ["month1_emplvl", "month2_emplvl", "month3_emplvl"]] = np.nan
qq["emp"] = qq[["month1_emplvl", "month2_emplvl", "month3_emplvl"]].mean(1, skipna=False)
qq["fips"] = qq.area_fips.map(fx); qq["t"] = qq.year.astype(int) + (qq.qtr.astype(int) - 1) / 4
qp = qq.groupby(["fips", "t"]).emp.sum(min_count=1).unstack("t")  # Bedford/Valdez handled by fx sums
for k in qp.columns: put(qp[k], f"qq_{k:.2f}")

# ---------------- Opportunity Insights (descriptive) ----------------
oi = pd.read_csv(f"{R}/sc_county.csv", dtype={"county": str}); oi["fips"] = oi.county.str.zfill(5)
put(oi.drop_duplicates("fips").set_index("fips")["ec_county"], "oi_ec_county")
oo = pd.read_csv(f"{R}/oi_county_outcomes_simple.csv")
fcol = [c for c in oo.columns if c.lower() in ("fips", "county_fips", "cty")]
if not fcol and {"state", "county"} <= set(oo.columns):
    oo["fips"] = oo.state.astype(int).astype(str).str.zfill(2) + oo.county.astype(int).astype(str).str.zfill(3)
else:
    oo["fips"] = oo[fcol[0]].astype(int).astype(str).str.zfill(5)
kcol = [c for c in oo.columns if c.startswith("kfr_pooled_pooled_p25")] or [c for c in oo.columns if "kfr" in c and "p25" in c]
put(oo.drop_duplicates("fips").set_index("fips")[kcol[0]], "oi_kfr_p25")

# ---------------- Saiz (2010) elasticity via 1999 MSA/PMSA/NECMA definitions ----------------
sz = pd.read_stata(f"{R2}/saiz_housing_supply.dta"); sz["code"] = sz.msanecma.astype(int).astype(str).str.zfill(4)
NE = ("09", "23", "25", "33", "44", "50")  # New England: Saiz uses NECMAs (99nfips); 99mfips defines NE areas by towns
m99 = {}
for line in open(f"{R2}/99mfips.txt", encoding="latin1"):
    tok = line.split()
    if len(tok) < 3 or not re.fullmatch(r"\d{4}", tok[0]): continue
    i5 = [i for i, t_ in enumerate(tok) if re.fullmatch(r"\d{5}", t_)]
    if not i5 or tok[i5[0]].startswith(NE): continue
    four = [t_ for t_ in tok[:i5[0]] if re.fullmatch(r"\d{4}", t_)]
    m99[tok[i5[0]]] = four[1] if len(four) > 1 else four[0]
for line in open(f"{R2}/99nfips.txt", encoding="latin1"):
    mm = re.match(r"^(\d{4}) (\d{2}) (\d{3})\s", line)
    if mm: m99[mm.group(2) + mm.group(3)] = mm.group(1)
ms = pd.Series(m99); ms.index = ms.index.map(fx); ms = ms[~ms.index.duplicated()]
el = ms.map(dict(zip(sz.code, sz.elasticity))); put(el, "saiz_elast")

# ---------------- Shale centroid rule ----------------
import geopandas as gpd
from shapely.geometry import Point
sh = gpd.read_file(f"zip://{R2}/eia_lowperm_plays.zip")
sh = sh.to_crs(4326) if sh.crs is not None else sh.set_crs(4326)
pts = gpd.GeoDataFrame(F[["lat", "lon"]].dropna(), geometry=[Point(xy) for xy in zip(F.lon.dropna(), F.lat.dropna())], crs=4326)
joined = gpd.sjoin(pts, sh[["geometry"]], how="left", predicate="within")
put(joined.groupby(level=0).index_right.apply(lambda s: float(s.notna().any())), "shale")

F.index.name = "fips"
F.to_pickle(f"{C}/_F_stage1.pkl"); BEAV.to_pickle(f"{C}/_BEAV.pkl")
F.to_csv(f"{C}/frame_county2007_raw.csv")
json.dump({**merge_report, "n_frame": len(F), "n_shale_polygons": len(sh)}, open(f"{C}/build_report.json", "w"), indent=1)
print(merge_report, len(F))

# =====================================================================
# Aggregate to BEA scheme and derive analysis variables
# =====================================================================
FIRST = ["rucc03", "cz2000", "cbsa07", "lat", "lon", "saiz_elast", "shale", "oi_ec_county", "oi_kfr_p25"]  # take from largest-pop component
WAVG = ["hpi_g_2000_2006", "hpi_g_2006_2009"]  # 2000 occupied-unit weighted mean of available components
QQ = [c for c in F.columns if c.startswith("qq_")]
def to_bea(Fr):
    Fr = Fr.copy(); Fr["unit"] = [TOBEA.get(f, f) for f in Fr.index]
    Fr["_pop"] = Fr.pop07.fillna(0)
    sumcols = [c for c in Fr.columns if c not in FIRST + WAVG + ["unit", "_pop", "flag_sector_swing"] and not c.endswith("_supp")]
    g = Fr.groupby("unit")
    out = g[sumcols].sum(min_count=1)
    anyna = g[sumcols].apply(lambda d: d.isna().any())
    out = out.mask(anyna)  # strict
    lead = Fr.sort_values("_pop", ascending=False).groupby("unit").head(1).set_index("unit")
    for c in FIRST: out[c] = lead[c].reindex(out.index)
    for c in WAVG:
        w = Fr.occ00.where(Fr[c].notna()); out[c] = (Fr[c] * w).groupby(Fr.unit).sum(min_count=1) / w.groupby(Fr.unit).sum(min_count=1)
    for c in [c for c in Fr.columns if c.endswith("_supp")] + ["flag_sector_swing"]: out[c] = g[c].max()
    out["n_components"] = g.size()
    return out
def derive(D):
    D = D.copy(); st = D.index.str[:2]; D["state"] = st
    D["E1"] = 100 * D.susb_lt500_08 / D.susb_tot_08
    for y in ["04", "05", "06"]: D[f"E1_{y}"] = 100 * D[f"susb_lt500_{y}"] / D[f"susb_tot_{y}"]
    D["E1pre"] = D[["E1_04", "E1_05", "E1_06"]].mean(1, skipna=False)
    D["E1_02"] = 100 * D.susb_lt500_02 / D.susb_tot_02; D["E1_14"] = 100 * D.susb_lt500_14 / D.susb_tot_14
    D["E2"] = 100 * D.cbp_lt20_07 / D.cbp_est_07
    for y in ["05", "06", "22"]: D[f"E2_{y}"] = 100 * D[f"cbp_lt20_{y}"] / D[f"cbp_est_{y}"]
    D["E2avg0507"] = D[["E2_05", "E2_06", "E2"]].mean(1, skipna=False)
    D["E3"] = 1000 * D.nes_estab_07 / D.pop07
    D["B2"] = 1e4 * D.fdic_br_cb_07 / D.pop07; D["B2_large"] = 1e4 * D.fdic_br_noncb_07 / D.pop07
    D["B2_lt10b"] = 1e4 * D.fdic_br_lt10b_07 / D.pop07
    D["B2_ge10b"] = 1e4 * (D.fdic_br_all_07 - D.fdic_br_lt10b_07) / D.pop07
    D["B3"] = (1e4 * D.cbp_credit_unions_07 / D.pop07).where(D.cbp_credit_unions_07 >= 3)
    D["E_ret15"] = 100 * (1 - D.susb15_ret_big / D.susb15_ret_tot)
    # controls
    D["ba00"] = 100 * D.ba00_n / D.ad25_00
    D["ln_pop07"] = np.log(D.pop07); D["ln_dens07"] = np.log(D.pop07 / D.aland_sqmi)
    D["ln_retail_pc07"] = np.log((D.cbp_retail_est_07.where(D.cbp_retail_est_07 > 0)) / D.pop07)
    D["pct65_07"] = 100 * D.p65_07 / D.pall_07; D["pct65_22"] = 100 * D.p65_22 / D.pall_22
    D["nhwhite00"] = 100 * D.nhwhite00 / D.p4tot00; D["seasonal00"] = 100 * D.seasonal00 / D.hu00
    D["hpi_miss"] = D.hpi_g_2000_2006.isna().astype(float); D["hpi0006"] = D.hpi_g_2000_2006.fillna(0)
    D["popg0007"] = 100 * (D.pop07 / D.pop00 - 1)
    for k in ["constr", "manuf", "mining"]: D[f"sh_{k}07"] = 100 * D[f"qcew_{k}_07"] / D.qcew_priv_07
    # Study A outcomes
    D["ho09"] = 100 * D.own09 / D.occ09; D["ho22"] = 100 * D.own22 / D.occ22; D["ho23"] = 100 * D.own23 / D.occ23
    D["ho15"] = 100 * D.own15 / D.occ15; D["ho00"] = 100 * D.own00 / D.occ00; D["ho90"] = 100 * D.own90 / D.occ90
    D["d_ho"] = D.ho22 - D.ho09; D["d_ho23"] = D.ho23 - D.ho09; D["d_ho_15_22"] = D.ho22 - D.ho15; D["d_ho_90_00"] = D.ho00 - D.ho90
    def pvar(own, occ, vo, vc):  # ACS proportion variance (ratio formula if radicand < 0)
        p = own / occ; rad = vo - p ** 2 * vc; rad = rad.where(rad > 0, vo + p ** 2 * vc); return (100 ** 2) * rad / occ ** 2
    D["var_d_ho"] = pvar(D.own09, D.occ09, D.own09_var, D.occ09_var) + pvar(D.own22, D.occ22, D.own22_var, D.occ22_var)
    D["d_lnval_hh"] = 100 * np.log((D.aggval22 / D.hh22) / (D.aggval09 / D.hh09))
    D["lnval_hh09"] = 100 * np.log(D.aggval09 / D.hh09)
    D["d_hhsize"] = D.hhpop22 / D.occ22 - D.hhpop09 / D.occ09
    D["own_per_adult09"] = 100 * D.own09 / D.adults09; D["d_own_per_adult"] = 100 * D.own22 / D.adults22 - D.own_per_adult09
    D["d_pct65"] = D.pct65_22 - D.pct65_07
    D["d_hpi0609"] = D.hpi_g_2006_2009
    # BEA-based (BEA scheme only)
    for y in ["07", "22"]:
        D[f"ihs_nfpi_pc{y}"] = np.arcsinh(1000 * D[f"nfpi{y}"] / D[f"bea_pop{y}"])
    D["d_ihs_nfpi_pc"] = D.ihs_nfpi_pc22 - D.ihs_nfpi_pc07
    for y in ["07", "14", "22"]: D[f"pes{y}"] = 100 * D[f"nfpe{y}"] / D[f"totemp{y}"]
    D["d_pes_07_14"] = D.pes14 - D.pes07; D["d_pes_07_22"] = D.pes22 - D.pes07
    D["pct_totemp_07_10"] = 100 * (D.totemp10 / D.totemp07 - 1)
    # BDS exit rate = exits_t / mean(estabs_t, estabs_t-1) (BDS definition)
    for y, ym in [("07", "06"), ("19", "18"), ("22", "21")]:
        D[f"exit{y}"] = 100 * D[f"bds_exit_{y}"] / (0.5 * (D[f"bds_est_{y}"] + D[f"bds_est_{ym}"]))
    D["d_exit_07_19"] = D.exit19 - D.exit07; D["d_exit_07_22"] = D.exit22 - D.exit07
    D["d_ln_apps"] = 100 * np.log(D.ba_apps22.where(D.ba_apps22 > 0) / D.ba_apps07.where(D.ba_apps07 > 0))
    D["ln_apps07"] = np.log(D.ba_apps07.where(D.ba_apps07 > 0) / D.pop07)
    D["d_nes_exgig_pc"] = 100 * (D.nes_exgig_22 / D.pall_22 - D.nes_exgig_07 / D.pop07)  # per 100 residents
    D["nes_exgig_pc07"] = 100 * D.nes_exgig_07 / D.pop07
    D["divint_pr07"] = 1000 * (D.irs_div07 + D.irs_int07) / D.irs_n07; D["divint_pr22"] = 1000 * (D.irs_div22 + D.irs_int22) / D.irs_n22
    # Study B outcomes
    D["pct_priv_07_10"] = 100 * (D.qcew_priv_10 / D.qcew_priv_07 - 1)
    D["pct_priv_10_14"] = 100 * (D.qcew_priv_14 / D.qcew_priv_10 - 1)
    D["pct_priv_02_06"] = 100 * (D.qcew_priv_06 / D.qcew_priv_02 - 1)
    qc = sorted([c for c in D.columns if c.startswith("qq_")], key=lambda c: float(c[3:]))
    Q = D[qc]; Q.columns = [float(c[3:]) for c in qc]
    pk_win = [t for t in Q.columns if 2006 <= t < 2009]; tr_win = [t for t in Q.columns if 2009 <= t < 2013]
    full = Q.notna().all(1)
    peak = Q[pk_win].max(1); trough = Q[tr_win].min(1)
    D["p2t"] = (100 * (trough / peak - 1)).where(full)
    pk2 = [t for t in Q.columns if 2006 <= t < 2011]
    tpk = Q.loc[full, pk2].idxmax(1).reindex(Q.index)
    D["peak_t_0610"] = tpk; D["flag_peak_0910"] = ((tpk >= 2009) & (tpk < 2011)).astype(float).where(full)
    tr2 = [Q.loc[i, [t for t in Q.columns if t > tpk[i] and t < 2013]].min() if full[i] else np.nan for i in Q.index]
    D["p2t_0610"] = (100 * (pd.Series(tr2, index=Q.index) / Q[pk2].max(1) - 1)).where(full)
    D["drop_energy"] = ((D.sh_mining07 > 5) | (D.shale == 1)).astype(float)
    D = D.drop(columns=qc)
    return D
Fraw = derive(F.join(BEAV, how="left"))
Fb = to_bea(F)
Fb = Fb.join(BEAV, how="left")
Fb = derive(Fb); Fb.index.name = "fips"
Fraw.to_csv(f"{C}/frame_county2007.csv"); Fb.to_csv(f"{C}/frame_bea.csv")
print("raw", Fraw.shape, "bea", Fb.shape)
print(Fb[["E1", "E2", "E3", "B2", "d_ho", "pct_priv_07_10", "d_pes_07_14", "d_exit_07_19"]].describe().T[["count"]])  # counts only
