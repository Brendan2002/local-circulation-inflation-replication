"""Post-hoc revision (e): download HPS PUF microdata for Study 1 windows (base wk34-39, peak wk46-52); keep person-level
variables needed for an individual-level model. Zips deleted after extraction; URLs logged."""
import os, zipfile, subprocess, pandas as pd
RAW = os.path.join(os.path.dirname(__file__), "..", "raw"); os.makedirs(RAW, exist_ok=True)
KEEP = ["SCRAM", "WEEK", "EST_ST", "PWEIGHT", "EXPNS_DIF", "INCOME", "TBIRTH_YEAR", "RRACE", "RHISPANIC", "EEDUC", "TENURE", "THHLD_NUMPER", "EGENID_BIRTH", "EGENDER"]
out, log = [], []
for wk in list(range(34, 40)) + list(range(46, 53)):
    for yr in (2021, 2022, 2023):
        url = f"https://www2.census.gov/programs-surveys/demo/datasets/hhp/{yr}/wk{wk}/HPS_Week{wk}_PUF_CSV.zip"
        zp = os.path.join(RAW, f"wk{wk}.zip")
        r = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "-o", zp, "-w", "%{http_code}", url], capture_output=True, text=True)
        if r.stdout == "200" and zipfile.is_zipfile(zp): break
    with zipfile.ZipFile(zp) as z:
        name = [n for n in z.namelist() if n.lower().startswith("pulse") and n.endswith(".csv") and "repwgt" not in n.lower()][0]
        hdr = pd.read_csv(z.open(name), nrows=0).columns
        df = pd.read_csv(z.open(name), usecols=[c for c in KEEP if c in hdr])
    df["WEEK"] = wk; out.append(df); log.append(dict(week=wk, url=url, file=name, n=len(df)))
    os.remove(zp); print(wk, len(df), flush=True)
pd.concat(out).to_csv(os.path.join(RAW, "hps_micro_wk34_39_46_52.csv.gz"), index=False)
pd.DataFrame(log).to_csv(os.path.join(RAW, "hps_micro_download_log.csv"), index=False)
