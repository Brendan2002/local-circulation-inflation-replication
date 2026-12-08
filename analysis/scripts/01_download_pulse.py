"""Download Census Household Pulse Survey PUF microdata (weeks 28-63) and
aggregate to state-week weighted shares. Raw zips are deleted after aggregation
(they are ~70 MB each); the URL and retrieval timestamp of every file are logged."""
import os, io, zipfile, subprocess, datetime, pandas as pd, numpy as np
RAW = os.path.join(os.path.dirname(__file__), '..', 'raw', 'pulse')
os.makedirs(RAW, exist_ok=True)
LOG = os.path.join(RAW, 'pulse_download_log.csv')
OUT = os.path.join(RAW, 'pulse_state_week.csv')
done = set(pd.read_csv(OUT)['week']) if os.path.exists(OUT) else set()
rows_log = []
for wk in range(28, 64):
    if wk in done: continue
    got = None
    for yr in (2021, 2022, 2023):
        url = f'https://www2.census.gov/programs-surveys/demo/datasets/hhp/{yr}/wk{wk}/HPS_Week{wk}_PUF_CSV.zip'
        zp = os.path.join(RAW, f'wk{wk}.zip')
        r = subprocess.run(['curl', '-sL', '-A', 'Mozilla/5.0', '-o', zp, '-w', '%{http_code}', url], capture_output=True, text=True)
        if r.stdout == '200' and zipfile.is_zipfile(zp):
            got = (url, zp); break
    if not got:
        print('week', wk, 'not found'); continue
    url, zp = got
    with zipfile.ZipFile(zp) as z:
        name = [n for n in z.namelist() if n.lower().startswith('pulse') and n.endswith('.csv') and 'repwgt' not in n.lower()][0]
        hdr = pd.read_csv(z.open(name), nrows=0).columns
        cols = [c for c in ['WEEK', 'EST_ST', 'PWEIGHT', 'EXPNS_DIF', 'CURFOODSUF'] if c in hdr]
        df = pd.read_csv(z.open(name), usecols=cols)
    w = df['PWEIGHT']
    out = []
    for st, g in df.groupby('EST_ST'):
        rec = {'week': wk, 'state_fips': int(st), 'n_resp': len(g)}
        if 'EXPNS_DIF' in g:
            v = g[g['EXPNS_DIF'] > 0]  # drop -99 (no answer) / -88 (missing)
            rec['exp_diff_share'] = np.average(v['EXPNS_DIF'].isin([3, 4]), weights=v['PWEIGHT']) * 100
            rec['exp_very_share'] = np.average(v['EXPNS_DIF'] == 4, weights=v['PWEIGHT']) * 100
            rec['n_exp'] = len(v)
        v = g[g['CURFOODSUF'] > 0]
        rec['food_insuff_share'] = np.average(v['CURFOODSUF'].isin([3, 4]), weights=v['PWEIGHT']) * 100
        rec['n_food'] = len(v)
        out.append(rec)
    o = pd.DataFrame(out)
    o.to_csv(OUT, mode='a', header=not os.path.exists(OUT), index=False)
    pd.DataFrame([{'week': wk, 'url': url, 'file': name, 'retrieved_utc': datetime.datetime.utcnow().isoformat(timespec='seconds')}]).to_csv(LOG, mode='a', header=not os.path.exists(LOG), index=False)
    os.remove(zp)
    print('week', wk, 'ok', url, flush=True)
