"""Figures (300 dpi, academic style). Run from paper2/ after 04_estimate.py."""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "analysis/scripts"); from estlib import ols
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 10, "axes.titleweight": "bold"})
O, Fg = "analysis/output", "analysis/figures"
R = pd.read_csv(f"{O}/T_all_estimates.csv")

def coefplot(ax, df, margin=None, lenient=None, title="", xlabel=""):
    y = np.arange(len(df))[::-1]
    for yi, (_, r) in zip(y, df.iterrows()):
        col = "black" if r.family == "confirmatory" else ("#b2182b" if r.family == "placebo" else "#4d4d4d")
        ax.errorbar(r.beta, yi, xerr=[[r.beta - r.ci95_lo], [r.ci95_hi - r.beta]], fmt="o", color=col, ms=4, capsize=2, lw=1)
    ax.axvline(0, color="grey", lw=0.8)
    if margin:
        ax.axvspan(-margin, margin, color="#d1e5f0", alpha=0.6, lw=0, label=f"Equivalence margin ±{margin}")
    if lenient: ax.axvline(-lenient, ls=":", color="#2166ac", lw=0.8); ax.axvline(lenient, ls=":", color="#2166ac", lw=0.8, label=f"Lenient margin ±{lenient}")
    ax.set_yticks(y); ax.set_yticklabels(df.label_short, fontsize=7.5); ax.set_title(title, loc="left"); ax.set_xlabel(xlabel)
    if margin: ax.legend(fontsize=7, frameon=False, loc="lower right")

def pick(study, labels):
    d = R[R.study == study].copy(); d = d[d.label.isin([l for l, _ in labels])]
    d["label_short"] = d.label.map(dict(labels)); return d.set_index("label").loc[[l for l, _ in labels if l in set(d.label)]].reset_index()

LA = [("HA1 primary (pop-weighted, baseline level)", "HA1 primary (E1, pop-weighted)"), ("unweighted", "Unweighted"),
      ("no baseline level", "No baseline level"), ("no baseline level, unweighted", "No baseline, unweighted"),
      ("baseline IV by Census 2000 homeownership (2SLS)", "Baseline IV by 2000 tenure"), ("without 2007 per-capita income", "Without 2007 income"),
      ("HPI complete-case", "HPI complete-case"), ("drop top-50 2007 CBSAs", "Drop top-50 CBSAs"), ("add population growth 2000-07", "+ pop growth 2000-07"),
      ("drop energy counties (NAICS 21 share >5% or shale centroid)", "Drop energy counties"), ("alternative exposure E1pre", "Exposure E1-pre (2004-06)"),
      ("alternative exposure E2", "Exposure E2 (CBP <20)"), ("alternative exposure E3", "Exposure E3 (nonemployers)"),
      ("inverse-variance weights (ACS MOEs)", "Inverse-variance weights"), ("drop counties with pop < 5,000", "Drop pop < 5,000"),
      ("ACS 2019-23 end window", "ACS 2019-23 window"), ("Saiz metro subsample, with elasticity", "Saiz metros + elasticity"),
      ("P-A placebo: d homeownership 1990-2000, exposure E1", "Placebo 1990-2000 (E1)"),
      ("P-A placebo: d homeownership 1990-2000, exposure E1_02", "Placebo 1990-2000 (SUSB 2002)")]
LB = [("HB1 primary (pop-weighted, with Bartik)", "HB1 primary (E2, pop-weighted)"), ("without Bartik", "Without Bartik"),
      ("unweighted", "Unweighted"), ("without Bartik, unweighted", "Without Bartik, unweighted"), ("without 2007 per-capita income", "Without 2007 income"),
      ("HPI complete-case", "HPI complete-case"), ("drop top-50 2007 CBSAs", "Drop top-50 CBSAs"), ("add population growth 2000-07", "+ pop growth 2000-07"),
      ("drop energy counties (NAICS 21 share >5% or shale centroid)", "Drop energy counties"), ("alternative exposure E1pre", "Exposure E1-pre (2004-06)"),
      ("alternative exposure E1", "Exposure E1 (SUSB 2008)"), ("alternative exposure E3", "Exposure E3 (nonemployers)"),
      ("BEA CAEMP25N total employment 2007-10", "Outcome: BEA total employment"), ("peak (2006-08) to trough (2009-12), QCEW quarterly", "Outcome: peak-to-trough"),
      ("drop sector-swing flagged counties", "Drop sector-swing flags"),
      ("P-B placebo: % change QCEW private 2002-06, exposure E2", "Placebo 2002-06 (E2)"),
      ("P-B placebo: % change QCEW private 2002-06, exposure E1_02", "Placebo 2002-06 (SUSB 2002)")]
fig, ax = plt.subplots(1, 2, figsize=(11, 6.4))
coefplot(ax[0], pick("A", LA), margin=0.5, title="A. Study A: Δ homeownership, 2005–09 → 2018–22",
         xlabel="Coefficient per SD of exposure (percentage points), 95% CI")
coefplot(ax[1], pick("B", LB), margin=0.5, lenient=1.0, title="B. Study B: % Δ private employment, 2007–10",
         xlabel="Coefficient per SD of exposure (pp of % change), 95% CI")
fig.suptitle("Figure 1. Confirmatory estimates, pre-stated robustness checks and placebos (state-clustered 95% CIs)", fontsize=10.5, x=0.01, ha="left")
fig.text(0.01, 0.005, "Black = confirmatory; grey = robustness (read by sign/CI only); red = placebo. Shaded band = pre-registered TOST equivalence margin.", fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 0.97)); fig.savefig(f"{Fg}/fig1_confirmatory_robustness.png", dpi=300); plt.close(fig)

# Figure 2: secondary families
S = pd.read_csv(f"{O}/T2_secondary.csv")
short = ["H2a: Δ IHS proprietors' income p.c.\n(×100 IHS points)", "Proprietors' employment share\n2007–14 (pp)", "Establishment exit rate\n2007–19 (pp)",
         "Δ ln business applications\n2007–22 (×100 log points)", "Recovery: % change private\nemployment 2010–14 (pp)", "B2 community-bank branches\n(exposure) on 2007–10 (pp)"]
fig, axs = plt.subplots(2, 3, figsize=(10, 5.4)); axs = axs.ravel()
for i, (ax, (_, r)) in enumerate(zip(axs, S.iterrows())):
    ax.errorbar([0], [r.beta], yerr=[[r.beta - r.ci95_lo], [r.ci95_hi - r.beta]], fmt="o", color="black", capsize=3)
    ax.axhspan(-r.tost_margin, r.tost_margin, color="#d1e5f0", alpha=0.7, lw=0); ax.axhline(0, color="grey", lw=0.8)
    ax.set_xticks([]); ax.set_title(short[i], fontsize=8.5, loc="left"); ax.set_xlabel(("Holm p < 0.001" if r.p_holm_within < 0.001 else f"Holm p = {r.p_holm_within:.3f}") + f"; N = {int(r.n)}", fontsize=7.5)
    ax.set_ylabel("Coefficient per SD of exposure")
fig.suptitle("Figure 2. Secondary families (Holm within study): coefficients per SD of exposure with 95% CIs; band = equivalence margin", fontsize=10, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(f"{Fg}/fig2_secondary.png", dpi=300); plt.close(fig)

# Figure 3: binned residual scatter for the two confirmatory models (FWL, population-weighted bins)
def load(p):
    D = pd.read_csv(p, index_col=0, low_memory=False); D.index = D.index.astype(str).str.zfill(5); D["state"] = D.index.str[:2]; return D
D = load("analysis/clean/frame_bea.csv"); D = D[D.state != "09"]
for k in range(1, 10): D[f"rucc_{k}"] = (D.rucc03 == k).astype(float)
RUCC = [f"rucc_{k}" for k in range(2, 10)]
BASE = RUCC + ["ba00", "pcpi07", "ln_pop07", "ln_dens07", "ln_retail_pc07", "pct65_07", "nhwhite00", "seasonal00", "hpi0006", "hpi_miss"]
IND = ["sh_constr07", "sh_manuf07", "sh_mining07", "qcew_constr_07_supp", "qcew_manuf_07_supp", "qcew_mining_07_supp"]
fig, axs = plt.subplots(1, 2, figsize=(10, 4))
for ax, (y, e, ct, ttl, yl, xl) in zip(axs, [("d_ho", "E1", BASE + ["ho09"], "A. Δ homeownership vs E1 (SUSB 2008)", "Residual Δ homeownership (pp)", "Residual E1: share of establishments in firms <500 (pp)"),
                                             ("pct_priv_07_10", "E2", BASE + ["bartik_07_10"] + IND, "B. % change private employment 2007–10 vs E2 (CBP 2007)", "Residual % change in private employment (pp)", "Residual E2: share of establishments <20 employees (pp)")]):
    S = D.dropna(subset=[y, e, "pop07"] + ct).copy()
    from estlib import design, _fit
    w = S.pop07.values / S.pop07.mean()
    _, X = design(S, y, ct[0], ct[1:]); Xv = X.values
    _, ey, _ = _fit(S[y].values, Xv, w); _, ee, _ = _fit(S[e].values, Xv, w)
    q = pd.qcut(ee, 20, labels=False)
    bx = pd.Series(ee).groupby(q).apply(lambda s: np.average(s, weights=w[s.index])); by = pd.Series(ey).groupby(q).apply(lambda s: np.average(s, weights=w[s.index]))
    ax.scatter(bx, by, s=18, color="black")
    sl = np.sum(w * ee * ey) / np.sum(w * ee ** 2); xs = np.linspace(bx.min(), bx.max(), 10); ax.plot(xs, sl * xs, color="#b2182b", lw=1)
    ax.set_title(ttl, loc="left", fontsize=9); ax.set_xlabel(xl, fontsize=8); ax.set_ylabel(yl, fontsize=8)
    ax.text(0.02, 0.95, f"Slope = {sl:.3f} pp per pp of exposure; N = {len(S)}", transform=ax.transAxes, fontsize=7.5, va="top")
fig.suptitle("Figure 3. Binned residual plots (20 population-weighted bins; controls and state FE partialled out)", fontsize=10, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.93)); fig.savefig(f"{Fg}/fig3_binned_residuals.png", dpi=300); plt.close(fig)
print("figures done")
