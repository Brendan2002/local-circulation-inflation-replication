import pandas as pd, numpy as np
from pathlib import Path
RV = Path(__file__).resolve().parents[1]; O = RV/"output"
PL = {"p_retail_local": "Local retail ownership (estab., original) [primary]", "composite": "Composite (6 proxies)", "p_retail_local_emp": "Local retail ownership, employment-weighted",
      "p_retail_local_exfr": "Local retail ownership, excl. NAICS 441/447 (estab.)", "p_retail_local_emp_exfr": "Local retail ownership, emp.-weighted excl. 441/447",
      "p_small_emp": "Small-enterprise emp. share", "p_comm_bank": "Community-bank deposit share", "p_nonemp": "Nonemployers per 1k",
      "p_neg_dollar": "Dollar-store density (rev.)", "p_neg_supercenter": "Supercenter density 2006 (rev.)"}
o = []
t = pd.read_csv(O/"rev_tost.csv")
o.append("### Table R1. SESOI derivation (inputs and implied effect sizes)\n")
s = pd.read_csv(O/"rev_sesoi_derivation.csv", index_col=0).iloc[:, 0]
o.append("| Quantity | Value |\n|---|---|"); o += [f"| {k} | {v:.4f} |" for k, v in s.items()]
o.append("\n### Table R2. TOST equivalence tests (post-hoc). Equivalent = both one-sided tests p < .05, i.e., 90% CI inside ±SESOI\n")
o.append("| Study / outcome | Sample | Proxy | β | SE | 90% CI | SESOI | TOST p | Equivalent? |\n|---|---|---|---|---|---|---|---|---|")
for _, r in t.iterrows():
    o.append(f"| {r.study} | {r['sample']} | {PL[r.proxy]} | {r.beta:.3f} | {r.se:.3f} | [{r.ci90_lo:.3f}, {r.ci90_hi:.3f}] | {r.sesoi_label}: ±{r.sesoi:.3f} | {r.p_tost:.3f} | {'yes' if r.equivalent else 'no'} |")
i = pd.read_csv(O/"rev_inference_dcc.csv")
o.append("\n### Table R3. Alternative inference for Δ CC delinquency (pp per SD): cluster (CR1, t(G−1)), wild-cluster restricted bootstrap (Webb, 1,999 reps), Conley uniform-kernel SEs\n")
o.append("| Sample | Proxy | N | β | SE cluster | p cluster | p WCR bootstrap | SE Conley 100 km | p | SE Conley 200 km | p |\n|---|---|---|---|---|---|---|---|---|---|---|")
for _, r in i.iterrows():
    o.append(f"| {r['sample']} | {PL[r.proxy]} | {r.n:,} | {r.beta:.3f} | {r.se_cluster:.3f} | {r.p_cluster:.3f} | {r.p_wcb:.3f} | {r.se_conley100:.3f} | {r.p_conley100:.3f} | {r.se_conley200:.3f} | {r.p_conley200:.3f} |")
w = pd.read_csv(O/"rev_romano_wolf_dcc.csv")
o.append("\n### Table R4. Romano–Wolf stepdown across the six proxies (common complete-case sample; wild-cluster bootstrap, 1,999 reps)\n")
o.append("| Sample | Proxy | N | β | SE | p raw | p Romano–Wolf |\n|---|---|---|---|---|---|---|")
for _, r in w.iterrows():
    o.append(f"| {r['sample']} | {PL[r.proxy]} | {r.n:,} | {r.beta:.3f} | {r.se:.3f} | {r.p_raw:.3f} | {r.p_romano_wolf:.3f} |")
L = pd.read_csv(O/"rev_pca_loadings.csv"); E = pd.read_csv(O/"rev_pca_eigen.csv"); Cm = pd.read_csv(O/"rev_proxy_correlations.csv", index_col=0)
o.append("\n### Table R5. Proxy correlation matrix and principal components\n")
o.append("| | " + " | ".join(PL[c] for c in Cm.columns) + " |\n|---|" + "---|"*len(Cm.columns))
for k, r in Cm.iterrows(): o.append(f"| {PL[k]} | " + " | ".join(f"{v:.2f}" for v in r) + " |")
o.append("\n| Proxy | PC1 loading | PC2 loading |\n|---|---|---|"); o += [f"| {PL[r.proxy]} | {r.PC1_loading:.3f} | {r.PC2_loading:.3f} |" for _, r in L.iterrows()]
o.append("\nEigenvalues: " + ", ".join(f"{v:.2f} ({100*s:.0f}%)" for v, s in zip(E.eigenvalue, E.share)) + ". " + open(O/"rev_meff.txt").read())
h = pd.read_csv(O/"rev_hps_individual.csv")
o.append("\n### Table R6. Individual-level HPS models (Study 1 revision): β on state proxy (z) × post, pp\n")
o.append("Persons: 722,157 adults (weeks 34–39 and 46–52), 51 states; PWEIGHT (normalized within week); state FE + week FE; state-clustered CR1 SEs; Holm across 8 proxies within outcome×spec.\n")
o.append("| Outcome | Proxy (hyp. sign) | A: FE only | B: + individual controls | C: B + state SES×post + region×post (S4 analog) | Holm p (C) |\n|---|---|---|---|---|---|")
for (yv, p), g in h.groupby(["outcome", "proxy"], sort=False):
    g = g.set_index("spec"); cells = []
    for sp in g.index: cells.append(f"{g.loc[sp].beta:.2f} ({g.loc[sp].se:.2f}), p={g.loc[sp].p:.2f}")
    o.append(f"| {'Somewhat/very difficult' if yv == 'y' else 'Very difficult'} | {p} ({g.hyp_sign.iloc[0]}) | " + " | ".join(cells) + f" | {g.iloc[2].p_holm:.2f} |")
x = pd.read_csv(O/"rev_h3_within_state_irpd.csv", index_col=0).iloc[:, 0]
o.append("\n### Table R7. H3: within-state variation in metro deflator growth (BEA MAIRPD, 2021→23, %), metro county sample\n")
o.append("| Quantity | Value |\n|---|---|"); o += [f"| {k} | {v:.4f} |" for k, v in x.items()]
(O/"rev_tables.md").write_text("\n".join(o) + "\n"); print(len(o))
