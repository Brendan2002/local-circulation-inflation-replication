# County study — data sources (all downloaded 2026-12-08, free and public)

| Local file(s) | What | URL |
|---|---|---|
| `urban/dia_lbls_all_overall_county_2022_02_14Sep2023.xlsx` | Urban Institute *Debt in America*, county, **Feb 2022** credit-bureau data (Oct 2023 re-release) | https://urban-data-catalog.s3.amazonaws.com/drupal-root-live/2023/10/11/dia_lbls_all_overall_county_2022_02_14Sep2023.xlsx (bucket listing: https://urban-data-catalog.s3.amazonaws.com/) |
| `urban/dia_lbls_all_overall_county_2023_1Jul2024.xlsx` | *Debt in America*, county, **Aug 2023** credit-bureau data | https://urban-data-catalog.s3.amazonaws.com/drupal-root-live/2024/09/dia_lbls_all_overall_county_2023_1Jul2024.xlsx |
| `urban/Debt in America County-Level Overall Debt.xlsx` | *Debt in America*, county, Aug 2026 data (downloaded, not used: outside the inflation window) | https://urban-data-catalog.s3.amazonaws.com/drupal-root-live/2026/11/09/Debt%20in%20America%20County-Level%20Overall%20Debt.xlsx |
| `urban/county_dia_delinquency_25 Mar 2021.xlsx`, `..._ 7 Jun 2022.xlsx` | Older DIA vintages (Dec 2020; Feb 2022 original release). Not used: the Dec-2020 file measures "delinquent or derogatory card debt", a different definition from 2022/2023 | see `urban/urls.txt` |
| `urban/covidcredithealth_county.xlsx` | Urban *Credit Health During the COVID-19 Pandemic*, county, Feb 2020 … Aug 2021 (2% panel) | https://urban-data-catalog.s3.amazonaws.com/drupal-root-live/2022/02/08/covidcredithealth_county.xlsx |
| `urban/county-delinquencies-v2.csv` | Urban county credit-card delinquency 2024 + % change 2022→2024 | https://urban-data-catalog.s3.amazonaws.com/drupal-root-live/2025/05/19/county-delinquencies-v2.csv |
| `urban/*Technical Appendix*.pdf` | Definitions and data months for each vintage | see `urban/urls.txt` |
| `snap/fns388a.zip` | USDA FNS bi-annual (Jan/Jul) SNAP participation by project area/county, FY89–Jul 2025 | https://www.fns.usda.gov/sites/default/files/resource-files/snap-zip-fns388a-2.zip |
| `susb_county_3digitnaics_2019.xlsx` | Census Statistics of US Businesses 2019, county × NAICS × enterprise size | https://www2.census.gov/programs-surveys/susb/tables/2019/county_3digitnaics_2019.xlsx |
| `cbp19co.zip` | County Business Patterns 2019 (downloaded; SUSB used instead because it classifies by *enterprise* size) | https://www2.census.gov/programs-surveys/cbp/datasets/2019/cbp19co.zip |
| `nonemp19co.zip` | Nonemployer Statistics 2019, county | https://www2.census.gov/programs-surveys/nonemployer-statistics/datasets/2019/historical-datasets/nonemp19co.zip |
| `fdic/sod2019_*.json` | FDIC Summary of Deposits, June 2019, all 86,392 branches | https://api.fdic.gov/banks/sod?filters=YEAR:2019&limit=10000&offset=… |
| `osm/atp_dollar_general.geojson`, `atp_dollar_tree_us.geojson`, `atp_family_dollar_us.geojson` | AllThePlaces run 2026-11-28 store points | https://alltheplaces-data.openaddresses.io/runs/2026-11-28-13-32-35/output/{spider}.geojson |
| `osm/atp_walmart_us.geojson` | AllThePlaces run 2026-11-07 Walmart (only 989 features — incomplete; not used) | https://alltheplaces-data.openaddresses.io/runs/2026-11-07-13-32-32/output/walmart_us.geojson |
| `holmes_store_openings.csv` | Holmes (2011, *Econometrica*) Walmart store & supercenter openings to Jan 2006 | http://users.econ.umn.edu/~holmes/data/WalMart/store_openings.csv |
| `cb_2019_us_county_500k.zip` | Census cartographic county boundaries 2019 | https://www2.census.gov/geo/tiger/GENZ2019/shp/cb_2019_us_county_500k.zip |
| `saipe19.xls` | SAIPE 2019 county poverty & median household income | https://www2.census.gov/programs-surveys/saipe/datasets/2019/2019-state-and-county/est19all.xls |
| `coest2019.csv`, `agesex/cc-est2019-agesex-*.csv` | Census Vintage 2019 county population and age | https://www2.census.gov/programs-surveys/popest/datasets/2010-2019/counties/ |
| `ers_unemp.csv` | USDA ERS county unemployment (BLS LAUS) | https://ers.usda.gov/sites/default/files/_laserfiche/DataFiles/48747/Unemployment2023.csv |
| `ers_education.csv` | USDA ERS education (downloaded; lacks 2015–19, so ACS used) | https://ers.usda.gov/sites/default/files/_laserfiche/DataFiles/48747/Education2023.csv |
| `acs/acsdt5y2019-b15003.dat`, `-b25106.dat`, `-b01003.dat` | ACS 2015–19 5-year summary-file tables (education, housing cost burden) | https://www2.census.gov/programs-surveys/acs/summary_file/2019/prototype/5YRData/ |
| `rucc2013.xls` | USDA ERS Rural-Urban Continuum Codes 2013 | https://ers.usda.gov/sites/default/files/_laserfiche/DataFiles/53251/ruralurbancodes2013.xls |
| `bea/MAIRPD_MSA_2008_2024.csv` | BEA implicit regional price deflator by metro area | https://apps.bea.gov/regional/zip/MARPP.zip |
| `cbsa_list1_2020.xls` | OMB/Census 2020 CBSA delineation (county → metro) | https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/2020/delineation-files/list1_2020.xls |
| `nyfed/area_report_by_year.xlsx` | NY Fed CCP household debt — **state level only** (no county file published); not used | https://www.newyorkfed.org/medialibrary/interactives/householdcredit/data/xls/area_report_by_year.xlsx |

## Attempted and failed / not used (documented as required)
- **Feeding America Map the Meal Gap** county files: download is gated behind a Qualtrics request form (https://feedingamerica.az1.qualtrics.com/jfe/form/SV_5tJt5m9K62hRC6N); no direct file. Not used.
- **NY Fed / Equifax CCP county data**: only state-level area report is public. Not used for the county study.
- **Eviction Lab**: data page returned HTTP 403 to automated download. Not used.
- **Google Trends (pytrends) DMA "inflation" interest**: Google returned HTTP 429 (rate-limited) on the first request. Not used.
- **Overpass/OSM** dollar-store query: HTTP 502/timeout on overpass-api.de; AllThePlaces used instead.
- **Urban Data Catalog web pages** return HTTP 403 (Cloudflare); files were fetched directly from the public S3 bucket listed above.
- **USDA farmers-market directory**: not attempted (lowest-priority proxy; time used on stronger proxies).
