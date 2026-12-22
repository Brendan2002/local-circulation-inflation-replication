"""Age checks exactly as specified in Paper 2 draft v4 (deviations log, section F, X1-X8). Usage: 04_paper2_v4_spec.py DIR [RAW_DIR]; RAW_DIR is needed only if DIR/county_frame.csv has no ma07 and d_ma columns
Median age is interpolated within 18 five-year groups (2007 intercensal; 2022 Vintage 2022), summed to BEA units.
Draft v4 has N = 3,090 in rows using median age. Leaving out one unit, 15901 (Maui + Kalawao, HI), from those rows gives its sample and figures; "beta" keeps it, "beta_no15901" drops it.
"All age controls" = median age 2007, householder shares 65+ and 15-34, change in % 65+, change in median age."""
import ast, importlib.util, os, re, sys
import numpy as np, pandas as pd
O, R = sys.argv[1], (sys.argv + [None])[2]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], O]
sp = importlib.util.spec_from_file_location("e", f"{HERE}/02_estimate.py"); e = importlib.util.module_from_spec(sp); sp.loader.exec_module(e)
A = e.A.copy()
if 'ma07' not in A:
    src = open(f"{HERE}/../../paper2_results/scripts/03_build_frame.py").read()
    RE = ast.literal_eval(re.search(r"RECODE = (\{.*?\})", src).group(1)); BEA = ast.literal_eval(re.search(r"^BEA = (\{.*?\]\})", src, re.S | re.M).group(1))
    TO = {c: k for k, v in BEA.items() for c in v}; unit = lambda f: TO.get(RE.get(f, f), RE.get(f, f))
    def med(P):
        P = P[P.sum(axis=1) > 0]; V = P.values; C = V.cumsum(1); half = V.sum(1) / 2; i = (C >= half[:, None]).argmax(1); k = np.arange(len(i))
        return pd.Series(5.0 * i + 5 * (half - np.where(i > 0, C[k, i - 1], 0)) / V[k, i], P.index)
    a = pd.read_csv(f"{R}/co-est00int-agesex-5yr.csv", dtype=str, encoding="latin1"); a = a[(a.SUMLEV == "050") & (a.SEX == "0")]
    a = a.assign(u=(a.STATE + a.COUNTY).map(unit), g=a.AGEGRP.astype(int), p=pd.to_numeric(a.POPESTIMATE2007)); a = a[a.g > 0]
    G22 = [f"AGE{s}_TOT" for s in ["04", "59", "1014", "1519", "2024", "2529", "3034", "3539", "4044", "4549", "5054", "5559", "6064", "6569", "7074", "7579", "8084", "85PLUS"]]
    c = pd.read_csv(f"{R}/cc-est2022-agesex-all.csv", dtype=str, encoding="latin1"); c = c[(c.SUMLEV == "050") & (c.YEAR == "4")]; c["u"] = (c.STATE + c.COUNTY).map(unit)
    c[G22] = c[G22].apply(pd.to_numeric, errors="coerce")
    M = pd.DataFrame({"ma07": med(a.pivot_table(index="u", columns="g", values="p", aggfunc="sum"))}); M["d_ma"] = med(c.groupby("u")[G22].sum()).reindex(M.index) - M.ma07
    M = M.reindex(e.D.index); A = A.join(M)
RX = []
for k in range(2, 10): A[f"rx{k}"] = A[f"rucc_{k}"] * A.pct65_07; RX.append(f"rx{k}")
base, chg = ["ma07", "hs65p", "hs1534"], ["d_pct65", "d_ma"]; H, Q = e.H, e.Q
T = [("+ median age 2007", "d_ho", H + ["ma07"], .619), ("+ householder-age shares", "d_ho", H + base[1:], .682), ("+ change in % 65+", "d_ho", H + ["d_pct65"], .526), ("+ change in median age", "d_ho", H + ["d_ma"], .523),
     ("+ all age controls", "d_ho", H + base + chg, .590), ("Kitchen sink", "d_ho", H + base + chg + RX + ["popg0007"], .557), ("Per adult + all age controls", "d_opa", Q + base + chg, .020),
     ("Per adult + baseline age only", "d_opa", Q + base, .081), ("Per adult + change in age only", "d_opa", Q + chg, .162)]
# age-standardized homeownership: band-specific owner rates at the fixed national 2005-09 householder-age mix (empty band = county overall rate)
B = ["1534", "3544", "4554", "5564", "65p"]; nat = e.D[[f"h{b}_09" for b in B]].sum(); nat = nat / nat.sum()
def std(y): return sum(100 * nat[f"h{b}_09"] * (A[f"o{b}_{y}"] / A[f"h{b}_{y}"]).fillna(A[f"own{y}"] / A[f"occ{y}"]) for b in B)
A["as09"] = std("09"); A["d_as"] = std("22") - A.as09
def fit(y, ct, S=A, w="pop07"):
    S = S.dropna(subset=[y, "E1", "pop07"] + ct).copy(); S["_z"] = (S.E1 - S.E1.mean()) / S.E1.std(); return e.ols(S, y, "_z", ct, w)
if __name__ == "__main__":
    rows = []
    for l, y, ct, d in T:
        q = fit(y, ct); z = fit(y, ct, A.drop("15901")) if {"ma07", "d_ma"} & set(ct) else q
        rows.append((l, y, q["beta"], *q["ci95"], q["n"], z["beta"], *z["ci95"], z["n"], d))
    for l, w, d in [("Age-standardized", "pop07", .628), ("Age-standardized, unweighted", None, .736)]:
        q = fit("d_as", e.BASE + ["as09"], w=w); rows.append((l, "d_as", *(2 * (q["beta"], *q["ci95"], q["n"])), d))
    X = pd.DataFrame(rows, columns=["check", "outcome", "beta", "lo", "hi", "n", "beta_no15901", "lo_no15901", "hi_no15901", "n_no15901", "draft_v4"]); X.to_csv(f"{O}/paper2_v4_spec.csv", index=False); print(X.round(4).to_string())
