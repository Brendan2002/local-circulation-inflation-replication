"""POST-HOC (referee 3.7b): individual-level HPS model for Study 1. Expense difficulty (somewhat/very difficult) on
state proxy x post, individual controls (income bracket, age group, race/ethnicity, education, tenure, household size),
state FE, week FE, survey weights (PWEIGHT), state-clustered SEs. Not pre-specified."""
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from pathlib import Path
R = Path(__file__).resolve().parents[1]; S1 = R.parents[1]/"analysis"
m = pd.read_csv(R/"raw"/"hps_micro_wk34_39_46_52.csv.gz")
m = m[m.EXPNS_DIF > 0].copy()
m["y"] = 100*m.EXPNS_DIF.isin([3, 4]); m["y_very"] = 100*(m.EXPNS_DIF == 4)
m["post"] = (m.WEEK >= 46).astype(float)
yr = np.where(m.WEEK >= 46, 2022, 2021); age = yr - m.TBIRTH_YEAR
m["agegrp"] = pd.cut(age, [0, 29, 39, 49, 64, 74, 200], labels=["18-29", "30-39", "40-49", "50-64", "65-74", "75+"]).astype(str)
m["inc"] = m.INCOME.where(m.INCOME > 0, 0).astype(int).astype(str)          # 0 = not reported
m["race"] = np.where(m.RHISPANIC == 2, "hisp", m.RRACE.astype(str))
m["educ"] = m.EEDUC.astype(int).astype(str)
m["ten"] = m.TENURE.where(m.TENURE > 0, 0).astype(int).astype(str)
m["hh"] = m.THHLD_NUMPER.clip(upper=6).astype(int).astype(str)
m["fem"] = (m.EGENID_BIRTH == 2).astype(float)
st = pd.read_csv(S1/"clean"/"state_analysis_dataset.csv")
PROX = ["weak_circ_index", "sh_lt20_all", "sh_lt500_all", "sh_lt20_retail", "sh_lt500_retail", "nonemp_per1k", "sh_gm_retail", "sh_wcs_retail"]
SIGN = {"weak_circ_index": "+", "sh_lt20_all": "-", "sh_lt500_all": "-", "sh_lt20_retail": "-", "sh_lt500_retail": "-", "nonemp_per1k": "-", "sh_gm_retail": "+", "sh_wcs_retail": "+"}
SCTRL = ["med_hh_inc", "poverty", "urban", "unemp2019", "cost_burden"]
for p in PROX: st[p + "_z"] = (st[p] - st[p].mean())/st[p].std()
m = m.merge(st[["state_fips", "region"] + [p + "_z" for p in PROX] + SCTRL], left_on="EST_ST", right_on="state_fips")
m["w"] = m.PWEIGHT/m.groupby("WEEK").PWEIGHT.transform("mean")
print("N persons:", len(m), "states:", m.state_fips.nunique())
IND = ["agegrp", "inc", "race", "educ", "ten", "hh"]
D_ind = pd.get_dummies(m[IND], drop_first=True).astype(float); D_ind["fem"] = m.fem
D_indpost = D_ind.mul(m.post, axis=0).add_suffix("_xpost")
D_st = pd.get_dummies(m.state_fips.astype(str), prefix="s", drop_first=True).astype(float)
D_wk = pd.get_dummies(m.WEEK.astype(str), prefix="wk", drop_first=True).astype(float)
sc = m[SCTRL].apply(lambda s: (s - s.mean())/s.std())
D_scpost = sc.mul(m.post, axis=0).add_suffix("_xpost").join(pd.get_dummies(m.region, prefix="reg", drop_first=True).astype(float).mul(m.post, axis=0).add_suffix("_xpost"))
g = m.state_fips.to_numpy(); G = len(np.unique(g)); sw = np.sqrt(m.w.to_numpy())
def wls(y, X, j):
    Xa = np.column_stack([np.ones(len(y)), X]); Xw = Xa*sw[:, None]; yw = y*sw
    b, *_ = np.linalg.lstsq(Xw, yw, rcond=None); e = yw - Xw @ b
    A = np.linalg.pinv(Xw.T @ Xw); S = Xw*e[:, None]
    meat = sum(np.outer(S[g == c].sum(0), S[g == c].sum(0)) for c in np.unique(g))
    n, k = Xa.shape; V = G/(G-1)*(n-1)/(n-k)*A @ meat @ A
    return b[j+1], np.sqrt(V[j+1, j+1])
rows = []
for yv in ["y", "y_very"]:
    for p in PROX:
        x = (m[p + "_z"]*m.post).to_numpy()
        specs = {"A: state FE + week FE (no indiv. controls)": [D_st, D_wk],
                 "B: + individual controls (and x post)": [D_st, D_wk, D_ind, D_indpost],
                 "C: B + state SES x post + region x post (S4 analog)": [D_st, D_wk, D_ind, D_indpost, D_scpost]}
        for sn, blocks in specs.items():
            X = np.column_stack([x] + [b.to_numpy() for b in blocks])
            b, se = wls(m[yv].to_numpy(float), X, 0)
            rows.append(dict(outcome=yv, proxy=p, hyp_sign=SIGN[p], spec=sn, beta=b, se=se, p=2*stats.t.sf(abs(b/se), G-1), n=len(m), G=G))
            print(yv, p, sn[:2], round(b, 3), round(se, 3), flush=True)
r = pd.DataFrame(rows)
r["p_holm"] = np.nan
for k, gg in r.groupby(["outcome", "spec"]): r.loc[gg.index, "p_holm"] = multipletests(gg.p, method="holm")[1]
# state-level S4 comparison from Study 1
r.to_csv(R/"output"/"rev_hps_individual.csv", index=False)
print(r.round(3).to_string())
