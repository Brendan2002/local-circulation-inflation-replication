import pandas as pd, numpy as np
from pathlib import Path
B = Path(__file__).resolve().parents[1]; O = B/"output"
est = pd.read_csv(O/"all_estimates.csv"); pt = pd.read_csv(O/"passthrough_estimates.csv"); ev = pd.read_csv(O/"walmart_event_study.csv")
PL = {"p_retail_local": "Local retail ownership [P]", "p_small_emp": "Small-enterprise emp.", "p_comm_bank": "Community-bank dep.",
      "p_nonemp": "Nonemployers/1k", "p_neg_dollar": "Dollar stores (rev.)", "p_neg_supercenter": "Supercenters 2006 (rev.)", "composite": "Composite"}
ROLE = ["PRIMARY", "S1", "S2", "S3", "S4", "S5", "S5b", "S6", "P0"]
f = lambda r: f"{r.beta:.2f} ({r.se:.2f})" + ("**" if r.p_holm < .05 else ("*" if r.p < .05 else ""))
m = est[est.spec == "main"]
out = ["### Table 1. Main specification: β (SE) per 1 SD of proxy, by outcome\n",
       "Outcome units: log points ×100 (growth) or pp of 2019 personal income (S5/S5b). `*` raw p<.05; `**` Holm p<.05 (6 proxies; composite not in family).\n",
       "| Outcome | N | Mean (SD) | " + " | ".join(PL.values()) + " |", "|" + "---|"*(3+len(PL))]
for ro in ROLE:
    g = m[m.role == ro].set_index("proxy")
    out.append(f"| {ro} `{g.outcome.iloc[0]}` | {int(g.n.max()):,} | {g.y_mean.iloc[0]:.2f} ({g.y_sd.iloc[0]:.2f}) | " + " | ".join(f(g.loc[p]) for p in PL) + " |")
out.append("\nHolm-adjusted p-values, main spec:\n")
out.append("| Outcome | " + " | ".join(list(PL.values())[:6]) + " |"); out.append("|" + "---|"*7)
for ro in ROLE:
    g = m[m.role == ro].set_index("proxy")
    out.append(f"| {ro} | " + " | ".join(f"{g.loc[p].p_holm:.3f}" for p in list(PL)[:6]) + " |")
out.append("\n### Table 2. Robustness checks on the primary outcome (and metro real-income versions)\n")
specs = ["main", "R1_no_controls", "R2_no_stateFE", "R3_emp_growth_ctrl", "R4_emp_weighted", "R5_drop_lt1000jobs", "R6_joint"]
out.append("| Spec | " + " | ".join(PL.values()) + " |"); out.append("|" + "---|"*(1+len(PL)))
for s in specs:
    g = est[(est.outcome == "g_wk_priv_21_23") & (est.spec == s)].set_index("proxy")
    out.append(f"| {s} (N={int(g.n.max()):,}) | " + " | ".join(f(g.loc[p]) if p in g.index else "—" for p in PL) + " |")
for o, s, lab in [("rg_wk_priv_21_23", "R7_metro_real", "R7 metro REAL private wage 21→23"), ("g_wk_priv_21_23", "R7_metro_nominal_same_sample", "R7 metro nominal, same sample"),
                  ("rg_pcpi_19_23", "R7_metro_real", "R7 metro REAL per-capita PI 19→23"), ("g_pcpi_19_23", "R7_metro_nominal_same_sample", "R7 metro nominal PCPI, same sample"),
                  ("dd_wk_priv", "EXPLORATORY_surge_minus_pretrend", "EXPLORATORY: (21→23) − (17→19) wage growth")]:
    g = est[(est.outcome == o) & (est.spec == s)].set_index("proxy")
    out.append(f"| {lab} (N={int(g.n.max()):,}) | " + " | ".join(f(g.loc[p]) for p in PL) + " |")
out.append("\n### Table 3. Pass-through test (Womply revenue on Affinity spending × proxy), county×month Jan 2020–Feb 2022\n")
out.append("| Proxy | Base slope β_spend (SE) | Interaction γ (SE) | p | Holm p | 95% CI | N obs | Counties |"); out.append("|---|---|---|---|---|---|---|---|")
for _, r in pt.iterrows():
    out.append(f"| {PL[r.proxy]} | {r.beta_spend:.3f} ({r.se_spend:.3f}) | {r.gamma:.3f} ({r.se:.3f}) | {r.p:.3f} | {'' if np.isnan(r.p_holm) else f'{r.p_holm:.2f}'} | [{r.ci_lo:.3f}, {r.ci_hi:.3f}] | {int(r.n):,} | {int(r.n_counties)} |")
out.append("\n### Table 4 (exploratory). Walmart event study coefficients (log points ×100 vs year −1)\n")
w = ev.pivot(index="k", columns="outcome", values="b").round(2); s = ev.pivot(index="k", columns="outcome", values="se").round(2)
out.append("| Event year | Nonfarm proprietors' inc. p.c. | Wages & salaries p.c. | Population |"); out.append("|---|---|---|---|")
for k in w.index:
    out.append(f"| {k} | {w.loc[k,'ln_nfpi_pc']} ({s.loc[k,'ln_nfpi_pc']}) | {w.loc[k,'ln_wage_pc']} ({s.loc[k,'ln_wage_pc']}) | {w.loc[k,'ln_pop']} ({s.loc[k,'ln_pop']}) |")
c = pd.read_csv(O/"ct_ma_counties.csv", dtype={"fips": str})
out.append("\n### Table 5. Connecticut and western Massachusetts counties\n")
out.append("| County | Private wage Δln 21→23 | Retail wage Δln 21→23 | Private wage Δln 19→23 | PCPI Δln 19→23 | ΔNFPI 19→23 (pp PI) | Private wage Δln 17→19 | Local retail share 2019 (%) | Composite (SD) |")
out.append("|---|---|---|---|---|---|---|---|---|")
for _, r in c.iterrows():
    v = [r.g_wk_priv_21_23, r.g_wk_ret_21_23, r.g_wk_priv_19_23, r.g_pcpi_19_23, r.d_nfpi_19_23, r.g_wk_priv_17_19, r.p_retail_local, r.composite]
    out.append(f"| {r.county} ({r.fips}) | " + " | ".join("n/a (suppressed)" if pd.isna(x) else f"{x:.2f}" for x in v) + " |")
open(O/"tables.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
