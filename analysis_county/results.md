# County-level test of the local-multiplier-erosion hypothesis

Second, higher-power study (≈3,000 counties) behind the claim that the erosion of local economic circulation is why inflation *felt* the way it did. Everything is reproducible from `scripts/01–06` using only the free public files listed in `raw/SOURCES.md`.

## Bottom line

| Question | Verdict | Evidence |
|---|---|---|
| **Primary test:** do counties with more local circulation (pre-2020) show a smaller rise in credit-card delinquency during the late inflation surge, within the same state? | **Not supported** | No proxy significant after Holm. The pre-registered primary proxy (local retail ownership) has the *wrong* sign: β = +0.13 pp per SD, p = 0.075, Holm p = 0.45. The composite is +0.06 (p = 0.29). |
| Power: could the county data have detected a meaningful effect? | **Yes; well powered** | 80%-power MDE ≈ 0.14–0.23 pp per SD (≈ 0.1 SD of the outcome, or ~9–14% of the average +1.64 pp rise). That is about 7–10× tighter than the state study (MDE ≈ 1.5 pp/SD on a different outcome). The CIs exclude moderate protective effects: for the primary proxy, anything more protective than −0.013 pp/SD is outside the 95% CI. |
| Secondary hardship outcomes | **Mixed, mostly null** | 1 of 30 secondary proxy×outcome tests supports H1 after Holm (small-enterprise share → smaller rise in SNAP participation, −0.17 pp per SD, Holm p = 0.015). 2 go the *contrary* way (collections), but those look like an artifact of the 2022–23 medical-debt reporting changes and lose significance once you control for baseline medical collections. |
| Robustness | **Mostly null; some supportive results in population-weighted and no-controls specifications** | Population weighting gives support for small-enterprise share (−0.10, Holm p = 0.016) and community-bank share (−0.09, Holm p = 0.03). This is not robust: dropping counties under 10,000 people, which is the other way of reducing small-cell noise, gives nulls. The large raw (no-controls) associations for small-enterprise share and nonemployers disappear once demographics are controlled. |
| "Same inflation, different pain" | **The first half replicates; the second does not** | Within states, metro measured inflation (BEA IRPD growth 2021–23) does **not** predict the delinquency rise (β = +0.009 pp per SD, p = 0.89). Pain varied a lot across counties facing the same price growth, but local-circulation proxies don't explain that variation. Adding IRPD as a control doesn't change any proxy coefficient. |
| Measured inflation as an outcome | **Weak, exploratory echo of the state result** | Small-enterprise share → slightly lower metro deflator growth (−0.13 pp per SD, p = 0.022, Holm p = 0.13). Same direction as the state study's exploratory finding. Not significant after correction. |
| Placebo (pre-surge 2020→21 window) | **Clean** | No proxy predicts the Feb 2020 → Aug 2021 change in card delinquency (all Holm p = 1.0). There is no pre-trend to explain, and also no primary effect for a placebo to rule out. |
| Walmart / Bentonville IV (exploratory) | **Uninformative** | First-stage F = 3.2 with state FE (weak). Without state FE, F = 21 and the 2SLS estimate is +0.16 pp per supercenter/100k (SE 0.19, p = 0.41). |

Under the verdict rule fixed in advance in the pre-registration, the primary hypothesis is **not supported** at the county level. The honest reading for the paper: **in credit-file measures of felt hardship, the higher-power county data find no evidence that pre-2020 local-circulation structure cushioned households during the 2022–23 inflation**, and the data are precise enough to rule out more than a modest cushioning effect. A few secondary and weighted results lean the hypothesized way. They are isolated, not robust across specifications, and should not be presented as confirmation.

Correlational, not causal. See Threats to validity below.

## Pre-registration (verbatim; written before estimation)

Written 2026-12-08 (UTC) **before any regression of an outcome on a local-circulation proxy was run**. At the time of writing, the only thing inspected in the outcome files was column names, data month, CT county codes, and the count of non-missing values (≈2,970 counties for credit-card delinquency in both vintages). No outcome–proxy correlations had been computed. This file is copied verbatim into `results.md`; anything run later that is not listed here is labeled **exploratory**.

### Unit and sample
US counties (2019 boundaries; Connecticut uses its 8 legacy counties, which is what every source here uses). 50 states + DC. Counties lacking the outcome or any primary control are dropped (listwise); the number dropped is reported.

### Primary outcome (felt hardship)
**ΔCC = change in the credit-card delinquency rate, February 2022 → August 2023** (percentage points), Urban Institute *Debt in America*: share of people with credit/charge-card debt who are 60+ days delinquent. Both vintages use the same definition, the same 4% credit-bureau panel, and the same county codes.
Rationale: credit-card delinquency is the most direct credit-file trace of households failing to cover everyday costs during the price surge. Limitation known in advance: February 2022 is already ~10 months into the inflation surge (CPI-U y/y 7.9% that month), so this window captures the late surge + post-peak period, not the full surge.

### Secondary outcomes (each reported; Holm applied within each outcome across the proxy family)
S1. Δ auto/retail-loan delinquency rate (60+), Feb 2022 → Aug 2023 (DIA, same definition both vintages).
S2. Δ share with any debt in collections, Feb 2022 → Aug 2023 (DIA). Caveat known in advance: the credit bureaus removed paid medical collections (July 2022) and medical collections under $500 (April 2023), mechanically lowering this measure in a way that varies with local medical-debt prevalence. S2 is therefore also run controlling for the Feb 2022 medical-collections share.
S3. Δ credit-card delinquency rate 2022 → 2024 (Urban "county-delinquencies-v2", which reports the 2024 rate and the % change 2022→2024; the 2022 level is backed out). Longer post window.
S4. Δ auto/retail delinquency (60+), Feb 2020 → Aug 2023 (Feb 2020 from Urban *Credit Health During COVID-19*, 2% panel; same 60+ definition). Full pre-pandemic → post-surge window, but cross-file (different panel size).
S5. Δ SNAP participants per 100 residents, July 2019 → July 2023 (USDA FNS bi-annual project-area data; only rows whose project-area code maps 1:1 to a county). July 2023 is after all pandemic Emergency Allotments ended.
**Placebo / pre-trend (P0):** Δ credit-card delinquency (30+), Feb 2020 → Aug 2021 (Credit Health During COVID-19), a pre-surge window (CPI y/y < 2.6% until April 2021). If proxies predict this as strongly as the primary outcome, the primary association reflects general distress dynamics, not the inflation surge.
**Measured inflation (secondary outcome / control):** BEA metropolitan implicit regional price deflator (MAIRPD) growth 2021→2023, metro counties only. Used (a) as an outcome regressed on proxies, and (b) as a control in the "same inflation, different pain" test.

### Local-circulation proxy family (K = 6, all measured 2019 unless noted; each standardized to mean 0, SD 1 across the estimation sample; signed so that **higher = more local circulation**)
1. **PRIMARY — Local retail ownership:** 1 − share of retail (NAICS 44-45) establishments owned by enterprises with 500+ employees (SUSB 2019 county file).
2. Small-enterprise employment share: share of county private employment in enterprises with <20 employees (SUSB 2019, all industries).
3. Community-bank deposit share: share of county branch deposits (FDIC Summary of Deposits, June 2019) held by institutions with total assets < $10 billion.
4. Nonemployer establishments per 1,000 residents (Census Nonemployer Statistics 2019).
5. Dollar-store density, **sign reversed** (negative of Dollar General + Dollar Tree + Family Dollar stores per 10,000 residents). Caveat: locations come from the AllThePlaces Nov-2026 run (current stores), not 2019 — the best free point data available; post-period contamination acknowledged.
6. Walmart supercenter density, **sign reversed** (negative of supercenters open by Jan 2006 per 100,000 residents; Holmes 2011 data; excludes AK and HI).

**Hypothesis (H1):** each proxy (higher local circulation) predicts a *smaller* rise in hardship, i.e. β < 0 for ΔCC. Tests are two-sided.

### Primary model
ΔCC_c = β·Proxy_c + γ'X_c + α_state + ε_c, OLS, unweighted, standard errors clustered by state (51 clusters).
Controls X (pre-2020): log median household income 2019 and poverty rate 2019 (SAIPE), unemployment rate 2019 (BLS LAUS via USDA ERS), % adults with BA+ and % with less than high school (ACS 2015–19 via ERS), % age 65+ (Census population estimates 2019), share people of color (from DIA file), log population density 2019, RUCC-2013 dummies (9 categories).
State fixed effects: compares counties within the same state, i.e., facing (approximately) the same state-level measured inflation, regulation and SNAP policy.

### Multiple testing
Holm–Bonferroni across the 6 proxies within the primary outcome (family-wise α = 0.05). Secondary outcomes: Holm across 6 proxies within each outcome, reported, but not the basis for the verdict.

### Pre-specified robustness (for the primary outcome; reported regardless of result)
R1 no controls, state FE only; R2 controls without state FE (SE clustered by state); R3 + baseline (Feb 2022) CC delinquency level; R4 population-weighted; R5 drop counties with < 10,000 residents (noisy credit-panel cells); R6 all six proxies jointly; R7 composite (mean of the six standardized proxies, re-standardized); R8 metro counties only + control for MAIRPD growth 2021→2023 ("same inflation, different pain").

### Optional design (only if time allows; labeled exploratory if done)
Walmart-supercenter density IV using distance from Bentonville, AR (Basker/Neumark). Known weakness: distance from Bentonville is correlated with region (South/Midwest), and state FE absorb most of its variation; report first-stage F and do not interpret if weak.

### Verdict rule (fixed in advance)
- **Supported:** primary proxy β < 0 with Holm-adjusted p < 0.05 on the primary outcome, sign survives R1–R8 (allowing loss of significance in at most two), AND the placebo P0 is not equally strong.
- **Mixed:** some proxies significant after Holm, or the primary is significant but fails the placebo/robustness conditions, or nominal-only significance with consistent sign.
- **Not supported:** no proxy significant after Holm, or the significant signs are contrary to H1.

### Amendment 1 (written after data download, still before any outcome–proxy estimation)
- Education controls come from the ACS 2015–19 5-year table B15003 (Census summary-file prototype), because the current USDA ERS education file no longer carries the 2015–19 period (it has 2008–12 and 2019–23 only, and 2019–23 overlaps the outcome window).
- Housing cost burden (share of occupied households paying 30%+ of income on housing, ACS 2015–19 B25106) is added to the primary control set; the parent request listed it among controls and it became available after the plan above was written.
- Walmart current-store data from AllThePlaces was incomplete (989 stores, mostly Neighborhood Markets), so proxy 6 uses only the Holmes historical supercenter data, as planned.


## Data actually used

- **Outcomes (felt hardship).** Urban Institute *Debt in America* county files for Feb 2022 and Aug 2023. Both use the same 4% credit-bureau panel and the same definitions (60+ day delinquency on credit/charge cards and on auto/retail loans; any debt in collections). Also used:
  - Urban *Credit Health During COVID-19* (Feb 2020, Aug 2021) for the placebo window and the long auto window.
  - Urban's 2024 county card-delinquency file.
  - USDA FNS county SNAP participation (Jul 2019, Jul 2023).
- **Proxies (2019 unless noted).**
  - SUSB 2019 enterprise-size by county. Local retail ownership is the share of retail establishments *not* owned by 500+-employee enterprises. Small-enterprise share is the share of employment in <20-employee firms.
  - FDIC Summary of Deposits, June 2019: 86,392 branches. Community-bank share is the share of county deposits in institutions under $10B in assets.
  - Nonemployer Statistics 2019.
  - AllThePlaces store points: 36,751 Dollar General / Dollar Tree / Family Dollar stores, spatially joined to 2019 county polygons.
  - Holmes (2011) Walmart supercenter openings through Jan 2006.
- **Controls.**
  - SAIPE 2019: median household income and poverty.
  - LAUS 2019 unemployment (via ERS).
  - ACS 2015–19: education (B15003) and housing-cost burden (B25106).
  - Census 2019 estimates: age 65+ and density.
  - Share people of color (DIA file) and RUCC 2013.
- **Measured prices.** BEA metro implicit regional price deflator (MAIRPD) 2021→2023, mapped to counties with the 2020 CBSA delineation (metro counties only). There is no county or nonmetro price index below the state level, so nonmetro counties rely on state FE.
- **Sample.** 3,142 counties (50 states + DC; Connecticut's 8 legacy counties). The primary regression has N = 2,958; the rest lack published delinquency cells (small counties) or a proxy.

## Results

### Table 1. Primary outcome: Δ credit-card delinquency (60+), Feb 2022 → Aug 2023, pp per 1 SD more local circulation

| Proxy | β (SE) | 95% CI | p | Holm p | N |
|---|---|---|---|---|---|
| Local retail ownership (SUSB) [PRIMARY] | +0.132 (0.074) | [-0.013, +0.278] | 0.075 | 0.447 | 2958 |
| Small-enterprise (<20) employment share | -0.037 (0.064) | [-0.162, +0.088] | 0.563 | 1.000 | 2959 |
| Community-bank (<$10B) deposit share | -0.057 (0.065) | [-0.183, +0.069] | 0.377 | 1.000 | 2950 |
| Nonemployer firms per 1,000 | +0.003 (0.050) | [-0.096, +0.102] | 0.952 | 1.000 | 2959 |
| Dollar-store density (reversed) | +0.107 (0.081) | [-0.051, +0.265] | 0.185 | 0.926 | 2959 |
| Walmart supercenter density 2006 (reversed) | -0.002 (0.061) | [-0.121, +0.117] | 0.973 | 1.000 | 2937 |
| Composite (mean of 6, re-standardized) | +0.059 (0.056) | [-0.050, +0.169] | 0.286 | — | 2928 |

All models: state FE, controls (log median HH income, poverty, unemployment, %BA+, %<HS, %65+, % people of color, log density, % housing-cost-burdened, RUCC dummies), SEs clustered by state (51). Mean outcome change = +1.64 pp (SD 1.90). H1 predicts β < 0. Holm across the 6 proxies; composite is not part of the Holm family.

### Table 2. All pre-specified outcomes (main specification). Cell = β (SE); † = Holm p < 0.05 within outcome

| Outcome | Local retail ownership (SUSB)* | Small-enterprise (<20) employment share | Community-bank (<$10B) deposit share | Nonemployer firms per 1,000 | Dollar-store density (reversed) | Walmart supercenter density 2006 (reversed) | Composite (mean of 6, re-standardized) | N |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: Δ credit-card delinq. 60+ (pp), Feb22→Aug23 | +0.132 (0.074) | -0.037 (0.064) | -0.057 (0.065) | +0.003 (0.050) | +0.107 (0.081) | -0.002 (0.061) | +0.059 (0.056) | 2928–2959 |
| S1: Δ auto/retail delinq. 60+ (pp), Feb22→Aug23 | +0.013 (0.060) | -0.014 (0.052) | +0.125 (0.064) | +0.061 (0.053) | +0.085 (0.077) | +0.090 (0.084) | +0.132 (0.076) | 2809–2828 |
| S2: Δ any debt in collections (pp), Feb22→Aug23 | +0.242 (0.087) † | +0.012 (0.097) | -0.054 (0.081) | +0.034 (0.091) | +0.290 (0.088) † | +0.019 (0.066) | +0.194 (0.080) | 3016–3054 |
| S3: Δ credit-card delinq. (pp), 2022→2024 (v2 file) | -0.082 (0.083) | +0.095 (0.067) | +0.027 (0.149) | +0.019 (0.066) | -0.160 (0.096) | +0.245 (0.203) | +0.134 (0.175) | 2823–2848 |
| S4: Δ auto/retail delinq. 60+ (pp), Feb20→Aug23 | -0.087 (0.077) | -0.024 (0.067) | +0.091 (0.071) | -0.099 (0.078) | +0.056 (0.101) | +0.065 (0.060) | +0.015 (0.089) | 2514–2526 |
| S5: Δ SNAP participants per 100 (pp), Jul19→Jul23 | -0.011 (0.091) | -0.167 (0.055) † | -0.027 (0.073) | -0.101 (0.078) | +0.003 (0.059) | +0.044 (0.083) | -0.072 (0.068) | 2422–2443 |
| P0 placebo: Δ credit-card delinq. 30+ (pp), Feb20→Aug21 | +0.024 (0.051) | +0.029 (0.071) | +0.035 (0.069) | -0.113 (0.082) | +0.039 (0.097) | -0.008 (0.039) | -0.026 (0.074) | 2659–2675 |
| Measured inflation: metro IRPD growth 2021→23 (%) | -0.096 (0.064) | -0.132 (0.058) | +0.051 (0.064) | -0.068 (0.108) | +0.110 (0.114) | +0.059 (0.036) | -0.035 (0.082) | 1097–1107 |
| S2 + control for Feb-2022 medical-collections share | +0.083 (0.069) | -0.122 (0.081) | -0.007 (0.074) | -0.146 (0.082) | +0.183 (0.089) | -0.006 (0.063) | -0.014 (0.078) | 3016–3054 |

Hardship outcomes: H1 predicts negative β. Measured-inflation row: metro counties only (BEA MAIRPD), % growth.

### Table 3. Primary outcome robustness (β (SE); † = Holm p < 0.05 across 6 proxies within spec)

| Spec | Local retail ownership (SUSB)* | Small-enterprise (<20) employment share | Community-bank (<$10B) deposit share | Nonemployer firms per 1,000 | Dollar-store density (reversed) | Walmart supercenter density 2006 (reversed) | Composite (mean of 6, re-standardized) | N |
|---|---|---|---|---|---|---|---|---|
| main | +0.132 (0.074) | -0.037 (0.064) | -0.057 (0.065) | +0.003 (0.050) | +0.107 (0.081) | -0.002 (0.061) | +0.059 (0.056) | 2928–2959 |
| R1 no controls, state FE | -0.010 (0.055) | -0.162 (0.041) † | -0.051 (0.063) | -0.223 (0.052) † | +0.019 (0.068) | -0.031 (0.052) | -0.150 (0.048) | 2928–2960 |
| R2 controls, no state FE | +0.140 (0.077) | -0.043 (0.060) | -0.029 (0.045) | +0.060 (0.056) | +0.009 (0.078) | -0.011 (0.058) | +0.054 (0.053) | 2928–2959 |
| R3 + baseline CC level | +0.067 (0.078) | -0.108 (0.039) † | -0.003 (0.064) | -0.079 (0.054) | +0.013 (0.069) | -0.028 (0.038) | -0.047 (0.063) | 2928–2959 |
| R4 population-weighted | -0.016 (0.026) | -0.101 (0.034) † | -0.089 (0.032) † | -0.003 (0.021) | +0.050 (0.059) | +0.004 (0.042) | -0.050 (0.028) | 2928–2959 |
| R5 pop >= 10,000 | -0.036 (0.047) | -0.033 (0.036) | +0.009 (0.050) | +0.034 (0.037) | +0.040 (0.052) | -0.045 (0.043) | -0.032 (0.045) | 2407–2420 |
| R6 all six jointly | +0.134 (0.087) | -0.058 (0.072) | -0.049 (0.067) | +0.006 (0.052) | +0.095 (0.077) | -0.003 (0.057) | — | 2928–2928 |
| R8b metro, same sample, no IRPD control | -0.041 (0.058) | -0.075 (0.083) | +0.046 (0.079) | -0.019 (0.070) | +0.088 (0.098) | +0.059 (0.045) | +0.036 (0.055) | 1092–1101 |
| R8 metro + control IRPD growth 21-23 | -0.041 (0.059) | -0.075 (0.085) | +0.046 (0.079) | -0.019 (0.071) | +0.087 (0.099) | +0.059 (0.045) | +0.036 (0.055) | 1092–1101 |

Measured inflation as a predictor of the primary outcome (metro counties, state FE + controls): β = +0.009 pp per 1 SD of 2021–23 IRPD growth (SE 0.062, p = 0.89, N = 1101).

### Table 4. EXPLORATORY: Walmart supercenter density (per 100k, 2006) instrumented by distance from Bentonville

| State FE | N | First-stage coef (per 100 km) | First-stage F | Reduced form coef (p) | 2SLS β per supercenter/100k (SE, p) |
|---|---|---|---|---|---|
| False | 2937 | -0.0521 | 21.5 | -0.0083 (0.41) | +0.160 (0.194, 0.41) |
| True | 2937 | -0.0589 | 3.2 | +0.0305 (0.33) | -0.517 (0.563, 0.36) |

### Table 5. Connecticut (legacy counties) and Massachusetts

| County | Pop. 2019 | CC delinq. Feb22 → Aug23 (%) | Δ (pp) | Δ vs. prediction (pp)¹ | Nat'l pctile of Δ | Local retail own. (%) | Community-bank dep. (%) | Small-ent. emp. (%) | Dollar stores /10k | Metro IRPD growth 21–23 (%) |
|---|---|---|---|---|---|---|---|---|---|---|
| Fairfield County, CT | 943,332 | 2.51 → 3.81 | +1.30 | -0.04 | 42 | 71.6 | 17.6 | 17.9 | 0.17 | 11.4 |
| Hartford County, CT | 891,720 | 3.66 → 5.43 | +1.77 | -0.05 | 57 | 65.1 | 14.2 | 13.3 | 0.77 | 11.9 |
| Litchfield County, CT | 180,333 | 2.58 → 4.11 | +1.53 | +0.28 | 50 | 81.2 | 60.4 | 26.7 | 0.78 |  |
| Middlesex County, CT | 162,436 | 2.42 → 3.44 | +1.02 | -0.14 | 33 | 67.8 | 46.9 | 19.2 | 0.74 | 11.9 |
| New Haven County, CT | 854,757 | 3.96 → 5.76 | +1.80 | -0.09 | 58 | 68.9 | 12.1 | 17.0 | 0.67 | 13.5 |
| New London County, CT | 265,206 | 3.41 → 4.85 | +1.43 | -0.07 | 47 | 66.3 | 49.3 | 15.3 | 0.94 | 11.3 |
| Tolland County, CT | 150,721 | 2.19 → 3.22 | +1.03 | -0.21 | 34 | 73.5 | 35.2 | 26.8 | 1.00 | 11.9 |
| Windham County, CT | 116,782 | 4.59 → 6.53 | +1.94 | +0.31 | 62 | 69.8 | 49.1 | 20.8 | 1.37 | 13.4 |
| Barnstable County, MA | 212,990 | 2.15 → 2.96 | +0.81 | +0.10 | 27 | 80.7 | 46.2 | 31.4 | 0.42 | 16.2 |
| Berkshire County, MA | 124,944 | 3.67 → 4.01 | +0.33 | -0.66 | 17 | 70.8 | 36.7 | 21.7 | 0.96 | 7.7 |
| Bristol County, MA | 565,217 | 3.80 → 5.35 | +1.55 | +0.02 | 51 | 66.5 | 50.1 | 17.6 | 0.76 | 10.8 |
| Dukes County, MA | 17,332 | 1.68 → 3.31 | +1.63 | +0.80 | 53 | 93.8 | 68.1 | 53.0 | 0.00 |  |
| Essex County, MA | 789,034 | 2.87 → 4.51 | +1.64 | +0.21 | 53 | 73.0 | 54.2 | 18.8 | 0.42 | 11.2 |
| Franklin County, MA | 70,180 | 1.89 → 4.35 | +2.47 | +1.41 | 75 | 76.5 | 68.1 | 22.5 | 0.71 | 11.1 |
| Hampden County, MA | 466,372 | 4.62 → 7.21 | +2.58 | +0.64 | 77 | 67.5 | 46.9 | 15.0 | 0.99 | 11.1 |
| Hampshire County, MA | 160,830 | 2.88 → 2.83 | -0.05 | -0.99 | 13 | 75.5 | 74.4 | 22.6 | 0.50 | 11.1 |
| Middlesex County, MA | 1,611,699 | 2.12 → 2.74 | +0.62 | -0.36 | 22 | 69.4 | 45.8 | 13.5 | 0.24 | 11.2 |
| Nantucket County, MA | 11,399 | 2.12 → 2.25 | +0.13 | -0.71 | 14 | 95.9 | 39.5 | 55.4 | 0.00 |  |
| Norfolk County, MA | 706,775 | 2.02 → 2.86 | +0.84 | -0.11 | 28 | 63.8 | 41.6 | 17.2 | 0.31 | 11.2 |
| Plymouth County, MA | 521,202 | 2.74 → 4.28 | +1.54 | +0.22 | 50 | 70.3 | 38.3 | 21.0 | 0.56 | 11.2 |
| Suffolk County, MA | 803,907 | 3.44 → 5.08 | +1.63 | -0.38 | 53 | 74.2 | 4.3 | 8.6 | 0.25 | 11.2 |
| Worcester County, MA | 830,622 | 3.33 → 4.53 | +1.21 | -0.18 | 39 | 67.8 | 51.9 | 16.3 | 0.59 | 13.4 |

¹ Residual from regressing Δ on the control set + RUCC + state FE (no proxy): positive = worse than similar counties in the same state.


### Figures (300 dpi, `figures/`)
- `fig1_coefplot_primary.png`: primary test, six proxies + composite.
- `fig2_coefplot_all_outcomes.png`: every pre-specified outcome × proxy, with Holm-significant cells colored.
- `fig3_binscatter_state_fe.png`: binned scatter of the primary outcome against three proxies, after partialling out controls, RUCC and state FE, with CT/MA counties overlaid.
- `fig4_robustness_primary.png`: R1–R8 for the three most policy-relevant proxies.
- `fig5_ct_ma_map.png`: CT and MA maps of the delinquency rise and local retail ownership, with callouts for Hartford, Tolland, Hampden, Hampshire, Franklin and Berkshire.

## Interpretation

1. **The primary null is informative.** With about 2,950 counties and state fixed effects, the standard errors are 0.05–0.08 pp per SD. A cushioning effect as large as one-fifth of the average delinquency rise would very likely have been detected. It wasn't. The primary proxy points slightly the other way.
2. **Why the raw correlations mislead.** Without controls, small-enterprise share and nonemployer density are strongly associated with *smaller* delinquency rises (Table 3, R1). Those proxies are also high in older, rural, whiter, lower-density counties (e.g. corr(small-enterprise share, % age 65+) = 0.50; corr(with log density) = −0.58). Once age, density and income are held fixed, the association disappears. This is exactly the confounding that a naive version of the thesis would fall into.
3. **The population-weighted results (R4).** Two proxies become supportive when large counties get more weight: small-enterprise share and community-bank deposit share. One possible reading is that local ownership matters where most people live, and the effect is diluted by the many tiny counties. The alternative is that a handful of very large counties drive the weighted estimate. R5 (dropping <10k counties, unweighted) does not reproduce it, so it remains a hypothesis to test, not a finding.
4. **SNAP.** Small-enterprise share predicts a smaller rise in SNAP participation from 2019 to 2023 (Holm p = 0.015). SNAP take-up is also shaped by administration, outreach and county labor markets. This is one supportive result among 30 secondary tests, and it does not carry over to the credit outcomes.
5. **Collections (contrary).** Counties with more local retail ownership and fewer dollar stores saw *smaller declines* in collections. But collections fell mostly because the credit bureaus removed medical collections in 2022–23 (the medical-collections share fell from 15.3% to 6.3%), and that drop was mechanically largest where medical debt was common. Controlling for Feb-2022 medical collections shrinks both coefficients, and neither survives Holm. Treat this as a measurement artifact, not as evidence either way.
6. **"Same inflation, different pain."** The county data reinforce half of this idea. Within a state, a metro's measured price growth tells you essentially nothing about how much its delinquency rose. Felt hardship clearly varied across places facing similar inflation. The data do *not* support attributing that variation to local circulation as measured here.

## Connecticut and western Massachusetts

See Table 5 and Fig. 5.
- **Connecticut.** Rises ran from +1.0 pp in Tolland and Middlesex to +1.9 pp in Windham. Hartford rose +1.77 pp, almost exactly what its demographics predict (residual −0.05). CT counties sit near the national middle on both the outcome and the proxies.
- **Western Massachusetts.** This region is a useful counterexample. Hampden (+2.58 pp) and Franklin (+2.47 pp) had among the largest rises in the two states, well above prediction (+0.64 and +1.41). Yet Franklin has relatively high local retail ownership (77%) and community-bank share (68%). Hampshire, with similarly high local ownership (76%, 74%), saw essentially no rise (−0.05 pp). Berkshire saw +0.33 pp.
- Neighbouring counties with similar local-ownership structure had very different experiences. That is consistent with the national null. (Caution: small counties have noisy credit-panel cells. Franklin's and Hampshire's rates rest on a few thousand panel members.)

## Threats to validity

- **Correlational, not causal.**
- **Confounding.** Local-ownership proxies are tied to rurality, age and region. State FE and controls absorb much of this, but not unobserved factors such as industry mix shocks or local housing-cost surges.
- **Reverse causality.** It's limited, because proxies are measured in 2019 and outcomes are changes after 2022. Pre-existing distress could still have shaped 2019 business structure, and the outcome *changes* partly address this.
- **Ecological fallacy.** County averages do not tell us which households were hurt.
- **Measurement.**
  - A 4% credit panel gives noisy rates in small counties.
  - The credit outcomes cover only people with credit files and cards. Unbanked households, who are arguably most exposed to local price shocks, are invisible here.
  - Dollar-store locations are from 2026, so they are post-treatment.
  - The Walmart data stop in 2006.
  - "Local retail ownership" uses the 500+-employee enterprise cutoff, which counts regional chains as non-local.
  - County price indices do not exist, so the "same inflation" control is metro-only.
- **Timing.** Feb 2022 is already about 10 months into the surge, so the primary window covers the late surge and post-peak period. The cross-file Feb 2020 → Aug 2023 window (S4) is also null.
- **Inference.** SEs are clustered by state (51 clusters). Holm is applied within outcome across the 6 proxies. With about 40 secondary tests, one or two nominal hits are expected by chance.

## Deviations from the request and the plan (all documented)

1. **Outcomes not obtained:** Feeding America MMG (form-gated), NY Fed CCP county data (only state-level is public), Eviction Lab (HTTP 403), Google Trends (HTTP 429). Credit-file and SNAP outcomes were used instead.
2. **Proxy data changes:**
   - The AllThePlaces Walmart feed was incomplete (989 stores), so only the Holmes 2006 data are used.
   - Dollar-store data are current (2026), not 2019.
   - County Business Patterns was downloaded, but SUSB was used instead because it classifies by *enterprise* size, which captures chain ownership better than establishment size.
   - Farmers markets were not attempted.
3. **Amendment 1 to the pre-registration**, made before any estimation: ACS replaced ERS for education, and housing-cost burden was added as a control.
4. **S3 data quality.** Urban's 2024 file reports a percent change. Ten counties have impossible values (≤ −100%) and were set to missing. The implied 2022 level averages 4.69% versus 3.85% in the Feb-2022 file (corr 0.62), so it probably refers to a different month (likely Aug 2022). Treat S3 as lower reliability.
5. **S4 and P0** combine the 2% COVID-era panel with the 4% DIA panel. Definitions match (auto 60+). P0 uses the 30+ card definition, consistent within its own file.
6. **The Bentonville IV** was the optional design. It is labeled exploratory, and its weak first stage is reported.

## Reproduce

```
cd analysis_county/scripts
python3 01_build_dataset.py      # -> clean/county_analysis_dataset.csv, clean/build_log.txt
python3 02_analysis.py           # -> output/all_estimates.csv, descriptives.csv, proxy_control_correlations.csv
python3 03_exploratory_iv.py     # -> output/exploratory_bentonville_iv.csv
python3 04_figures_tables.py     # -> figures/*.png, output/ct_ma_counties.csv
python3 05_tables.py             # -> output/tables.md
python3 06_assemble_results.py   # -> results.md
```
