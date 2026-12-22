"""Exploratory checks. Usage: python3 02_estimate.py DIR (reads DIR/county_frame.csv; civic rows are skipped if it has no Penn State columns)"""
import os, sys, warnings
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "paper2_results", "scripts"))
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from estlib import ols, wild_boot_p
warnings.filterwarnings("ignore")
O = sys.argv[1]; D = pd.read_csv(f"{O}/county_frame.csv", dtype={"fips": str, "state": str, "cbsa07": str}).set_index("fips")
for k in range(1, 10): D[f"rucc_{k}"] = (D.rucc03 == k).astype(float)
BASE = [f"rucc_{k}" for k in range(2, 10)] + ["ba00", "pcpi07", "ln_pop07", "ln_dens07", "ln_retail_pc07", "pct65_07", "nhwhite00", "seasonal00", "hpi0006", "hpi_miss"]
A = D[D.state != "09"]; H = BASE + ["ho09"]; Q = BASE + ["opa09"]
B2 = ["hs1534", "hs3544", "hs4554", "hs5564"]; A4 = ["medage09"] + B2 + ["d_pct65"]
def ok(S): return S.mix.notna()
def met(S): return S.nonmetro == 0
def non(S): return S.nonmetro == 1
T = [("0", "Registered result", "d_ho", H, None, 0.684), ("0b", "Registered, homes per 100 adults", "d_opa", Q, None, 0.338), ("0c", "Registered, unweighted", "d_ho", H, None, 0.6646),
     ("A1", "+ median age", "d_ho", H + ["medage09"], None, .619), ("A2", "+ householder age shares", "d_ho", H + B2, None, .682), ("A3", "+ change in share 65+", "d_ho", H + ["d_pct65"], None, .526),
     ("A4", "All three age controls", "d_ho", H + A4, None, .590), ("A5", "A4 + pop growth + 65+ x non-metro", "d_ho", H + A4 + ["popg0007", "p65xnm"], None, .557),
     ("A6 mix", "Age-mix part", "mix", H, None, .057), ("A6 within", "Within-age part", "within", H, None, .627), ("A6 check", "Main result, same counties as A6", "d_ho", H, ok, np.nan),
     ("A7", "A4, homes per 100 adults", "d_opa", Q + A4, None, .020), ("A8", "A1 + A2, homes per 100 adults", "d_opa", Q + ["medage09"] + B2, None, .081),
     ("C1", "Civic groups per 1,000, 2005", "assn05", BASE, None, -.045), ("C2a", "Social capital index 2005", "sk05", BASE, None, -.094), ("C2b", "Social capital index 2009", "sk09", BASE, None, -.123),
     ("C1 alt", "C1, also controlling 2005-09 homeownership", "assn05", H, None, np.nan), ("C2a alt", "C2 2005, same", "sk05", H, None, np.nan), ("C2b alt", "C2 2009, same", "sk09", H, None, np.nan),
     ("C3", "Registered + civic measures", "d_ho", H + ["assn05", "sk05"], None, .688), ("M1 metro", "Metro counties", "d_ho", H, met, .679), ("M1 nonmetro", "Non-metro counties", "d_ho", H, non, .558)]
CIVIC = {"assn05", "sk05", "sk09"} <= set(D.columns)
if not CIVIC: T = [t for t in T if not t[0].startswith("C")]
def go(t):
    i, lab, y, ct, keep, dr = t; w = None if i == "0c" else "pop07"
    S = A.dropna(subset=list(dict.fromkeys([y, "E1", "pop07"] + ct)))
    if keep is not None: S = S[keep(S)]
    ct = [c for c in ct if S[c].std() > 0]; S = S.copy(); sd = S.E1.std(); S["_z"] = (S.E1 - S.E1.mean()) / sd
    r = ols(S, y, "_z", ct, w); S["_one"] = 1.0
    wp = wild_boot_p(S, y, "_z", ct, w or "_one", B=9999)[0]
    return dict(id=i, test=lab, beta=r["beta"], lo=r["ci95"][0], hi=r["ci95"][1], se=r["se"], p=r["p"], wild_p=wp, n=r["n"], sd_exposure=sd, sd_outcome=S[y].std(), beta_full_sd=r["beta"] * FULL / sd, draft=dr)
FULL = A.dropna(subset=["d_ho", "E1", "pop07"] + H).E1.std()
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: R = pd.DataFrame(ex.map(go, T if len(sys.argv) < 3 else T[:3]))
    R.to_csv(f"{O}/{'ch9_results' if len(sys.argv) < 3 else 'step0'}.csv", index=False); print(R.round(4).to_string())
