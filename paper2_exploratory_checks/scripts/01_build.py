"""Trimmed county build: only the variables the homeownership model and the chapter 9 checks need.
Logic and formulas follow paper2_results/scripts/03_build_frame.py (repo commit 2fbbbde); QCEW, FDIC, IRS and EIA inputs are left out.
Usage: python3 01_build.py RAW_DIR OUT_DIR"""
import os
import glob, re, sys, zipfile, ast, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
R, O = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
src = open(f"{REPO}/paper2_results/scripts/03_build_frame.py").read()
RECODE = ast.literal_eval(re.search(r"RECODE = (\{.*?\})", src).group(1))
BEA = ast.literal_eval(re.search(r"^BEA = (\{.*?\]\})", src, re.S | re.M).group(1))
TOBEA = {c: k for k, v in BEA.items() for c in v}
def fx(s): s = str(s).strip().strip('"').zfill(5); return RECODE.get(s, s)
def num(s): return pd.to_numeric(s, errors="coerce")
def sumfx(df, cols):
    df = df.copy(); df["fips"] = df.fips.map(fx); return df.groupby("fips")[cols].sum(min_count=1)

c = pd.read_csv(zipfile.ZipFile(f"{R}/cbp07co.zip").open("Cbp07co.txt"), dtype=str, usecols=["fipstate", "fipscty", "naics", "est"])
c = c[(c.fipscty != "999") & (c.fipstate.astype(int) <= 56)]; c["fips"] = (c.fipstate + c.fipscty).map(fx)
F = pd.DataFrame(index=pd.Index(sorted(c[c.naics == "------"].fips.unique()), name="fips"))
def put(s, n): F[n] = s.reindex(F.index)
ret = c[c.naics == "44----"].copy(); ret["est"] = num(ret.est); put(sumfx(ret, ["est"]).est, "retail_est_07"); F["retail_est_07"] = F.retail_est_07.fillna(0)

s = pd.read_excel(f"{R}/susb_county_totals_2008.xls", header=None, skiprows=6, dtype=str)[[0, 2, 4, 6]].dropna(); s.columns = ["st", "cty", "size", "estab"]
s = s[s.st.str.strip().str.fullmatch(r"\d+") & s.cty.str.strip().str.fullmatch(r"\d+")]
s["fips"] = s.st.str.strip().str.zfill(2) + s.cty.str.strip().str.zfill(3); s = s[~s.fips.str.endswith("000")]
lab = s["size"].str.replace(r"\s+", "", regex=True)
s["k"] = np.where(lab.str.contains("Total"), "tot", np.where(lab.str.contains("<500"), "lt500", np.where(lab.str.contains(r"500\+"), "ge500", "other")))
s["estab"] = num(s.estab); p = s[s.k != "other"].pivot_table(index="fips", columns="k", values="estab", aggfunc="sum")
if "lt500" not in p: p["lt500"] = p.tot - p.ge500.fillna(0)
p = sumfx(p.reset_index(), ["tot", "lt500"]); put(p.lt500, "susb_lt500"); put(p.tot, "susb_tot")

pt = pd.read_csv(f"{R}/co-est00int-tot.csv", dtype=str, encoding="latin1"); pt = pt[pt.SUMLEV == "50"]
pt["fips"] = pt.STATE.str.zfill(2) + pt.COUNTY.str.zfill(3); pt["pop07"] = num(pt.POPESTIMATE2007); pt["pop00"] = num(pt.POPESTIMATE2000)
pt = sumfx(pt, ["pop07", "pop00"]); put(pt.pop07, "pop07"); put(pt.pop00, "pop00")
ag = pd.read_csv(f"{R}/co-est00int-agesex-5yr.csv", dtype=str, encoding="latin1")
ag = ag[(ag.SUMLEV == "050") & (ag.SEX == "0")]; ag["fips"] = ag.STATE + ag.COUNTY; ag["p"] = num(ag.POPESTIMATE2007); ag["g"] = ag.AGEGRP.astype(int)
a0 = ag[ag.g == 0].groupby("fips").p.sum(); a65 = ag[ag.g >= 14].groupby("fips").p.sum()
a = sumfx(pd.DataFrame({"fips": a0.index, "p65_07": a65.reindex(a0.index).values, "pall_07": a0.values}), ["p65_07", "pall_07"])
for k in a: put(a[k], k)
c22 = pd.read_csv(f"{R}/cc-est2022-agesex-all.csv", dtype=str, encoding="latin1"); c22 = c22[(c22.SUMLEV == "050") & (c22.YEAR == "4")]
c22["fips"] = c22.STATE + c22.COUNTY; c22["p65_22"] = num(c22.AGE65PLUS_TOT); c22["pall_22"] = num(c22.POPESTIMATE)
c22 = sumfx(c22, ["p65_22", "pall_22"])
for k in c22: put(c22[k], k)

gz = pd.read_csv(f"{R}/gaz/Gaz_counties_national.txt", sep="\t", dtype=str, encoding="latin1"); gz.columns = [x.strip() for x in gz.columns]
gz["fips"] = gz.GEOID.map(fx); gz["a"] = num(gz.ALAND_SQMI); put(gz.groupby("fips").a.sum(), "aland")
ru = pd.read_excel(f"{R}/rucc2003.xls", dtype=str); ru = ru.rename(columns={ru.columns[0]: "fips"}); rc = [x for x in ru if "2003 Rural" in x][0]
ru["fips"] = ru.fips.map(fx); put(num(ru.drop_duplicates("fips").set_index("fips")[rc]), "rucc03")
cb = pd.read_excel(f"{R}/cbsa_2007_list3.xls", header=3, dtype=str); cb = cb[cb["Level of CBSA"].str.contains("Metropolitan", na=False)]
cb["fips"] = cb.FIPS.str.zfill(5).map(fx); put(cb.drop_duplicates("fips").set_index("fips")["CBSA Code"], "cbsa07")

geo = {}
for l in open(f"{R}/sf1/usgeo.uf1", encoding="latin1"):
    if l[8:11] == "050" and l[11:13] == "00": geo[l[18:25]] = l[29:31] + l[31:34]
def seg(fn, idx, nm):
    out = {}
    for l in open(fn):
        k = l.split(",", 5)[4]
        if k in geo: f = l.rstrip("\n").split(","); out[geo[k]] = [float(f[i]) for i in idx]
    return pd.DataFrame.from_dict(out, orient="index", columns=nm)
sf = seg(f"{R}/sf1/us00037.uf1", [5, 15, 16, 22], ["hu00", "occ00", "own00", "seas00"]).join(seg(f"{R}/sf1/us00001.uf1", [83, 87], ["p4tot00", "nhw00"]))
sf = sumfx(sf.reset_index().rename(columns={"index": "fips"}), list(sf.columns))
for k in sf: put(sf[k], k)
ed = pd.read_csv(f"{R}/ers_education.csv", encoding="latin1", dtype={"FIPS Code": str}); ed["fips"] = ed["FIPS Code"].str.zfill(5); ed["Value"] = num(ed.Value)
cats = ["Less than high school graduate, 2000", "High school graduate (or equivalency), 2000", "Some college or associate degree, 2000", "Bachelor's degree or higher, 2000"]
e = ed[ed.Attribute.isin(cats)].pivot_table(index="fips", columns="Attribute", values="Value", aggfunc="first")
e = sumfx(pd.DataFrame({"fips": e.index, "ba00_n": e[cats[3]].values, "ad25_00": e[cats].sum(axis=1, min_count=4).values}), ["ba00_n", "ad25_00"])
for k in e: put(e[k], k)
h = pd.read_excel(f"{R}/fhfa_hpi_at_county.xlsx", header=5, dtype={"FIPS code": str}); h["fips"] = h["FIPS code"].str.zfill(5); h["HPI"] = num(h.HPI)
hp = h.pivot_table(index="fips", columns="Year", values="HPI", aggfunc="first"); put(100 * (hp[2006] / hp[2000] - 1), "hpi_g")
F.loc[F.index.str.startswith("09"), "hpi_g"] = np.nan

U18 = [3, 4, 5, 6, 27, 28, 29, 30]
BANDS = {"1534": [3, 4], "3544": [5], "4554": [6], "5564": [7, 8], "65p": [9, 10, 11]}  # B25007 owner cells; renter cells are +10
ho = [f"{t}{b}" for b in BANDS for t in ("o", "h")]
def bands(cell, y): return {f"{t}{b}_{y}": sum(cell(i) for i in v) + (sum(cell(i + 10) for i in v) if t == "h" else 0) for b, v in BANDS.items() for t in ("o", "h")}
out = []
for g in sorted(glob.glob(f"{R}/acs09/g_*.txt")):
    ab = g[-6:-4]; g9 = {}
    for l in open(g, encoding="latin1"):
        if l[8:11] == "050" and l[11:13] == "00": g9[l[13:20]] = l[25:30]
    def seq(q):
        z = zipfile.ZipFile(f"{R}/acs09/{ab}_{q}.zip"); nm = [x for x in z.namelist() if x.startswith("e")][0]
        t = pd.read_csv(z.open(nm), header=None, dtype=str); t = t[t[5].isin(g9)]; return t.set_index(t[5].map(g9))
    e96, e10, e11 = seq("0096"), seq("0010"), seq("0011")
    d = {"occ09": num(e96[10]), "own09": num(e96[11]), "occ09_b": num(e96[61]), "pop_acs09": num(e10[6]), "u18_09": sum(num(e10[5 + i]) for i in U18), "medage09": num(e11[161])}
    d.update(bands(lambda i: num(e96[60 + i]), "09")); out.append(pd.DataFrame(d))
A9 = pd.concat(out); A9.index.name = "fips"
assert (A9.occ09 == A9.occ09_b).mean() > .99, "B25007 total does not match B25003"
assert np.allclose(A9[[f"h{b}_09" for b in BANDS]].sum(axis=1), A9.occ09), "householder bands do not add up"
A9["adults09"] = A9.pop_acs09 - A9.u18_09; A9["medage_x"] = A9.medage09 * A9.pop_acs09
A9 = sumfx(A9.reset_index(), [x for x in A9 if x not in ("medage09", "occ09_b", "u18_09")])
for k in A9: put(A9[k], k)
def tb(t):
    d = pd.read_csv(f"{R}/acs22_{t}.dat", sep="|", dtype=str); d = d[d.GEO_ID.str.startswith("0500000US")]; d.index = d.GEO_ID.str[-5:]; return d
b3, b1, b7 = tb("b25003"), tb("b01001"), tb("b25007")
A22 = pd.DataFrame({"occ22": num(b3.B25003_E001), "own22": num(b3.B25003_E002), "adults22": num(b1.B01001_E001) - sum(num(b1[f"B01001_E{i:03d}"]) for i in U18),
                    **bands(lambda i: num(b7[f"B25007_E{i:03d}"]), "22")})
assert np.allclose(A22[[f"h{b}_22" for b in BANDS]].sum(axis=1), A22.occ22)
A22.index.name = "fips"; A22 = sumfx(A22.reset_index(), list(A22))
for k in A22: put(A22[k], k); F.loc[F.index.str.startswith("09"), k] = np.nan

z = zipfile.ZipFile(f"{R}/bea/CAINC4.zip")
b = pd.read_csv(z.open("CAINC4__ALL_AREAS_1969_2025.csv"), encoding="latin1", dtype=str, usecols=["GeoFIPS", "LineCode", "2007"])
b["fips"] = b.GeoFIPS.str.strip().str.strip('"').str.strip(); b = b[(b.LineCode.astype(str).str.strip() == "30") & ~b.fips.str.endswith("000")]
pcpi = num(b.drop_duplicates("fips").set_index("fips")["2007"])

S5 = pd.read_excel(f"{R}/soccap_97_05_09.xlsx", sheet_name=None, dtype=str)
g5 = ["relig05", "civic05", "bus05", "pol05", "prof05", "labor05", "bowl05", "fitns05", "golf05", "sport05"]
s5 = S5["2005"].copy(); s5["n05"] = s5[g5].apply(num).sum(axis=1); s5["scpop05"] = num(s5.pop05); s5["sk05_x"] = num(s5.sk05) * s5.scpop05
print("max gap, my associations per 1,000 vs Penn State's assn05:", (1000 * s5.n05 / s5.scpop05 - num(s5.assn05)).abs().max())
s9 = S5["2009"].copy(); s9["scpop09"] = num(s9.pop09); s9["sk09_x"] = num(s9.sk09) * s9.scpop09
s5, s9 = sumfx(s5, ["n05", "scpop05", "sk05_x"]), sumfx(s9, ["scpop09", "sk09_x"])
for d in (s5, s9):
    for k in d: put(d[k], k)

# aggregate to the BEA scheme (strict: missing if any part is missing)
FIRST = ["rucc03", "cbsa07"]; unit = pd.Series([TOBEA.get(f, f) for f in F.index], index=F.index)
cols = [k for k in F if k not in FIRST + ["hpi_g"]]; G = F[cols].groupby(unit)
D = G.sum(min_count=1).mask(F[cols].isna().groupby(unit).any())
lead = F.assign(u=unit, q=F.pop07.fillna(0)).sort_values("q", ascending=False).groupby("u").head(1).set_index("u")
for k in FIRST: D[k] = lead[k].reindex(D.index)
w = F.occ00.where(F.hpi_g.notna()); D["hpi_g"] = (F.hpi_g * w).groupby(unit).sum(min_count=1) / w.groupby(unit).sum(min_count=1)
D["pcpi07"] = pcpi.reindex(D.index); D["state"] = D.index.str[:2]

D["E1"] = 100 * D.susb_lt500 / D.susb_tot; D["ba00"] = 100 * D.ba00_n / D.ad25_00
D["ln_pop07"] = np.log(D.pop07); D["ln_dens07"] = np.log(D.pop07 / D.aland); D["ln_retail_pc07"] = np.log(D.retail_est_07.where(D.retail_est_07 > 0) / D.pop07)
D["pct65_07"] = 100 * D.p65_07 / D.pall_07; D["pct65_22"] = 100 * D.p65_22 / D.pall_22; D["d_pct65"] = D.pct65_22 - D.pct65_07
D["nhwhite00"] = 100 * D.nhw00 / D.p4tot00; D["seasonal00"] = 100 * D.seas00 / D.hu00
D["hpi_miss"] = D.hpi_g.isna().astype(float); D["hpi0006"] = D.hpi_g.fillna(0); D["popg0007"] = 100 * (D.pop07 / D.pop00 - 1)
D["ho09"] = 100 * D.own09 / D.occ09; D["d_ho"] = 100 * D.own22 / D.occ22 - D.ho09
D["opa09"] = 100 * D.own09 / D.adults09; D["d_opa"] = 100 * D.own22 / D.adults22 - D.opa09
D["medage09"] = D.medage_x / D.pop_acs09; D["nonmetro"] = (D.rucc03 >= 4).astype(float); D["p65xnm"] = D.pct65_07 * D.nonmetro
mix = within = 0
for k in BANDS:
    s0, s1 = D[f"h{k}_09"] / D.occ09, D[f"h{k}_22"] / D.occ22; r0, r1 = D[f"o{k}_09"] / D[f"h{k}_09"], D[f"o{k}_22"] / D[f"h{k}_22"]
    D[f"hs{k}"] = 100 * s0; mix = mix + 100 * (s1 - s0) * (r0 + r1) / 2; within = within + 100 * (r1 - r0) * (s0 + s1) / 2
D["mix"], D["within"] = mix, within
D["assn05"] = 1000 * D.n05 / D.scpop05; D["sk05"] = D.sk05_x / D.scpop05; D["sk09"] = D.sk09_x / D.scpop09
D.index.name = "fips"; D.to_csv(f"{O}/county_frame.csv"); print(D.shape); print(D[["E1", "d_ho", "d_opa", "medage09", "mix", "assn05", "sk05", "sk09"]].describe().T[["count"]])
