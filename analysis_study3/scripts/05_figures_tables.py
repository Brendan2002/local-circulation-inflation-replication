import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, statsmodels.api as sm
from pathlib import Path
B = Path(__file__).resolve().parents[1]; F = B/"figures"; O = B/"output"
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
CT, MA, G = "#b2182b", "#2166ac", "#555555"
LAB = {"p_retail_local": "Local retail ownership [primary]", "p_small_emp": "Small-enterprise emp. share",
       "p_comm_bank": "Community-bank deposit share", "p_nonemp": "Nonemployers per 1,000",
       "p_neg_dollar": "Dollar-store density (rev.)", "p_neg_supercenter": "Supercenter density 2006 (rev.)",
       "composite": "Composite (not in Holm family)"}
OUTL = {"g_wk_priv_21_23": "PRIMARY: private avg weekly wage\nΔln×100, 2021→23 (QCEW)",
        "g_wk_ret_21_23": "S1: retail (44-45) weekly wage\nΔln×100, 2021→23 (QCEW)",
        "g_wk_food_21_23": "S2: accomm./food (72) weekly wage\nΔln×100, 2021→23 (QCEW)",
        "g_wk_priv_19_23": "S3: private avg weekly wage\nΔln×100, 2019→23 (QCEW)",
        "g_pcpi_19_23": "S4: per-capita personal income\nΔln×100, 2019→23 (BEA)",
        "d_nfpi_19_23": "S5: Δ nonfarm proprietors' income\n2019→23, pp of 2019 PI (BEA)",
        "d_nfpi_21_23": "S5b: Δ nonfarm proprietors' income\n2021→23, pp of 2019 PI (BEA)",
        "g_bill_priv_21_23": "S6: private wage bill\nΔln×100, 2021→23 (QCEW)",
        "g_wk_priv_17_19": "P0 placebo: private avg weekly wage\nΔln×100, 2017→19 (QCEW)"}
SRC = "Sources: BLS QCEW; BEA CAINC4; Study 2 proxies (SUSB, FDIC SOD, Census NES, AllThePlaces, Holmes). State FE, controls, state-clustered 95% CIs."
est = pd.read_csv(O/"all_estimates.csv"); main = est[est.spec == "main"]
order = list(LAB)

# Fig 1: coefficient plot, all outcomes, standardized to outcome SD? keep native units (pp of log growth x100)
fig, axes = plt.subplots(3, 3, figsize=(10.5, 10), sharey=True)
for ax, (o, t) in zip(axes.flat, OUTL.items()):
    g = main[main.outcome == o].set_index("proxy").loc[order]
    yy = np.arange(len(order))[::-1]
    for i, (p, r) in enumerate(g.iterrows()):
        sig = (r.p_holm < .05) if p != "composite" else False
        c = "black" if sig else (G if p != "composite" else "#7f7f7f")
        mk = "D" if p == "composite" else "o"
        ax.errorbar(r.beta, yy[i], xerr=[[r.beta-r.ci_lo], [r.ci_hi-r.beta]], fmt=mk, color=c, mfc=c if sig else "white", ms=4.5, capsize=2, lw=1)
    ax.axvline(0, color="k", lw=.6, ls=":")
    ax.set_title(t, fontsize=8, loc="left"); ax.set_yticks(yy); ax.set_yticklabels([LAB[p] for p in order], fontsize=7.5)
    ax.tick_params(axis="x", labelsize=7.5)
    ax.set_xlabel("β per 1 SD of proxy (outcome units)", fontsize=7.5)
fig.tight_layout(); fig.savefig(F/"fig1_coefplot_all_outcomes.png", dpi=300); plt.close()

# Fig 2: binscatter of primary (residualized on controls + RUCC + state FE), CT/MA overlay
df = pd.read_csv(B/"clean"/"study3_analysis_frame.csv", dtype={"fips": str, "state_fips": str})
CONTROLS = ["log_mhi", "pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
fig, axes = plt.subplots(1, 2, figsize=(10, 4.3))
for ax, p in zip(axes, ["p_retail_local", "composite"]):
    d = df[["fips", "county_name", "state_fips", "g_wk_priv_21_23", p, "rucc"] + CONTROLS].dropna().copy()
    d[p] = (d[p]-d[p].mean())/d[p].std()
    W = d[CONTROLS].join(pd.get_dummies(d.rucc.astype(int), prefix="r", drop_first=True).astype(float)).join(pd.get_dummies(d.state_fips, prefix="s", drop_first=True).astype(float))
    W = sm.add_constant(W.astype(float))
    ry = sm.OLS(d.g_wk_priv_21_23, W).fit().resid + d.g_wk_priv_21_23.mean(); rx = sm.OLS(d[p], W).fit().resid
    d["ry"], d["rx"] = ry, rx
    d["bin"] = pd.qcut(d.rx, 20, labels=False)
    bs = d.groupby("bin")[["rx", "ry"]].mean()
    ax.scatter(d.rx, d.ry, s=3, color="#cccccc", alpha=.5, lw=0, rasterized=True)
    ax.scatter(bs.rx, bs.ry, s=18, color="k", zorder=3, label="20 quantile bins")
    b = np.polyfit(d.rx, d.ry, 1); xs = np.linspace(d.rx.quantile(.01), d.rx.quantile(.99), 10)
    ax.plot(xs, b[1]+b[0]*xs, color="k", lw=1)
    for st, col, nm in [("09", CT, "CT"), ("25", MA, "MA")]:
        s = d[d.fips.str[:2] == st]
        ax.scatter(s.rx, s.ry, s=22, color=col, edgecolor="white", lw=.5, zorder=4, label=f"{nm} counties")
    for f, nm in [("09003", "Hartford"), ("09013", "Tolland"), ("25013", "Hampden"), ("25015", "Hampshire"), ("25011", "Franklin"), ("25003", "Berkshire")]:
        s = d[d.fips == f]
        if len(s): ax.annotate(nm, (s.rx.iloc[0], s.ry.iloc[0]), xytext={"Hartford": (-38, -11), "Hampden": (6, -12)}.get(nm, (4, 4)), textcoords="offset points", fontsize=6.5, color=CT if f[:2] == "09" else MA,
                               bbox=dict(fc="white", ec="none", alpha=.7, pad=.5))
    r = est[(est.outcome == "g_wk_priv_21_23") & (est.spec == "main") & (est.proxy == p)].iloc[0]
    ax.set_ylim(d.ry.quantile(.005), d.ry.quantile(.995)); ax.set_xlim(d.rx.quantile(.005), d.rx.quantile(.995))
    ax.set_xlabel(f"{LAB[p]} (SD, residualized)"); ax.set_ylabel("Private wage growth 2021→23\n(log pts ×100, residualized)")
    ht = f", Holm p = {r.p_holm:.2f}" if p != "composite" else ""
    ax.set_title(f"β = {r.beta:.2f} (SE {r.se:.2f}), p = {r.p:.3f}{ht}, N = {int(r.n):,}", fontsize=8.5, loc="left")
    ax.legend(fontsize=7, frameon=False, loc="lower right")
fig.suptitle("Figure 2. Primary outcome: within-state relationship, QCEW private wage growth during the surge", fontsize=10.5, x=.01, ha="left")
fig.text(.01, .01, "Both axes residualized on controls, RUCC dummies and state FE (Frisch–Waugh); y re-centered at sample mean. Axes trimmed at 0.5/99.5 pct for display only.\n" + SRC, fontsize=6.8, color=G)
fig.tight_layout(rect=[0, .07, 1, .93]); fig.savefig(F/"fig2_binscatter_primary.png", dpi=300); plt.close()

# Fig 3: pass-through
pt = pd.read_csv(O/"passthrough_estimates.csv"); pt = pt.set_index("proxy").loc[order]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw={"width_ratios": [1.15, 1]})
ax = axes[0]; yy = np.arange(len(order))[::-1]
for i, (p, r) in enumerate(pt.iterrows()):
    ax.errorbar(r.gamma, yy[i], xerr=[[r.gamma-r.ci_lo], [r.ci_hi-r.gamma]], fmt="D" if p == "composite" else "o", color=G, mfc="white", ms=4.5, capsize=2)
ax.axvline(0, color="k", lw=.6, ls=":"); ax.set_yticks(yy); ax.set_yticklabels([LAB[p] for p in order], fontsize=7.5)
ax.set_xlabel("γ: change in revenue–spending slope per 1 SD of proxy")
ax.set_title(f"A. Interaction γ (base slope β ≈ {pt.beta_spend.iloc[0]:.2f}); all Holm p = 1.00", fontsize=8.5, loc="left")
# Panel B: raw co-movement, high vs low retail-local tercile
pan = pd.read_csv(B/"clean"/"passthrough_panel.csv", dtype={"fips": str})
cz = pan.drop_duplicates("fips").set_index("fips").p_retail_local
terc = pd.qcut(cz, 3, labels=["Low", "Mid", "High"]); pan["t"] = pan.fips.map(terc)
pan["date"] = pd.to_datetime(dict(year=pan.year, month=pan.month, day=1))
ax = axes[1]
for t, col, ls in [("Low", "#999999", "--"), ("High", "k", "-")]:
    s = pan[pan.t == t].groupby("date")[["rev", "spend"]].median()
    ax.plot(s.index, s.rev, color=col, ls=ls, lw=1.3, label=f"Womply small-biz revenue, {t.lower()} local-retail tercile")
    ax.plot(s.index, s.spend, color=col, ls=ls, lw=.8, alpha=.6, marker=".", ms=3, label=f"Affinity resident spending, {t.lower()} tercile")
ax.axhline(0, color="k", lw=.5, ls=":"); ax.set_ylabel("% change vs Jan 2020 (county median)")
ax.set_title("B. Raw series by local-retail-ownership tercile", fontsize=8.5, loc="left"); ax.legend(fontsize=6, frameon=False, loc="lower right")
ax.tick_params(axis="x", labelsize=7, rotation=30)
fig.suptitle("Figure 3. Pass-through test: does small-business revenue track local spending more closely where ownership is local?", fontsize=10, x=.01, ha="left")
fig.text(.01, .01, f"County×month, Jan 2020–Feb 2022, N = {int(pt.n.iloc[0]):,} obs, {int(pt.n_counties.iloc[0])} counties (Womply coverage). County FE + state×month FE; state-clustered 95% CIs.\nSources: Opportunity Insights Economic Tracker (Womply, Affinity Solutions); Study 2 proxies. COVID-period test, not the 2022–23 surge.", fontsize=6.8, color=G)
fig.tight_layout(rect=[0, .08, 1, .94]); fig.savefig(F/"fig3_passthrough.png", dpi=300); plt.close()

# Fig 4: event study
ev = pd.read_csv(O/"walmart_event_study.csv")
fig, ax = plt.subplots(figsize=(7.5, 4.2))
for o, col, lab, off in [("ln_nfpi_pc", "k", "Nonfarm proprietors' income per capita", -.12), ("ln_wage_pc", "#7f7f7f", "Wages & salaries per capita", 0), ("ln_pop", "#bbbbbb", "Population (selection check)", .12)]:
    g = ev[ev.outcome == o].sort_values("k")
    ax.errorbar(g.k+off, g.b, yerr=1.96*g.se, fmt="o-", color=col, ms=3.5, lw=1, capsize=1.5, label=lab)
ax.axhline(0, color="k", lw=.6, ls=":"); ax.axvline(-.5, color="k", lw=.6, ls="--")
ax.set_xlabel("Years relative to first Walmart opening in county (−5 and +10 are binned endpoints; −1 omitted)")
ax.set_ylabel("Log points ×100 relative to year −1")
ax.legend(fontsize=7.5, loc="upper left", framealpha=1, frameon=True, edgecolor="none")
fig.tight_layout(); fig.savefig(F/"fig4_walmart_event_study.png", dpi=300); plt.close()

# CT/MA table
keep = {"09001": "Fairfield", "09003": "Hartford", "09005": "Litchfield", "09007": "Middlesex", "09009": "New Haven", "09011": "New London", "09013": "Tolland", "09015": "Windham",
        "25003": "Berkshire", "25011": "Franklin", "25013": "Hampden", "25015": "Hampshire"}
c = df[df.fips.isin(keep)][["fips", "g_wk_priv_21_23", "g_wk_ret_21_23", "g_wk_priv_19_23", "g_pcpi_19_23", "d_nfpi_19_23", "g_wk_priv_17_19", "p_retail_local", "composite"]].copy()
c.insert(1, "county", c.fips.map(keep)); c.round(2).to_csv(O/"ct_ma_counties.csv", index=False)
nat = df[["g_wk_priv_21_23", "g_wk_ret_21_23", "g_wk_priv_19_23", "g_pcpi_19_23", "d_nfpi_19_23", "g_wk_priv_17_19"]].median()
print(c.round(2).to_string()); print("US county median:\n", nat.round(2))
