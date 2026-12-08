"""Build the state-level analysis dataset from raw public files in ../raw.
Every input is a bulk file downloaded from a public federal endpoint (see ../raw/SOURCES.md)."""
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, '..', 'raw'); CLEAN = os.path.join(H, '..', 'clean')
os.makedirs(CLEAN, exist_ok=True)

ABBR = dict(zip([1,2,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,49,50,51,53,54,55,56],
 'AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split()))
# Census Bureau regions
NE_ = 'CT ME MA NH RI VT NJ NY PA'.split(); MW = 'IL IN MI OH WI IA KS MN MO NE ND SD'.split()
SO = 'DE DC FL GA MD NC SC VA WV AL KY MS TN AR LA OK TX'.split()
def region(a): return 'Northeast' if a in NE_ else 'Midwest' if a in MW else 'South' if a in SO else 'West'
d = pd.DataFrame({'state_fips': list(ABBR), 'st': list(ABBR.values())}); d['region'] = d.st.map(region)

# ---------- Household Pulse Survey (state x week weighted shares) ----------
p = pd.read_csv(os.path.join(RAW, 'pulse', 'pulse_state_week.csv'))
p = p[p.state_fips.isin(ABBR)]
def win(var, weeks, name):
    s = p[p.week.isin(weeks)].groupby('state_fips')[var].mean().rename(name); return s
BASE = range(34, 40)      # Jul 21 - Oct 11, 2021 (Phase 3.2): first weeks with EXPNS_DIF
PEAK = range(46, 53)      # Jun 1 - Dec 12, 2022 (Phases 3.5-3.6): CPI y/y peak 9.1% Jun 2022
LATE = range(53, 64)      # Jan 4 - Oct 30, 2023 (Phases 3.7-3.10)
EARLY = range(28, 34)     # Apr 14 - Jul 5, 2021 (Phase 3.1) food insufficiency only
for var, short in [('exp_diff_share', 'expdiff'), ('exp_very_share', 'expvery'), ('food_insuff_share', 'foodins')]:
    for w, nm in [(BASE, 'base'), (PEAK, 'peak'), (LATE, 'late')]:
        d = d.merge(win(var, w, f'{short}_{nm}'), left_on='state_fips', right_index=True, how='left')
d = d.merge(win('food_insuff_share', EARLY, 'foodins_early'), left_on='state_fips', right_index=True, how='left')
for s in ['expdiff', 'expvery', 'foodins']:
    d[f'd_{s}'] = d[f'{s}_peak'] - d[f'{s}_base']; d[f'd_{s}_late'] = d[f'{s}_late'] - d[f'{s}_base']
d['d_foodins_early'] = d['foodins_peak'] - d['foodins_early']
d = d.merge(p[p.week.isin(PEAK)].groupby('state_fips').n_exp.sum().rename('n_resp_peak'), left_on='state_fips', right_index=True)

# ---------- SUSB 2019: enterprise-size employment shares ----------
s = pd.read_excel(os.path.join(RAW, 'us_state_naics_detailedsizes_2019.xlsx'), header=2, dtype=str)
s['Employment'] = pd.to_numeric(s['Employment'], errors='coerce'); s['fips'] = s['State'].astype(int)
def susb(naics, size): return s[(s.NAICS == naics) & (s['Enterprise Size'] == size)].set_index('fips')['Employment']
for naics, tag in [('--', 'all'), ('44-45', 'retail')]:
    tot = susb(naics, '01: Total')
    d[f'sh_lt20_{tag}'] = d.state_fips.map(susb(naics, '06: <20 employees') / tot * 100)
    d[f'sh_lt500_{tag}'] = d.state_fips.map(susb(naics, '19: <500 employees') / tot * 100)

# ---------- CBP 2019: general merchandise & warehouse club/supercenter share of retail ----------
c = pd.read_csv(os.path.join(RAW, 'cbp19st.txt'), dtype={'fipstate': str, 'naics': str})
c = c[c.lfo == '-']; c['fips'] = c.fipstate.astype(int)
def cbp(code, col='emp'): return c[c.naics == code].set_index('fips')[col]
ret_emp, ret_est = cbp('44----'), cbp('44----', 'est')
d['sh_gm_retail'] = d.state_fips.map(cbp('452///') / ret_emp * 100)          # NAICS 452 general merchandise
d['sh_wcs_retail'] = d.state_fips.map(cbp('452311') / ret_emp * 100)         # warehouse clubs & supercenters
d['gm_est_share'] = d.state_fips.map(cbp('452///', 'est') / ret_est * 100)
d['wcs_flag'] = d.state_fips.map(c[c.naics == '452311'].set_index('fips')['emp_nf'])

# ---------- Population (Census Vintage 2019) ----------
pop = pd.read_csv(os.path.join(RAW, 'nst-est2019-alldata.csv'))
pop = pop[pop.SUMLEV == 40].set_index('STATE')['POPESTIMATE2019']; d['pop2019'] = d.state_fips.map(pop)

# ---------- Nonemployer Statistics 2019 ----------
n = pd.read_csv(os.path.join(RAW, 'nonemp19st.txt'), dtype={'ST': str, 'NAICS': str})
n = n[(n.NAICS == '00') & (n.LFO == '-')]; n['fips'] = n.ST.astype(int)
d['nonemp_per1k'] = d.state_fips.map(n.set_index('fips').ESTAB) / d.pop2019 * 1000
nr = pd.read_csv(os.path.join(RAW, 'nonemp19st.txt'), dtype={'ST': str, 'NAICS': str})
nr = nr[(nr.NAICS == '44-45') & (nr.LFO == '-')]; nr['fips'] = nr.ST.astype(int)
d['nonemp_retail_per1k'] = d.state_fips.map(nr.set_index('fips').ESTAB) / d.pop2019 * 1000

# ---------- ACS 2019 1-year (table-based prototype summary file) ----------
def acs(t):
    a = pd.read_csv(os.path.join(RAW, 'acs', f'acsdt1y2019-{t}.dat'), sep='|', dtype={'GEO_ID': str})
    a = a[a.GEO_ID.str.startswith('0400000US')].copy(); a['fips'] = a.GEO_ID.str[-2:].astype(int); return a.set_index('fips')
a = acs('b19013'); d['med_hh_inc'] = d.state_fips.map(a.B19013_E001.astype(float)) / 1000
a = acs('b17001'); d['poverty'] = d.state_fips.map(a.B17001_E002 / a.B17001_E001 * 100)
a = acs('b23025'); d['unemp_acs'] = d.state_fips.map(a.B23025_E005 / a.B23025_E003 * 100)
a = acs('b25106')
# '30 percent or more' cells of B25106 (owner: 006..022, renter: 028..044), per ACS2019_Table_Shells.csv
burden_cols = [f'B25106_E{i:03d}' for i in (6, 10, 14, 18, 22, 28, 32, 36, 40, 44)]
d['cost_burden'] = d.state_fips.map(a[burden_cols].sum(axis=1) / a.B25106_E001 * 100)

# ---------- Urban share (2010 Census, PctUrbanRural_State.txt) ----------
u = pd.read_csv(os.path.join(RAW, 'PctUrbanRural_State.txt'), dtype={'STATE': str}, encoding='latin-1'); u['fips'] = u.STATE.astype(int)
d['urban'] = d.state_fips.map(u.set_index('fips').POPPCT_URBAN)

# ---------- BLS LAUS via FRED: unemployment rate ----------
def ur(st, yrs):
    f = pd.read_csv(os.path.join(RAW, 'fred', f'{st}UR.csv'), parse_dates=['observation_date'])
    return f[f.observation_date.dt.year.isin(yrs)].iloc[:, 1].mean()
d['unemp2019'] = [ur(x, [2019]) for x in d.st]
d['d_unemp'] = [ur(x, [2022]) - ur(x, [2021]) for x in d.st]

# ---------- BEA implicit regional price deflator (secondary outcome) ----------
b = pd.read_csv(os.path.join(RAW, 'sarpp', 'SAIRPD_STATE_2008_2024.csv'), dtype={'GeoFIPS': str}, encoding='latin-1')
b = b[b.LineCode == 1].copy(); b['fips'] = b.GeoFIPS.str.strip().str.strip('"').str[:2].astype(int)
b = b[b.fips.between(1, 56)].set_index('fips')
for y in ['2019', '2020', '2021', '2022', '2023']: b[y] = pd.to_numeric(b[y], errors='coerce')
d['infl_irpd_21_23'] = d.state_fips.map(100 * np.log(b['2023'] / b['2021']))
d['infl_irpd_21_22'] = d.state_fips.map(100 * np.log(b['2022'] / b['2021']))
d['infl_irpd_20_22'] = d.state_fips.map(100 * np.log(b['2022'] / b['2020']))
r = pd.read_csv(os.path.join(RAW, 'sarpp', 'SARPP_STATE_2008_2024.csv'), dtype={'GeoFIPS': str}, encoding='latin-1')
r = r[r.LineCode == 1].copy(); r['fips'] = r.GeoFIPS.str.strip().str.strip('"').str[:2].astype(int); r = r[r.fips.between(1, 56)].set_index('fips')
d['rpp2019'] = d.state_fips.map(pd.to_numeric(r['2019'], errors='coerce'))

# ---------- HPS price-perception items (Phase 3.6+, weeks 49-63) ----------
pr = pd.read_csv(os.path.join(RAW, 'pulse', 'pulse_price_state_week.csv')); pr = pr[pr.state_fips.isin(ABBR)]
for v in ['price_very_stress', 'price_mod_very_stress', 'price_very_concern']:
    d[v + '_22'] = d.state_fips.map(pr[pr.week.between(49, 52)].groupby('state_fips')[v].mean())   # Sep 14 - Dec 12, 2022
    d[v + '_23'] = d.state_fips.map(pr[pr.week.between(53, 63)].groupby('state_fips')[v].mean())   # Jan 4 - Oct 30, 2023

# ---------- COVID employment recovery: BLS CES total nonfarm payrolls (SA) via FRED {ST}NA ----------
def na(st, date):
    f = pd.read_csv(os.path.join(RAW, 'fred', f'{st}NA.csv'), parse_dates=['observation_date']).set_index('observation_date').iloc[:, 0]
    return f.loc[date]
for tag, dt in [('feb20', '2020-02-01'), ('apr20', '2020-04-01'), ('dec21', '2021-12-01'), ('dec22', '2022-12-01')]:
    d['nfp_' + tag] = [na(x, dt) for x in d.st]
d['emp_rec_feb20_dec22'] = 100 * np.log(d.nfp_dec22 / d.nfp_feb20)          # % vs pre-pandemic peak
d['emp_rec_feb20_dec21'] = 100 * np.log(d.nfp_dec21 / d.nfp_feb20)
d['emp_trough_drop'] = 100 * np.log(d.nfp_apr20 / d.nfp_feb20)
d['emp_share_regained_dec21'] = 100 * (d.nfp_dec21 - d.nfp_apr20) / (d.nfp_feb20 - d.nfp_apr20)
# 2019 industry exposure: accommodation & food services (NAICS 72) share of CBP employment
d['sh_accomfood'] = d.state_fips.map(cbp('72----') / cbp('------') * 100)

# ---------- Composite "weak local circulation" index (higher = weaker) ----------
z = lambda x: (x - x.mean()) / x.std()
d['weak_circ_index'] = (-z(d.sh_lt20_all) - z(d.sh_lt20_retail) - z(d.nonemp_per1k) + z(d.sh_gm_retail)) / 4
d.to_csv(os.path.join(CLEAN, 'state_analysis_dataset.csv'), index=False)
pp = p.merge(d[['state_fips', 'st', 'region', 'pop2019', 'sh_lt20_all', 'sh_gm_retail', 'weak_circ_index']], on='state_fips')
pp.to_csv(os.path.join(CLEAN, 'state_week_panel.csv'), index=False)
print(d.describe().T.round(2).to_string()); print(d.isna().sum()[d.isna().sum() > 0])
