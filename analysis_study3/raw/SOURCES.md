# Study 3 raw data sources (all free, downloaded 2026-12-07)

| File(s) | Source | URL |
|---|---|---|
| `qcew_{2017,2019,2021,2022,2023}_annual_singlefile.zip` | BLS Quarterly Census of Employment and Wages, annual averages, county | https://data.bls.gov/cew/data/files/{year}/csv/{year}_annual_singlefile.zip |
| `bea/CAINC4.zip` → `bea/cainc4/CAINC4_{ST}_1969_2025.csv` | BEA Regional, CAINC4 personal income & employment by component, county | https://apps.bea.gov/regional/zip/CAINC4.zip |
| `bea/CAINC30.zip` | BEA CAINC30 economic profile (downloaded, not used) | https://apps.bea.gov/regional/zip/CAINC30.zip |
| `bea/SARPP.zip` → `SAIRPD_STATE_2008_2024.csv` | BEA state implicit regional price deflator (only used to document that state deflation is absorbed by state FE) | https://apps.bea.gov/regional/zip/SARPP.zip |
| `oi/Womply - County - Weekly.csv`, `oi/Affinity - County - Monthly.csv` (+ Daily, GeoIDs, data_dictionary.md) | Opportunity Insights Economic Tracker (Chetty, Friedman, Stepner et al.) | https://raw.githubusercontent.com/OpportunityInsights/EconomicTracker/main/data/ |
| Metro IRPD (MAIRPD), proxies, controls, Holmes Walmart openings | reused from Study 2 (`../../analysis_county/raw/SOURCES.md`) | see that file |

Extraction notes: QCEW `own_code`=5 (private); total private = `agglvl_code` 71/`industry_code` 10; retail 44-45 and accommodation/food 72 = `agglvl_code` 74. Rows with `disclosure_code`="N" (suppressed) set to missing (e.g., Tolland and Windham CT total private 2022–23). BEA "(D)"/"(NA)" set to missing. CT uses legacy 8 counties in both sources through 2023.
