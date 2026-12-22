"""Run AFTER seeing 02_estimate.py. Diagnostic only: do other readings of the draft's age controls land on its figures? Plus unweighted / no-big-metro civic rows."""
import sys, numpy as np, pandas as pd
sys.argv = [sys.argv[0], sys.argv[1]]
import importlib.util, os
sp = importlib.util.spec_from_file_location("e", os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_estimate.py")); e = importlib.util.module_from_spec(sp); sp.loader.exec_module(e)
A, H, Q, BASE, B2, ols = e.A.copy(), e.H, e.Q, e.BASE, e.B2, e.ols
A["age2"] = A.medage09 ** 2; A["hs55p"] = A.hs5564 + A.hs65p; A["hs3554"] = A.hs3544 + A.hs4554
va = A.index.str.startswith("519")
rows = []
def r(lab, y, ct, S=A, w="pop07"):
    S = S.dropna(subset=list(dict.fromkeys([y, "E1", "pop07"] + ct))).copy(); ct = [c for c in ct if S[c].std() > 0]
    S["_z"] = (S.E1 - S.E1.mean()) / S.E1.std(); q = ols(S, y, "_z", ct, w); rows.append((lab, y, q["beta"], *q["ci95"], q["n"]))
G = {"4 shares (as run)": B2, "65+ share only": ["hs65p"], "15-34 and 65+": ["hs1534", "hs65p"], "3 groups": ["hs1534", "hs3554"], "55+ share": ["hs55p"]}
for m, M in {"median age": ["medage09"], "median age + square": ["medage09", "age2"]}.items():
    r(f"A1 {m}", "d_ho", H + M)
    for g, X in G.items():
        r(f"A4 {m}; {g}", "d_ho", H + M + X + ["d_pct65"]); r(f"A5 {m}; {g}", "d_ho", H + M + X + ["d_pct65", "popg0007", "p65xnm"])
        r(f"A7 {m}; {g}", "d_opa", Q + M + X + ["d_pct65"]); r(f"A8 {m}; {g}", "d_opa", Q + M + X)
for g, X in G.items(): r(f"A2 {g}", "d_ho", H + X)
r("A1 without merged Virginia areas", "d_ho", H + ["medage09"], A[~va])
N = [c for c in H if c != "pct65_07"]; NQ = [c for c in Q if c != "pct65_07"]
r("A1 median age replaces 65+ share", "d_ho", N + ["medage09"]); r("A2 shares replace 65+ share", "d_ho", N + B2); r("A4 both replace 65+ share", "d_ho", N + e.A4)
r("A7 both replace 65+ share", "d_opa", NQ + e.A4); r("A8 both replace 65+ share", "d_opa", NQ + ["medage09"] + B2)
b = e.D[e.D.cbsa07.notna()].groupby("cbsa07").pop07.sum().nlargest(50).index; small = A[~A.cbsa07.isin(b)]
for y in ("assn05", "sk05", "sk09") if e.CIVIC else (): r("C unweighted", y, BASE, A, None); r("C without 50 largest metros", y, BASE, small)
R = pd.DataFrame(rows, columns=["variant", "outcome", "beta", "lo", "hi", "n"]); R.to_csv(f"{sys.argv[1]}/reconcile.csv", index=False); print(R.round(3).to_string())
