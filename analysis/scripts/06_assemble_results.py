"""Assemble results.md from results_narrative.md + generated tables."""
import os, re
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
t = open(os.path.join(A, 'output', 'summary_tables.md')).read()
sec = {m.group(1): m.group(0) for m in re.finditer(r'### (\S+)[^\n]*\n.*?(?=\n### |\Z)', t, re.S)}
main = '\n\n'.join(sec[k] for k in ['TABLE_A', 'TABLE_A2', 'TABLE_S6', 'TABLE_B', 'TABLE_C', 'TABLE_D', 'TABLE_P'] if k in sec)
# TABLE_B appears twice (two outcomes); capture both
main = main.replace(sec['TABLE_B'], '\n\n'.join(m.group(0) for m in re.finditer(r'### TABLE_B[^\n]*\n.*?(?=\n### |\Z)', t, re.S)))
main = main.replace(sec['TABLE_P'], sec['TABLE_P'] + '\n\n' + sec['TABLE_COVID'])
mult = sec['illustrative_multiplier_table'] + '\n\n' + sec['illustrative_multiplier_change']
appx = sec['DESC'] + '\n\n' + sec['CORR'] + '\n\n' + sec['panel_did']
full = open(os.path.join(A, 'output', 'regression_tables.md')).read()
n = open(os.path.join(A, 'results_narrative.md')).read()
n = n.replace('{TABLES_MAIN}', main).replace('{TABLES_MULT}', mult).replace('{TABLES_APPX}', appx).replace('{TABLES_FULL}', full)
n = re.sub(r'### TABLE_(\w+) ', r'### Table \1. ', n)
for a, b in [('### illustrative_multiplier_table', '### Table M1. Illustrative multiplier under assumed retention rates'), ('### illustrative_multiplier_change', '### Table M2. Illustrative change in k when retention falls 10 pp'),
             ('### DESC', '### Table X1. Descriptive statistics (N = 51)'), ('### CORR', '### Table X2. Correlation matrix'), ('### panel_did', '### Table X3. State-week panel: proxy (z) × post-June-2022, state & week FE, clustered SEs')]:
    n = n.replace(a, b)
n = n.replace('| Unnamed: 0      |', '| Proxy           |')
open(os.path.join(A, 'results.md'), 'w').write(n)
