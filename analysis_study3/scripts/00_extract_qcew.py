"""Extract county private-sector rows from BLS QCEW annual singlefiles -> clean/qcew_county.csv"""
import zipfile, pandas as pd
from pathlib import Path
B = Path(__file__).resolve().parents[1]
keep = []
for y in [2017, 2019, 2021, 2022, 2023]:
    z = zipfile.ZipFile(B / "raw" / f"qcew_{y}_annual_singlefile.zip")
    with z.open(z.namelist()[0]) as f:
        for ch in pd.read_csv(f, dtype=str, chunksize=1_000_000,
                              usecols=["area_fips", "own_code", "industry_code", "agglvl_code", "year", "disclosure_code",
                                       "annual_avg_estabs", "annual_avg_emplvl", "total_annual_wages", "annual_avg_wkly_wage"]):
            m = (ch.own_code == "5") & (((ch.agglvl_code == "71") & (ch.industry_code == "10")) |
                                         ((ch.agglvl_code == "74") & ch.industry_code.isin(["44-45", "72"])))
            keep.append(ch[m])
    print(y, sum(len(k) for k in keep))
q = pd.concat(keep)
(B / "clean").mkdir(exist_ok=True)
q.to_csv(B / "clean" / "qcew_county.csv", index=False)
print(q.groupby(["year", "industry_code"]).size())
