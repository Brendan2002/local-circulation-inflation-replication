"""Compile markdown summary tables used in results.md -> ../output/summary_tables.md"""
import os, pandas as pd
from statsmodels.stats.multitest import multipletests
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'output')
R = pd.read_csv(os.path.join(O, 'all_estimates.csv'))
LAB = {'weak_circ_index': 'Composite weak-circulation index (+)', 'sh_lt20_all': 'Emp. share, firms <20, all industries (−)', 'sh_lt500_all': 'Emp. share, firms <500, all industries (−)',
       'sh_lt20_retail': 'Retail emp. share, firms <20 (−)', 'sh_lt500_retail': 'Retail emp. share, firms <500 (−)', 'nonemp_per1k': 'Nonemployers per 1,000 residents (−)',
       'sh_gm_retail': 'General merchandise share of retail emp. (+)', 'sh_wcs_retail': 'Warehouse club/supercenter share of retail emp. (+)'}
def f(q): s = '***' if q.p < .01 else '**' if q.p < .05 else '*' if q.p < .1 else ''; return f'{q.coef_per_SD:.2f}{s} [{q.ci_lo:.2f}, {q.ci_hi:.2f}]'
base = R[(R['sample'] == 'All 51') & (R.weight == 'none')]
out = []
def outcome_table(spec, outs, title):
    r = base[base.spec == spec]; rows = []
    for p in LAB:
        row = {'Proxy (expected sign)': LAB[p]}
        for y, n in outs:
            q = r[(r.proxy == p) & (r.outcome == y)]
            row[n] = f(q.iloc[0]) if len(q) else '—'
        rows.append(row)
    out.append(f'### {title}\n\n' + pd.DataFrame(rows).to_markdown(index=False))
outcome_table('S4 + region FE (primary)', [('d_expdiff', 'Δ expense difficulty 21→22'), ('d_expvery', 'Δ "very difficult" 21→22'), ('d_foodins', 'Δ food insufficiency 21→22'),
     ('d_expdiff_late', 'Δ expense difficulty 21→23'), ('d_foodins_early', 'Δ food insuff. 21Q2→22')], 'TABLE_A Felt hardship (changes), primary spec S4')
outcome_table('S4 + region FE (primary)', [('price_very_stress_22', 'Price incr. very stressful, 2022'), ('price_mod_very_stress_22', 'Moderately/very stressful, 2022'), ('price_very_stress_23', 'Very stressful, 2023'),
     ('infl_irpd_21_23', 'Measured price growth 21→23 (BEA IRPD)')], 'TABLE_A2 Price-stress levels and measured inflation, spec S4')
outcome_table('S6 S4 + measured price growth', [('d_expdiff', 'Δ expense difficulty 21→22'), ('d_expvery', 'Δ "very difficult"'), ('d_foodins', 'Δ food insufficiency'), ('price_very_stress_22', 'Price very stressful 2022'), ('price_very_stress_23', 'Price very stressful 2023')],
     'TABLE_S6 Same inflation, different pain: S4 + BEA price growth 2021→22')
for y, nm in [('d_expdiff', 'Δ expense difficulty'), ('price_very_stress_22', 'Price increases very stressful, 2022')]:
    r = base[base.outcome == y]; rows = []
    for p in LAB:
        row = {'Proxy': LAB[p]}
        for s in r.spec.unique():
            q = r[(r.proxy == p) & (r.spec == s)].iloc[0]; row[s.split(' ')[0]] = f(q) + f' (R²={q.r2:.2f})'
        rows.append(row)
    out.append(f'### TABLE_B Across specifications: {nm}\n\n' + pd.DataFrame(rows).to_markdown(index=False))
r = R[(R.outcome == 'd_expdiff') & (R.spec.str.startswith('S4'))]; rows = []
for p in LAB:
    row = {'Proxy': LAB[p]}
    for _, q in r[r.proxy == p].iterrows():
        k = 'Pop-weighted WLS' if q.weight != 'none' else q['sample']; k = "Drop Cook's D>4/N" if k.startswith('Drop Cook') else k
        row[k] = f(q) + f' n={q.N}'
    rows.append(row)
out.append('### TABLE_C Robustness, Δ expense difficulty, spec S4\n\n' + pd.DataFrame(rows).to_markdown(index=False))
rows = []
for y in ['d_expdiff', 'd_expvery', 'd_foodins', 'price_very_stress_22', 'price_very_stress_23', 'infl_irpd_21_23']:
    q = base[(base.spec.str.startswith('S4')) & (base.outcome == y)]
    adj = multipletests(q.p, method='holm')[1]
    rows.append({'Outcome': y, 'min raw p (proxy)': f'{q.p.min():.3f} ({q.loc[q.p.idxmin(), "proxy"]})', 'min Holm-adjusted p (8 proxies)': f'{adj.min():.3f}',
                 'n proxies with hypothesized sign': int(sum((q.coef_per_SD > 0) == (q.proxy.map(lambda x: LAB[x].endswith('(+)'))))) if y != 'infl_irpd_21_23' else '—'})
out.append('### TABLE_D Multiple-testing check (spec S4)\n\n' + pd.DataFrame(rows).to_markdown(index=False))
pg = pd.read_csv(os.path.join(O, 'price_growth_vs_hardship.csv')); pg['spec'] = ['bivariate', 'S4 controls'] * 3
out.append('### TABLE_P Measured price growth (BEA IRPD 2021→22, per 1 log-pt) as predictor of hardship\n\n' + pg[['outcome', 'spec', 'coef', 'se', 'p', 'r2', 'N']].round(3).to_markdown(index=False))
cv = pd.read_csv(os.path.join(O, 'covid_recovery_estimates.csv')); cv = cv[cv['sample'] == 'All 51']; rows = []
for (y, p), g in cv.groupby(['outcome', 'proxy'], sort=False):
    row = {'Outcome': y, 'Proxy': p}
    for _, q in g.iterrows(): row[q.spec.split(' ')[0]] = f(q)
    rows.append(row)
out.append('### TABLE_COVID Employment recovery (per 1 SD of proxy)\n\n' + pd.DataFrame(rows).to_markdown(index=False))
out.append('### DESC\n\n' + pd.read_csv(os.path.join(O, 'descriptives.csv'), index_col=0).to_markdown())
c = pd.read_csv(os.path.join(O, 'correlations.csv'), index_col=0)
v = ['d_expdiff', 'd_foodins', 'infl_irpd_21_23', 'weak_circ_index', 'sh_lt20_all', 'sh_lt20_retail', 'nonemp_per1k', 'sh_gm_retail', 'med_hh_inc', 'poverty', 'urban', 'cost_burden']
out.append('### CORR\n\n' + c.loc[v, v].to_markdown())
for n in ['illustrative_multiplier_table', 'illustrative_multiplier_change', 'm2v_summary', 'panel_did']:
    out.append(f'### {n}\n\n' + pd.read_csv(os.path.join(O, n + '.csv')).round(3).to_markdown(index=False))
open(os.path.join(O, 'summary_tables.md'), 'w').write('\n\n'.join(out) + '\n')
