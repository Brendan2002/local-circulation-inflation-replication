"""Extract the QCEW annual slices needed (private ownership, own_code 5):
agglvl 71 county total, 74 county x NAICS sector, 75 county x 3-digit, 15 national x 3-digit (checked below).
Output: analysis/clean/qcew_annual_slices.csv (long)."""
import zipfile, pandas as pd, pathlib
P = pathlib.Path(__file__).resolve().parents[2]
src = {y: P/f"raw/qcew_{y}.zip" for y in [2007, 2010, 2014]} | {y: P/f"raw2/qcew_{y}.zip" for y in [2002, 2006, 2008, 2009]}
keep = {"71", "74", "75", "14", "15"}
out = []
for y, f in sorted(src.items()):
    z = zipfile.ZipFile(f); nm = z.namelist()[0]
    for c in pd.read_csv(z.open(nm), dtype=str, chunksize=1_000_000,
                         usecols=["area_fips", "own_code", "industry_code", "agglvl_code", "disclosure_code", "annual_avg_emplvl"]):
        c = c[(c.own_code == "5") & c.agglvl_code.isin(keep)]
        c["year"] = y; out.append(c)
    print(y, "done", flush=True)
d = pd.concat(out); d["annual_avg_emplvl"] = pd.to_numeric(d.annual_avg_emplvl)
d.to_csv(P/"analysis/clean/qcew_annual_slices.csv", index=False)
n = d[d.area_fips == "US000"]
print(n.groupby(["year", "agglvl_code"]).industry_code.agg(["count", lambda s: s.str.len().max()]))
