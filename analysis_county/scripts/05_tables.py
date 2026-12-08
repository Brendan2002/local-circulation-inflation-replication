"""Markdown tables for results.md."""
import numpy as np, pandas as pd
from pathlib import Path
B = Path(__file__).resolve().parents[1]; OUT = B / "output"
res = pd.read_csv(OUT / "all_estimates.csv")
PROX = ["p_retail_local", "p_small_emp", "p_comm_bank", "p_nonemp", "p_neg_dollar", "p_neg_supercenter", "composite"]
fmt = lambda r: f"{r.beta:+.3f} ({r.se:.3f})"
def star(r):
    return "" if np.isnan(r.p_holm) else (" †" if r.p_holm < 0.05 else "")
out = []
# Table 1: primary
m = res[(res.outcome == "d_cc") & (res.spec == "main")].set_index("proxy").loc[PROX]
out.append("### Table 1. Primary outcome: Δ credit-card delinquency (60+), Feb 2022 → Aug 2023, pp per 1 SD more local circulation\n")
out.append("| Proxy | β (SE) | 95% CI | p | Holm p | N |\n|---|---|---|---|---|---|")
for p, r in m.iterrows():
    h = "—" if np.isnan(r.p_holm) else f"{r.p_holm:.3f}"
    out.append(f"| {r.proxy_label} | {fmt(r)} | [{r.ci_lo:+.3f}, {r.ci_hi:+.3f}] | {r.p:.3f} | {h} | {r.n} |")
out.append(f"\nAll models: state FE, controls (log median HH income, poverty, unemployment, %BA+, %<HS, %65+, % people of color, log density, % housing-cost-burdened, RUCC dummies), SEs clustered by state (51). Mean outcome change = +{m.y_mean.iloc[0]:.2f} pp (SD {m.y_sd.iloc[0]:.2f}). H1 predicts β < 0. Holm across the 6 proxies; composite is not part of the Holm family.\n")
# Table 2: all outcomes
OUTS = ["d_cc", "d_auto", "d_coll", "d_cc_22_24", "d_auto_20_23", "d_snap", "d_cc30_placebo", "irpd_g_21_23"]
lab = res.drop_duplicates("outcome").set_index("outcome").outcome_label
out.append("### Table 2. All pre-specified outcomes (main specification). Cell = β (SE); † = Holm p < 0.05 within outcome\n")
hdr = "| Outcome | " + " | ".join(res.drop_duplicates("proxy").set_index("proxy").proxy_label.loc[PROX].str.replace(" [PRIMARY]", "*", regex=False)) + " | N |"
out.append(hdr); out.append("|" + "---|" * (len(PROX) + 2))
for o in OUTS:
    mm = res[(res.outcome == o) & (res.spec == "main")].set_index("proxy").loc[PROX]
    out.append(f"| {lab[o]} | " + " | ".join(fmt(r) + star(r) for _, r in mm.iterrows()) + f" | {mm.n.min()}–{mm.n.max()} |")
mm = res[(res.outcome == "d_coll") & (res.spec == "main+med2202")].set_index("proxy").loc[PROX]
out.append("| S2 + control for Feb-2022 medical-collections share | " + " | ".join(fmt(r) + star(r) for _, r in mm.iterrows()) + f" | {mm.n.min()}–{mm.n.max()} |")
out.append("\nHardship outcomes: H1 predicts negative β. Measured-inflation row: metro counties only (BEA MAIRPD), % growth.\n")
# Table 3: robustness
SPECS = ["main", "R1 no controls, state FE", "R2 controls, no state FE", "R3 + baseline CC level", "R4 population-weighted",
         "R5 pop >= 10,000", "R6 all six jointly", "R8b metro, same sample, no IRPD control", "R8 metro + control IRPD growth 21-23"]
out.append("### Table 3. Primary outcome robustness (β (SE); † = Holm p < 0.05 across 6 proxies within spec)\n")
out.append("| Spec | " + " | ".join(res.drop_duplicates("proxy").set_index("proxy").proxy_label.loc[PROX].str.replace(" [PRIMARY]", "*", regex=False)) + " | N |")
out.append("|" + "---|" * (len(PROX) + 2))
for s in SPECS:
    mm = res[(res.outcome == "d_cc") & (res.spec == s)].set_index("proxy")
    cells = [(fmt(mm.loc[p]) + star(mm.loc[p])) if p in mm.index else "—" for p in PROX]
    out.append(f"| {s} | " + " | ".join(cells) + f" | {mm.n.min()}–{mm.n.max()} |")
r = res[res.spec == "IRPD growth as predictor (metro)"].iloc[0]
out.append(f"\nMeasured inflation as a predictor of the primary outcome (metro counties, state FE + controls): β = {r.beta:+.3f} pp per 1 SD of 2021–23 IRPD growth (SE {r.se:.3f}, p = {r.p:.2f}, N = {r.n}).\n")
iv = pd.read_csv(OUT / "exploratory_bentonville_iv.csv")
out.append("### Table 4. EXPLORATORY: Walmart supercenter density (per 100k, 2006) instrumented by distance from Bentonville\n")
out.append("| State FE | N | First-stage coef (per 100 km) | First-stage F | Reduced form coef (p) | 2SLS β per supercenter/100k (SE, p) |\n|---|---|---|---|---|---|")
for _, r in iv.iterrows():
    out.append(f"| {r.state_fe} | {r.n} | {r.first_stage_coef:+.4f} | {r.first_stage_F:.1f} | {r.reduced_form_coef:+.4f} ({r.reduced_form_p:.2f}) | {r.iv_beta_per_supercenter_per100k:+.3f} ({r.iv_se:.3f}, {r.iv_p:.2f}) |")
out.append("")
# Table 5 CT/MA
t = pd.read_csv(OUT / "ct_ma_counties.csv")
out.append("### Table 5. Connecticut (legacy counties) and Massachusetts\n")
out.append("| County | Pop. 2019 | CC delinq. Feb22 → Aug23 (%) | Δ (pp) | Δ vs. prediction (pp)¹ | Nat'l pctile of Δ | Local retail own. (%) | Community-bank dep. (%) | Small-ent. emp. (%) | Dollar stores /10k | Metro IRPD growth 21–23 (%) |\n|---|---|---|---|---|---|---|---|---|---|---|")
for _, r in t.iterrows():
    nm = r.county_name.split(",")[0] + (", CT" if r.state_name == "Connecticut" else ", MA")
    ir = "" if pd.isna(r.irpd_g_21_23) else f"{r.irpd_g_21_23:.1f}"
    out.append(f"| {nm} | {int(r.pop2019):,} | {r.cc_2202:.2f} → {r.cc_2308:.2f} | {r.d_cc:+.2f} | {r.d_cc_resid:+.2f} | {r.d_cc_natl_pctile:.0f} | {r.retail_local_share:.1f} | {r.comm_bank_dep_share:.1f} | {r.small_emp_share:.1f} | {r.dollar_per10k:.2f} | {ir} |")
out.append("\n¹ Residual from regressing Δ on the control set + RUCC + state FE (no proxy): positive = worse than similar counties in the same state.\n")
(OUT / "tables.md").write_text("\n".join(out))
print("\n".join(out))
