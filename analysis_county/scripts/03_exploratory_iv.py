"""EXPLORATORY (optional design in pre-registration): Walmart supercenter density instrumented by
distance from Bentonville, AR. Reports first stage and 2SLS by hand (cluster-robust via linearmodels if present)."""
import numpy as np, pandas as pd, geopandas as gpd, statsmodels.api as sm
from pathlib import Path
B = Path(__file__).resolve().parents[1]
df = pd.read_csv(B / "clean" / "county_analysis_dataset.csv", dtype={"fips": str, "state_fips": str})
shp = gpd.read_file(f"zip://{B}/raw/cb_2019_us_county_500k.zip").to_crs("EPSG:5070")
cent = shp.set_index("GEOID").geometry.centroid
bent = gpd.GeoSeries(gpd.points_from_xy([-94.2088], [36.3729]), crs="EPSG:4326").to_crs("EPSG:5070").iloc[0]
df["dist_bentonville_100km"] = df.fips.map(cent.distance(bent) / 1e5)
CONTROLS = ["log_mhi", "pov2019", "unemp2019", "pct_ba", "pct_lths", "pct65", "poc_share", "log_density", "pct_burden30"]
d = df[["d_cc", "supercenter_per100k", "dist_bentonville_100km", "state_fips", "rucc"] + CONTROLS].dropna().copy()
W = d[CONTROLS].join(pd.get_dummies(d.rucc.astype(int), prefix="r", drop_first=True).astype(float))
rows = []
for fe in [False, True]:
    Wf = W.join(pd.get_dummies(d.state_fips, prefix="st", drop_first=True).astype(float)) if fe else W
    Z = sm.add_constant(Wf.join(d[["dist_bentonville_100km"]]))
    fs = sm.OLS(d.supercenter_per100k, Z).fit(cov_type="cluster", cov_kwds={"groups": d.state_fips.astype(int)})
    F = (fs.params["dist_bentonville_100km"] / fs.bse["dist_bentonville_100km"]) ** 2
    try:
        from linearmodels.iv import IV2SLS
        iv = IV2SLS(d.d_cc, sm.add_constant(Wf), d[["supercenter_per100k"]], d[["dist_bentonville_100km"]]).fit(
            cov_type="clustered", clusters=d.state_fips.astype(int))
        b, se, p = iv.params["supercenter_per100k"], iv.std_errors["supercenter_per100k"], iv.pvalues["supercenter_per100k"]
    except ImportError:
        b = se = p = np.nan
    rf = sm.OLS(d.d_cc, Z).fit(cov_type="cluster", cov_kwds={"groups": d.state_fips.astype(int)})
    rows.append(dict(state_fe=fe, n=len(d), first_stage_coef=fs.params["dist_bentonville_100km"],
                     first_stage_F=F, reduced_form_coef=rf.params["dist_bentonville_100km"],
                     reduced_form_p=rf.pvalues["dist_bentonville_100km"], iv_beta_per_supercenter_per100k=b, iv_se=se, iv_p=p))
out = pd.DataFrame(rows); print(out.T)
out.to_csv(B / "output" / "exploratory_bentonville_iv.csv", index=False)
