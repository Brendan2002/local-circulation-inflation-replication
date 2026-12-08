# Inflation and the local multiplier effect: empirical results

Working paper by Brendan Couzens. Empirical analysis completed 2026-12-07 (US Eastern). Everything in this file is reproducible from `analysis/scripts/` using public data downloaded on that date. Sources and exact URLs are in `raw/SOURCES.md`.

## Bottom line

The hypothesis is mixed to weakly unsupported. It is not supported at conventional significance levels.

- Direction: in the primary specification (S4: baseline hardship, income, poverty, urban share, unemployment, housing cost burden, and region fixed effects), all 8 local-circulation proxies have the sign the hypothesis predicts for felt expense hardship. The same holds for felt price stress. States with less small-firm and nonemployer activity, and more general-merchandise or big-box retail employment, tended to report larger rises in difficulty paying usual expenses from 2021 to 2022, and more stress from price increases.
- Precision: none of these estimates survives a multiple-testing correction. The smallest Holm-adjusted p-value across the 8 proxies is 0.48 for expense difficulty and 0.58 for price stress. Most 95% CIs include zero. The effects are modest: about 0.4–1.3 percentage points per 1 SD of a proxy, against an outcome SD of 2.7 pp.
- Fragility: for the firm-size proxies, the "right" sign appears only after region fixed effects are added. Bivariate, states with more employment in firms with fewer than 20 employees saw slightly larger hardship increases (S1 = +0.35 pp/SD). The most consistent proxy is general-merchandise share of retail, but it is strongly correlated with low income (r = −0.63) and high poverty (r = +0.61), so it is the proxy most exposed to confounding.
- Food insufficiency: no relationship (all |β| ≤ 0.35 pp/SD, all p > 0.3).
- "Same inflation, different pain": measured state price growth (BEA implicit regional price deflator) does not predict felt hardship at all (β ≈ 0, R² ≈ 0.00 bivariate). Adding it as a control leaves the circulation coefficients essentially unchanged. This fits the idea that felt hardship is not simply measured inflation, but it does not show that local circulation is the missing factor.
- Measured inflation (secondary outcome): states with a larger small-firm employment share had somewhat lower measured price growth from 2021 to 2023 (−0.89 log points per SD, p = 0.010; Holm-adjusted p = 0.076). This was not pre-specified as the main test and should be treated as exploratory. The BEA deflator is driven heavily by housing costs.
- COVID recovery claim from the original draft: not supported. Pre-pandemic small-business share does not predict state payroll employment recovery from Feb 2020 to Dec 2021 or Dec 2022 in any specification (all p > 0.25, mixed signs).
- Connecticut and Massachusetts both have stronger-than-median local-circulation scores, ranked 37th and 36th of 51 on the weak-circulation index. CT's rise in expense hardship (+12.1 pp) was close to the median (+12.5 pp). MA's (+9.1 pp) was among the smallest. Both are high-income states, so this cannot separate circulation from income.

This is a state-level ecological, correlational study with N = 51. Statistical power is low: the minimum detectable effect is about 1.5 pp per SD at 80% power. A true effect of the size of the point estimates could therefore exist and still go undetected, and these data can neither confirm nor rule it out.

## 1. Design and deviations from the suggested plan

| Element | What was done | Deviation and reason |
|---|---|---|
| Unit | 50 states + DC (N = 51) | No metro or county analysis. The Household Pulse Survey (HPS) is representative only for states and 15 large metros, which is too few for a CBSA analysis. |
| Primary outcome | Change in the % of adults whose household found it "somewhat" or "very" difficult to pay usual expenses (EXPNS_DIF ∈ {3,4}), from baseline (HPS weeks 34–39, Jul 21–Oct 11, 2021) to peak (weeks 46–52, Jun 1–Dec 12, 2022) | The baseline is mid-2021 because EXPNS_DIF first appears in week 34. By then CPI inflation was already about 5%, so the "pre-period" is not inflation-free. |
| Felt price stress | % of adults reporting recent price increases were "very stressful" (PRICESTRESS = 1; adults who perceived no increase coded 0), weeks 49–52 (Sep–Dec 2022) and 2023 | The question starts in Phase 3.6, so it is a level, not a change. The models control for 2021 expense-difficulty as a pre-period hardship level. |
| Other outcomes | Δ "very difficult"; Δ food insufficiency (CURFOODSUF ∈ {3,4}); 2023 window; Apr–Jul 2021 food-insufficiency baseline | — |
| Measured inflation | BEA implicit regional price deflator (SAIRPD), 100 × log change 2021→2022 (control) and 2021→2023 (outcome) | BEA state PCE price indexes and RPP-based deflators are bulk downloads, so no API key was needed. Metro CPI was not used (too few metros). |
| Proxies (2019, pre-period) | SUSB employment share in firms with <20 and <500 employees (all industries; retail); nonemployer establishments per 1,000 residents; CBP general merchandise (NAICS 452) and warehouse clubs & supercenters (452311) share of retail employment; composite index | No Walmart/Target store counts: I found no reliable, citable public state file. No e-commerce exposure: no state-level public measure. Note that SUSB firm size counts national enterprise size, so a Walmart store counts as a 500+ firm. |
| Controls | ACS 2019 median household income, poverty rate, housing cost burden (B25106, ≥30% of income); 2010 Census urban share; LAUS 2019 unemployment rate; Census regions; extras: Δ unemployment 2021→22, RPP 2019, measured price growth | HUD CHAS was blocked, so ACS B25106 is used for cost burden. The Census API now requires a key, so ACS bulk table files are used. |
| Inference | OLS with HC3 robust SEs (appropriate for small N); state-week panel with state and week fixed effects, SEs clustered by state | — |

Composite index: weak_circ_index = mean of (−z[firms <20 share], −z[retail firms <20 share], −z[nonemployers per 1k], +z[general merchandise share]). Higher values mean weaker local circulation. Its SD is 0.71, so all regressions use the standardized version.

The specifications were fixed before estimation. S4 was designated the primary specification and was not changed after seeing the results. All estimated proxy × outcome × specification combinations are reported in `output/all_estimates.csv`: 8 proxies × 9 outcomes × 6 specifications, plus robustness checks.

Specifications:
- S1: bivariate
- S2: + baseline level of the outcome (or 2021 expense difficulty for price stress; RPP 2019 for price growth)
- S3: + median income, poverty, urban share, 2019 unemployment, cost burden
- S4 (primary): S3 + Census region fixed effects
- S5: S4 + Δ unemployment 2021→22 + RPP 2019
- S6: S4 + measured price growth 2021→22 (the "same inflation, different pain" test)

## 2. Variable definitions

| Variable | Definition | Source |
|---|---|---|
| `d_expdiff` | pp change, % adults: household found it somewhat or very difficult to pay usual expenses in the last 7 days; mean of weeks 46–52 minus mean of weeks 34–39; person-weighted (PWEIGHT) | HPS PUF |
| `d_expvery` | Same, "very difficult" only | HPS PUF |
| `d_foodins` | pp change, % adults in households that sometimes or often did not have enough to eat (last 7 days) | HPS PUF |
| `price_very_stress_22/23` | % adults reporting price increases in the last two months were "very stressful"; weeks 49–52 / 53–63 | HPS PUF (PRICECHNG, PRICESTRESS) |
| `infl_irpd_21_22`, `infl_irpd_21_23` | 100 × log change in the implicit regional price deflator | BEA SAIRPD |
| `sh_lt20_all`, `sh_lt500_all` | % of paid employment in enterprises with <20 / <500 employees, 2019 | SUSB 2019 |
| `sh_lt20_retail`, `sh_lt500_retail` | Same, within retail (NAICS 44-45) | SUSB 2019 |
| `nonemp_per1k` | Nonemployer establishments per 1,000 residents, 2019 | Nonemployer Statistics 2019; Census pop. est. |
| `sh_gm_retail` | NAICS 452 employment as % of NAICS 44-45 employment, 2019 | CBP 2019 |
| `sh_wcs_retail` | NAICS 452311 (warehouse clubs & supercenters) as % of retail employment | CBP 2019 |
| `med_hh_inc` | Median household income, $000 (2019) | ACS 1-yr B19013 |
| `poverty` | % persons below poverty | ACS B17001 |
| `cost_burden` | % occupied units paying ≥30% of income for housing | ACS B25106 |
| `urban` | % population urban (2010) | Census |
| `unemp2019`, `d_unemp` | LAUS unemployment rate, 2019 average; 2022 average minus 2021 average | BLS via FRED |
| `emp_rec_feb20_dec22` | 100 × log(payrolls Dec 2022 / Feb 2020) | BLS CES via FRED |
| `sh_accomfood` | Accommodation & food services (NAICS 72) share of employment, 2019 | CBP 2019 |

## 3. National context: velocity of money (M2V)

![M2V](figures/fig1_m2v.png)

| Statistic | Value | Date |
|---|---|---|
| Quarterly observations | 271 | 1959Q1–2026Q3 |
| First observation | 1.773 | 1959Q1 |
| Maximum | 2.192 | 1997Q3 |
| Minimum | 1.126 | 2020Q2 |
| Latest | 1.419 | 2026Q3 |
| Change, minimum → latest | +26.0% | 2020Q2 → 2026Q3 |
| Pre-COVID level | 1.435 | 2019Q4 |
| Full-sample mean | 1.754 | — |

Source: Federal Reserve Bank of St. Louis, [Velocity of M2 Money Stock (M2V)](https://fred.stlouisfed.org/series/M2V), snapshot retrieved 2026-12-08. [Download the CSV from FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=M2V). NBER recessions are shaded using [FRED USREC](https://fred.stlouisfed.org/series/USREC).

M2V is nominal GDP divided by the average M2 stock for the whole U.S. economy. It provides national context only. It does not measure how money circulates within a community, it is not a local multiplier, and it cannot test the local hypothesis. The 2020 collapse and partial recovery mainly reflect the pandemic surge in M2 and the GDP shock, not changes in local re-spending.

## 4. Descriptive patterns

- The person-weighted share of adults reporting difficulty paying usual expenses rose from a state mean of 26.5% (Jul–Oct 2021) to 39.0% (Jun–Dec 2022). Every state rose, ranging from +2.2 pp (DC) to +16.9 pp (NH).
- Measured price growth 2021→22 ranged from 3.6 to 11.4 log points across states. It is uncorrelated with the rise in hardship (r ≈ 0.0).
- The strongest simple correlate of the hardship rise is median household income (r = −0.54), not any circulation proxy (|r| ≤ 0.29).

![Ranked change](figures/fig5_ranked_hardship_change.png)

![Scatter](figures/fig2_scatter_proxy_vs_hardship.png)

## 5. Main results

![Coefficient plot](figures/fig3_coefficient_plot.png)

Coefficients are expressed per 1 SD of each proxy, with 95% CIs in brackets. HC3 SEs: * p<0.10, ** p<0.05, *** p<0.01. "Expected sign" is the sign implied by the hypothesis.

### Table A. Felt hardship (changes), primary spec S4

| Proxy (expected sign)                               | Δ expense difficulty 21→22   | Δ "very difficult" 21→22   | Δ food insufficiency 21→22   | Δ expense difficulty 21→23   | Δ food insuff. 21Q2→22   |
|:----------------------------------------------------|:-----------------------------|:---------------------------|:-----------------------------|:-----------------------------|:-------------------------|
| Composite weak-circulation index (+)                | 0.76 [-0.29, 1.81]           | 0.55 [-0.31, 1.41]         | 0.10 [-0.42, 0.62]           | 0.48 [-0.73, 1.69]           | -0.12 [-0.75, 0.51]      |
| Emp. share, firms <20, all industries (−)           | -0.43 [-1.45, 0.59]          | -0.28 [-1.14, 0.58]        | 0.06 [-0.60, 0.72]           | -0.37 [-1.18, 0.43]          | 0.30 [-0.31, 0.91]       |
| Emp. share, firms <500, all industries (−)          | -0.58 [-1.56, 0.39]          | -0.35 [-1.10, 0.39]        | -0.12 [-0.77, 0.54]          | -0.67 [-1.61, 0.26]          | 0.09 [-0.55, 0.72]       |
| Retail emp. share, firms <20 (−)                    | -0.76 [-1.74, 0.23]          | -0.61* [-1.29, 0.07]       | -0.10 [-0.48, 0.29]          | -0.50 [-1.51, 0.52]          | 0.06 [-0.45, 0.56]       |
| Retail emp. share, firms <500 (−)                   | -0.65 [-1.83, 0.52]          | -0.49 [-1.23, 0.24]        | -0.17 [-0.64, 0.30]          | -0.40 [-1.31, 0.52]          | 0.05 [-0.48, 0.57]       |
| Nonemployers per 1,000 residents (−)                | -0.39 [-1.38, 0.61]          | -0.29 [-0.97, 0.40]        | -0.01 [-0.46, 0.44]          | -0.02 [-1.13, 1.10]          | 0.21 [-0.30, 0.72]       |
| General merchandise share of retail emp. (+)        | 1.32* [-0.05, 2.70]          | 0.80* [-0.11, 1.72]        | 0.35 [-0.39, 1.10]           | 1.17 [-0.79, 3.13]           | 0.30 [-0.45, 1.04]       |
| Warehouse club/supercenter share of retail emp. (+) | 0.73 [-0.77, 2.22]           | 0.34 [-0.86, 1.54]         | 0.09 [-0.78, 0.97]           | 0.69 [-0.82, 2.20]           | 0.04 [-0.72, 0.80]       |


### Table A2. Price-stress levels and measured inflation, spec S4

| Proxy (expected sign)                               | Price incr. very stressful, 2022   | Moderately/very stressful, 2022   | Very stressful, 2023   | Measured price growth 21→23 (BEA IRPD)   |
|:----------------------------------------------------|:-----------------------------------|:----------------------------------|:-----------------------|:-----------------------------------------|
| Composite weak-circulation index (+)                | 1.17 [-0.41, 2.74]                 | 0.98 [-0.67, 2.63]                | 0.90 [-0.56, 2.36]     | 0.47 [-0.36, 1.29]                       |
| Emp. share, firms <20, all industries (−)           | -0.61 [-1.90, 0.68]                | -0.46 [-1.57, 0.66]               | -0.70 [-1.74, 0.34]    | -0.89*** [-1.56, -0.22]                  |
| Emp. share, firms <500, all industries (−)          | -0.72 [-2.00, 0.55]                | -0.74 [-2.08, 0.60]               | -1.09** [-2.16, -0.02] | -0.69** [-1.25, -0.13]                   |
| Retail emp. share, firms <20 (−)                    | -1.10* [-2.40, 0.20]               | -0.84 [-2.35, 0.67]               | -0.87 [-2.12, 0.39]    | -0.61* [-1.26, 0.04]                     |
| Retail emp. share, firms <500 (−)                   | -0.92 [-2.33, 0.50]                | -0.34 [-1.76, 1.09]               | -0.78 [-1.96, 0.40]    | -0.72** [-1.30, -0.14]                   |
| Nonemployers per 1,000 residents (−)                | -0.79 [-2.09, 0.50]                | -0.63 [-2.10, 0.85]               | -0.26 [-1.64, 1.13]    | -0.19 [-0.86, 0.48]                      |
| General merchandise share of retail emp. (+)        | 1.83* [-0.17, 3.82]                | 1.96 [-0.84, 4.75]                | 1.79 [-0.46, 4.05]     | -0.33 [-1.25, 0.59]                      |
| Warehouse club/supercenter share of retail emp. (+) | 1.02 [-1.10, 3.13]                 | 1.02 [-1.10, 3.14]                | 0.97 [-1.06, 3.00]     | -0.57 [-1.37, 0.23]                      |


### Table S6. Same inflation, different pain: S4 + BEA price growth 2021→22

| Proxy (expected sign)                               | Δ expense difficulty 21→22   | Δ "very difficult"   | Δ food insufficiency   | Price very stressful 2022   | Price very stressful 2023   |
|:----------------------------------------------------|:-----------------------------|:---------------------|:-----------------------|:----------------------------|:----------------------------|
| Composite weak-circulation index (+)                | 0.82 [-0.25, 1.90]           | 0.55 [-0.40, 1.49]   | 0.15 [-0.42, 0.71]     | 1.19 [-0.65, 3.02]          | 0.93 [-0.78, 2.63]          |
| Emp. share, firms <20, all industries (−)           | -0.49 [-1.47, 0.48]          | -0.25 [-1.24, 0.75]  | -0.04 [-0.85, 0.78]    | -0.59 [-1.97, 0.79]         | -0.72 [-1.92, 0.47]         |
| Emp. share, firms <500, all industries (−)          | -0.63 [-1.61, 0.35]          | -0.34 [-1.17, 0.50]  | -0.18 [-0.95, 0.59]    | -0.71 [-2.09, 0.67]         | -1.12* [-2.34, 0.10]        |
| Retail emp. share, firms <20 (−)                    | -0.90* [-1.92, 0.13]         | -0.63* [-1.39, 0.12] | -0.19 [-0.64, 0.25]    | -1.19 [-2.67, 0.30]         | -0.96 [-2.51, 0.60]         |
| Retail emp. share, firms <500 (−)                   | -0.77 [-1.98, 0.44]          | -0.50 [-1.31, 0.31]  | -0.28 [-0.87, 0.31]    | -0.96 [-2.44, 0.52]         | -0.84 [-2.26, 0.58]         |
| Nonemployers per 1,000 residents (−)                | -0.40 [-1.39, 0.60]          | -0.28 [-1.00, 0.44]  | -0.02 [-0.45, 0.41]    | -0.78 [-2.12, 0.56]         | -0.25 [-1.71, 1.22]         |
| General merchandise share of retail emp. (+)        | 1.32* [-0.19, 2.82]          | 0.82 [-0.16, 1.80]   | 0.30 [-0.45, 1.05]     | 1.84* [-0.22, 3.90]         | 1.80 [-0.48, 4.09]          |
| Warehouse club/supercenter share of retail emp. (+) | 0.72 [-0.97, 2.42]           | 0.36 [-0.89, 1.61]   | 0.02 [-0.87, 0.91]     | 1.06 [-1.13, 3.24]          | 1.00 [-1.02, 3.02]          |


### Table B. Across specifications: Δ expense difficulty

| Proxy                                               | S1                             | S2                            | S3                            | S4                            | S5                            | S6                             |
|:----------------------------------------------------|:-------------------------------|:------------------------------|:------------------------------|:------------------------------|:------------------------------|:-------------------------------|
| Composite weak-circulation index (+)                | 0.46 [-0.31, 1.22] (R²=0.03)   | 0.50 [-0.25, 1.26] (R²=0.03)  | 0.50 [-0.61, 1.61] (R²=0.50)  | 0.76 [-0.29, 1.81] (R²=0.60)  | 0.79 [-0.34, 1.92] (R²=0.61)  | 0.82 [-0.25, 1.90] (R²=0.60)   |
| Emp. share, firms <20, all industries (−)           | 0.35 [-0.66, 1.37] (R²=0.02)   | 0.36 [-0.75, 1.47] (R²=0.02)  | 0.13 [-0.70, 0.95] (R²=0.48)  | -0.43 [-1.45, 0.59] (R²=0.57) | -0.42 [-1.48, 0.64] (R²=0.57) | -0.49 [-1.47, 0.48] (R²=0.57)  |
| Emp. share, firms <500, all industries (−)          | 0.09 [-0.58, 0.76] (R²=0.00)   | 0.09 [-0.64, 0.81] (R²=0.00)  | -0.03 [-0.82, 0.76] (R²=0.48) | -0.58 [-1.56, 0.39] (R²=0.58) | -0.58 [-1.62, 0.46] (R²=0.58) | -0.63 [-1.61, 0.35] (R²=0.58)  |
| Retail emp. share, firms <20 (−)                    | -0.25 [-1.03, 0.54] (R²=0.01)  | -0.26 [-1.05, 0.54] (R²=0.01) | -0.42 [-1.44, 0.61] (R²=0.49) | -0.76 [-1.74, 0.23] (R²=0.61) | -0.77 [-1.85, 0.31] (R²=0.61) | -0.90* [-1.92, 0.13] (R²=0.62) |
| Retail emp. share, firms <500 (−)                   | 0.28 [-0.30, 0.86] (R²=0.01)   | 0.30 [-0.40, 1.00] (R²=0.01)  | -0.11 [-1.23, 1.00] (R²=0.48) | -0.65 [-1.83, 0.52] (R²=0.59) | -0.66 [-1.96, 0.65] (R²=0.59) | -0.77 [-1.98, 0.44] (R²=0.59)  |
| Nonemployers per 1,000 residents (−)                | -0.65* [-1.40, 0.11] (R²=0.06) | -0.65 [-1.42, 0.13] (R²=0.06) | -0.56 [-1.56, 0.44] (R²=0.50) | -0.39 [-1.38, 0.61] (R²=0.57) | -0.46 [-1.54, 0.63] (R²=0.58) | -0.40 [-1.39, 0.60] (R²=0.57)  |
| General merchandise share of retail emp. (+)        | 0.76 [-0.26, 1.79] (R²=0.08)   | 1.11* [-0.10, 2.32] (R²=0.12) | 0.87 [-0.57, 2.31] (R²=0.51)  | 1.32* [-0.05, 2.70] (R²=0.61) | 1.51** [0.06, 2.96] (R²=0.63) | 1.32* [-0.19, 2.82] (R²=0.61)  |
| Warehouse club/supercenter share of retail emp. (+) | 0.53 [-0.65, 1.72] (R²=0.04)   | 0.64 [-0.66, 1.93] (R²=0.05)  | 0.42 [-0.68, 1.52] (R²=0.49)  | 0.73 [-0.77, 2.22] (R²=0.58)  | 0.93 [-0.62, 2.47] (R²=0.59)  | 0.72 [-0.97, 2.42] (R²=0.58)   |


### Table B. Across specifications: Price increases very stressful, 2022

| Proxy                                               | S1                               | S2                            | S3                            | S4                             | S5                            | S6                            |
|:----------------------------------------------------|:---------------------------------|:------------------------------|:------------------------------|:-------------------------------|:------------------------------|:------------------------------|
| Composite weak-circulation index (+)                | 1.93*** [0.51, 3.34] (R²=0.13)   | 0.79* [-0.10, 1.67] (R²=0.64) | 0.82 [-0.95, 2.59] (R²=0.81)  | 1.17 [-0.41, 2.74] (R²=0.85)   | 1.17 [-0.47, 2.80] (R²=0.85)  | 1.19 [-0.65, 3.02] (R²=0.85)  |
| Emp. share, firms <20, all industries (−)           | -0.38 [-2.33, 1.57] (R²=0.00)    | 0.43 [-1.00, 1.86] (R²=0.63)  | 0.05 [-1.16, 1.25] (R²=0.80)  | -0.61 [-1.90, 0.68] (R²=0.83)  | -0.64 [-1.96, 0.68] (R²=0.83) | -0.59 [-1.97, 0.79] (R²=0.83) |
| Emp. share, firms <500, all industries (−)          | -1.36* [-2.79, 0.06] (R²=0.06)   | -0.14 [-0.93, 0.66] (R²=0.62) | -0.19 [-1.34, 0.96] (R²=0.80) | -0.72 [-2.00, 0.55] (R²=0.83)  | -0.75 [-2.08, 0.58] (R²=0.83) | -0.71 [-2.09, 0.67] (R²=0.83) |
| Retail emp. share, firms <20 (−)                    | -1.28* [-2.71, 0.14] (R²=0.06)   | -0.72 [-1.63, 0.19] (R²=0.64) | -0.80 [-2.14, 0.54] (R²=0.82) | -1.10* [-2.40, 0.20] (R²=0.85) | -1.10 [-2.53, 0.34] (R²=0.85) | -1.19 [-2.67, 0.30] (R²=0.85) |
| Retail emp. share, firms <500 (−)                   | -1.36** [-2.53, -0.19] (R²=0.06) | -0.07 [-0.84, 0.70] (R²=0.62) | -0.50 [-1.81, 0.80] (R²=0.81) | -0.92 [-2.33, 0.50] (R²=0.84)  | -0.92 [-2.57, 0.72] (R²=0.84) | -0.96 [-2.44, 0.52] (R²=0.84) |
| Nonemployers per 1,000 residents (−)                | -0.50 [-2.58, 1.57] (R²=0.01)    | -0.80 [-1.96, 0.37] (R²=0.64) | -0.82 [-2.15, 0.51] (R²=0.81) | -0.79 [-2.09, 0.50] (R²=0.83)  | -0.83 [-2.18, 0.52] (R²=0.84) | -0.78 [-2.12, 0.56] (R²=0.83) |
| General merchandise share of retail emp. (+)        | 3.34*** [1.97, 4.71] (R²=0.38)   | 1.42* [-0.25, 3.08] (R²=0.67) | 1.07 [-0.74, 2.88] (R²=0.81)  | 1.83* [-0.17, 3.82] (R²=0.85)  | 1.92* [-0.18, 4.02] (R²=0.85) | 1.84* [-0.22, 3.90] (R²=0.85) |
| Warehouse club/supercenter share of retail emp. (+) | 2.41** [0.50, 4.32] (R²=0.20)    | 0.92 [-0.67, 2.50] (R²=0.64)  | 0.51 [-0.91, 1.93] (R²=0.81)  | 1.02 [-1.10, 3.13] (R²=0.83)   | 1.10 [-1.18, 3.38] (R²=0.83)  | 1.06 [-1.13, 3.24] (R²=0.83)  |


### Table C. Robustness, Δ expense difficulty, spec S4

| Proxy                                               | All 51                   | Drop DC                  | Drop DC, AK, HI          | Pop-weighted WLS         | Drop Cook's D>4/N        | Winsorize proxy 5/95      |
|:----------------------------------------------------|:-------------------------|:-------------------------|:-------------------------|:-------------------------|:-------------------------|:--------------------------|
| Composite weak-circulation index (+)                | 0.76 [-0.29, 1.81] n=51  | 0.52 [-0.61, 1.64] n=50  | 0.61 [-0.74, 1.95] n=48  | 0.40 [-0.93, 1.74] n=51  | 0.48 [-0.26, 1.22] n=45  | 0.69 [-0.30, 1.68] n=51   |
| Emp. share, firms <20, all industries (−)           | -0.43 [-1.45, 0.59] n=51 | -0.35 [-1.38, 0.67] n=50 | -0.44 [-1.60, 0.73] n=48 | -0.20 [-1.72, 1.32] n=51 | -0.04 [-0.93, 0.85] n=46 | -0.69 [-1.75, 0.36] n=51  |
| Emp. share, firms <500, all industries (−)          | -0.58 [-1.56, 0.39] n=51 | -0.41 [-1.34, 0.52] n=50 | -0.50 [-1.46, 0.46] n=48 | -0.42 [-1.69, 0.86] n=51 | -0.38 [-1.38, 0.62] n=45 | -0.67 [-1.57, 0.23] n=51  |
| Retail emp. share, firms <20 (−)                    | -0.76 [-1.74, 0.23] n=51 | -0.56 [-1.66, 0.55] n=50 | -0.56 [-1.77, 0.64] n=48 | -0.36 [-1.43, 0.71] n=51 | -0.09 [-0.74, 0.56] n=47 | -0.80* [-1.70, 0.11] n=51 |
| Retail emp. share, firms <500 (−)                   | -0.65 [-1.83, 0.52] n=51 | -0.50 [-1.71, 0.72] n=50 | -0.51 [-1.74, 0.72] n=48 | -0.24 [-1.59, 1.10] n=51 | -0.04 [-0.86, 0.77] n=47 | -0.69 [-1.78, 0.39] n=51  |
| Nonemployers per 1,000 residents (−)                | -0.39 [-1.38, 0.61] n=51 | -0.14 [-1.07, 0.79] n=50 | -0.09 [-1.30, 1.12] n=48 | 0.12 [-1.06, 1.29] n=51  | -0.32 [-1.16, 0.53] n=44 | -0.36 [-1.25, 0.52] n=51  |
| General merchandise share of retail emp. (+)        | 1.32* [-0.05, 2.70] n=51 | 0.94 [-0.64, 2.51] n=50  | 1.20 [-0.69, 3.09] n=48  | 1.07 [-0.46, 2.61] n=51  | 0.99** [0.04, 1.94] n=45 | 0.90 [-0.60, 2.41] n=51   |
| Warehouse club/supercenter share of retail emp. (+) | 0.73 [-0.77, 2.22] n=51  | 0.44 [-1.01, 1.88] n=50  | 0.89 [-1.04, 2.82] n=48  | 0.62 [-1.21, 2.45] n=51  | 1.06** [0.07, 2.05] n=44 | 0.85 [-0.63, 2.34] n=51   |


### Table D. Multiple-testing check (spec S4)

| Outcome              | min raw p (proxy)      |   min Holm-adjusted p (8 proxies) | n proxies with hypothesized sign   |
|:---------------------|:-----------------------|----------------------------------:|:-----------------------------------|
| d_expdiff            | 0.060 (sh_gm_retail)   |                             0.478 | 8                                  |
| d_expvery            | 0.077 (sh_lt20_retail) |                             0.613 | 8                                  |
| d_foodins            | 0.349 (sh_gm_retail)   |                             1     | 7                                  |
| price_very_stress_22 | 0.072 (sh_gm_retail)   |                             0.58  | 8                                  |
| price_very_stress_23 | 0.046 (sh_lt500_all)   |                             0.371 | 8                                  |
| infl_irpd_21_23      | 0.010 (sh_lt20_all)    |                             0.076 | —                                  |


### Table P. Measured price growth (BEA IRPD 2021→22, per 1 log-pt) as predictor of hardship

| outcome              | spec        |   coef |    se |     p |    r2 |   N |
|:---------------------|:------------|-------:|------:|------:|------:|----:|
| d_expdiff            | bivariate   | -0.047 | 0.261 | 0.856 | 0.001 |  51 |
| d_expdiff            | S4 controls | -0.036 | 0.372 | 0.923 | 0.558 |  51 |
| d_foodins            | bivariate   | -0.096 | 0.104 | 0.36  | 0.019 |  51 |
| d_foodins            | S4 controls | -0.143 | 0.203 | 0.48  | 0.429 |  51 |
| price_very_stress_22 | bivariate   | -0.222 | 0.374 | 0.553 | 0.005 |  51 |
| price_very_stress_22 | S4 controls |  0.117 | 0.423 | 0.782 | 0.823 |  51 |


### Table COVID. Employment recovery (per 1 SD of proxy)

| Outcome                  | Proxy           | C1                   | C2                   | C3                   | C4                   |
|:-------------------------|:----------------|:---------------------|:---------------------|:---------------------|:---------------------|
| emp_rec_feb20_dec22      | sh_lt20_all     | 0.06 [-1.11, 1.23]   | 0.05 [-1.20, 1.31]   | -0.53 [-2.12, 1.05]  | -0.67 [-2.34, 1.01]  |
| emp_rec_feb20_dec22      | sh_lt500_all    | -0.62 [-1.90, 0.67]  | -0.63 [-1.94, 0.68]  | -0.60 [-2.00, 0.80]  | -0.82 [-2.26, 0.61]  |
| emp_rec_feb20_dec22      | nonemp_per1k    | 0.38 [-0.50, 1.26]   | 0.37 [-0.53, 1.28]   | 0.32 [-0.64, 1.28]   | 0.29 [-0.63, 1.20]   |
| emp_rec_feb20_dec22      | weak_circ_index | 0.27 [-0.73, 1.26]   | 0.28 [-0.75, 1.31]   | -0.04 [-1.35, 1.26]  | 0.07 [-1.16, 1.30]   |
| emp_rec_feb20_dec21      | sh_lt20_all     | 0.18 [-0.86, 1.21]   | 0.19 [-0.91, 1.30]   | -0.27 [-1.79, 1.24]  | -0.41 [-2.00, 1.19]  |
| emp_rec_feb20_dec21      | sh_lt500_all    | -0.33 [-1.47, 0.80]  | -0.32 [-1.51, 0.88]  | -0.32 [-1.66, 1.02]  | -0.54 [-1.91, 0.83]  |
| emp_rec_feb20_dec21      | nonemp_per1k    | 0.18 [-0.48, 0.83]   | 0.23 [-0.42, 0.87]   | 0.32 [-0.57, 1.21]   | 0.29 [-0.55, 1.12]   |
| emp_rec_feb20_dec21      | weak_circ_index | 0.17 [-0.74, 1.07]   | 0.15 [-0.80, 1.10]   | -0.20 [-1.45, 1.04]  | -0.09 [-1.24, 1.07]  |
| emp_share_regained_dec21 | sh_lt20_all     | 1.66 [-7.10, 10.42]  | 1.73 [-7.31, 10.77]  | -3.74 [-15.67, 8.19] | -4.09 [-16.50, 8.32] |
| emp_share_regained_dec21 | sh_lt500_all    | -2.34 [-10.85, 6.18] | -2.28 [-10.93, 6.37] | -3.89 [-13.91, 6.12] | -4.53 [-14.89, 5.83] |
| emp_share_regained_dec21 | nonemp_per1k    | 2.24 [-1.75, 6.24]   | 2.47 [-1.41, 6.35]   | 1.78 [-4.48, 8.04]   | 1.70 [-4.65, 8.05]   |
| emp_share_regained_dec21 | weak_circ_index | 0.33 [-5.76, 6.41]   | 0.25 [-5.91, 6.42]   | -0.09 [-8.19, 8.01]  | 0.18 [-8.00, 8.37]   |


Plain-language reading:

1. In the preferred model, a state one SD weaker on the composite circulation index saw its expense-hardship rise about 0.8 pp larger (95% CI −0.3 to +1.8). For comparison, the average rise was 12.5 pp. The estimate is in the hypothesized direction but statistically indistinguishable from zero.
2. The general-merchandise share of retail is the most consistent proxy, at about +1.3 pp per SD (p = 0.06) for expense hardship and +1.8 pp per SD (p = 0.07) for "very stressful" price increases. It loses significance when DC is dropped or the regression is population-weighted, and gains it (p = 0.04) when high-influence states are dropped. It is also the proxy most entangled with low income and poverty.
3. Food insufficiency shows no relationship with any proxy.
4. Adding measured price growth (S6) changes no proxy coefficient by more than about 0.25 pp. Measured price growth itself has no predictive power (Table P). Places did not "feel" inflation in proportion to their measured price growth, and local circulation explains at most a small, imprecisely estimated share of the difference.

### Panel and event-study check

A state × week panel (HPS weeks 34–63, 1,530 observations) with state and week fixed effects and SEs clustered by state estimates the index × post-June-2022 interaction at +0.37 pp per SD (SE 0.28, p = 0.18). For the firms <20 share the estimate is +0.23 (wrong sign, p = 0.56), and for general-merchandise share it is +0.57 (p = 0.16). Week-by-week coefficients relative to the Jul–Oct 2021 baseline (Figure 6) are close to zero through spring 2022. They are positive but imprecise from June 2022 onward, with the largest value in the first peak week (+1.2 pp, CI −0.1 to +2.5). This pattern is in the hypothesized direction but not statistically distinguishable from zero.

![Event study](figures/fig6_event_study.png)

## 6. COVID employment-recovery claim

The preliminary draft suggested that places with more local or small-business activity recovered faster after COVID. Using BLS payroll employment, there is no evidence of this at the state level. The bivariate slope of the Feb 2020 → Dec 2022 recovery on the firms <20 share is 0.02 log points per pp of share (R² = 0.00). Adding industry exposure (accommodation & food share), income, poverty, urbanization, region fixed effects, and trough depth does not produce a significant or sign-stable coefficient (Table COVID). Recovery was dominated by the Sun Belt and Mountain West (ID, UT, TX, FL). CT (−1.2) and MA (−1.5) were still below their Feb 2020 payroll levels in Dec 2022.

![COVID recovery](figures/fig7_covid_recovery.png)

## 7. Illustrative leakage multiplier (not estimated)

The multiplier is k = 1/(1 − r), where r is an assumed share of each dollar re-spent locally in every round. This is a textbook geometric series for illustration only. The retention rates are assumptions, not estimates. The simple form ignores taxes, savings timing, supply constraints, and the fact that r differs across rounds and sectors. Published local-multiplier figures (for example the 1.3–1.7 vs ~1.1 range mentioned in the preliminary text) come from specific studies with their own methods and must be cited directly. They are not implied by this table.

![Multiplier](figures/fig4_illustrative_multiplier.png)

### Table M1. Illustrative multiplier under assumed retention rates

|   retention_share_r |   multiplier_k |   local_activity_per_$100_initial |   after_3_rounds_$ |   rounds_until_re-spend_<=$1 |
|--------------------:|---------------:|----------------------------------:|-------------------:|-----------------------------:|
|                0.1  |          1.111 |                           111.111 |             111    |                            2 |
|                0.15 |          1.176 |                           117.647 |             117.25 |                            3 |
|                0.2  |          1.25  |                           125     |             124    |                            3 |
|                0.25 |          1.333 |                           133.333 |             131.25 |                            4 |
|                0.3  |          1.429 |                           142.857 |             139    |                            4 |
|                0.35 |          1.538 |                           153.846 |             147.25 |                            5 |
|                0.4  |          1.667 |                           166.667 |             156    |                            6 |
|                0.45 |          1.818 |                           181.818 |             165.25 |                            6 |
|                0.5  |          2     |                           200     |             175    |                            7 |
|                0.6  |          2.5   |                           250     |             196    |                           10 |
|                0.7  |          3.333 |                           333.333 |             219    |                           13 |


### Table M2. Illustrative change in k when retention falls 10 pp

|   r_from |   r_to |   k_from |   k_to |   pct_change_k |
|---------:|-------:|---------:|-------:|---------------:|
|      0.5 |    0.4 |    2     |  1.667 |        -16.667 |
|      0.4 |    0.3 |    1.667 |  1.429 |        -14.286 |
|      0.3 |    0.2 |    1.429 |  1.25  |        -12.5   |
|      0.2 |    0.1 |    1.25  |  1.111 |        -11.111 |


Under these assumptions, a 10-point drop in local retention (for example from 40% to 30%) lowers the implied multiplier by about 12–17%. The empirical sections above do not measure r for any place, so they cannot validate any particular value of k.

## 8. Limitations and threats to validity

- Correlational and ecological. State aggregates cannot show that households who shop at independent businesses fare better (ecological fallacy). States differ in many unmeasured ways, including policy responses, energy mix, rent dynamics, and the expiry of pandemic aid such as the monthly Child Tax Credit after Dec 2021, which hit states differently.
- Confounding. The big-box proxy is strongly correlated with low income and high poverty. The controls are coarse, so residual confounding is likely. Firm-size proxies change sign once region fixed effects are added, which shows sensitivity to model choice.
- Reverse causality and selection. Retail structure in 2019 predates the outcome, which helps. But chains locate where land is cheap and incomes are lower, so the proxy partly measures what kind of place a state is.
- Measurement. HPS has low response rates (single digits in 2022–23) and nonresponse bias is possible. State-week cells are sometimes small (minimum 342, median about 1,030 respondents per state-week), and I did not use replicate weights to propagate survey sampling error, which further understates uncertainty. The CBP and SUSB employment data are noise-infused. SUSB firm size is national enterprise size, not local ownership, so none of these is a direct measure of local re-spending.
- Timing. The baseline (Jul–Oct 2021) is already inside the inflation surge, and expense difficulty had no pre-inflation measurement.
- Power. With N = 51 and SEs of about 0.5 pp per SD, the minimum detectable effect is about 1.5 pp per SD. Many tests were run, and the one nominally significant hardship result (price stress 2023 vs firms <500 share, p = 0.046) is the kind expected by chance.
- Measured inflation outcome. The BEA deflator combines national PCE inflation with state RPP changes, which are dominated by housing. The small-firm/lower-inflation association should be treated as exploratory.

## 9. Suggested next steps for a stronger test

1. County-level panel: CBP/SUSB county proxies (or Data Axle/Infogroup establishment ownership data, if licensable) against county-level hardship from SNAP caseloads, eviction filings, or credit delinquency (e.g., NY Fed/Urban Institute debt-in-America county data).
2. Individual-level HPS model: person-level EXPNS_DIF with individual income and household controls, plus state circulation proxies with clustered SEs. This removes much of the ecological confound, but the treatment remains state-level.
3. A direct measure of local ownership or re-spending, such as an ownership-based independent-business share or local-procurement surveys, instead of firm size.
4. Pre-register the primary proxy and outcome before running the county analysis.

## Files

- `scripts/01_download_pulse.py`, `01b_download_pulse_price.py`: HPS microdata → state-week shares
- `scripts/02_build_dataset.py`: builds `clean/state_analysis_dataset.csv` (51 × 59) and `clean/state_week_panel.csv`
- `scripts/03_analysis.py`: all regressions → `output/all_estimates.csv`, `regression_tables.md`, `panel_did.csv`, `event_study_wci.csv`, `price_growth_vs_hardship.csv`, `covid_recovery_estimates.csv`
- `scripts/04_figures_multiplier.py`: figures 1–7 (300 dpi) and the multiplier tables
- `scripts/05_tables.py`: `output/summary_tables.md`
- Run order: 01 → 01b → 02 → 03 → 04 → 05 (Python 3, pandas, statsmodels, matplotlib, tabulate)

---

## Appendix A. Supporting tables

### Table X1. Descriptive statistics (N = 51)

|                      |   count |   mean |   std |   min |   50% |    max |
|:---------------------|--------:|-------:|------:|------:|------:|-------:|
| d_expdiff            |      51 |  12.46 |  2.66 |  2.24 | 12.51 |  16.86 |
| d_expvery            |      51 |   6.43 |  1.69 |  1.48 |  6.46 |   9.56 |
| d_foodins            |      51 |   2.74 |  1.23 | -0.13 |  2.53 |   5.56 |
| price_very_stress_22 |      51 |  42.63 |  5.43 | 24.74 | 42.2  |  52.89 |
| infl_irpd_21_22      |      51 |   6.39 |  1.76 |  3.62 |  6.22 |  11.36 |
| infl_irpd_21_23      |      51 |   9.91 |  1.57 |  6.95 |  9.92 |  14.26 |
| emp_rec_feb20_dec22  |      51 |   0.92 |  2.98 | -5.51 |  0.51 |   7.82 |
| expdiff_base         |      51 |  26.49 |  4.17 | 18.05 | 26.31 |  36.82 |
| expdiff_peak         |      51 |  38.95 |  4.93 | 25.75 | 38.8  |  51.44 |
| foodins_base         |      51 |   8.31 |  1.88 |  4.42 |  8.14 |  13.84 |
| weak_circ_index      |      51 |   0    |  0.71 | -2.26 |  0.21 |   1.13 |
| sh_lt20_all          |      51 |  17.13 |  3.38 | 11.25 | 16.24 |  28.7  |
| sh_lt500_all         |      51 |  48.85 |  5.47 | 40.52 | 47.94 |  66.82 |
| sh_lt20_retail       |      51 |  16.61 |  2.88 | 10.77 | 15.83 |  24.31 |
| sh_lt500_retail      |      51 |  36.94 |  6.03 | 25.31 | 36.53 |  54.85 |
| nonemp_per1k         |      51 |  78.72 | 11.39 | 48.49 | 77.81 | 116.8  |
| sh_gm_retail         |      51 |  17.7  |  3.54 |  8.11 | 18.1  |  25.39 |
| sh_wcs_retail        |      51 |  11.84 |  3.02 |  4.21 | 11.8  |  19.92 |
| med_hh_inc           |      51 |  65.51 | 11.17 | 45.79 | 63.23 |  92.27 |
| poverty              |      51 |  12.17 |  2.68 |  7.27 | 11.75 |  19.6  |
| urban                |      51 |  74.1  | 14.89 | 38.66 | 74.2  | 100    |
| unemp2019            |      51 |   3.57 |  0.83 |  2.1  |  3.49 |   5.6  |
| cost_burden          |      51 |  27.85 |  4.46 | 19.63 | 26.84 |  39.29 |
| d_unemp              |      51 |  -1.45 |  0.7  | -3.07 | -1.27 |  -0.37 |
| rpp2019              |      51 |  97.44 |  6.77 | 86.53 | 95.61 | 111.77 |
| sh_accomfood         |      51 |  11.49 |  2.83 |  8.85 | 10.85 |  25.93 |


### Table X2. Correlation matrix

|                 |   d_expdiff |   d_foodins |   infl_irpd_21_23 |   weak_circ_index |   sh_lt20_all |   sh_lt20_retail |   nonemp_per1k |   sh_gm_retail |   med_hh_inc |   poverty |   urban |   cost_burden |
|:----------------|------------:|------------:|------------------:|------------------:|--------------:|-----------------:|---------------:|---------------:|-------------:|----------:|--------:|--------------:|
| d_expdiff       |        1    |        0.57 |              0.13 |              0.17 |          0.13 |            -0.09 |          -0.24 |           0.29 |        -0.54 |      0.19 |   -0.35 |         -0.36 |
| d_foodins       |        0.57 |        1    |              0.07 |              0.21 |          0.06 |            -0.05 |          -0.28 |           0.32 |        -0.4  |      0.34 |   -0.14 |         -0.24 |
| infl_irpd_21_23 |        0.13 |        0.07 |              1    |              0.09 |         -0.14 |            -0.32 |           0.07 |          -0.12 |        -0.02 |     -0.01 |    0.18 |          0.2  |
| weak_circ_index |        0.17 |        0.21 |              0.09 |              1    |         -0.74 |            -0.77 |          -0.72 |           0.62 |        -0.28 |      0.35 |    0.11 |         -0.37 |
| sh_lt20_all     |        0.13 |        0.06 |             -0.14 |             -0.74 |          1    |             0.75 |           0.25 |          -0.11 |        -0.09 |     -0.17 |   -0.43 |         -0.05 |
| sh_lt20_retail  |       -0.09 |       -0.05 |             -0.32 |             -0.77 |          0.75 |             1    |           0.3  |          -0.16 |        -0.07 |      0.01 |   -0.43 |         -0.04 |
| nonemp_per1k    |       -0.24 |       -0.28 |              0.07 |             -0.72 |          0.25 |             0.3  |           1    |          -0.51 |         0.32 |     -0.23 |    0.24 |          0.57 |
| sh_gm_retail    |        0.29 |        0.32 |             -0.12 |              0.62 |         -0.11 |            -0.16 |          -0.51 |           1    |        -0.63 |      0.61 |   -0.31 |         -0.58 |
| med_hh_inc      |       -0.54 |       -0.4  |             -0.02 |             -0.28 |         -0.09 |            -0.07 |           0.32 |          -0.63 |         1    |     -0.74 |    0.65 |          0.68 |
| poverty         |        0.19 |        0.34 |             -0.01 |              0.35 |         -0.17 |             0.01 |          -0.23 |           0.61 |        -0.74 |      1    |   -0.28 |         -0.33 |
| urban           |       -0.35 |       -0.14 |              0.18 |              0.11 |         -0.43 |            -0.43 |           0.24 |          -0.31 |         0.65 |     -0.28 |    1    |          0.66 |
| cost_burden     |       -0.36 |       -0.24 |              0.2  |             -0.37 |         -0.05 |            -0.04 |           0.57 |          -0.58 |         0.68 |     -0.33 |    0.66 |          1    |


### Table X3. State-week panel: proxy (z) × post-June-2022, state & week FE, clustered SEs

| Proxy           |   coef |    se |     p |    N |
|:----------------|-------:|------:|------:|-----:|
| weak_circ_index |  0.369 | 0.276 | 0.18  | 1530 |
| sh_lt20_all     |  0.229 | 0.394 | 0.561 | 1530 |
| sh_gm_retail    |  0.568 | 0.403 | 0.158 | 1530 |


## Appendix B. Full regression tables (all coefficients)


#### Outcome: Δ % adults: somewhat/very difficult to pay usual expenses, 2021 Q3 → 2022 H2 — key regressor: Composite weak-circulation index (higher = weaker) (standardized, per 1 SD)

|                        | S1                | S2                | S3                | S4                | S5               | S6                |
|:-----------------------|:------------------|:------------------|:------------------|:------------------|:-----------------|:------------------|
| weak_circ_index_z      | 0.455 (0.389)     | 0.502 (0.386)     | 0.502 (0.565)     | 0.757 (0.535)     | 0.792 (0.576)    | 0.824 (0.548)     |
| expdiff_base           |                   | -0.040 (0.077)    | -0.209 (0.164)    | -0.073 (0.178)    | -0.084 (0.184)   | -0.110 (0.189)    |
| med_hh_inc             |                   |                   | -0.258** (0.130)  | -0.178* (0.100)   | -0.128 (0.167)   | -0.193* (0.109)   |
| poverty                |                   |                   | -0.170 (0.582)    | 0.127 (0.389)     | 0.108 (0.484)    | 0.109 (0.423)     |
| urban                  |                   |                   | 0.019 (0.049)     | 0.019 (0.049)     | 0.014 (0.054)    | 0.020 (0.058)     |
| unemp2019              |                   |                   | -0.731 (0.470)    | -1.276** (0.587)  | -1.147* (0.676)  | -1.227* (0.713)   |
| cost_burden            |                   |                   | 0.193 (0.188)     | -0.003 (0.161)    | 0.131 (0.301)    | 0.026 (0.162)     |
| C(region)[T.Northeast] |                   |                   |                   | 2.302* (1.266)    | 2.296* (1.347)   | 2.812* (1.586)    |
| C(region)[T.South]     |                   |                   |                   | -1.111 (1.293)    | -1.291 (1.536)   | -0.761 (1.462)    |
| C(region)[T.West]      |                   |                   |                   | 1.557* (0.925)    | 1.517 (0.967)    | 1.866 (1.155)     |
| d_unemp                |                   |                   |                   |                   | -0.041 (0.863)   |                   |
| rpp2019                |                   |                   |                   |                   | -0.161 (0.289)   |                   |
| infl_irpd_21_22        |                   |                   |                   |                   |                  | -0.150 (0.346)    |
| Intercept              | 12.462*** (0.378) | 13.514*** (2.179) | 32.745*** (9.794) | 27.292*** (7.796) | 36.474* (18.765) | 29.109*** (9.090) |
| N                      | 51                | 51                | 51                | 51                | 51               | 51                |
| R²                     | 0.029             | 0.033             | 0.496             | 0.600             | 0.606            | 0.605             |
| Adj. R²                | 0.010             | -0.007            | 0.413             | 0.500             | 0.481            | 0.494             |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: Δ % adults: somewhat/very difficult to pay usual expenses, 2021 Q3 → 2022 H2 — key regressor: Emp. share, firms <20 employees (all industries) (standardized, per 1 SD)

|                        | S1                | S2                | S3                 | S4                | S5               | S6                |
|:-----------------------|:------------------|:------------------|:-------------------|:------------------|:-----------------|:------------------|
| sh_lt20_all_z          | 0.354 (0.520)     | 0.361 (0.567)     | 0.125 (0.420)      | -0.430 (0.518)    | -0.419 (0.541)   | -0.494 (0.499)    |
| expdiff_base           |                   | 0.010 (0.089)     | -0.192 (0.176)     | -0.029 (0.216)    | -0.041 (0.220)   | -0.051 (0.224)    |
| med_hh_inc             |                   |                   | -0.253* (0.134)    | -0.182* (0.102)   | -0.159 (0.172)   | -0.193* (0.110)   |
| poverty                |                   |                   | -0.107 (0.595)     | 0.095 (0.454)     | 0.070 (0.545)    | 0.077 (0.495)     |
| urban                  |                   |                   | 0.046 (0.056)      | 0.026 (0.055)     | 0.025 (0.058)    | 0.025 (0.062)     |
| unemp2019              |                   |                   | -0.757 (0.510)     | -1.184** (0.601)  | -1.115 (0.698)   | -1.145 (0.743)    |
| cost_burden            |                   |                   | 0.098 (0.149)      | -0.084 (0.146)    | -0.017 (0.306)   | -0.069 (0.138)    |
| C(region)[T.Northeast] |                   |                   |                    | 2.083* (1.254)    | 2.051 (1.328)    | 2.444 (1.606)     |
| C(region)[T.South]     |                   |                   |                    | -1.308 (1.315)    | -1.341 (1.513)   | -1.085 (1.480)    |
| C(region)[T.West]      |                   |                   |                    | 1.647 (1.002)     | 1.618 (1.130)    | 1.917 (1.259)     |
| d_unemp                |                   |                   |                    |                   | -0.123 (0.900)   |                   |
| rpp2019                |                   |                   |                    |                   | -0.092 (0.289)   |                   |
| infl_irpd_21_22        |                   |                   |                    |                   |                  | -0.105 (0.376)    |
| Intercept              | 12.462*** (0.386) | 12.193*** (2.507) | 31.970*** (10.155) | 28.323*** (8.471) | 34.134* (17.582) | 29.747*** (9.718) |
| N                      | 51                | 51                | 51                 | 51                | 51               | 51                |
| R²                     | 0.018             | 0.018             | 0.477              | 0.568             | 0.570            | 0.570             |
| Adj. R²                | -0.002            | -0.023            | 0.392              | 0.460             | 0.434            | 0.449             |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: Δ % adults: somewhat/very difficult to pay usual expenses, 2021 Q3 → 2022 H2 — key regressor: General merchandise (NAICS 452) share of retail emp. (standardized, per 1 SD)

|                        | S1                | S2                | S3                | S4                | S5                | S6                |
|:-----------------------|:------------------|:------------------|:------------------|:------------------|:------------------|:------------------|
| sh_gm_retail_z         | 0.761 (0.523)     | 1.111* (0.617)    | 0.871 (0.735)     | 1.321* (0.701)    | 1.510** (0.740)   | 1.319* (0.768)    |
| expdiff_base           |                   | -0.153* (0.092)   | -0.305** (0.138)  | -0.255 (0.171)    | -0.293* (0.163)   | -0.259* (0.155)   |
| med_hh_inc             |                   |                   | -0.244** (0.118)  | -0.192** (0.085)  | -0.111 (0.139)    | -0.194** (0.090)  |
| poverty                |                   |                   | -0.067 (0.514)    | 0.162 (0.353)     | 0.156 (0.421)     | 0.160 (0.382)     |
| urban                  |                   |                   | 0.035 (0.040)     | 0.059 (0.040)     | 0.055 (0.039)     | 0.060 (0.045)     |
| unemp2019              |                   |                   | -0.942 (0.600)    | -1.368** (0.629)  | -1.176* (0.689)   | -1.361* (0.736)   |
| cost_burden            |                   |                   | 0.229 (0.193)     | 0.046 (0.161)     | 0.277 (0.323)     | 0.048 (0.149)     |
| C(region)[T.Northeast] |                   |                   |                   | 3.122** (1.389)   | 3.274** (1.469)   | 3.173** (1.486)   |
| C(region)[T.South]     |                   |                   |                   | -0.484 (1.244)    | -0.761 (1.423)    | -0.446 (1.306)    |
| C(region)[T.West]      |                   |                   |                   | 1.054 (0.775)     | 0.925 (0.792)     | 1.084 (1.058)     |
| d_unemp                |                   |                   |                   |                   | 0.069 (0.829)     |                   |
| rpp2019                |                   |                   |                   |                   | -0.252 (0.293)    |                   |
| infl_irpd_21_22        |                   |                   |                   |                   |                   | -0.017 (0.369)    |
| Intercept              | 12.462*** (0.374) | 16.503*** (2.534) | 31.738*** (8.752) | 28.391*** (7.116) | 42.088** (18.694) | 28.594*** (7.931) |
| N                      | 51                | 51                | 51                | 51                | 51                | 51                |
| R²                     | 0.082             | 0.122             | 0.511             | 0.615             | 0.629             | 0.615             |
| Adj. R²                | 0.063             | 0.085             | 0.431             | 0.519             | 0.512             | 0.506             |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: Δ % adults in food-insufficient households, 2021 Q3 → 2022 H2 — key regressor: Composite weak-circulation index (higher = weaker) (standardized, per 1 SD)

|                        | S1               | S2               | S3                | S4             | S5             | S6             |
|:-----------------------|:-----------------|:-----------------|:------------------|:---------------|:---------------|:---------------|
| weak_circ_index_z      | 0.252 (0.223)    | 0.280 (0.228)    | 0.017 (0.281)     | 0.097 (0.265)  | 0.111 (0.278)  | 0.147 (0.288)  |
| foodins_base           |                  | -0.056 (0.112)   | -0.473*** (0.169) | -0.379 (0.238) | -0.403 (0.248) | -0.420 (0.296) |
| med_hh_inc             |                  |                  | -0.049 (0.043)    | -0.029 (0.037) | 0.003 (0.077)  | -0.039 (0.035) |
| poverty                |                  |                  | 0.303 (0.228)     | 0.361 (0.265)  | 0.343 (0.297)  | 0.342 (0.365)  |
| urban                  |                  |                  | 0.027 (0.025)     | 0.019 (0.031)  | 0.016 (0.034)  | 0.019 (0.040)  |
| unemp2019              |                  |                  | -0.058 (0.412)    | -0.187 (0.485) | -0.110 (0.523) | -0.153 (0.730) |
| cost_burden            |                  |                  | -0.008 (0.075)    | -0.022 (0.074) | 0.062 (0.188)  | -0.002 (0.079) |
| C(region)[T.Northeast] |                  |                  |                   | 0.096 (0.618)  | 0.064 (0.634)  | 0.577 (1.018)  |
| C(region)[T.South]     |                  |                  |                   | -0.399 (0.563) | -0.496 (0.787) | -0.149 (0.661) |
| C(region)[T.West]      |                  |                  |                   | 0.413 (0.490)  | 0.372 (0.568)  | 0.663 (0.760)  |
| d_unemp                |                  |                  |                   |                | -0.092 (0.486) |                |
| rpp2019                |                  |                  |                   |                | -0.110 (0.165) |                |
| infl_irpd_21_22        |                  |                  |                   |                |                | -0.157 (0.216) |
| Intercept              | 2.738*** (0.175) | 3.199*** (0.894) | 4.657 (3.600)     | 3.310 (3.633)  | 9.805 (8.733)  | 4.611 (4.375)  |
| N                      | 51               | 51               | 51                | 51             | 51             | 51             |
| R²                     | 0.042            | 0.049            | 0.377             | 0.407          | 0.420          | 0.436          |
| Adj. R²                | 0.022            | 0.009            | 0.276             | 0.259          | 0.237          | 0.277          |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: Δ % adults in food-insufficient households, 2021 Q3 → 2022 H2 — key regressor: Emp. share, firms <20 employees (all industries) (standardized, per 1 SD)

|                        | S1               | S2               | S3                | S4             | S5              | S6             |
|:-----------------------|:-----------------|:-----------------|:------------------|:---------------|:----------------|:---------------|
| sh_lt20_all_z          | 0.072 (0.222)    | 0.069 (0.233)    | 0.185 (0.223)     | 0.059 (0.337)  | 0.080 (0.337)   | -0.035 (0.415) |
| foodins_base           |                  | -0.006 (0.118)   | -0.474*** (0.172) | -0.400 (0.247) | -0.429* (0.259) | -0.430 (0.319) |
| med_hh_inc             |                  |                  | -0.043 (0.039)    | -0.031 (0.039) | 0.001 (0.079)   | -0.041 (0.039) |
| poverty                |                  |                  | 0.350 (0.219)     | 0.377 (0.267)  | 0.362 (0.303)   | 0.349 (0.396)  |
| urban                  |                  |                  | 0.036 (0.026)     | 0.026 (0.038)  | 0.025 (0.039)   | 0.023 (0.049)  |
| unemp2019              |                  |                  | -0.114 (0.419)    | -0.176 (0.482) | -0.099 (0.523)  | -0.136 (0.771) |
| cost_burden            |                  |                  | -0.029 (0.059)    | -0.033 (0.065) | 0.048 (0.180)   | -0.017 (0.069) |
| C(region)[T.Northeast] |                  |                  |                   | 0.001 (0.561)  | -0.053 (0.601)  | 0.483 (1.040)  |
| C(region)[T.South]     |                  |                  |                   | -0.375 (0.601) | -0.459 (0.800)  | -0.151 (0.678) |
| C(region)[T.West]      |                  |                  |                   | 0.266 (0.572)  | 0.188 (0.660)   | 0.607 (1.014)  |
| d_unemp                |                  |                  |                   |                | -0.100 (0.494)  |                |
| rpp2019                |                  |                  |                   |                | -0.109 (0.166)  |                |
| infl_irpd_21_22        |                  |                  |                   |                |                 | -0.148 (0.234) |
| Intercept              | 2.738*** (0.179) | 2.788*** (0.933) | 3.758 (3.326)     | 3.175 (3.791)  | 9.586 (8.853)   | 4.730 (5.098)  |
| N                      | 51               | 51               | 51                | 51             | 51              | 51             |
| R²                     | 0.003            | 0.004            | 0.391             | 0.405          | 0.418           | 0.429          |
| Adj. R²                | -0.017           | -0.038           | 0.292             | 0.256          | 0.234           | 0.268          |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: Δ % adults in food-insufficient households, 2021 Q3 → 2022 H2 — key regressor: General merchandise (NAICS 452) share of retail emp. (standardized, per 1 SD)

|                        | S1               | S2               | S3                | S4              | S5               | S6              |
|:-----------------------|:-----------------|:-----------------|:------------------|:----------------|:-----------------|:----------------|
| sh_gm_retail_z         | 0.391** (0.195)  | 0.565*** (0.210) | 0.348 (0.275)     | 0.354 (0.378)   | 0.436 (0.404)    | 0.303 (0.382)   |
| foodins_base           |                  | -0.174* (0.100)  | -0.535*** (0.174) | -0.457* (0.239) | -0.499** (0.252) | -0.485* (0.271) |
| med_hh_inc             |                  |                  | -0.039 (0.031)    | -0.024 (0.033)  | 0.023 (0.074)    | -0.034 (0.036)  |
| poverty                |                  |                  | 0.323 (0.246)     | 0.379 (0.274)   | 0.379 (0.293)    | 0.365 (0.353)   |
| urban                  |                  |                  | 0.024 (0.024)     | 0.024 (0.029)   | 0.021 (0.030)    | 0.026 (0.035)   |
| unemp2019              |                  |                  | -0.164 (0.477)    | -0.256 (0.515)  | -0.158 (0.537)   | -0.212 (0.708)  |
| cost_burden            |                  |                  | 0.025 (0.062)     | -0.007 (0.065)  | 0.117 (0.194)    | 0.002 (0.069)   |
| C(region)[T.Northeast] |                  |                  |                   | 0.316 (0.715)   | 0.346 (0.717)    | 0.627 (1.006)   |
| C(region)[T.South]     |                  |                  |                   | -0.341 (0.542)  | -0.524 (0.762)   | -0.147 (0.661)  |
| C(region)[T.West]      |                  |                  |                   | 0.255 (0.531)   | 0.150 (0.619)    | 0.439 (0.735)   |
| d_unemp                |                  |                  |                   |                 | 0.008 (0.464)    |                 |
| rpp2019                |                  |                  |                   |                 | -0.143 (0.168)   |                 |
| infl_irpd_21_22        |                  |                  |                   |                 |                  | -0.123 (0.207)  |
| Intercept              | 2.738*** (0.169) | 4.188*** (0.853) | 3.904 (2.880)     | 2.846 (3.311)   | 10.543 (8.490)   | 3.960 (4.391)   |
| N                      | 51               | 51               | 51                | 51              | 51               | 51              |
| R²                     | 0.101            | 0.152            | 0.409             | 0.429           | 0.450            | 0.446           |
| Adj. R²                | 0.083            | 0.117            | 0.312             | 0.286           | 0.276            | 0.290           |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: % adults: recent price increases "very stressful", Sep–Dec 2022 (level) — key regressor: Composite weak-circulation index (higher = weaker) (standardized, per 1 SD)

|                        | S1                | S2                | S3                 | S4                 | S5                 | S6                 |
|:-----------------------|:------------------|:------------------|:-------------------|:-------------------|:-------------------|:-------------------|
| weak_circ_index_z      | 1.927*** (0.721)  | 0.788* (0.452)    | 0.824 (0.903)      | 1.166 (0.804)      | 1.168 (0.834)      | 1.187 (0.935)      |
| expdiff_base           |                   | 0.971*** (0.094)  | 0.957*** (0.253)   | 0.971*** (0.285)   | 0.951*** (0.276)   | 0.959*** (0.309)   |
| med_hh_inc             |                   |                   | -0.397** (0.156)   | -0.361*** (0.128)  | -0.360* (0.189)    | -0.365** (0.144)   |
| poverty                |                   |                   | -0.929 (0.794)     | -0.737 (0.585)     | -0.787 (0.680)     | -0.743 (0.634)     |
| urban                  |                   |                   | 0.037 (0.061)      | 0.057 (0.060)      | 0.058 (0.066)      | 0.058 (0.066)      |
| unemp2019              |                   |                   | -0.295 (0.824)     | -0.774 (0.854)     | -0.759 (0.912)     | -0.758 (0.977)     |
| cost_burden            |                   |                   | 0.227 (0.275)      | -0.004 (0.252)     | 0.010 (0.377)      | 0.005 (0.293)      |
| C(region)[T.Northeast] |                   |                   |                    | 3.640** (1.838)    | 3.603* (1.938)     | 3.802 (2.355)      |
| C(region)[T.South]     |                   |                   |                    | 0.959 (1.641)      | 1.121 (1.710)      | 1.070 (1.802)      |
| C(region)[T.West]      |                   |                   |                    | 3.057** (1.252)    | 3.105** (1.307)    | 3.155** (1.442)    |
| d_unemp                |                   |                   |                    |                    | -0.310 (1.055)     |                    |
| rpp2019                |                   |                   |                    |                    | -0.043 (0.275)     |                    |
| infl_irpd_21_22        |                   |                   |                    |                    |                    | -0.048 (0.430)     |
| Intercept              | 42.626*** (0.731) | 16.902*** (2.703) | 46.552*** (12.008) | 46.402*** (10.052) | 50.682*** (18.420) | 46.977*** (11.763) |
| N                      | 51                | 51                | 51                 | 51                 | 51                 | 51                 |
| R²                     | 0.126             | 0.640             | 0.815              | 0.846              | 0.847              | 0.847              |
| Adj. R²                | 0.108             | 0.625             | 0.784              | 0.808              | 0.799              | 0.803              |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: % adults: recent price increases "very stressful", Sep–Dec 2022 (level) — key regressor: Emp. share, firms <20 employees (all industries) (standardized, per 1 SD)

|                        | S1                | S2                | S3                 | S4                 | S5                 | S6                 |
|:-----------------------|:------------------|:------------------|:-------------------|:-------------------|:-------------------|:-------------------|
| sh_lt20_all_z          | -0.376 (0.995)    | 0.430 (0.728)     | 0.048 (0.615)      | -0.610 (0.659)     | -0.640 (0.675)     | -0.589 (0.703)     |
| expdiff_base           |                   | 1.043*** (0.114)  | 0.986*** (0.243)   | 1.035*** (0.314)   | 1.016*** (0.306)   | 1.042*** (0.310)   |
| med_hh_inc             |                   |                   | -0.395** (0.169)   | -0.368*** (0.138)  | -0.405* (0.211)    | -0.365** (0.153)   |
| poverty                |                   |                   | -0.866 (0.805)     | -0.781 (0.675)     | -0.844 (0.761)     | -0.775 (0.725)     |
| urban                  |                   |                   | 0.074 (0.066)      | 0.071 (0.068)      | 0.073 (0.073)      | 0.071 (0.073)      |
| unemp2019              |                   |                   | -0.290 (0.791)     | -0.631 (0.875)     | -0.713 (0.969)     | -0.644 (1.014)     |
| cost_burden            |                   |                   | 0.086 (0.180)      | -0.130 (0.183)     | -0.208 (0.353)     | -0.135 (0.185)     |
| C(region)[T.Northeast] |                   |                   |                    | 3.276* (1.815)     | 3.255* (1.927)     | 3.154 (2.234)      |
| C(region)[T.South]     |                   |                   |                    | 0.667 (1.729)      | 1.045 (1.747)      | 0.592 (1.818)      |
| C(region)[T.West]      |                   |                   |                    | 3.127** (1.411)    | 3.285** (1.575)    | 3.036* (1.730)     |
| d_unemp                |                   |                   |                    |                    | -0.432 (1.173)     |                    |
| rpp2019                |                   |                   |                    |                    | 0.060 (0.301)      |                    |
| infl_irpd_21_22        |                   |                   |                    |                    |                    | 0.035 (0.442)      |
| Intercept              | 42.626*** (0.789) | 14.991*** (3.300) | 46.033*** (12.773) | 47.856*** (11.565) | 47.258*** (18.247) | 47.376*** (13.386) |
| N                      | 51                | 51                | 51                 | 51                 | 51                 | 51                 |
| R²                     | 0.005             | 0.626             | 0.802              | 0.827              | 0.829              | 0.827              |
| Adj. R²                | -0.016            | 0.611             | 0.770              | 0.784              | 0.774              | 0.779              |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: % adults: recent price increases "very stressful", Sep–Dec 2022 (level) — key regressor: General merchandise (NAICS 452) share of retail emp. (standardized, per 1 SD)

|                        | S1                | S2                | S3                 | S4                | S5                 | S6                 |
|:-----------------------|:------------------|:------------------|:-------------------|:------------------|:-------------------|:-------------------|
| sh_gm_retail_z         | 3.340*** (0.701)  | 1.417* (0.850)    | 1.072 (0.923)      | 1.828* (1.018)    | 1.917* (1.071)     | 1.843* (1.051)     |
| expdiff_base           |                   | 0.837*** (0.122)  | 0.845*** (0.204)   | 0.722*** (0.264)  | 0.691*** (0.262)   | 0.754*** (0.245)   |
| med_hh_inc             |                   |                   | -0.380** (0.149)   | -0.382*** (0.116) | -0.343** (0.164)   | -0.367*** (0.125)  |
| poverty                |                   |                   | -0.789 (0.743)     | -0.687 (0.559)    | -0.724 (0.642)     | -0.670 (0.581)     |
| urban                  |                   |                   | 0.065 (0.050)      | 0.118** (0.052)   | 0.116** (0.053)    | 0.114** (0.052)    |
| unemp2019              |                   |                   | -0.549 (0.974)     | -0.885 (0.942)    | -0.785 (0.972)     | -0.942 (1.032)     |
| cost_burden            |                   |                   | 0.237 (0.235)      | 0.050 (0.219)     | 0.168 (0.390)      | 0.031 (0.214)      |
| C(region)[T.Northeast] |                   |                   |                    | 4.706** (2.142)   | 4.751** (2.232)    | 4.270* (2.349)     |
| C(region)[T.South]     |                   |                   |                    | 1.812 (1.629)     | 1.792 (1.708)      | 1.494 (1.684)      |
| C(region)[T.West]      |                   |                   |                    | 2.287** (1.039)   | 2.258** (1.127)    | 2.030* (1.207)     |
| d_unemp                |                   |                   |                    |                   | -0.179 (1.087)     |                    |
| rpp2019                |                   |                   |                    |                   | -0.147 (0.292)     |                    |
| infl_irpd_21_22        |                   |                   |                    |                   |                    | 0.144 (0.393)      |
| Intercept              | 42.626*** (0.620) | 20.449*** (3.261) | 45.241*** (11.207) | 47.912*** (9.775) | 57.242*** (19.647) | 46.193*** (10.728) |
| N                      | 51                | 51                | 51                 | 51                | 51                 | 51                 |
| R²                     | 0.379             | 0.668             | 0.815              | 0.849             | 0.850              | 0.850              |
| Adj. R²                | 0.366             | 0.654             | 0.784              | 0.811             | 0.802              | 0.807              |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: BEA implicit regional price deflator, 100×log change 2021→2023 — key regressor: Composite weak-circulation index (higher = weaker) (standardized, per 1 SD)

|                        | S1               | S2               | S3                | S4                | S5               |
|:-----------------------|:-----------------|:-----------------|:------------------|:------------------|:-----------------|
| weak_circ_index_z      | 0.145 (0.195)    | 0.145 (0.195)    | 0.307 (0.367)     | 0.467 (0.421)     | 0.504 (0.375)    |
| med_hh_inc             |                  |                  | -0.133*** (0.051) | -0.151* (0.078)   | -0.120 (0.078)   |
| poverty                |                  |                  | -0.441* (0.240)   | -0.558* (0.315)   | -0.393 (0.331)   |
| urban                  |                  |                  | 0.015 (0.035)     | 0.041 (0.036)     | 0.038 (0.034)    |
| unemp2019              |                  |                  | 0.678 (0.559)     | 0.602 (0.627)     | 0.682 (0.566)    |
| cost_burden            |                  |                  | 0.193 (0.122)     | 0.036 (0.126)     | 0.119 (0.122)    |
| C(region)[T.Northeast] |                  |                  |                   | 2.777*** (1.006)  | 2.933*** (0.930) |
| C(region)[T.South]     |                  |                  |                   | 1.953*** (0.646)  | 1.502** (0.704)  |
| C(region)[T.West]      |                  |                  |                   | 2.163*** (0.782)  | 2.045** (0.845)  |
| d_unemp                |                  |                  |                   |                   | 0.950 (0.621)    |
| Intercept              | 9.905*** (0.224) | 9.905*** (0.224) | 15.039*** (4.210) | 18.719*** (6.362) | 13.807** (6.720) |
| N                      | 51               | 51               | 51                | 51                | 51               |
| R²                     | 0.009            | 0.009            | 0.233             | 0.442             | 0.500            |
| Adj. R²                | -0.012           | -0.012           | 0.129             | 0.320             | 0.375            |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: BEA implicit regional price deflator, 100×log change 2021→2023 — key regressor: Emp. share, firms <20 employees (all industries) (standardized, per 1 SD)

|                        | S1               | S2               | S3                | S4                | S5                |
|:-----------------------|:-----------------|:-----------------|:------------------|:------------------|:------------------|
| sh_lt20_all_z          | -0.215 (0.193)   | -0.215 (0.193)   | -0.389 (0.296)    | -0.888*** (0.342) | -0.834** (0.328)  |
| med_hh_inc             |                  |                  | -0.147*** (0.041) | -0.161*** (0.056) | -0.137** (0.053)  |
| poverty                |                  |                  | -0.502** (0.230)  | -0.609** (0.275)  | -0.477* (0.287)   |
| urban                  |                  |                  | 0.011 (0.033)     | 0.019 (0.034)     | 0.020 (0.034)     |
| unemp2019              |                  |                  | 0.799 (0.530)     | 0.666 (0.589)     | 0.733 (0.545)     |
| cost_burden            |                  |                  | 0.184** (0.087)   | 0.008 (0.100)     | 0.068 (0.119)     |
| C(region)[T.Northeast] |                  |                  |                   | 3.006*** (0.893)  | 3.081*** (0.858)  |
| C(region)[T.South]     |                  |                  |                   | 1.939*** (0.617)  | 1.589** (0.664)   |
| C(region)[T.West]      |                  |                  |                   | 3.108*** (0.779)  | 2.925*** (0.885)  |
| d_unemp                |                  |                  |                   |                   | 0.737 (0.594)     |
| Intercept              | 9.905*** (0.223) | 9.905*** (0.223) | 16.875*** (3.840) | 21.930*** (4.728) | 17.949*** (4.860) |
| N                      | 51               | 51               | 51                | 51                | 51                |
| R²                     | 0.019            | 0.019            | 0.250             | 0.521             | 0.555             |
| Adj. R²                | -0.001           | -0.001           | 0.147             | 0.416             | 0.444             |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

#### Outcome: BEA implicit regional price deflator, 100×log change 2021→2023 — key regressor: General merchandise (NAICS 452) share of retail emp. (standardized, per 1 SD)

|                        | S1               | S2               | S3                | S4                | S5                |
|:-----------------------|:-----------------|:-----------------|:------------------|:------------------|:------------------|
| sh_gm_retail_z         | -0.191 (0.227)   | -0.191 (0.227)   | -0.352 (0.417)    | -0.330 (0.468)    | -0.186 (0.462)    |
| med_hh_inc             |                  |                  | -0.141*** (0.040) | -0.165*** (0.046) | -0.135*** (0.045) |
| poverty                |                  |                  | -0.380* (0.211)   | -0.530* (0.272)   | -0.394 (0.271)    |
| urban                  |                  |                  | 0.033 (0.033)     | 0.060* (0.031)    | 0.058* (0.030)    |
| unemp2019              |                  |                  | 0.760 (0.498)     | 0.735 (0.528)     | 0.780 (0.492)     |
| cost_burden            |                  |                  | 0.108 (0.092)     | -0.034 (0.099)    | 0.043 (0.130)     |
| C(region)[T.Northeast] |                  |                  |                   | 2.233** (0.902)   | 2.471*** (0.871)  |
| C(region)[T.South]     |                  |                  |                   | 1.980*** (0.593)  | 1.577** (0.624)   |
| C(region)[T.West]      |                  |                  |                   | 1.952*** (0.658)  | 1.802** (0.759)   |
| d_unemp                |                  |                  |                   |                   | 0.816 (0.641)     |
| Intercept              | 9.905*** (0.224) | 9.905*** (0.224) | 15.597*** (3.428) | 19.474*** (4.340) | 15.015*** (4.586) |
| N                      | 51               | 51               | 51                | 51                | 51                |
| R²                     | 0.015            | 0.015            | 0.234             | 0.411             | 0.451             |
| Adj. R²                | -0.005           | -0.005           | 0.129             | 0.282             | 0.314             |

HC3 heteroskedasticity-robust SEs in parentheses. * p<0.10, ** p<0.05, *** p<0.01. Region FE reference = Midwest.

