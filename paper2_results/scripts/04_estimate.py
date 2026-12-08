"""Paper 2, Studies A and B: confirmatory family, secondaries, TOST, robustness, placebos, inference variants,
Oster, descriptives and Appendix C, exactly per analysis_plan_v3_FROZEN.md (deviations in paper2/DEVIATIONS.md).
Run from paper2/:  python3 analysis/scripts/04_estimate.py"""
import json, sys, warnings
import numpy as np, pandas as pd
sys.path.insert(0, "analysis/scripts")
from estlib import ols, se_twoway, se_conley, wild_boot_p, tsls, tost, holm, oster
warnings.filterwarnings("ignore")
O = "analysis/output"
def load(p):
    D = pd.read_csv(p, index_col=0, low_memory=False); D.index = D.index.astype(str).str.zfill(5)
    D["state"] = D.index.str[:2]; return D
DB = load("analysis/clean/frame_bea.csv")
DR = load("analysis/clean/frame_county2007.csv")
for D in (DB, DR):
    for k in range(1, 10): D[f"rucc_{k}"] = (D.rucc03 == k).astype(float)
    D["cz2000"] = D.cz2000.astype(str)
RUCC = [f"rucc_{k}" for k in range(2, 10)]
BASE = RUCC + ["ba00", "pcpi07", "ln_pop07", "ln_dens07", "ln_retail_pc07", "pct65_07", "nhwhite00", "seasonal00", "hpi0006", "hpi_miss"]
IND = ["sh_constr07", "sh_manuf07", "sh_mining07", "qcew_constr_07_supp", "qcew_manuf_07_supp", "qcew_mining_07_supp"]
BCTRL = BASE + ["bartik_07_10"] + IND
W = "pop07"
MAIN = lambda D: D[D.state != "09"]  # CT excluded from all main estimates
ROWS = []

def run(D, y, expo, ctrls, weight=W, label="", family="", study="", keep=None, extra=None, ret=False):
    cols = list(dict.fromkeys([y, expo] + ctrls + [W, "state", "lat", "lon", "cz2000"]))
    S = D.dropna(subset=[c for c in cols if c not in ("lat", "lon", "cz2000")]).copy()
    if keep is not None: S = S[keep(S)]
    for c in ctrls:  # drop constant controls in this sample (e.g. hpi_miss in complete-case)
        if S[c].std() == 0: ctrls = [x for x in ctrls if x != c]
    sd = S[expo].std(); S["_z"] = (S[expo] - S[expo].mean()) / sd
    r = ols(S, y, "_z", ctrls, weight)
    row = dict(study=study, family=family, label=label, outcome=y, exposure=expo, weight=weight or "none",
               beta=r["beta"], se=r["se"], ci95_lo=r["ci95"][0], ci95_hi=r["ci95"][1], ci90_lo=r["ci90"][0], ci90_hi=r["ci90"][1],
               p=r["p"], n=r["n"], clusters=r["G"], sd_exposure=sd, beta_per10pts=r["beta"] * 10 / sd, r2=r["r2"])
    if extra: row.update(extra)
    ROWS.append(row)
    return (row, r, S) if ret else row

# =========================== CONFIRMATORY ===========================
A = MAIN(DB); Bd = MAIN(DB)
ha1, rA, SA = run(A, "d_ho", "E1", BASE + ["ho09"], label="HA1 primary (pop-weighted, baseline level)", family="confirmatory", study="A", ret=True)
hb1, rB, SB = run(Bd, "pct_priv_07_10", "E2", BCTRL, label="HB1 primary (pop-weighted, with Bartik)", family="confirmatory", study="B", ret=True)
pc = holm([ha1["p"], hb1["p"]])
conf = []
for h, r_, S_, m, nm, y, e, ct in [(ha1, rA, SA, 0.5, "HA1", "d_ho", "E1", BASE + ["ho09"]), (hb1, rB, SB, 0.5, "HB1", "pct_priv_07_10", "E2", BCTRL)]:
    t = tost(r_, m); h["p_holm"] = pc[0] if nm == "HA1" else pc[1]; h.update({f"tost_{k}": v for k, v in t.items()})
    if nm == "HB1":
        t2 = tost(r_, 1.0); h.update({"tost_lenient_margin": 1.0, "tost_lenient_p": t2["p_tost"], "tost_lenient_equivalent": t2["equivalent"]})
    S_ = S_.copy(); S_["_z"] = (S_[e] - S_[e].mean()) / S_[e].std()
    wb, _ = wild_boot_p(S_, y, "_z", ct, W, B=9999)
    tw, _ = se_twoway(r_, S_)
    h.update({"wild_boot_p": wb, "se_twoway_state_cz": tw, "se_conley100": se_conley(r_, S_, 100),
              "se_conley200": se_conley(r_, S_, 200), "se_conley400": se_conley(r_, S_, 400),
              "margin_per10pts": m * 10 / h["sd_exposure"]})
    conf.append(h)
pd.DataFrame(conf).to_csv(f"{O}/T1_confirmatory.csv", index=False)
print(pd.DataFrame(conf)[["label", "beta", "se", "p", "p_holm", "tost_equivalent", "n"]].to_string())

# =========================== CONFIRMATORY VARIANTS (robustness; sign/CI only) ===========================
def variantsA(y="d_ho", base="ho09", expo="E1", inst="ho00", fam="robustness"):
    run(A, y, expo, BASE + [base], weight=None, label="unweighted", family=fam, study="A")
    run(A, y, expo, BASE, label="no baseline level", family=fam, study="A")
    run(A, y, expo, BASE, weight=None, label="no baseline level, unweighted", family=fam, study="A")
    S = A.dropna(subset=[y, expo, base, inst, W] + BASE).copy(); sd = S[expo].std(); S["_z"] = (S[expo] - S[expo].mean()) / sd
    for wt, lb in [(W, "baseline IV by Census 2000 homeownership (2SLS)"), (None, "baseline IV by Census 2000 homeownership (2SLS), unweighted")]:
        r = tsls(S, y, "_z", BASE, base, inst, wt)
        ROWS.append(dict(study="A", family=fam, label=lb, outcome=y, exposure=expo, weight=wt or "none", beta=r["beta"], se=r["se"],
                         ci95_lo=r["ci95"][0], ci95_hi=r["ci95"][1], ci90_lo=r["ci90"][0], ci90_hi=r["ci90"][1], p=r["p"], n=r["n"],
                         clusters=r["G"], sd_exposure=sd, beta_per10pts=r["beta"] * 10 / sd, first_stage_F=r["fs_F"]))
    nopc = [c for c in BASE if c != "pcpi07"]
    run(A, y, expo, nopc + [base], label="without 2007 per-capita income", family=fam, study="A")
    run(A, y, expo, [c for c in BASE if c not in ("hpi0006", "hpi_miss")] + ["hpi_g_2000_2006", base], label="HPI complete-case", family=fam, study="A")
variantsA()
run(Bd, "pct_priv_07_10", "E2", BASE + IND, label="without Bartik", family="robustness", study="B")
run(Bd, "pct_priv_07_10", "E2", BCTRL, weight=None, label="unweighted", family="robustness", study="B")
run(Bd, "pct_priv_07_10", "E2", BASE + IND, weight=None, label="without Bartik, unweighted", family="robustness", study="B")
run(Bd, "pct_priv_07_10", "E2", [c for c in BCTRL if c != "pcpi07"], label="without 2007 per-capita income", family="robustness", study="B")
run(Bd, "pct_priv_07_10", "E2", [c for c in BCTRL if c not in ("hpi0006", "hpi_miss")] + ["hpi_g_2000_2006"], label="HPI complete-case", family="robustness", study="B")

# =========================== SECONDARY FAMILIES ===========================
secA = [("d_ihs_nfpi_pc", "ihs_nfpi_pc07", 2.0, "H2a: d IHS nonfarm proprietors' income per capita 2007-22 (x100)"),
        ("d_pes_07_14", "pes07", None, "Proprietors' employment share 2007-14 (pp)"),
        ("d_exit_07_19", "exit07", None, "Establishment exit rate 2007-19 (pp)"),
        ("d_ln_apps", "ln_apps07", 2.0, "d ln business applications 2007-22 (x100)")]
nm = pd.read_csv(f"{O}/national_margins.csv").set_index("outcome").margin_25pct
marg = {"d_pes_07_14": nm["prop_emp_share_2007_14"], "d_exit_07_19": nm["exit_rate_2007_19"],
        "d_pes_07_22": nm["prop_emp_share_2007_22"], "d_exit_07_22": nm["exit_rate_2007_22"]}
for D in (A,):
    D["d_ihs_nfpi_pc"] = 100 * D["d_ihs_nfpi_pc"]; D["ihs_nfpi_pc07"] = 100 * D["ihs_nfpi_pc07"]
sec = []
for y, b0, m, lb in secA:
    row, r_, _ = run(A, y, "E1", BASE + [b0], label=lb, family="secondary A", study="A", ret=True)
    row.update({f"tost_{k}": v for k, v in tost(r_, m if m else marg[y]).items()}); sec.append(row)
ph = holm([s["p"] for s in sec])
for s, p in zip(sec, ph): s["p_holm_within"] = p
secB = []
row, r_, _ = run(Bd, "pct_priv_10_14", "E2", BASE + ["bartik_10_14"] + IND, label="Recovery 2010-14 (% change, QCEW private)", family="secondary B", study="B", ret=True)
row.update({f"tost_{k}": v for k, v in tost(r_, 0.5).items()}); secB.append(row)
row, r_, _ = run(Bd, "pct_priv_07_10", "B2", BCTRL + ["B2_large"], label="B2 community-bank branches per 10k as exposure (2007-10)", family="secondary B", study="B", ret=True)
row.update({f"tost_{k}": v for k, v in tost(r_, 0.5).items()}); secB.append(row)
for s, p in zip(secB, holm([s["p"] for s in secB])): s["p_holm_within"] = p
pd.DataFrame(sec + secB).to_csv(f"{O}/T2_secondary.csv", index=False)
# also-reported windows (not in Holm families)
for y, b0, lb in [("d_pes_07_22", "pes07", "Proprietors' employment share 2007-22 (also reported)"), ("d_exit_07_22", "exit07", "Exit rate 2007-22 (also reported)")]:
    row, r_, _ = run(A, y, "E1", BASE + [b0], label=lb, family="secondary A (also reported)", study="A", ret=True)
    row.update({f"tost_{k}": v for k, v in tost(r_, marg[y]).items()})
run(Bd, "pct_priv_07_10", "B2_lt10b", BCTRL + ["B2_ge10b"], label="B2 check: branches of banks with assets < $10B", family="secondary B (check)", study="B")
run(A, "d_nes_exgig_pc", "E1", BASE + ["nes_exgig_pc07"], label="Gig robustness: nonemployers excl. NAICS 4853/492 per 100 residents 2007-22", family="robustness", study="A")
# companion
row, r_, _ = run(A, "d_lnval_hh", "E1", BASE + ["lnval_hh09"], label="Companion: d ln aggregate owner-occupied value per household (x100)", family="companion", study="A", ret=True)
row.update({f"tost_{k}": v for k, v in tost(r_, 2.0).items()})

# =========================== ROBUSTNESS (both confirmatory) ===========================
cb = DB[DB.cbsa07.notna()].groupby("cbsa07").pop07.sum().sort_values(ascending=False)
top50 = set(cb.index[:50].astype(str)); 
for D in (A, Bd): D["top50"] = D.cbsa07.astype(str).isin(top50)
specs = {"A": (A, "d_ho", "E1", BASE + ["ho09"]), "B": (Bd, "pct_priv_07_10", "E2", BCTRL)}
for st, (D, y, e, ct) in specs.items():
    run(D, y, e, ct, label="drop top-50 2007 CBSAs", family="robustness", study=st, keep=lambda S: ~S.top50)
    run(D, y, e, ct + ["popg0007"], label="add population growth 2000-07", family="robustness", study=st)
    run(D, y, e, ct, label="drop energy counties (NAICS 21 share >5% or shale centroid)", family="robustness", study=st, keep=lambda S: S.drop_energy == 0)
    if st == "A": run(D, y, e, ct + ["sh_mining07", "qcew_mining_07_supp"], label="control for NAICS 21 share", family="robustness", study=st)
alts = {"A": ["E1pre", "E2", "E2avg0507", "E3"], "B": ["E1pre", "E1", "E2avg0507", "E3", "B3"]}
for st, ex in alts.items():
    D, y, e, ct = specs[st]
    for x in ex: run(D, y, x, ct, label=f"alternative exposure {x}", family="robustness", study=st)
run(A, "d_ho_15_22", "E_ret15", BASE + ["ho15"], label="Paper 1 retail measure (SUSB 2015) on d homeownership 2011-15 -> 2018-22", family="robustness", study="A")
run(A, "d_ho_15_22", "E1", BASE + ["ho15"], label="E1 on d homeownership 2011-15 -> 2018-22 (comparison)", family="robustness", study="A")
# homeownership variants
run(A, "d_ho", "E1", BASE + ["ho09", "d_hhsize"], label="add d average household size", family="robustness", study="A")
run(A, "d_own_per_adult", "E1", BASE + ["own_per_adult09"], label="outcome: d owner-occupied units per 100 adults", family="robustness", study="A")
A["ivw"] = 1 / A.var_d_ho.where(A.var_d_ho > 0)
run(A, "d_ho", "E1", BASE + ["ho09"], weight="ivw", label="inverse-variance weights (ACS MOEs)", family="robustness", study="A", keep=lambda S: S.ivw.notna())
run(A, "d_ho", "E1", BASE + ["ho09"], label="drop counties with pop < 5,000", family="robustness", study="A", keep=lambda S: S.pop07 >= 5000)
run(A, "d_ho23", "E1", BASE + ["ho09"], label="ACS 2019-23 end window", family="robustness", study="A")
run(A, "d_ho", "E1", BASE + ["ho09"], label="Saiz metro subsample, without elasticity", family="robustness", study="A", keep=lambda S: S.saiz_elast.notna())
run(A, "d_ho", "E1", BASE + ["ho09", "saiz_elast"], label="Saiz metro subsample, with elasticity", family="robustness", study="A")
# Study B alternative outcomes / data check
run(Bd, "pct_totemp_07_10", "E2", BCTRL, label="BEA CAEMP25N total employment 2007-10", family="robustness", study="B")
run(Bd, "p2t", "E2", BCTRL, label="peak (2006-08) to trough (2009-12), QCEW quarterly", family="robustness", study="B")
run(Bd, "p2t_0610", "E2", BCTRL, label="peak (2006-10) to post-peak trough (to 2012)", family="robustness", study="B")
run(Bd, "pct_priv_07_10", "E2", BCTRL, label="drop sector-swing flagged counties", family="robustness", study="B", keep=lambda S: S.flag_sector_swing == 0)
# VA scheme: unaggregated 2007 counties
DRm = MAIN(DR)
for D in (DRm,): D["top50"] = False
run(DRm, "d_ho", "E1", BASE + ["ho09"], label="unaggregated 2007 county scheme (VA cities separate)", family="robustness", study="A")
run(DRm, "pct_priv_07_10", "E2", BCTRL, label="unaggregated 2007 county scheme (VA cities separate)", family="robustness", study="B")

# =========================== PLACEBOS ===========================
plac = []
for e in ["E1", "E1_02"]:
    plac.append(run(A, "d_ho_90_00", e, BASE + ["ho90"], label=f"P-A placebo: d homeownership 1990-2000, exposure {e}", family="placebo", study="A"))
for e in ["E2", "E1_02"]:
    plac.append(run(Bd, "pct_priv_02_06", e, BASE + ["bartik_02_06"] + IND, label=f"P-B placebo: % change QCEW private 2002-06, exposure {e}", family="placebo", study="B"))
for p_ in plac:
    main = ha1 if p_["study"] == "A" else hb1
    p_["selection_flag"] = bool(np.sign(p_["beta"]) == np.sign(main["beta"]) and abs(p_["beta"]) >= abs(main["beta"]))
pd.DataFrame(plac).to_csv(f"{O}/T4_placebos.csv", index=False)

# =========================== MARKET SIZE & OSTER ===========================
ms = []
for st, (D, y, e, ct) in specs.items():
    S = D.dropna(subset=[y, e, W] + ct).copy()
    r = ols(S, e, "ln_pop07", RUCC, weight=None)
    ms.append(dict(study=st, exposure=e, r2_logpop_rucc_state=r["r2"]))
    S["_res"] = r["_e"]
    run(S, y, "_res", ct, label=f"exposure residualized on log pop + RUCC within state ({e})", family="robustness", study=st)
    full = ols(S.assign(_z=(S[e] - S[e].mean()) / S[e].std()), y, "_z", ct, W)
    mn = ols(S.assign(_z=(S[e] - S[e].mean()) / S[e].std()), y, "_z", RUCC, W)
    ms[-1].update(oster(full, mn))
pd.DataFrame(ms).to_csv(f"{O}/T5_marketsize_oster.csv", index=False)

# =========================== CT APPENDIX ===========================
ct = DB[DB.state == "09"].copy()
x = pd.read_csv("raw2/ct_cou_to_cousub_crosswalk.txt", sep="|", dtype=str, encoding="utf-8-sig")
x.columns = [c.split("\n")[0].strip('"') for c in x.columns]
t = pd.read_csv("raw/acs22_b25003.dat", sep="|", dtype=str); t = t[t.GEO_ID.str.startswith("0600000US09")]
t["geoid"] = t.GEO_ID.str[-10:]; t = t.merge(x[["NEW_COUSUB_GEOID", "OLD_COUNTYFP"]], left_on="geoid", right_on="NEW_COUSUB_GEOID")
g = t.assign(o=pd.to_numeric(t.B25003_E002), c=pd.to_numeric(t.B25003_E001)).groupby("OLD_COUNTYFP")[["o", "c"]].sum()
g.index = "09" + g.index
DBct = DB.copy(); DBct.loc[g.index, "ho22"] = 100 * g.o / g.c; DBct["d_ho"] = DBct.ho22 - DBct.ho09
for k in range(1, 10): DBct[f"rucc_{k}"] = (DBct.rucc03 == k).astype(float)
run(DBct, "d_ho", "E1", BASE + ["ho09"], label="CT appendix: include CT legacy counties (2022 rebuilt from towns)", family="robustness", study="A")
run(DB, "pct_priv_07_10", "E2", BCTRL, label="CT appendix: include CT legacy counties (QCEW)", family="robustness", study="B")
json.dump({"ct_rebuilt_counties": len(g), "ct_towns_matched": int(len(t))}, open(f"{O}/ct_appendix_note.json", "w"))

# =========================== DESCRIPTIVE (no tests; beta with 95% CI only) ===========================
desc = []
A["d_ln_div_pr"] = 100 * np.log((1000 * A.irs_div22 / A.irs_n22) / (1000 * A.irs_div07 / A.irs_n07))
A["d_ln_int_pr"] = 100 * np.log((1000 * A.irs_int22 / A.irs_n22) / (1000 * A.irs_int07 / A.irs_n07))
for c in ["d_ln_div_pr", "d_ln_int_pr"]:
    v = A[c].replace([np.inf, -np.inf], np.nan); lo, hi = v.quantile([0.01, 0.99]); A[c] = v.clip(lo, hi)
for y, lb, ct_ in [("d_ln_div_pr", "IRS dividends per return, d ln 2007-22 (x100, winsorized 1/99; capitalized = same up to a constant)", BASE),
                   ("d_ln_int_pr", "IRS taxable+exempt interest per return, d ln 2007-22 (x100, winsorized 1/99)", BASE),
                   ("d_pct65", "Mechanism: d % aged 65+, 2007-22", BASE),
                   ("d_hpi0609", "Mechanism: FHFA HPI % change 2006-09 (outcome only)", [c for c in BASE if c not in ("hpi0006", "hpi_miss")]),
                   ("oi_ec_county", "Opportunity Insights economic connectedness (cross-section)", BASE),
                   ("oi_kfr_p25", "Opportunity Insights kfr_pooled_pooled_p25 (cross-section)", BASE)]:
    r = run(A, y, "E1", ct_, label=lb, family="descriptive (no test)", study="A"); r["p"] = np.nan; ROWS[-1]["p"] = np.nan; desc.append(r)
pd.DataFrame(desc).drop(columns=["p"]).to_csv(f"{O}/T6_descriptive.csv", index=False)

# =========================== EXPOSURE PERSISTENCE ===========================
pers = pd.DataFrame([dict(pair="E2 2007 vs E2 2022 (CBP)", r=A[["E2", "E2_22"]].dropna().corr().iloc[0, 1], n=len(A[["E2", "E2_22"]].dropna())),
                     dict(pair="E1 2008 vs E1 2014 (SUSB)", r=A[["E1", "E1_14"]].dropna().corr().iloc[0, 1], n=len(A[["E1", "E1_14"]].dropna()))])
pers.to_csv(f"{O}/T7_exposure_persistence.csv", index=False)

# =========================== APPENDIX C (descriptive; no tests) ===========================
NOTE = "Counts measure presence, not practices or harm."
cats = {"consumer_lending": "522291 Consumer lending", "other_credit_interm": "522390 Other activities related to credit intermediation",
        "other_nondep_credit": "522298 All other nondepository credit intermediation", "beer_wine_liquor": "445310 Beer, wine and liquor stores",
        "drinking_places": "722410 Drinking places (alcoholic beverages)", "other_gambling": "713290 Other gambling industries",
        "commercial_banking": "522110 Commercial banking", "credit_unions": "522130 Credit unions"}
C1, C2 = [], []
AC = A.copy(); AC["pall_22"] = AC.pall_22
for k, lb in list(cats.items()) + [("fdic", "FDIC-insured bank branches (SOD)")]:
    c07 = AC[f"cbp_{k}_07"] if k != "fdic" else AC.fdic_br_all_07
    c22 = AC[f"cbp_{k}_22"] if k != "fdic" else AC.fdic_br_all_22
    ok07, ok22 = c07 >= 3, c22 >= 3
    both = ok07 & ok22 & c22.notna()
    d07 = (1e4 * c07 / AC.pop07).where(ok07); d22 = (1e4 * c22 / AC.pall_22).where(ok22)
    C1.append(dict(category=lb, n_counties=int(c07.notna().sum()), share_ge3_2007=ok07.mean(), share_ge3_2022=ok22[c22.notna()].mean(),
                   n_ge3_both=int(both.sum()), mean_per10k_2007_ge3both=d07[both].mean(), mean_per10k_2022_ge3both=d22[both].mean(),
                   median_per10k_2007_ge3both=d07[both].median(), median_per10k_2022_ge3both=d22[both].median(), note=NOTE))
    AC[f"_d07_{k}"] = d07; AC[f"_i07_{k}"] = ok07.astype(float)
    for y, b0 in [("d_ho", "ho09"), ("d_lnval_hh", "lnval_hh09"), ("d_ihs_nfpi_pc", "ihs_nfpi_pc07"), ("d_pes_07_14", "pes07"), ("d_exit_07_19", "exit07"), ("d_ln_apps", "ln_apps07")]:
        for ex, desc_ in [(f"_d07_{k}", "density per 10k (2007, counties with >=3; per SD)"), (f"_i07_{k}", ">=3 establishments indicator (2007; per SD)")]:
            if AC[ex].notna().sum() < 50 or AC[ex].std() == 0: continue
            r = run(AC, y, ex, BASE + [b0], label=f"Appendix C: {lb}", family="appendix C (descriptive)", study="A")
            ROWS.pop()
            C2.append(dict(category=lb, measure=desc_, outcome=y, beta=r["beta"], ci95_lo=r["ci95_lo"], ci95_hi=r["ci95_hi"], n=r["n"], note=NOTE))
pd.DataFrame(C1).to_csv(f"{O}/TC1_appendixC_presence.csv", index=False)
pd.DataFrame(C2).to_csv(f"{O}/TC2_appendixC_associations.csv", index=False)

# =========================== SAVE ALL ===========================
R = pd.DataFrame(ROWS)
R.loc[R.family.isin(["robustness", "secondary A (also reported)", "secondary B (check)", "descriptive (no test)"]), "p"] = np.nan  # not used for inference
R.to_csv(f"{O}/T_all_estimates.csv", index=False)
# sample N under each scheme
nb = dict(bea_scheme_units=len(DB), bea_units_ex_CT=int((DB.state != "09").sum()), raw_2007_counties=len(DR),
          N_HA1_bea=ha1["n"], N_HB1_bea=hb1["n"],
          N_HA1_raw=int(R[(R.study == "A") & R.label.str.startswith("unaggregated")].n.iloc[0]),
          N_HB1_raw=int(R[(R.study == "B") & R.label.str.startswith("unaggregated")].n.iloc[0]),
          top50_units=int(A.top50.sum()), energy_drop_units=int((A.drop_energy == 1).sum()), shale_units=int((A.shale == 1).sum()),
          peak_0910_flag=int(A.flag_peak_0910.sum()), sector_swing_flag=int(A.flag_sector_swing.sum()), saiz_units=int(A.saiz_elast.notna().sum()))
json.dump(nb, open(f"{O}/sample_counts.json", "w"), indent=1, default=float)
print(json.dumps(nb, indent=1, default=float))
