"""Second pass over HPS PUF weeks 49-63 (Phase 3.6+), when price-perception questions were added:
PRICECHNG (prices increased in area, last 2 months), PRICESTRESS (stress of price increases; asked if PRICECHNG=1),
PRICECONCRN (concern prices rise in next 6 months). Aggregated to state-week; zips deleted after use."""
import os, zipfile, subprocess, datetime, pandas as pd, numpy as np
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw', 'pulse')
OUT = os.path.join(RAW, 'pulse_price_state_week.csv'); LOG = os.path.join(RAW, 'pulse_price_download_log.csv')
done = set(pd.read_csv(OUT)['week']) if os.path.exists(OUT) else set()
for wk in range(49, 64):
    if wk in done: continue
    yr = 2022 if wk <= 51 else 2023  # week 52 is filed under 2023
    url = f'https://www2.census.gov/programs-surveys/demo/datasets/hhp/{yr}/wk{wk}/HPS_Week{wk}_PUF_CSV.zip'
    zp = os.path.join(RAW, f'p{wk}.zip')
    subprocess.run(['curl', '-sL', '-A', 'Mozilla/5.0', '-o', zp, url], check=True)
    with zipfile.ZipFile(zp) as z:
        name = [n for n in z.namelist() if n.lower().startswith('pulse') and n.endswith('.csv') and 'repwgt' not in n.lower()][0]
        df = pd.read_csv(z.open(name), usecols=['EST_ST', 'PWEIGHT', 'PRICECHNG', 'PRICESTRESS', 'PRICECONCRN'])
    out = []
    for st, g in df.groupby('EST_ST'):
        v = g[g.PRICECHNG > 0]
        # all adults answering PRICECHNG; those not perceiving increases are coded as not stressed
        very = (v.PRICECHNG == 1) & (v.PRICESTRESS == 1)
        modv = (v.PRICECHNG == 1) & (v.PRICESTRESS.isin([1, 2]))
        c = g[g.PRICECONCRN > 0]
        out.append(dict(week=wk, state_fips=int(st), price_very_stress=np.average(very, weights=v.PWEIGHT) * 100,
                        price_mod_very_stress=np.average(modv, weights=v.PWEIGHT) * 100,
                        price_perceive_incr=np.average(v.PRICECHNG == 1, weights=v.PWEIGHT) * 100,
                        price_very_concern=np.average(c.PRICECONCRN == 1, weights=c.PWEIGHT) * 100, n_price=len(v)))
    pd.DataFrame(out).to_csv(OUT, mode='a', header=not os.path.exists(OUT), index=False)
    pd.DataFrame([dict(week=wk, url=url, file=name, retrieved_utc=datetime.datetime.now(datetime.UTC).isoformat(timespec='seconds'))]).to_csv(LOG, mode='a', header=not os.path.exists(LOG), index=False)
    os.remove(zp); print('week', wk, 'ok', flush=True)
