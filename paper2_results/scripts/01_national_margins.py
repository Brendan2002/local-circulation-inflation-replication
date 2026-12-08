"""Plan step 2: the two national-total equivalence margins, computed from NATIONAL rows only,
before any exposure-outcome merge. Writes output/national_margins.csv (appended to DEVIATIONS.md by hand-run log)."""
import pandas as pd, pathlib
P = pathlib.Path(__file__).resolve().parents[2]
ca = pd.read_csv(P/"raw/caemp/CAEMP25N__ALL_AREAS_2001_2022.csv", dtype=str, encoding="latin1")
ca["GeoFIPS"] = ca.GeoFIPS.str.strip().str.strip('"')
us = ca[(ca.GeoFIPS == "00000") & ca.LineCode.isin(["10", "60"])].set_index("LineCode")
sh = {y: 100*float(us.loc["60", y])/float(us.loc["10", y]) for y in ["2007", "2014", "2022"]}
bds = pd.read_csv(P/"raw2/bds2022_national.csv").set_index("year")
ex = {y: float(bds.loc[y, "estabs_exit_rate"]) for y in [2007, 2019, 2022]}
rows = [
 ("prop_emp_share_2007_14", sh["2007"], sh["2014"]), ("prop_emp_share_2007_22", sh["2007"], sh["2022"]),
 ("exit_rate_2007_19", ex[2007], ex[2019]), ("exit_rate_2007_22", ex[2007], ex[2022])]
out = pd.DataFrame([{"outcome": n, "national_start": a, "national_end": b, "national_change": b-a,
                     "margin_25pct": abs(0.25*(b-a))} for n, a, b in rows])
out["source"] = ["BEA CAEMP25N US (GeoFIPS 00000) line60/line10"]*2 + ["Census BDS 2022 economy-wide bds2022.csv estabs_exit_rate"]*2
out.to_csv(P/"analysis/output/national_margins.csv", index=False)
print(out.to_string())
