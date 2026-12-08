"""Figures (300 dpi) and CT / western-MA table for the county study."""
import numpy as np, pandas as pd, geopandas as gpd, statsmodels.api as sm
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
B = Path(__file__).resolve().parents[1]
FIG = B / "figures"; FIG.mkdir(exist_ok=True)
OUT = B / "output"
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "savefig.dpi": 300, "savefig.bbox": "tight"})
CT, MA, GREY = "#b2182b", "#2166ac", "#555555"
res = pd.read_csv(OUT / "all_estimates.csv")
df = pd.read_csv(B / "clean" / "county_analysis_dataset.csv", dtype={"fips": str, "state_fips": str})
PROX = ["p_retail_local", "p_small_emp", "p_comm_bank", "p_nonemp", "p_neg_dollar", "p_neg_supercenter", "composite"]
SHORT = {"p_retail_local": "Local retail ownership\n(PRIMARY)", "p_small_emp": "Small-enterprise\nemployment share",
         "p_comm_bank": "Community-bank\ndeposit share", "p_nonemp": "Nonemployer firms\nper capita",
         "p_neg_dollar": "Fewer dollar stores", "p_neg_supercenter": "Fewer Walmart\nsupercenters (2006)",
         "composite": "Composite index"}
SRC = "Sources: Urban Institute Debt in America (Feb 2022, Aug 2023); Census SUSB/CBP & Nonemployer 2019; FDIC SOD 2019; AllThePlaces; Holmes (2011)."

# ---------- Fig 1: coefficient plot, primary outcome, main spec ----------
m = res[(res.outcome == "d_cc") & (res.spec == "main")].set_index("proxy").loc[PROX]
fig, ax = plt.subplots(figsize=(6.2, 3.8))
y = np.arange(len(PROX))[::-1]
for yi, (p, r) in zip(y, m.iterrows()):
    col = "black" if p == "p_retail_local" else GREY
    ax.errorbar(r.beta, yi, xerr=[[r.beta - r.ci_lo], [r.ci_hi - r.beta]], fmt="o", color=col, capsize=3, ms=5)
    lab = f"p={r.p:.2f}" + (f", Holm p={r.p_holm:.2f}" if not np.isnan(r.p_holm) else "")
    ax.text(1.02, yi, lab, va="center", fontsize=7.5, color=GREY, transform=ax.get_yaxis_transform())
ax.axvline(0, color="k", lw=0.7)
ax.set_yticks(y); ax.set_yticklabels([SHORT[p] for p in PROX], fontsize=8)
ax.set_xlabel("Change in credit-card delinquency (pp) per 1 SD more local circulation\n"
              "(H1 predicts < 0; 95% CI, SEs clustered by state)")
ax.set_title("Primary test: local circulation vs. rise in credit-card delinquency,\nFeb 2022 → Aug 2023, within-state (state FE + controls)", fontsize=9.5)
ax.set_xlim(-0.35, 0.45)
fig.text(0, -0.10, f"N ≈ 2,930–2,960 counties, 51 state clusters. Mean change = +{m.y_mean.iloc[0]:.2f} pp (SD {m.y_sd.iloc[0]:.2f}).\n{SRC}", fontsize=6.5, color=GREY)
fig.savefig(FIG / "fig1_coefplot_primary.png"); plt.close(fig)

# ---------- Fig 2: all outcomes x proxies ----------
OUTS = [("d_cc", "PRIMARY Δ CC delinq.\nFeb22→Aug23"), ("d_auto", "S1 Δ auto delinq.\nFeb22→Aug23"),
        ("d_coll", "S2 Δ any collections\nFeb22→Aug23"), ("d_cc_22_24", "S3 Δ CC delinq.\n2022→2024"),
        ("d_auto_20_23", "S4 Δ auto delinq.\nFeb20→Aug23"), ("d_snap", "S5 Δ SNAP per 100\nJul19→Jul23"),
        ("d_cc30_placebo", "P0 PLACEBO Δ CC 30+\nFeb20→Aug21"), ("irpd_g_21_23", "Measured inflation\nmetro IRPD 21→23 (%)")]
fig, axes = plt.subplots(2, 4, figsize=(10, 5.6), sharey=True)
for ax, (o, t) in zip(axes.flat, OUTS):
    mm = res[(res.outcome == o) & (res.spec == "main")].set_index("proxy").loc[PROX]
    for yi, (p, r) in zip(y, mm.iterrows()):
        sig = (not np.isnan(r.p_holm)) and r.p_holm < 0.05
        col = (CT if r.beta > 0 else MA) if sig else GREY
        ax.errorbar(r.beta, yi, xerr=[[r.beta - r.ci_lo], [r.ci_hi - r.beta]], fmt="o", color=col, ms=3.5, capsize=2, lw=1)
    ax.axvline(0, color="k", lw=0.6); ax.set_title(t, fontsize=8)
    ax.tick_params(labelsize=7)
axes[0, 0].set_yticks(y); axes[0, 0].set_yticklabels([SHORT[p].replace("\n", " ") for p in PROX], fontsize=7)
axes[1, 0].set_yticks(y); axes[1, 0].set_yticklabels([SHORT[p].replace("\n", " ") for p in PROX], fontsize=7)
fig.suptitle("Coefficient per 1 SD more local circulation, all pre-specified outcomes (state FE + controls; 95% CI)\n"
             "Colored = Holm-adjusted p < 0.05 within outcome (blue: lower hardship, as H1 predicts; red: higher hardship, contrary)", fontsize=9)
fig.text(0, -0.03, "Hardship outcomes in percentage points. H1 predicts negative coefficients for hardship outcomes. " + SRC, fontsize=6.5, color=GREY)
fig.tight_layout(); fig.savefig(FIG / "fig2_coefplot_all_outcomes.png"); plt.close(fig)

# ---------- Fig 3: binned scatter, residualized on controls + state FE ----------
CONTROLS = ["log_mhi", "pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
def resid(d, v):
    X = sm.add_constant(d[CONTROLS].join(pd.get_dummies(d.rucc.astype(int), prefix="r", drop_first=True).astype(float))
                        .join(pd.get_dummies(d.state_fips, prefix="s", drop_first=True).astype(float)))
    return sm.OLS(d[v], X).fit().resid
fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
for ax, (p, lab) in zip(axes, [("retail_local_share", "Local retail ownership share (%) — PRIMARY"),
                               ("small_emp_share", "Small-enterprise (<20) employment share (%)"),
                               ("comm_bank_dep_share", "Community-bank deposit share (%)")]):
    d = df[["d_cc", p, "state_fips", "rucc"] + CONTROLS].dropna().copy()
    ry, rx = resid(d, "d_cc") + d.d_cc.mean(), resid(d, p) + d[p].mean()
    bins = pd.qcut(rx, 20, labels=False, duplicates="drop")
    g = pd.DataFrame({"x": rx, "y": ry, "b": bins}).groupby("b").mean()
    ax.scatter(g.x, g.y, color="black", s=14)
    sl, ic = np.polyfit(rx, ry, 1); xs = np.linspace(g.x.min(), g.x.max(), 10)
    ax.plot(xs, ic + sl * xs, color=GREY, lw=1)
    for st, c, nm in [("09", CT, "CT"), ("25", MA, "MA")]:
        k = d.state_fips == st
        ax.scatter(rx[k], ry[k], color=c, s=10, alpha=0.8, label=f"{nm} counties", marker="^" if st == "09" else "s")
    ax.set_xlabel(f"{lab}\n(residualized)", fontsize=7.5); ax.set_ylabel("Δ CC delinquency, pp (residualized)", fontsize=7.5)
    ax.tick_params(labelsize=7)
axes[0].legend(fontsize=7, frameon=False)
# title and source note live in the paper caption
fig.tight_layout(); fig.savefig(FIG / "fig3_binscatter_state_fe.png"); plt.close(fig)

# ---------- Fig 4: robustness of primary outcome ----------
SPECS = ["main", "R1 no controls, state FE", "R2 controls, no state FE", "R3 + baseline CC level",
         "R4 population-weighted", "R5 pop >= 10,000", "R6 all six jointly", "R8b metro, same sample, no IRPD control",
         "R8 metro + control IRPD growth 21-23"]
fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharey=True)
for ax, p in zip(axes, ["p_retail_local", "p_small_emp", "p_comm_bank"]):
    yy = np.arange(len(SPECS))[::-1]
    for yi, s in zip(yy, SPECS):
        r = res[(res.outcome == "d_cc") & (res.spec == s) & (res.proxy == p)]
        if r.empty: continue
        r = r.iloc[0]
        sig = (not np.isnan(r.p_holm)) and r.p_holm < 0.05
        ax.errorbar(r.beta, yi, xerr=[[r.beta - r.ci_lo], [r.ci_hi - r.beta]], fmt="o", ms=4, capsize=2,
                    color=(MA if r.beta < 0 else CT) if sig else GREY)
    ax.axvline(0, color="k", lw=0.6); ax.set_title(SHORT[p].replace("\n", " "), fontsize=8.5)
    ax.tick_params(labelsize=7)
axes[0].set_yticks(yy); axes[0].set_yticklabels(SPECS, fontsize=7)
fig.suptitle("Primary outcome (Δ CC delinquency, Feb 2022 → Aug 2023): pre-specified robustness checks; colored = Holm p < 0.05", fontsize=9)
fig.text(0, -0.04, "Coefficient (pp) per 1 SD more local circulation, 95% CI, SEs clustered by state. " + SRC, fontsize=6.5, color=GREY)
fig.tight_layout(); fig.savefig(FIG / "fig4_robustness_primary.png"); plt.close(fig)

# ---------- CT / western MA table + map ----------
NE = df[df.state_fips.isin(["09", "25"])].copy()
cols = ["county_name", "state_name", "pop2019", "cc_2202", "cc_2308", "d_cc", "d_auto", "d_coll", "retail_local_share",
        "small_emp_share", "comm_bank_dep_share", "nonemp_per1k", "dollar_per10k", "supercenter_per100k", "irpd_g_21_23"]
tab = NE[["fips"] + cols].sort_values(["state_name", "county_name"])
# within-state-FE residual of d_cc (relative to what controls predict), for full sample
d = df[["fips", "d_cc", "state_fips", "rucc"] + CONTROLS].dropna().copy()
d["d_cc_resid"] = resid(d, "d_cc")
tab = tab.merge(d[["fips", "d_cc_resid"]], on="fips", how="left")
pct = lambda c: df[c].rank(pct=True)
for c in ["retail_local_share", "comm_bank_dep_share", "d_cc"]:
    tab[c + "_natl_pctile"] = tab.fips.map(dict(zip(df.fips, (100 * pct(c)).round(0))))
tab.round(2).to_csv(OUT / "ct_ma_counties.csv", index=False)
focus = ["Hartford County", "Tolland County", "Hampden County", "Hampshire County", "Franklin County", "Berkshire County"]
shp = gpd.read_file(f"zip://{B}/raw/cb_2019_us_county_500k.zip")
g = shp[shp.STATEFP.isin(["09", "25"])].merge(tab, left_on="GEOID", right_on="fips")
g = g.to_crs("EPSG:2249")
fig, axes = plt.subplots(1, 2, figsize=(11, 4.0))
OFF = {"Berkshire": (-30, 30), "Franklin": (20, 30), "Hampshire": (75, 12), "Hampden": (60, -8),
       "Hartford": (-45, -40), "Tolland": (40, -38)}
for ax, (c, t, cmap, fmt) in zip(axes, [("d_cc", "Δ credit-card delinquency, Feb 2022 → Aug 2023 (pp)", "Reds", "{:+.2f} pp"),
                                   ("retail_local_share", "Local retail ownership share, 2019 (%)", "Blues", "{:.0f}%")]):
    g.plot(column=c, cmap=cmap, legend=True, ax=ax, edgecolor="#888888", linewidth=0.4,
           legend_kwds={"shrink": 0.6}, missing_kwds={"color": "#dddddd"})
    for _, r in g.iterrows():
        if r.NAME in OFF:
            pt = r.geometry.representative_point()
            ax.annotate(f"{r.NAME} " + fmt.format(r[c]), (pt.x, pt.y), xytext=OFF[r.NAME], textcoords="offset points",
                        ha="center", fontsize=6.5, bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#999999", lw=0.5),
                        arrowprops=dict(arrowstyle="-", color="#333333", lw=0.6))
    ax.set_title(t, fontsize=9, pad=22); ax.set_axis_off()
# title and source note live in the paper caption
fig.savefig(FIG / "fig5_ct_ma_map.png"); plt.close(fig)
print(tab[["county_name", "state_name", "d_cc", "d_cc_resid", "retail_local_share", "comm_bank_dep_share", "d_cc_natl_pctile"]].round(2).to_string())
