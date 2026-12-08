# Study 3 — Mechanism test: does local circulation turn rising prices into local income?

Written 2026-12-07, **before any outcome was regressed on any proxy**. At the time of writing, outcome files had been downloaded and checked only for structure: column names, years present, CT county codes (legacy 8 counties are present in QCEW 2017–2023 and BEA CAINC4), and suppression flags (QCEW: 4,174 of 49,004 county×industry×year rows flagged "N"). Anything not listed here is labeled **exploratory** in results.

## Hypothesis (from the paper's thesis)
Where money recirculates locally, rising prices come back as local income, partly offsetting inflation. Testable implication **H3**: counties with more 2019 local circulation show **stronger local nominal income growth** during the 2021–23 surge than other counties in the same state with similar demographics. H3 predicts **β > 0** for income-growth outcomes. Tests are two-sided.

## Sample, proxies, controls, inference (identical to Study 2 unless stated)
- **Units.** US counties, 2019 boundaries, CT legacy counties. Proxy and control data are reused from `analysis_county/clean/county_analysis_dataset.csv`.
- **Six proxies,** each standardized and signed so that higher = more local circulation:
  - local retail ownership (SUSB) [PRIMARY]
  - small-enterprise employment share
  - community-bank deposit share
  - nonemployers per 1,000
  - dollar-store density, reversed
  - Walmart supercenter density 2006, reversed
- **Composite:** the mean of the six proxies, re-standardized. Reported, but not in the Holm family.
- **Controls:** log median household income 2019, poverty, unemployment 2019, % BA+, % less than high school, % 65+, % people of color, log density, % housing-cost-burdened, RUCC dummies.
- **Estimation:** state fixed effects; OLS, unweighted; SEs clustered by state.
- **Multiple testing:** Holm across the 6 proxies within each outcome.

## Primary outcome
**ΔlnW_priv = 100 × [ln(avg weekly wage 2023) − ln(avg weekly wage 2021)]**, total private sector, BLS QCEW annual county file.
Why: QCEW comes from near-census unemployment-insurance administrative records, and 2021→2023 is the surge window.
Known limitation: average wages shift with employment composition, e.g. low-wage hospitality workers returning in 2021–22. The robustness checks control for employment growth.

## Secondary outcomes (Holm within each)
- **S1.** Δln avg weekly wage, retail trade (NAICS 44-45), 2021→2023, QCEW.
- **S2.** Δln avg weekly wage, accommodation & food services (NAICS 72), 2021→2023, QCEW.
- **S3.** Δln avg weekly wage, total private, 2019→2023, QCEW (full pre-pandemic → post-surge window).
- **S4.** Δln per-capita personal income, 2019→2023, BEA CAINC4. 2019 is used as the base because 2021 personal income is inflated by pandemic transfers.
- **S5. Nonfarm proprietors' income** (local business-owner income, the most direct recirculation channel), BEA CAINC4 line 72: change 2019→2023 as a share of 2019 personal income, 100 × (NFPI₂₀₂₃ − NFPI₂₀₁₉)/PI₂₀₁₉, in pp. A level-based change is used because proprietors' income can be ≤ 0. **S5b:** the same for 2021→2023.
- **S6.** Δln total private QCEW wage bill (total annual wages), 2021→2023. This is aggregate local labor income and includes employment growth.
- **Real versions (R-real).** Under state fixed effects, deflating by a *state* price index subtracts a state constant, so coefficients are **mathematically identical** to the nominal ones. This is stated rather than estimated. For metro counties, the primary and S4 are re-estimated as **real** growth: nominal log growth minus log growth of the BEA metro implicit regional price deflator (MAIRPD 2021→2023, and 2019→2023 for S4).
- **Placebo / pre-trend (P0).** Δln avg weekly wage, total private, 2017→2019 (QCEW). Before the surge, proxies should not predict wage growth, or should predict it no more strongly than during the surge.

## Pass-through test (Opportunity Insights Economic Tracker), pre-specified
- **Panel:** county × month, Jan 2020 – Feb 2022 (Womply ends Feb 2022). The outcome is the Womply small-business net revenue index (`revenue_all`, % change vs Jan 2020, monthly mean of weekly values). The regressor is the Affinity card-spending index (`spend_all`, % change vs Jan 2020, monthly).
- **Model:** revenue_ct = μ_c + δ_{state×month} + β·spend_ct + γ·(spend_ct × Proxy_c) + ε, with SEs clustered by state.
- **H3-PT:** γ > 0. Small-business revenue tracks local consumer spending more closely where ownership is local. Holm is applied across the 6 proxies' γ.
- **Caveats stated in advance:**
  - The window is the COVID shock and early surge, not 2022–23.
  - Affinity measures spending *by residents* (cardholder location) and Womply measures revenue *of small businesses located in* the county, so γ is exactly the "spending stays local" channel.
  - Both series are noisy in small counties, and coverage is limited to counties OI publishes.

## Pre-specified robustness (primary outcome)
- **R1:** no controls, state FE.
- **R2:** no state FE.
- **R3:** + 2021 private employment growth (2021→2023 Δln employment) as a composition control. Because this is a "bad control" risk, it is reported as a robustness check, not as the main spec.
- **R4:** weighted by 2021 private employment.
- **R5:** drop counties with < 1,000 private jobs.
- **R6:** all six proxies jointly.
- **R7:** metro counties, real growth (MAIRPD-deflated), plus the same sample in nominal terms.

## Optional (exploratory if done)
**Walmart-entry event study, background evidence (pre-2006).**
- **Data and sample:** Holmes (2011) store openings; BEA CAINC4 1969–2005; counties whose first Walmart opened between 1975 and 2000.
- **Outcomes:** log nonfarm proprietors' income per capita, and log wages & salaries per capita.
- **Specification:** event-time dummies from −5 to +10 years around first entry (−1 omitted); county FE and state×year FE. The not-yet-treated and later-treated counties serve as controls.
- **Interpretation limits:** this is staggered-adoption TWFE, so heterogeneity bias is possible. Results are reported descriptively.

## Verdict rule (fixed in advance)
- **Supported:** primary proxy β > 0 with Holm p < 0.05 on the primary outcome; the sign holds in R1–R7 (significance may be lost in at most two); the placebo P0 is not equally strong.
- **Mixed:** some Holm-significant proxies with the predicted sign on primary/secondary outcomes or the pass-through test, but the primary rule fails, or there are significant results of both signs.
- **Not supported:** no proxy is Holm-significant on the primary outcome, and there is no consistent pattern of predicted-sign Holm-significant results across secondary outcomes.
