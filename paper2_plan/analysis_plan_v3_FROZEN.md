# Does Local Ownership Build Community Wealth? Small-Firm Economies and County Resilience from the Great Recession to 2022

## Analysis Plan (Paper 2), frozen version

**Brendan Couzens**, Independent researcher, Connecticut, USA · ORCID: https://orcid.org/0009-0008-6313-1266

**Frozen 2026-12-07; registered on OSF [link pending] and committed to GitHub before any outcome data are merged with exposures.**

**Version history:**

- `analysis_plan_DRAFT.md`: first draft.
- `analysis_plan_v2.md`: revised after the referee review in `plan_review.md`.
- This version: applies the corrections in `factcheck_plan_v2.md` and the author's resolutions of the open decisions (see "Decisions resolved at freezing").

**A note on the title.** The paper keeps "local ownership" in the title as the question that motivates it. The measured exposure is the **small-firm establishment share**, a firm-size measure, not an ownership measure. Hypotheses, tables and results use only the firm-size name, and the abstract and limitations say plainly that firm size is a proxy.

---

## Decisions resolved at freezing

| Decision | Resolution | Rationale |
|---|---|---|
| Scope | Paper 2 consists of Study A (long-run outcomes) and Study B (Great Recession resilience). Study C becomes a separate short exploratory note, kept as Appendix C of this plan, with no hypothesis tests. | A and B share one exposure, one sample and one question (did small-firm structure buffer the shock, and did any buffering lead to longer-run asset building?). Study C has a different question and a descriptive status. |
| Motivation | A short non-evidentiary Motivation section is kept. The former "Narrative only" items (drug-market wages, informal economy, tax gap, shadow economy) and the song-lyric opening frame are removed. | No estimate depends on them, and setting the drug economy beside local business mix invites a reading the framing rule forbids (`plan_review.md` M11). |
| Unset equivalence margins (proprietors' employment share; establishment exit rate) | Each margin = 25% of the national mean change over the same window, computed from national totals before any county-level estimation. | This matches the HA1 logic (0.5 pp ≈ 24% of the national change). The national figures for these two outcomes are not in the project files, so no number is entered here. |
| 1990 tenure source (placebo P-A) | NHGIS 1990 STF 1 county tenure tables (H003/H008-type tenure tables). To be downloaded at registration. | 1990 decennial data are not in the Census API (`factcheck_plan_v2.md` A10b). NHGIS provides county-level STF 1 extracts. |
| Shale-play counties | A county is a shale county if its Census TIGER/Line county internal point (INTPTLAT/INTPTLON) falls inside any polygon of the EIA shapefile "Low permeability oil and gas play boundaries in Lower 48 States" (10/8/2019). | EIA publishes play boundaries only as shapefiles, not as county lists (`factcheck_plan_v2.md` A11). A centroid rule is simple and has no tuning parameter. |
| IRS dividends and interest | Demoted to a descriptive outcome under the plan's fallback rule; removed from the testing family. | The 2007 and 2022 county income files are not comparable compilations (2007: Census tabulation through Cycle 39, about 95–98% of returns; 2022: SOI tabulation of all returns filed in 2023 plus prior-year proxies; `factcheck_plan_v2.md` A7). |

---

## Question

Did counties with a larger small-firm establishment share in 2007–08 lose fewer jobs in 2007–10 and recover more by 2014 (Study B)? Did they see larger long-run gains in homeownership and proprietors' income by 2022 (Study A)?

## Motivation (non-evidentiary)

This section motivates the question only. It is not evidence, no estimate depends on it, and nothing here is cited as support for a hypothesis.

- **History.** One paragraph on the Hebrew Free Loan Society (1892), rotating savings and credit associations, and Greenwood/Tulsa (NPS 2005; Messer et al. 2018; Albright et al.).
- **Box, "Popular claims vs. evidence."** It lists the folklore circulation figures (Greenwood "36–100 times"; "6 hours vs. 19/20 days") as untraced, with no group-comparison framing.
- **Counterpoint.** Consumers save money at big-box retailers (Hausman & Leibtag 2007).

## Contribution

To my knowledge, no published county study makes small-firm share the main explanatory variable for 2007–10 job loss. Schneiberg (2021) includes small-business share as a control. In his Table 1 (model 2), it shows no detectable 2007–10 unemployment-spike effect, and it is associated with greater recoveries (coefficient 3.968, SE 1.550, p < .05). Han and Goetz (2015) is descriptive work: it documents county drop, rebound and resilience in QCEW monthly employment by RUCC and BEA region, and it explicitly does not model county determinants. Before submission, *Review of Regional Studies*, *Growth and Change* and *Economic Development Quarterly* (2012–2026) will be searched again.

## Prior literature and competing hypotheses

- **Resilience hypothesis:** a larger small-firm establishment share buffers local job loss and supports longer-run asset building.
- **Competing hypothesis 1 (Kolko & Neumark, 2010):** the insulating effect comes from corporate headquarters and, to a lesser extent, small local chains, not from small independents. Independents contract more under downward industry shocks.
- **Competing hypothesis 2 (Fort et al., 2013):** young (typically small) businesses are the most cyclically sensitive, and evidence comparing small and large older firms is mixed. The housing-price collapse accounts for much of the 2007–09 decline among young and small firms.
- **Implication:** the hypotheses can fail because firm size is the wrong margin, and a null is interpreted with that in mind.

Other literature: Mian & Sufi 2014; Martin 2012; Schneiberg 2021; Schneiberg & Parmentier 2022.

---

## Exposure

| Code | Definition | Source | Role |
|---|---|---|---|
| E1 | Share of county establishments in firms with fewer than 500 employees | Census SUSB 2008 | Primary for Study A |
| E1-pre | The same share, averaged over 2004–2006 | SUSB `county_totals_2004.xls`–`county_totals_2006.xls` (3,138 frame counties in 2004; 3,137 in 2005–06, Loving, TX 48301 missing) | Alternative exposure for Study B (pre-shock) |
| E2 | Share of county establishments with fewer than 20 employees | CBP 2007 (CBP 2005–07 average as a check) | Primary for Study B |
| E3 | Nonemployer establishments per 1,000 residents | Census Nonemployer Statistics 2007 | Alternative exposure (robustness) |
| B2 | Branches of FDIC community banks per 10,000 residents, 2007. Large-bank branch density enters as a separate covariate. | FDIC Summary of Deposits 2007, merged on CERT with the `CB` flag from the FDIC financials endpoint (REPDTE 2007-06-30). The SOD `CB` field is null in 2007. | Study B secondary exposure. Assets < $10B is a check. |
| B3 | Credit-union establishments (CBP 522130, with the ≥3 truncation) | CBP 2007 | Study B, robustness |

**B2 merge.** The CERT merge gives 36,390 community-bank branches, 60,873 other branches and 11 unmatched, with at least one community-bank branch in 3,043 county codes (`factcheck_plan_v2.md` A5).

**Stated limits.**

- Firm size is a proxy, not a measure of local ownership.
- Franchisees count as small firms, and a 400-employee regional chain counts as "small."
- The shares count establishments without employment weights.
- The SUSB pre-2007 files report firms and establishments, not employment, by size class. E1-pre is therefore defined exactly as E1 is, as an establishment share.
- E1 correlates 0.73 with the Paper 1 retail-ownership measure.

**Exposure persistence (descriptive; computed before freezing is allowed because no outcome enters).** Report the correlation of E2 between 2007 and 2022, and of E1 between 2008 and 2014 (the last SUSB county-totals year of that series).

---

## Study A: long-run outcomes, 2007 → 2022

### Outcomes

| Role | Outcome | Source | Window |
|---|---|---|---|
| Confirmatory (HA1) | Homeownership rate, pp (owner-occupied / occupied units, B25003). This measures tenure, not equity. | ACS 5-year | 2005–09 → 2018–22 |
| Companion (pre-specified) | Δ log aggregate owner-occupied home value per household (B25079 / B11001) | ACS 5-year | 2005–09 → 2018–22 |
| Secondary (H2a) | Δ inverse-hyperbolic-sine of nonfarm proprietors' income per capita (nominal; national deflation cancels across counties) | BEA CAINC | 2007 → 2022 |
| Secondary | Proprietors' employment share (BEA nonfarm proprietors' employment / total employment). 2007→2022 is also reported, with the caveat that post-2015 gig and platform sole proprietors are concentrated in metros. | BEA CAEMP25N | 2007 → 2014 (primary window) |
| Secondary | Δ establishment exit rate | Census BDS | 2007 → 2019 (pre-COVID); 2022 also reported |
| Secondary | Δ ln business applications | Census BFS (county, 2005–2025) | 2007 → 2022 |
| Descriptive (demoted) | Interest and dividends per return, reported separately and capitalized with national yields as in Saez & Zucman (2016); winsorized at the 1st/99th percentiles | IRS SOI county | 2007 → 2022 |
| Mechanism (no test) | Δ % aged 65+ | ACS / Census | 2007 → 2022 |
| Mechanism (no test) | House-price change 2006 → 09, reported only as an outcome and never as a control | FHFA county HPI | 2006 → 09 |
| Descriptive | Opportunity Insights social capital and mobility (cross-section; no causal claim) | Opportunity Insights | cross-section |

**Gig-work robustness for proprietors' employment.** CAEMP25N has only 2-digit sectors, and its industry lines are total employment, not proprietors' employment, so NAICS 4853/4921 cannot be excluded within BEA. The robustness check uses Nonemployer Statistics county counts excluding NAICS 4853 and 492 (2007: 4853 for 2,039 counties; 2022: 4853 for 2,445 counties, and 492 but not 4921).

**Why the IRS outcome was demoted.** Two problems make it unfit for a test:

- Interest and dividends move with national rates and equity markets, and portfolio composition differs by county.
- The 2007 and 2022 county files are not comparable compilations (see "Decisions resolved at freezing").

BEA CAINC line 46 is partly built from IRS data, so it is not an independent check. A consistent SOI base year (e.g., 2011) has not been verified and is not used.

### Model

- Long-difference OLS: ΔOutcome = β · Exposure (SD) + controls + state fixed effects.
- **Controls:**
  - RUCC 2003 dummies;
  - 2000 bachelor's share;
  - 2007 per-capita income;
  - log population 2007;
  - log population density 2007;
  - log retail establishments per capita 2007 (CBP);
  - 2007 % aged 65+;
  - % population non-Hispanic white, 2000;
  - % of housing for seasonal or recreational use, 2000;
  - FHFA county HPI growth 2000→2006 (pre-shock), with a missing indicator for counties without FHFA coverage (and a complete-case check);
  - the baseline level of the outcome (variants below).
- **Saiz (2010) housing-supply elasticity:** it covers 269 1999 MSAs/PMSAs/NECMAs, which map to 775 of 3,138 frame counties (24.7%; about 74% of 2007 population). It is used only in a metro-subsample robustness check, not as a full-sample control.
- **Estimand:** the association conditional on 2007 income level. A specification without 2007 per-capita income is reported alongside, because pre-2007 small-firm structure may have shaped 2007 income.
- **Baseline-level control:** results are reported with it, without it, and with the 2005–09 level instrumented by Census 2000 homeownership (SF1 H004, via the Census API).
- **Weighting:** the primary model is population-weighted (estimand: per resident). The unweighted model is co-reported, because E1's variation comes mostly from small counties.

---

## Study B: Great Recession resilience, 2007 → 2014

### Hypothesis and outcomes

- **HB1 (confirmatory):** β > 0 for the percent change in QCEW private-sector employment, 2007 → 2010 (annual averages). Higher exposure means a smaller loss. The test is two-sided.
  - Private rows exclude government, whose payrolls lagged the recession.
  - There are 12–14 suppressed private rows, and N is reported.
- **Secondary:** percent change in QCEW private employment, 2010 → 2014 (recovery).
- **Pre-specified alternatives (robustness):**
  - BEA CAEMP25N total employment (includes proprietors);
  - peak-to-trough change using each county's own maximum (2006–08) and minimum (2009–12) of QCEW quarterly employment.

  In Han and Goetz's data, 7.5% of counties peak in 2009 and 2.0% in 2010. Counties whose maximum falls in 2009–10 are therefore flagged, and the peak-to-trough results are re-run with a 2006–10 peak window.
- **Data check:** flag counties with year-on-year swings above 20% in a single NAICS sector, which may reflect multi-establishment reporting changes.

### Model

- **Estimator, weights and controls:** the same as Study A.
- **Exposure:** E2 (CBP 2007) is primary. E1-pre (SUSB 2004–06) and E1 (SUSB 2008, which postdates the December 2007 peak) are alternatives.
- **Bartik control:** `Σ_k s(c,k,2007) × g(k, 2007→10, US, leave-own-county-out)`. Here `s` is a county's 2007 QCEW 3-digit NAICS employment share and `g` is national industry growth. A parallel 2010→14 term enters the recovery regression.
- **Industry-share controls:** 2007 employment shares in construction (NAICS 23), manufacturing (31–33) and mining/oil and gas (21).
- **Reporting:** β is shown with and without the Bartik term in the main table.
- **Housing:** the post-treatment 2006→09 house-price control is removed. The pre-shock HPI 2000→06 replaces it, and FHFA is not used for Connecticut.

---

## Hypothesis hierarchy and error control

**Confirmatory family (Holm, family-wise α = 0.05, 2 tests):**

- HA1 = Study A β on Δ homeownership (E1);
- HB1 = Study B β on the 2007→10 percent change in QCEW private employment (E2).

**Secondary families (Holm within study):**

- Study A: {H2a proprietors' income; proprietors' employment share; establishment exit rate; business applications};
- Study B: {2010→14 recovery; community-bank branch density (B2) as exposure}.

**Robustness, not tests.** These are read by sign and CI overlap only, with no p-values used for inference:

- alternative exposures;
- with/without-control variants;
- weighting variants;
- sub-samples;
- inference variants.

The placebo tests are read by the decision rule stated with them.

**Descriptive outcomes** (IRS interest and dividends, Opportunity Insights, mechanism outcomes) and **Appendix C** carry no tests.

**Hypotheses:**

- HA1: β > 0 for homeownership.
- H2a: β > 0 for proprietors' income.
- HB1: β > 0 for the 2007→10 employment change.

All tests are two-sided. A null or opposite-sign result is reported with the same prominence as a positive one.

## Equivalence

- **Procedure:** TOST, two one-sided tests at α = 0.05, i.e., the 90% CI lies inside ±Δ, with state-clustered SEs.
- **Fixing the margins:** the margins below are fixed now. No outcome distribution in `output/feasibility_frame.csv` has been or will be inspected to set them.

| Outcome | Margin Δ (per SD of exposure) | Anchor and rationale |
|---|---|---|
| Homeownership (HA1) | ±0.5 pp | About 24% of the national change: 66.89% in 2005–09 (75,320,422 / 112,611,029) to 64.82% in 2018–22 (81,497,760 / 125,736,353), −2.07 pp. For the 2019–23 check window, 0.5 pp is about 27% of the national change (−1.86 pp). Small-county ACS margins of error are several points, so the margin may be reachable only in the population-weighted model. |
| 2007→10 private employment change (HB1) | ±0.5 percentage points of the percent change; ±1.0 reported as a lenient margin | Schneiberg (2021) reports −0.35 pp in the 2007–10 unemployment-rate spike per SD of community-bank branch density, so 0.5 / 0.35 = 1.43×. The units differ: his figure is in unemployment-rate points, HB1 in percent change in private employment. Treating one point of unemployment rate as roughly one percent of employment is an assumption. His exposure is bank density, not small-firm share. |
| 2010→14 recovery | ±0.5 percentage points of the percent change | Schneiberg's recovery figure is +0.32 pp per SD for community banks (0.5 / 0.32 ≈ 1.6×), with the same unit caveat. |
| Secondary log outcomes (proprietors' income IHS, business applications, home value per household) | ±0.02 (2%) | Referee proposal (`plan_review.md` M8). |
| Proprietors' employment share | 25% of the national mean change over the same window, computed from national totals before any county-level estimation | Same logic as HA1. The national figure is not in the project files, so no number is entered here. |
| Establishment exit rate | 25% of the national mean change over the same window, computed from national totals before any county-level estimation | Same logic as HA1. The national figure is not in the project files, so no number is entered here. |

Margins are also reported per 10 points of exposure. The two national-total margins are computed and recorded in the deviations log, with their sources, before any exposure is merged with outcome data.

The Schneiberg & Parmentier (2022) range of 0.17–0.84 is a time-series range of annual unemployment increases per SD of community-bank density. It is a different quantity and is not used as an anchor.

---

## Pre-stated robustness checks

1. **Large metros:** drop counties in the 50 most populous 2007 CBSAs.
2. **Population growth:** add population growth 2000–07 as a control.
3. **Alternative exposures:** E1-pre, E1, E2 and E3, whichever is not primary.
4. **Paper 1 retail measure:** use the SUSB 2015 county × 3-digit NAICS retail-ownership measure (the first year available) as the exposure for a 2015→2022 sub-window.
5. **Placebo pre-trends.** A placebo coefficient as large as the main coefficient and of the same sign is read as evidence of selection, not resilience.
   - **P-A (Study A):** Δ homeownership, Census 1990 (NHGIS STF 1 county tenure, to be downloaded at registration) → Census 2000 (SF1 H004).
   - **P-B (Study B):** Δ QCEW private employment 2002→2006.
   - Each placebo is run twice: with the main exposure, and with a pre-window exposure from the SUSB county totals (2002, the first file in the 2002–06 series), so that the exposure is not measured after the placebo window.
6. **Market size:** exposure residualized on log population and RUCC within state. Report the share of exposure variance explained by these.
7. **Oster (2019) bounds:** δ for β with R_max = min(1, 1.3·R̃), comparing a minimal-controls model (state FE + RUCC) with the full-controls model. Report the δ needed to explain away β and the bias-adjusted β at δ = 1.
8. **Energy counties (Studies A and B):**
   - drop counties with a 2007 NAICS 21 employment share above 5% (QCEW) or classed as shale counties by the centroid rule above;
   - separately, control for the NAICS 21 share.
9. **Homeownership (Study A):**
   - add Δ average household size as a control;
   - report Δ owner-occupied units per adult as an alternative outcome;
   - use inverse-variance weights from ACS margins of error;
   - drop counties with fewer than 5,000 residents;
   - use the 2019–23 ACS window.
10. **Housing-supply elasticity:** a metro subsample (775 Saiz-covered counties) with the Saiz elasticity added as a control.

## Inference

- Conley (1999) SEs with 100, 200 and 400 km cutoffs.
- SEs two-way clustered by state and commuting zone (2000 CZ delineation).
- Wild-cluster bootstrap p-values for the two confirmatory tests.

## Sample, Connecticut and Virginia

- **Connecticut (8 counties):** excluded from all main estimates.
  - Study B (QCEW 2007/10/14) keeps the legacy counties in an appendix check.
  - For Study A, homeownership is rebuilt for legacy counties from 2018–22 tract counts (B25003 sums). Median and aggregate values, BDS, BFS and IRS 2022 are not rebuilt.
  - FHFA, BDS, ACS 2022 and IRS 2022 code CT as planning regions.
- **Virginia independent cities:** all sources are aggregated to BEA combined areas. N is reported under each scheme.
- **Expected N:** about 2,978–3,079 counties, updated after the controls are merged.

## Registration and disclosure

> Disclosure: during feasibility, outcome changes and exposures were constructed in one file (`output/feasibility_frame.csv`, which contains, e.g., `d_homeown` and `d_ln_divint`). No exposure–outcome statistic (correlation, regression, plot) was computed. The fact-check of this plan read only `fips`, `pop07`, the exposures and `rucc03` from that file. This plan is registered on OSF (time-stamped) and committed to GitHub (commit hash reported in the paper) before any outcome data are merged with exposures. Deviations are logged in a table.

**Steps, in order:**

1. Download NHGIS 1990 STF 1 county tenure and the EIA play shapefile, and record the file names and dates.
2. Compute the two national-total margins.
3. Register on OSF.
4. Commit to GitHub.
5. Merge outcomes with exposures and estimate.

## Known limits

- **Not causal.** Places with more small firms differ in many other ways. Placebos and Oster bounds address this only partly.
- **Firm size, not ownership.** The exposure measures firm size and is tied to market size.
- **No county wealth series.** Homeownership measures tenure, and the IRS income measure is descriptive only.
- **Proprietors are missing from QCEW,** the group the exposure is about. CAEMP25N is the pre-specified alternative.

## Cut, with reasons

| Item | Why cut |
|---|---|
| House-price change 2006–09 as a control | Post-treatment; now a mechanism outcome only |
| BDS 5-year survival | Not reported in BDS county files; replaced by the exit rate |
| IRS dividends + interest as a tested outcome | 2007 and 2022 files are not comparable; demoted to descriptive |
| Saiz elasticity as a full-sample control | Covers 775 of 3,138 counties |
| "Narrative only" block and song-lyric frame | Non-evidentiary; removed at freezing |
| Overdose deaths and jail incarceration | Removed from Paper 2 and from Appendix C, so that no table places outlet counts beside harm measures |
| Strip clubs | No NAICS code. The only economics paper (Brooks, Humphreys & Nowak 2020) finds no house-price effect. |
| Rent-to-own stores | No NAICS code |
| Casinos (713210) | Only 26 counties with ≥3 establishments in 2022; tribal casinos largely outside CBP |
| CFPB mortgage delinquency | Starts 2008; only 501 large counties |
| HUD NSP foreclosure figures | Modelled, not observed |
| CDFI locations | No county FIPS in the public files |
| FBI UCR drug arrests | Measure policing, not drug use; county files end 2016 |
| County informal-economy measure | None credible |
| Vera prison data | Ends 2019 |

## Optional referee items not adopted

The following referee suggestions are not adopted:

- O1: historical-mine IV;
- O2: CBP 1998 lagged exposure;
- O3: Bartik for Study A;
- O4: leave-one-state-out figure;
- O5: exploratory heterogeneity;
- O6: Study B mechanism outcomes;
- O7: specification curve;
- O8: restricting the Opportunity Insights measures;
- O9: target journals.

Any of these, if run, is reported as exploratory and logged as a deviation.

---

## Appendix C. Exploratory note: local business mix (descriptive; no tests)

This note is separate from Paper 2. It runs no hypothesis tests, and no conclusion of Studies A or B depends on it.

**Framing rule:**

- Each business category is treated on its own, under its official NAICS title. Whole categories are not labeled "extractive."
- Establishment counts show how many outlets exist, not their prices, practices or owners. "Extractive" describes practices, not industries, and is used only when quoting published studies of specific practices.
- No table, figure or sentence places outlet counts alongside crime, overdose or incarceration measures.
- Every table carries the note: "Counts measure presence, not practices or harm."

**Measures:** CBP county establishment counts, 2007 and 2022, per 10,000 residents, one category at a time:

- **Credit intermediation:**
  - 522291 Consumer lending. In NAICS 2007, small-loan (payday) firms fall here; "payday lending services" is indexed only from 2022.
  - 522390 Other activities related to credit intermediation (includes check cashing, loan brokers, servicing, money orders).
  - 522298 All other nondepository credit intermediation (includes pawnshops and agricultural credit).
- **Alcohol and gambling:**
  - 445310 Beer, wine and liquor stores;
  - 722410 Drinking places;
  - 713290 Other gambling industries, reported with its CBP coverage stated.
  - Most such firms are themselves small, locally owned businesses.
- **Banks and credit unions:** CBP 522110/522130 and FDIC branches.

**Truncation:**

- The post-2017 CBP rule that drops cells with fewer than 3 establishments is applied to 2007 as well.
- Each category is reported as (i) an indicator of ≥3 establishments and (ii) density among counties with ≥3 in both years.
- Truncated cells are "not observed," never zero.

**Use:** associations with the Study A outcomes, as estimates with 95% CIs, labeled descriptive. Benjamini–Hochberg q-values may be shown for orientation only.

**Evidence on practices, attributed and balanced.** Each study's own estimate is reported, and no new harm or benefit claim is made.

- **Payday:**
  - Melzer (2011) and Skiba & Tobacman (2019) find harms.
  - Morse (2011, *JFE* 102(1), 28–44) finds benefits: after natural disasters, payday access mitigates foreclosures (1.0–1.3 of the 4.5 per 1,000 increase) and larcenies.
  - Zinman (2010, *JBF* 34(3), 546–556) finds that Oregon's cap pushed borrowers to overdrafts and late bills, so restriction harmed borrowers.
  - Bhutta, Skiba & Tobacman (2015, *JMCB* 47(2–3), 223–260) report effects on credit scores "close to zero," a null.
- **Casinos:**
  - Grinols & Mustard (2006);
  - Evans & Topoleski (2002): +26% tribal employment and −14% working poor, alongside +10% crime and bankruptcy.
- **Bars:**
  - Anderson et al. (2018) applies to on-premise establishments only, not package liquor stores;
  - Toomey et al. (2012) find off-premise associations insignificant for several crimes.
