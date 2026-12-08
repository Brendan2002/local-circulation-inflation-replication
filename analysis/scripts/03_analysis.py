"""Cross-sectional and panel analysis. Writes markdown tables to ../output/*.md and CSVs."""
import os, numpy as np, pandas as pd, statsmodels.formula.api as smf, statsmodels.api as sm
H = os.path.dirname(os.path.abspath(__file__)); CLEAN = os.path.join(H, '..', 'clean'); OUT = os.path.join(H, '..', 'output')
os.makedirs(OUT, exist_ok=True)
d = pd.read_csv(os.path.join(CLEAN, 'state_analysis_dataset.csv'))
PROXIES = {  # name: (label, sign under hypothesis: + means "more of X -> more hardship growth")
    'weak_circ_index': ('Composite weak-circulation index (higher = weaker)', '+'),
    'sh_lt20_all': ('Emp. share, firms <20 employees (all industries)', '-'),
    'sh_lt500_all': ('Emp. share, firms <500 employees (all industries)', '-'),
    'sh_lt20_retail': ('Retail emp. share, firms <20 employees', '-'),
    'sh_lt500_retail': ('Retail emp. share, firms <500 employees', '-'),
    'nonemp_per1k': ('Nonemployer establishments per 1,000 residents', '-'),
    'sh_gm_retail': ('General merchandise (NAICS 452) share of retail emp.', '+'),
    'sh_wcs_retail': ('Warehouse clubs & supercenters (452311) share of retail emp.', '+'),
}
for p in PROXIES: d[p + '_z'] = (d[p] - d[p].mean()) / d[p].std()
CTRL = 'med_hh_inc + poverty + urban + unemp2019 + cost_burden'
SPECS = {
    'S1 bivariate': '{y} ~ {x}',
    'S2 + baseline level': '{y} ~ {x} + {base}',
    'S3 + SES controls': '{y} ~ {x} + {base} + ' + CTRL,
    'S4 + region FE (primary)': '{y} ~ {x} + {base} + ' + CTRL + ' + C(region)',
    'S5 + labor mkt change, price level': '{y} ~ {x} + {base} + ' + CTRL + ' + C(region) + d_unemp + rpp2019',
    'S6 S4 + measured price growth': '{y} ~ {x} + {base} + ' + CTRL + ' + C(region) + infl_irpd_21_22',
}
OUTCOMES = {
    'd_expdiff': ('Δ % adults: somewhat/very difficult to pay usual expenses, 2021 Q3 → 2022 H2', 'expdiff_base'),
    'd_expvery': ('Δ % adults: very difficult to pay usual expenses, 2021 Q3 → 2022 H2', 'expvery_base'),
    'd_foodins': ('Δ % adults in food-insufficient households, 2021 Q3 → 2022 H2', 'foodins_base'),
    'price_very_stress_22': ('% adults: recent price increases "very stressful", Sep–Dec 2022 (level)', 'expdiff_base'),
    'price_mod_very_stress_22': ('% adults: price increases moderately/very stressful, Sep–Dec 2022 (level)', 'expdiff_base'),
    'price_very_stress_23': ('% adults: price increases "very stressful", 2023 (level)', 'expdiff_base'),
    'd_expdiff_late': ('Δ % difficulty paying expenses, 2021 Q3 → 2023', 'expdiff_base'),
    'd_foodins_early': ('Δ % food insufficiency, 2021 Q2 → 2022 H2', 'foodins_early'),
    'infl_irpd_21_23': ('BEA implicit regional price deflator, 100×log change 2021→2023', 'rpp2019'),
}
def fit(formula, data, w=None):
    m = smf.wls(formula, data, weights=w).fit(cov_type='HC3') if w is not None else smf.ols(formula, data).fit(cov_type='HC3')
    return m
rows = []
def run(y, x, spec, data, sample='All 51', w=None):
    base = OUTCOMES[y][1]
    f = SPECS[spec].format(y=y, x=x + '_z', base=base)
    if y == 'infl_irpd_21_23':
        if spec.startswith('S6'): return None
        f = f.replace(' + rpp2019', '')  # rpp2019 already the "baseline" for price outcome
    m = fit(f, data, None if w is None else data[w])
    b, se = m.params[x + '_z'], m.bse[x + '_z']; ci = m.conf_int().loc[x + '_z']
    rows.append(dict(outcome=y, proxy=x, spec=spec, sample=sample, weight=w or 'none', coef_per_SD=b, se_HC3=se, ci_lo=ci[0], ci_hi=ci[1],
                     p=m.pvalues[x + '_z'], r2=m.rsquared, adj_r2=m.rsquared_adj, N=int(m.nobs), sd_x=d[x].std(), coef_per_unit=b / d[x].std()))
    return m
models = {}
for y in OUTCOMES:
    for x in PROXIES:
        for s in SPECS:
            m_ = run(y, x, s, d)
            if m_ is not None: models[(y, x, s)] = m_
# robustness on primary outcome, primary spec
P = 'S4 + region FE (primary)'
for x in PROXIES:
    run('d_expdiff', x, P, d[d.st != 'DC'], 'Drop DC')
    run('d_expdiff', x, P, d[~d.st.isin(['DC', 'AK', 'HI'])], 'Drop DC, AK, HI')
    run('d_expdiff', x, P, d, 'All 51', 'pop2019')
    m = models[('d_expdiff', x, P)]
    infl = m.get_influence(); cook = infl.cooks_distance[0]
    keep = cook <= 4 / len(d)
    run('d_expdiff', x, P, d[keep], f'Drop Cook\'s D>4/N (n_drop={int((~keep).sum())})')
    lo, hi = d[x].quantile([.05, .95]); dd = d.copy(); dd[x + '_z'] = ((dd[x].clip(lo, hi)) - dd[x].clip(lo, hi).mean()) / dd[x].clip(lo, hi).std()
    run('d_expdiff', x, P, dd, 'Winsorize proxy 5/95')
R = pd.DataFrame(rows); R.to_csv(os.path.join(OUT, 'all_estimates.csv'), index=False)

# ---------- descriptives & correlations ----------
VARS = ['d_expdiff', 'd_expvery', 'd_foodins', 'price_very_stress_22', 'infl_irpd_21_22', 'infl_irpd_21_23', 'emp_rec_feb20_dec22', 'expdiff_base', 'expdiff_peak', 'foodins_base'] + list(PROXIES) + ['med_hh_inc', 'poverty', 'urban', 'unemp2019', 'cost_burden', 'd_unemp', 'rpp2019', 'sh_accomfood']
desc = d[VARS].describe().T[['count', 'mean', 'std', 'min', '50%', 'max']].round(2)
corr = d[VARS].corr().round(2)
desc.to_csv(os.path.join(OUT, 'descriptives.csv')); corr.to_csv(os.path.join(OUT, 'correlations.csv'))

# ---------- full regression tables (markdown) for primary outcome ----------
def full_table(y, x):
    cols = []; names = []
    for s in SPECS:
        if (y, x, s) not in models: continue
        m = models[(y, x, s)]; names.append(s.split(' ')[0])
        c = {}
        for k in m.params.index:
            star = '***' if m.pvalues[k] < .01 else '**' if m.pvalues[k] < .05 else '*' if m.pvalues[k] < .1 else ''
            c[k] = f'{m.params[k]:.3f}{star} ({m.bse[k]:.3f})'
        c['N'] = str(int(m.nobs)); c['R²'] = f'{m.rsquared:.3f}'; c['Adj. R²'] = f'{m.rsquared_adj:.3f}'
        cols.append(pd.Series(c))
    t = pd.concat(cols, axis=1); t.columns = names
    order = [x + '_z'] + [i for i in t.index if i not in (x + '_z', 'Intercept', 'N', 'R²', 'Adj. R²')] + ['Intercept', 'N', 'R²', 'Adj. R²']
    return t.loc[order].fillna('')
with open(os.path.join(OUT, 'regression_tables.md'), 'w') as f:
    for y in ['d_expdiff', 'd_foodins', 'price_very_stress_22', 'infl_irpd_21_23']:
        for x in ['weak_circ_index', 'sh_lt20_all', 'sh_gm_retail']:
            f.write(f'\n#### Outcome: {OUTCOMES[y][0]} — key regressor: {PROXIES[x][0]} (standardized, per 1 SD)\n\n')
            f.write(full_table(y, x).to_markdown() + '\n\nHC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.\n')

# ---------- panel: state x week ----------
pp = pd.read_csv(os.path.join(CLEAN, 'state_week_panel.csv'))
pp = pp[pp.week >= 34].copy()
pp['wci_z'] = (pp.weak_circ_index - d.weak_circ_index.mean()) / d.weak_circ_index.std()
for w in range(40, 64): pp[f'ix{w}'] = pp.wci_z * (pp.week == w)
ev = smf.ols('exp_diff_share ~ C(state_fips) + C(week) + ' + ' + '.join([f'ix{w}' for w in range(40, 64)]), pp).fit(cov_type='cluster', cov_kwds={'groups': pp.state_fips})
evt = pd.DataFrame({'week': range(40, 64), 'coef': [ev.params[f'ix{w}'] for w in range(40, 64)], 'se': [ev.bse[f'ix{w}'] for w in range(40, 64)]})
evt = pd.concat([pd.DataFrame({'week': list(range(34, 40)), 'coef': [0.0]*6, 'se': [0.0]*6}), evt]); evt.to_csv(os.path.join(OUT, 'event_study_wci.csv'), index=False)
# pooled DiD-style: index x post (weeks 46+), state & week FE, clustered by state
pp['post'] = (pp.week >= 46).astype(int)
did = {}
for x in ['weak_circ_index', 'sh_lt20_all', 'sh_gm_retail']:
    pp['xz'] = (pp[x] - d[x].mean()) / d[x].std()
    m = smf.ols('exp_diff_share ~ C(state_fips) + C(week) + xz:post', pp).fit(cov_type='cluster', cov_kwds={'groups': pp.state_fips})
    did[x] = (m.params['xz:post'], m.bse['xz:post'], m.pvalues['xz:post'], int(m.nobs))
pd.DataFrame(did, index=['coef', 'se', 'p', 'N']).T.to_csv(os.path.join(OUT, 'panel_did.csv'))
print(pd.DataFrame(did, index=['coef', 'se', 'p', 'N']).T)
print(R[(R.spec == P) & (R['sample'] == 'All 51') & (R.weight == 'none')][['outcome', 'proxy', 'coef_per_SD', 'ci_lo', 'ci_hi', 'p', 'r2']].round(3).to_string())

# ---------- "same inflation, different pain": does measured price growth predict hardship? ----------
pg = []
for y in ['d_expdiff', 'd_foodins', 'price_very_stress_22']:
    for f in [f'{y} ~ infl_irpd_21_22', f'{y} ~ infl_irpd_21_22 + {OUTCOMES[y][1]} + ' + CTRL + ' + C(region)']:
        m = smf.ols(f, d).fit(cov_type='HC3'); pg.append(dict(outcome=y, formula=f, coef=m.params['infl_irpd_21_22'], se=m.bse['infl_irpd_21_22'], p=m.pvalues['infl_irpd_21_22'], r2=m.rsquared, N=int(m.nobs)))
pd.DataFrame(pg).to_csv(os.path.join(OUT, 'price_growth_vs_hardship.csv'), index=False); print(pd.DataFrame(pg).round(3).to_string())

# ---------- COVID employment recovery (original draft claim) ----------
cv = []
CV_SPECS = {'C1 bivariate': '{y} ~ {x}', 'C2 + industry exposure': '{y} ~ {x} + sh_accomfood',
            'C3 + SES, urban, region FE': '{y} ~ {x} + sh_accomfood + med_hh_inc + poverty + urban + unemp2019 + C(region)',
            'C4 C3 + trough depth': '{y} ~ {x} + sh_accomfood + med_hh_inc + poverty + urban + unemp2019 + C(region) + emp_trough_drop'}
for y in ['emp_rec_feb20_dec22', 'emp_rec_feb20_dec21', 'emp_share_regained_dec21']:
    for x in ['sh_lt20_all', 'sh_lt500_all', 'nonemp_per1k', 'weak_circ_index']:
        for sn, sf in CV_SPECS.items():
            for samp, dd in [('All 51', d), ('Drop DC', d[d.st != 'DC'])]:
                m = smf.ols(sf.format(y=y, x=x + '_z'), dd).fit(cov_type='HC3'); ci = m.conf_int().loc[x + '_z']
                cv.append(dict(outcome=y, proxy=x, spec=sn, sample=samp, coef_per_SD=m.params[x + '_z'], se_HC3=m.bse[x + '_z'], ci_lo=ci[0], ci_hi=ci[1], p=m.pvalues[x + '_z'], r2=m.rsquared, N=int(m.nobs)))
CV = pd.DataFrame(cv); CV.to_csv(os.path.join(OUT, 'covid_recovery_estimates.csv'), index=False)
print(CV[(CV['sample'] == 'All 51')].pivot_table(index=['outcome', 'proxy'], columns='spec', values='coef_per_SD').round(2).to_string())
print(CV[(CV['sample'] == 'All 51')].pivot_table(index=['outcome', 'proxy'], columns='spec', values='p').round(3).to_string())
