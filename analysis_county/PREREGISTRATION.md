# County study — pre-specified analysis plan

Written 2026-12-08 (UTC) **before any regression of an outcome on a local-circulation proxy was run**. At the time of writing, the only thing inspected in the outcome files was column names, data month, CT county codes, and the count of non-missing values (≈2,970 counties for credit-card delinquency in both vintages). No outcome–proxy correlations had been computed. This file is copied verbatim into `results.md`; anything run later that is not listed here is labeled **exploratory**.

## Unit and sample
US counties (2019 boundaries; Connecticut uses its 8 legacy counties, which is what every source here uses). 50 states + DC. Counties lacking the outcome or any primary control are dropped (listwise); the number dropped is reported.

## Primary outcome (felt hardship)
**ΔCC = change in the credit-card delinquency rate, February 2022 → August 2023** (percentage points), Urban Institute *Debt in America*: share of people with credit/charge-card debt who are 60+ days delinquent. Both vintages use the same definition, the same 4% credit-bureau panel, and the same county codes.
Rationale: credit-card delinquency is the most direct credit-file trace of households failing to cover everyday costs during the price surge. Limitation known in advance: February 2022 is already ~10 months into the inflation surge (CPI-U y/y 7.9% that month), so this window captures the late surge + post-peak period, not the full surge.

## Secondary outcomes (each reported; Holm applied within each outcome across the proxy family)
S1. Δ auto/retail-loan delinquency rate (60+), Feb 2022 → Aug 2023 (DIA, same definition both vintages).
S2. Δ share with any debt in collections, Feb 2022 → Aug 2023 (DIA). Caveat known in advance: the credit bureaus removed paid medical collections (July 2022) and medical collections under $500 (April 2023), mechanically lowering this measure in a way that varies with local medical-debt prevalence. S2 is therefore also run controlling for the Feb 2022 medical-collections share.
S3. Δ credit-card delinquency rate 2022 → 2024 (Urban "county-delinquencies-v2", which reports the 2024 rate and the % change 2022→2024; the 2022 level is backed out). Longer post window.
S4. Δ auto/retail delinquency (60+), Feb 2020 → Aug 2023 (Feb 2020 from Urban *Credit Health During COVID-19*, 2% panel; same 60+ definition). Full pre-pandemic → post-surge window, but cross-file (different panel size).
S5. Δ SNAP participants per 100 residents, July 2019 → July 2023 (USDA FNS bi-annual project-area data; only rows whose project-area code maps 1:1 to a county). July 2023 is after all pandemic Emergency Allotments ended.
**Placebo / pre-trend (P0):** Δ credit-card delinquency (30+), Feb 2020 → Aug 2021 (Credit Health During COVID-19), a pre-surge window (CPI y/y < 2.6% until April 2021). If proxies predict this as strongly as the primary outcome, the primary association reflects general distress dynamics, not the inflation surge.
**Measured inflation (secondary outcome / control):** BEA metropolitan implicit regional price deflator (MAIRPD) growth 2021→2023, metro counties only. Used (a) as an outcome regressed on proxies, and (b) as a control in the "same inflation, different pain" test.

## Local-circulation proxy family (K = 6, all measured 2019 unless noted; each standardized to mean 0, SD 1 across the estimation sample; signed so that **higher = more local circulation**)
1. **PRIMARY — Local retail ownership:** 1 − share of retail (NAICS 44-45) establishments owned by enterprises with 500+ employees (SUSB 2019 county file).
2. Small-enterprise employment share: share of county private employment in enterprises with <20 employees (SUSB 2019, all industries).
3. Community-bank deposit share: share of county branch deposits (FDIC Summary of Deposits, June 2019) held by institutions with total assets < $10 billion.
4. Nonemployer establishments per 1,000 residents (Census Nonemployer Statistics 2019).
5. Dollar-store density, **sign reversed** (negative of Dollar General + Dollar Tree + Family Dollar stores per 10,000 residents). Caveat: locations come from the AllThePlaces Nov-2026 run (current stores), not 2019 — the best free point data available; post-period contamination acknowledged.
6. Walmart supercenter density, **sign reversed** (negative of supercenters open by Jan 2006 per 100,000 residents; Holmes 2011 data; excludes AK and HI).

**Hypothesis (H1):** each proxy (higher local circulation) predicts a *smaller* rise in hardship, i.e. β < 0 for ΔCC. Tests are two-sided.

## Primary model
ΔCC_c = β·Proxy_c + γ'X_c + α_state + ε_c, OLS, unweighted, standard errors clustered by state (51 clusters).
Controls X (pre-2020): log median household income 2019 and poverty rate 2019 (SAIPE), unemployment rate 2019 (BLS LAUS via USDA ERS), % adults with BA+ and % with less than high school (ACS 2015–19 via ERS), % age 65+ (Census population estimates 2019), share people of color (from DIA file), log population density 2019, RUCC-2013 dummies (9 categories).
State fixed effects: compares counties within the same state, i.e., facing (approximately) the same state-level measured inflation, regulation and SNAP policy.

## Multiple testing
Holm–Bonferroni across the 6 proxies within the primary outcome (family-wise α = 0.05). Secondary outcomes: Holm across 6 proxies within each outcome, reported, but not the basis for the verdict.

## Pre-specified robustness (for the primary outcome; reported regardless of result)
R1 no controls, state FE only; R2 controls without state FE (SE clustered by state); R3 + baseline (Feb 2022) CC delinquency level; R4 population-weighted; R5 drop counties with < 10,000 residents (noisy credit-panel cells); R6 all six proxies jointly; R7 composite (mean of the six standardized proxies, re-standardized); R8 metro counties only + control for MAIRPD growth 2021→2023 ("same inflation, different pain").

## Optional design (only if time allows; labeled exploratory if done)
Walmart-supercenter density IV using distance from Bentonville, AR (Basker/Neumark). Known weakness: distance from Bentonville is correlated with region (South/Midwest), and state FE absorb most of its variation; report first-stage F and do not interpret if weak.

## Verdict rule (fixed in advance)
- **Supported:** primary proxy β < 0 with Holm-adjusted p < 0.05 on the primary outcome, sign survives R1–R8 (allowing loss of significance in at most two), AND the placebo P0 is not equally strong.
- **Mixed:** some proxies significant after Holm, or the primary is significant but fails the placebo/robustness conditions, or nominal-only significance with consistent sign.
- **Not supported:** no proxy significant after Holm, or the significant signs are contrary to H1.

## Amendment 1 (written after data download, still before any outcome–proxy estimation)
- Education controls come from the ACS 2015–19 5-year table B15003 (Census summary-file prototype), because the current USDA ERS education file no longer carries the 2015–19 period (it has 2008–12 and 2019–23 only, and 2019–23 overlaps the outcome window).
- Housing cost burden (share of occupied households paying 30%+ of income on housing, ACS 2015–19 B25106) is added to the primary control set; the parent request listed it among controls and it became available after the plan above was written.
- Walmart current-store data from AllThePlaces was incomplete (989 stores, mostly Neighborhood Markets), so proxy 6 uses only the Holmes historical supercenter data, as planned.
