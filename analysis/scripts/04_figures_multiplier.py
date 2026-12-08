"""Figures (300 dpi PNG) and the illustrative leakage-multiplier table."""
import os, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '..'); FIG = os.path.join(A, 'figures'); OUT = os.path.join(A, 'output')
os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({'font.family': 'serif', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.alpha': .25, 'grid.linestyle': '-', 'savefig.dpi': 300, 'savefig.bbox': 'tight'})
HL = {'CT': '#b2182b', 'MA': '#2166ac'}; GREY = '#555555'
d = pd.read_csv(os.path.join(A, 'clean', 'state_analysis_dataset.csv'))
R = pd.read_csv(os.path.join(OUT, 'all_estimates.csv'))

# (1) M2V — national context only
m = pd.read_csv(os.path.join(A, '..', 'fred-m2v-2026-12-08.csv'), parse_dates=['observation_date'])
q = lambda t: f'{t:%Y}Q{(t.month - 1) // 3 + 1}'
rec = pd.read_csv(os.path.join(A, 'raw', 'fred', 'USREC.csv'), parse_dates=['observation_date'])
rec = rec[rec.observation_date >= '1959-01-01']; rec['grp'] = (rec.USREC.diff() != 0).cumsum()
fig, ax = plt.subplots(figsize=(7.5, 3.8))
for _, g in rec[rec.USREC == 1].groupby('grp'):
    ax.axvspan(g.observation_date.min(), g.observation_date.max() + pd.offsets.MonthEnd(0), color='#d9d9d9', lw=0, zorder=0)
ax.plot(m.observation_date, m.M2V, color='black', lw=1.3, zorder=2)
mx = m.loc[m.M2V.idxmax()]; mn = m.loc[m.M2V.idxmin()]; la = m.iloc[-1]; fi = m.iloc[0]
pts = [(fi, f'First: {fi.M2V:.3f} ({q(fi.observation_date)})', (10, 28)),
       (mx, f'Peak: {mx.M2V:.3f} ({q(mx.observation_date)})', (-150, 2)),
       (mn, f'Low: {mn.M2V:.3f} ({q(mn.observation_date)})', (-140, -4)),
       (la, f'Latest: {la.M2V:.3f} ({q(la.observation_date)})\n{100 * (la.M2V / mn.M2V - 1):+.1f}% since {q(mn.observation_date)}', (-75, 42))]
for r_, t, off in pts:
    ax.scatter(r_.observation_date, r_.M2V, s=16, color=HL['CT'], zorder=3)
    ax.annotate(t, (r_.observation_date, r_.M2V), xytext=off, textcoords='offset points', fontsize=7.5, arrowprops=dict(arrowstyle='-', lw=.5, color=GREY))
ax.set_ylabel('M2 velocity (nominal GDP / M2)'); ax.set_ylim(1.0, 2.35)
# title and source note live in the paper caption
fig.savefig(os.path.join(FIG, 'fig1_m2v.png')); plt.close()
ms = pd.DataFrame([dict(statistic='Observations (quarterly)', value=len(m), date=f'{q(fi.observation_date)}–{q(la.observation_date)}'),
    dict(statistic='First observation', value=round(fi.M2V, 3), date=q(fi.observation_date)), dict(statistic='Maximum', value=round(mx.M2V, 3), date=q(mx.observation_date)),
    dict(statistic='Minimum', value=round(mn.M2V, 3), date=q(mn.observation_date)), dict(statistic='Latest', value=round(la.M2V, 3), date=q(la.observation_date)),
    dict(statistic='Change, minimum to latest (%)', value=round(100 * (la.M2V / mn.M2V - 1), 1), date=f'{q(mn.observation_date)}→{q(la.observation_date)}'),
    dict(statistic='Mean, full sample', value=round(m.M2V.mean(), 3), date=''), dict(statistic='Pre-COVID level', value=round(m.set_index('observation_date').M2V.loc['2019-10-01'], 3), date='2019Q4')])
ms.to_csv(os.path.join(OUT, 'm2v_summary.csv'), index=False); print(ms)

# (2) scatter: proxies vs hardship change (raw and partial)
def scatter(ax, x, y, xl, title, partial=False):
    dd = d.copy()
    if partial:
        ctrl = 'expdiff_base + med_hh_inc + poverty + urban + unemp2019 + cost_burden + C(region)'
        dd['xr'] = smf.ols(f'{x} ~ {ctrl}', dd).fit().resid + dd[x].mean(); dd['yr'] = smf.ols(f'{y} ~ {ctrl}', dd).fit().resid + dd[y].mean(); xv, yv = 'xr', 'yr'
    else: xv, yv = x, y
    ax.scatter(dd[xv], dd[yv], s=14, color='#888888', edgecolor='none')
    f = smf.ols(f'{yv} ~ {xv}', dd).fit(cov_type='HC3'); xs = np.linspace(dd[xv].min(), dd[xv].max(), 50)
    pr = f.get_prediction(pd.DataFrame({xv: xs})).summary_frame(alpha=.05)
    ax.plot(xs, pr['mean'], color='black', lw=1); ax.fill_between(xs, pr.mean_ci_lower, pr.mean_ci_upper, color='black', alpha=.08, lw=0)
    for _, r in dd.iterrows():
        c = HL.get(r.st, GREY); fw = 'bold' if r.st in HL else 'normal'
        if r.st in HL: ax.scatter(r[xv], r[yv], s=30, color=c, zorder=3)
        ax.annotate(r.st, (r[xv], r[yv]), xytext=(2, 2), textcoords='offset points', fontsize=6 if r.st not in HL else 8, color=c, fontweight=fw)
    ax.set_xlabel(xl); ax.set_title(title + f'\nslope={f.params[xv]:.2f} (HC3 SE {f.bse[xv]:.2f}), R²={f.rsquared:.2f}, N={int(f.nobs)}', fontsize=9, loc='left')
fig, axs = plt.subplots(2, 2, figsize=(9.5, 8))
scatter(axs[0, 0], 'weak_circ_index', 'd_expdiff', 'Weak-circulation index (mean of z-scores; higher = weaker)', 'A. Composite index, bivariate')
scatter(axs[0, 1], 'weak_circ_index', 'd_expdiff', 'Weak-circulation index, residualized', 'B. Composite index, partial (S4 controls)', True)
scatter(axs[1, 0], 'sh_gm_retail', 'd_expdiff', 'General merchandise share of retail employment, 2019 (%)', 'C. Big-box proxy, bivariate')
scatter(axs[1, 1], 'sh_lt20_all', 'd_expdiff', 'Employment share in firms <20 employees, 2019 (%)', 'D. Small-firm proxy, bivariate')
for a in axs.flat: a.set_ylabel('Δ pp difficulty paying usual expenses\n(Jul–Oct 2021 → Jun–Dec 2022)')
fig.tight_layout()
fig.text(0, -0.01, 'Sources: Census Household Pulse Survey PUF wks 34–39, 46–52; SUSB 2019; CBP 2019; Nonemployer Statistics 2019; ACS 2019. Shaded band = 95% CI of fitted line.', fontsize=7, color=GREY)
fig.savefig(os.path.join(FIG, 'fig2_scatter_proxy_vs_hardship.png')); plt.close()

# (3) coefficient plot across specifications
LAB = {'weak_circ_index': 'Composite index (+ expected)', 'sh_lt20_all': 'Firms <20, all ind. (− expected)', 'sh_lt500_all': 'Firms <500, all ind. (− expected)',
       'sh_lt20_retail': 'Retail firms <20 (− expected)', 'sh_lt500_retail': 'Retail firms <500 (− expected)', 'nonemp_per1k': 'Nonemployers per 1k (− expected)',
       'sh_gm_retail': 'Gen. merchandise share (+ expected)', 'sh_wcs_retail': 'Warehouse/supercenter share (+ expected)'}
specs = ['S1 bivariate', 'S2 + baseline level', 'S3 + SES controls', 'S4 + region FE (primary)', 'S5 + labor mkt change, price level', 'S6 S4 + measured price growth']
cols = ['#d0d0d0', '#a8a8a8', '#707070', '#000000', '#2166ac', '#b2182b']
fig, axs = plt.subplots(1, 3, figsize=(13.5, 5.6), sharey=True)
for ax, y, t in [(axs[0], 'd_expdiff', 'A. Δ difficulty paying usual\nexpenses, 2021→2022 (pp)'), (axs[1], 'd_foodins', 'B. Δ food insufficiency,\n2021→2022 (pp)'), (axs[2], 'price_very_stress_22', 'C. Price increases "very stressful",\nSep–Dec 2022 (level, %)')]:
    r = R[(R.outcome == y) & (R['sample'] == 'All 51') & (R.weight == 'none')]
    for i, p in enumerate(LAB):
        for j, s in enumerate(specs):
            q = r[(r.proxy == p) & (r.spec == s)].iloc[0]; yy = i + (j - 2.5) * .13
            ax.errorbar(q.coef_per_SD, yy, xerr=[[q.coef_per_SD - q.ci_lo], [q.ci_hi - q.coef_per_SD]], fmt='o', ms=3.5, color=cols[j], lw=1, label=s if (i == 0) else None)
    ax.axvline(0, color='black', lw=.7); ax.set_title(t, fontsize=10, loc='left'); ax.set_xlabel('Coefficient per 1 SD of proxy (95% CI, HC3)')
axs[0].set_yticks(range(len(LAB))); axs[0].set_yticklabels(LAB.values()); axs[0].invert_yaxis()
fig.tight_layout(rect=(0, 0.06, 1, 1)); h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc='lower center', ncol=6, fontsize=7.5, frameon=False, bbox_to_anchor=(0.5, 0.0))
fig.text(0, -0.03, 'N = 51 (50 states + DC). Each point is a separate OLS regression. "Expected" = sign implied by the hypothesis. Panel C has no pre-period; S2+ control for 2021 expense-difficulty level.', fontsize=7, color=GREY)
fig.savefig(os.path.join(FIG, 'fig3_coefficient_plot.png')); plt.close()

# (4) illustrative multiplier
rs = np.linspace(0, .8, 200)
fig, ax = plt.subplots(figsize=(6, 3.8))
ax.plot(rs * 100, 1 / (1 - rs), color='black', lw=1.4)
for r_, lab in [(.15, ''), (.3, ''), (.45, ''), (.6, '')]:
    ax.scatter(r_ * 100, 1 / (1 - r_), color=HL['CT'], s=18, zorder=3); ax.annotate(f'r={r_:.2f} → k={1/(1-r_):.2f}', (r_ * 100, 1 / (1 - r_)), xytext=(8, -12), textcoords='offset points', fontsize=8)
ax.set_xlabel('Assumed local re-spend (retention) share per round, r (%)'); ax.set_ylabel('Implied local multiplier, k = 1/(1 − r)')
ax.set_title('ILLUSTRATIVE: geometric leakage multiplier under assumed retention rates', fontsize=9.5, loc='left')
fig.text(0, -0.03, 'Not estimated from data. Assumes a constant retention share every round and no other leakages, lags, or capacity constraints.', fontsize=7, color=GREY)
fig.savefig(os.path.join(FIG, 'fig4_illustrative_multiplier.png')); plt.close()
tab = pd.DataFrame({'retention_share_r': [.1, .15, .2, .25, .3, .35, .4, .45, .5, .6, .7]})
tab['multiplier_k'] = 1 / (1 - tab.retention_share_r)
tab['local_activity_per_$100_initial'] = 100 * tab.multiplier_k
tab['after_3_rounds_$'] = 100 * (1 + tab.retention_share_r + tab.retention_share_r ** 2)
tab['rounds_until_re-spend_<=$1'] = np.ceil(np.log(1 / 100) / np.log(tab.retention_share_r)).astype(int)
tab.round(3).to_csv(os.path.join(OUT, 'illustrative_multiplier_table.csv'), index=False)
# change in multiplier when retention falls by 10 pp
chg = pd.DataFrame({'r_from': [.5, .4, .3, .2], 'r_to': [.4, .3, .2, .1]}); chg['k_from'] = 1 / (1 - chg.r_from); chg['k_to'] = 1 / (1 - chg.r_to); chg['pct_change_k'] = 100 * (chg.k_to / chg.k_from - 1)
chg.round(3).to_csv(os.path.join(OUT, 'illustrative_multiplier_change.csv'), index=False)

# (5) ranked bar chart
s = d.sort_values('d_expdiff')
fig, ax = plt.subplots(figsize=(6.5, 9))
ax.barh(s.st, s.d_expdiff, color=[HL.get(x, '#a6a6a6') for x in s.st], height=.75)
ax.axvline(d.d_expdiff.median(), color='black', lw=.7, ls='--'); ax.text(d.d_expdiff.median() + .1, 1, 'median', fontsize=7)
for i, (st, v) in enumerate(zip(s.st, s.d_expdiff)):
    if st in HL: ax.text(v + .15, i, f'{v:.1f} pp', va='center', fontsize=8, color=HL[st], fontweight='bold')
ax.set_xlabel('Change in % of adults finding it somewhat/very difficult to pay usual expenses\n(Jul–Oct 2021 → Jun–Dec 2022, percentage points)'); ax.tick_params(axis='y', labelsize=7); ax.grid(axis='y', visible=False)
ax.set_title('Rise in household expense hardship by state', fontsize=10, loc='left')
fig.text(0, -0.01, 'Source: Census Household Pulse Survey PUF, person-weighted; author calculations.', fontsize=7, color=GREY)
fig.savefig(os.path.join(FIG, 'fig5_ranked_hardship_change.png')); plt.close()

# (6) event study
e = pd.read_csv(os.path.join(OUT, 'event_study_wci.csv'))
wkdate = pd.read_csv(os.path.join(A, 'raw', 'pulse_week_dates.csv'), parse_dates=['start', 'end']); wkdate['mid'] = wkdate.start + (wkdate.end - wkdate.start) / 2
e = e.merge(wkdate[['week', 'mid']], on='week')
fig, ax = plt.subplots(figsize=(7, 3.6))
eb = e[e.week < 40]; ax.axvspan(eb.mid.min() - pd.Timedelta(days=7), eb.mid.max() + pd.Timedelta(days=7), color='grey', alpha=.12, lw=0)
e = e[e.week >= 40]; ax.errorbar(e.mid, e.coef, yerr=1.96 * e.se, fmt='o', ms=3, color='black', lw=.8, capsize=0)
import matplotlib.dates as mdates; ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7])); ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
ax.axhline(0, color='black', lw=.7); ax.axvspan(pd.Timestamp('2022-06-01'), pd.Timestamp('2022-12-19'), color=HL['CT'], alpha=.08, lw=0)
ax.set_ylabel('pp per 1 SD of index\n(relative to Jul–Oct 2021 baseline)')
fig.savefig(os.path.join(FIG, 'fig6_event_study.png')); plt.close()
print(tab.round(2).to_string()); print(chg.round(2).to_string())

# (7) COVID employment recovery vs small-firm share
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, x, xl in [(axs[0], 'sh_lt20_all', 'Employment share in firms <20 employees, 2019 (%)'), (axs[1], 'sh_lt500_all', 'Employment share in firms <500 employees, 2019 (%)')]:
    ax.scatter(d[x], d.emp_rec_feb20_dec22, s=14, color='#888888', edgecolor='none')
    f = smf.ols(f'emp_rec_feb20_dec22 ~ {x}', d).fit(cov_type='HC3'); xs = np.linspace(d[x].min(), d[x].max(), 50)
    pr = f.get_prediction(pd.DataFrame({x: xs})).summary_frame(alpha=.05)
    ax.plot(xs, pr['mean'], color='black', lw=1); ax.fill_between(xs, pr.mean_ci_lower, pr.mean_ci_upper, color='black', alpha=.08, lw=0)
    for _, r in d.iterrows():
        c = HL.get(r.st, GREY)
        if r.st in HL: ax.scatter(r[x], r.emp_rec_feb20_dec22, s=30, color=c, zorder=3)
        ax.annotate(r.st, (r[x], r.emp_rec_feb20_dec22), xytext=(2, 2), textcoords='offset points', fontsize=6 if r.st not in HL else 8, color=c, fontweight='bold' if r.st in HL else 'normal')
    ax.axhline(0, color='black', lw=.6, ls=':'); ax.set_xlabel(xl); ax.set_ylabel('Payroll employment, Dec 2022 vs Feb 2020\n(100 × log change)')
    ax.set_title(f'slope={f.params[x]:.2f} (HC3 SE {f.bse[x]:.2f}), R²={f.rsquared:.2f}, N=51', fontsize=9, loc='left')
fig.suptitle('COVID-era employment recovery vs. pre-pandemic small-business share (bivariate)', fontsize=10, x=0.01, ha='left')
fig.tight_layout(); fig.text(0, -0.02, 'Sources: BLS CES total nonfarm payrolls (SA) via FRED {ST}NA; Census SUSB 2019.', fontsize=7, color=GREY)
fig.savefig(os.path.join(FIG, 'fig7_covid_recovery.png')); plt.close()
