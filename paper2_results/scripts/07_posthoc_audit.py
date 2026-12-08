"""POST-HOC (after results and referee audit, 2026-12-08 ~04:30Z): robustness and diagnostics requested by audit M2/M3.
Does NOT alter any confirmatory estimate. Writes output/T8_posthoc_audit.csv and output/T8_weight_concentration.json."""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "analysis/scripts"); from estlib import ols
D = pd.read_csv("analysis/clean/frame_bea.csv", index_col=0, low_memory=False); D.index = D.index.astype(str).str.zfill(5)
D["state"] = D.index.str[:2]; D = D[D.state != "09"].copy()
for k in range(1, 10): D[f"rucc_{k}"] = (D.rucc03 == k).astype(float)
RUCC = [f"rucc_{k}" for k in range(2, 10)]
BASE = RUCC + ["ba00", "pcpi07", "ln_pop07", "ln_dens07", "ln_retail_pc07", "pct65_07", "nhwhite00", "seasonal00", "hpi0006", "hpi_miss"]
IND = ["sh_constr07", "sh_manuf07", "sh_mining07", "qcew_constr_07_supp", "qcew_manuf_07_supp", "qcew_mining_07_supp"]
BCTRL = BASE + ["bartik_07_10"] + IND
D["ln_qcew_priv07"] = np.log(D.qcew_priv_07.where(D.qcew_priv_07 > 0))
D["emp_pop07"] = 100 * D.qcew_priv_07 / D.pop07
rows = []
def run(lbl, ctrls, extra_cols=()):
    cols = ["pct_priv_07_10", "E2", "pop07", "state"] + ctrls
    S = D.dropna(subset=cols).copy(); sd = S.E2.std(); S["_z"] = (S.E2 - S.E2.mean()) / sd
    r = ols(S, "pct_priv_07_10", "_z", ctrls, "pop07")
    rows.append(dict(study="B", family="robustness (POST-HOC, after results; audit M2)", label=lbl, beta=r["beta"], se=r["se"],
                     ci95_lo=r["ci95"][0], ci95_hi=r["ci95"][1], n=r["n"], sd_exposure=sd)); return S
S0 = run("HB1 primary specification (reference, reproduced)", BCTRL)
run("HB1 + ln 2007 QCEW private employment (baseline-level analog)", BCTRL + ["ln_qcew_priv07"])
run("HB1 + 2007 QCEW private employment per 100 residents", BCTRL + ["emp_pop07"])
pd.DataFrame(rows).to_csv("analysis/output/T8_posthoc_audit.csv", index=False)
w = S0.pop07
DB = pd.read_csv("analysis/clean/frame_bea.csv", index_col=0, low_memory=False)  # same top-50 rule as 04_estimate.py
cb = DB[DB.cbsa07.notna()].groupby("cbsa07").pop07.sum().sort_values(ascending=False); top50 = set(cb.index[:50].astype(str))
flag = S0.cbsa07.astype(str).isin(top50).astype(float); tcol = ["cbsa07 in top-50 by 2007 pop (as 04_estimate.py)"]
out = dict(n=int(len(S0)), kish_effective_n=float(w.sum() ** 2 / (w ** 2).sum()),
           weight_share_top10_counties=float(w.nlargest(10).sum() / w.sum()),
           top50_flag_column=tcol[0] if tcol else None,
           weight_share_top50_cbsa=float((w * flag).sum() / w.sum()) if tcol else None, n_top50_units=int(flag.sum()) if tcol else None,
           corr_ln_qcew_priv07_ln_pop07=float(S0[["ln_pop07"]].join(np.log(D.qcew_priv_07)).corr().iloc[0, 1]))
json.dump(out, open("analysis/output/T8_weight_concentration.json", "w"), indent=1)
print(pd.DataFrame(rows).round(4).to_string()); print(out)
