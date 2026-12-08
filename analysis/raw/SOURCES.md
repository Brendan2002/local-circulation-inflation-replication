# Raw data sources

All files were downloaded on 2026-12-08 (UTC), i.e. the evening of 2026-12-07 US Eastern time, from public federal endpoints without an API key. The Census Data API (api.census.gov) now returns a "Missing Key" page for unauthenticated calls, so every Census input below is a bulk file from www2.census.gov instead.

| File in `raw/` | Content | Source URL |
|---|---|---|
| `pulse/pulse_state_week.csv` | State × week weighted shares built from HPS PUF microdata, weeks 28–63 (Apr 2021–Oct 2023): EXPNS_DIF, CURFOODSUF | `https://www2.census.gov/programs-surveys/demo/datasets/hhp/{2021,2022,2023}/wk{NN}/HPS_Week{NN}_PUF_CSV.zip`. The exact URL and retrieval time for each week are in `pulse/pulse_download_log.csv`. Zips (~70 MB each) were deleted after aggregation. |
| `pulse/pulse_price_state_week.csv` | Same for the price-perception items PRICECHNG, PRICESTRESS, PRICECONCRN (new in Phase 3.6), weeks 49–63 | Same URL pattern; see `pulse/pulse_price_download_log.csv`. Week 52 is filed under `/2023/`. |
| `pulse_week_dates.csv` | HPS collection periods by week | Compiled from the Census HPS release schedule (https://www.census.gov/programs-surveys/household-pulse-survey/data/datasets.html); dates were entered by hand and should be spot-checked against the release notes. Correction 2026-12-08 (fact-check): week 52 = Dec 9–19, 2022 (Phase 3.7), previously mis-entered as Nov 30–Dec 12 (Phase 3.6); fig6 regenerated, estimates unaffected. Used only for plot x-axes and labelling the windows. |
| `us_state_naics_detailedsizes_2019.xlsx` | Statistics of U.S. Businesses 2019: employment by state × NAICS × enterprise size | https://www2.census.gov/programs-surveys/susb/tables/2019/us_state_naics_detailedsizes_2019.xlsx |
| `cbp19st.zip` / `cbp19st.txt` | County Business Patterns 2019, state file (employment by NAICS 2017) | https://www2.census.gov/programs-surveys/cbp/datasets/2019/cbp19st.zip |
| `nonemp19st.zip` / `nonemp19st.txt` | Nonemployer Statistics 2019, state file | https://www2.census.gov/programs-surveys/nonemployer-statistics/datasets/2019/historical-datasets/nonemp19st.zip |
| `acs/acsdt1y2019-*.dat` | ACS 2019 1-year table-based summary file (prototype): B19013, B17001, B23025, B25106, B25070, B01003 | https://www2.census.gov/programs-surveys/acs/summary_file/2019/prototype/1YRData/acsdt1y2019-{table}.dat (shells: .../2019/prototype/ACS2019_Table_Shells.csv) |
| `PctUrbanRural_State.txt` | 2010 Census urban population share by state | https://www2.census.gov/geo/docs/reference/ua/PctUrbanRural_State.txt |
| `nst-est2019-alldata.csv` | Census Vintage 2019 state population estimates | https://www2.census.gov/programs-surveys/popest/datasets/2010-2019/national/totals/nst-est2019-alldata.csv |
| `SARPP.zip` → `sarpp/` | BEA Regional Price Parities (SARPP) and implicit regional price deflators (SAIRPD), states 2008–2024 | https://apps.bea.gov/regional/zip/SARPP.zip |
| `fred/{ST}UR.csv` | BLS LAUS state unemployment rate (SA), via FRED | https://fred.stlouisfed.org/graph/fredgraph.csv?id={ST}UR |
| `fred/{ST}NA.csv` | BLS CES total nonfarm payroll employment (SA), via FRED | https://fred.stlouisfed.org/graph/fredgraph.csv?id={ST}NA |
| `fred/USREC.csv` | NBER-based recession indicator | https://fred.stlouisfed.org/graph/fredgraph.csv?id=USREC |
| `fred/CPIAUCSL.csv` | CPI-U (downloaded for context; not used in the models) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL |
| `../../fred-m2v-2026-12-08.csv` | M2V snapshot supplied with the project | https://fred.stlouisfed.org/graph/fredgraph.csv?id=M2V (series page: https://fred.stlouisfed.org/series/M2V) |

Two attempted sources were not used. HUD CHAS 2015–2019 (https://www.huduser.gov/portal/datasets/cp/2015thru2019-040-csv.zip) returned HTTP 202 with an empty body, so I measured housing cost burden with ACS B25106 instead. The SAIPE 2019 file was downloaded but not needed, because the ACS covers income and poverty.
