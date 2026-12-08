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

{TABLES_MAIN}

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

{TABLES_MULT}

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

{TABLES_APPX}

## Appendix B. Full regression tables (all coefficients)

{TABLES_FULL}
