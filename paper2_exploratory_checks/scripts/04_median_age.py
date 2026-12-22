"""Diagnostic, after results: median age interpolated from the 2007 intercensal 5-year age groups, with under-35 and 65+ householder shares. Usage: 04_median_age.py OUT_DIR RAW_DIR"""
import sys, re, ast, os, importlib.util, numpy as np, pandas as pd
O, R = sys.argv[1:3]; REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.argv = [sys.argv[0], O]
sp = importlib.util.spec_from_file_location("e", os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_estimate.py")); e = importlib.util.module_from_spec(sp); sp.loader.exec_module(e)
src = open(f"{REPO}/paper2_results/scripts/03_build_frame.py").read()
RE = ast.literal_eval(re.search(r"RECODE = (\{.*?\})", src).group(1)); BEA = ast.literal_eval(re.search(r"^BEA = (\{.*?\]\})", src, re.S | re.M).group(1)); TO = {c: k for k, v in BEA.items() for c in v}
a = pd.read_csv(f"{R}/co-est00int-agesex-5yr.csv", dtype=str, encoding="latin1"); a = a[(a.SUMLEV == "050") & (a.SEX == "0")]
a["u"] = (a.STATE + a.COUNTY).map(lambda f: TO.get(RE.get(f, f), RE.get(f, f))); a["g"] = a.AGEGRP.astype(int)
def med(y):
    P = a.assign(p=pd.to_numeric(a[y])).pivot_table(index="u", columns="g", values="p", aggfunc="sum")
    P = P[range(1, 19)]; lo = np.arange(18) * 5.0; C = P.cumsum(axis=1).values; half = P.sum(axis=1).values / 2
    i = (C >= half[:, None]).argmax(1); prev = np.where(i > 0, C[np.arange(len(i)), i - 1], 0); return pd.Series(lo[i] + 5 * (half - prev) / P.values[np.arange(len(i)), i], P.index)
S2 = ["hs1534", "hs65p"]; rows = []
for nm, m in {"ACS 2005-09 median age": e.A.medage09, "2007 estimates median age": med("POPESTIMATE2007").reindex(e.A.index)}.items():
    A = e.A.assign(m=m)
    for lab, y, ct, dr in [("A1", "d_ho", e.H + ["m"], .619), ("A2", "d_ho", e.H + S2, .682), ("A4", "d_ho", e.H + ["m"] + S2 + ["d_pct65"], .590), ("A5", "d_ho", e.H + ["m"] + S2 + ["d_pct65", "popg0007", "p65xnm"], .557),
                         ("A7", "d_opa", e.Q + ["m"] + S2 + ["d_pct65"], .020), ("A8", "d_opa", e.Q + ["m"] + S2, .081)]:
        S = A.dropna(subset=[y, "E1", "pop07"] + ct).copy(); S["_z"] = (S.E1 - S.E1.mean()) / S.E1.std(); q = e.ols(S, y, "_z", ct, "pop07")
        rows.append((nm, lab, q["beta"], *q["ci95"], q["n"], dr))
T = pd.DataFrame(rows, columns=["median age source", "row", "beta", "lo", "hi", "n", "draft"]); T.to_csv(f"{O}/median_age_check.csv", index=False); print(T.round(3).to_string())
