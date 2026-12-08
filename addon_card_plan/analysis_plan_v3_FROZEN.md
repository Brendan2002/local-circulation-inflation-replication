# Did Local Ownership Change Residents' Card Spending Paths During the 2021–2023 Inflation? A Pre-Specified Add-On to Paper 1

## Analysis Plan (Paper 1 add-on: card spending), frozen version

**Brendan Couzens**, Independent researcher, Connecticut, USA · ORCID: https://orcid.org/0009-0008-6313-1266

**Frozen 2026-12-08; to be registered on OSF and committed to GitHub before any spending–exposure merge.**

**Version history:**

- `analysis_plan_DRAFT.md`: first draft.
- `analysis_plan_v2.md`: applied all nine MUST-FIX items and most SHOULD-FIX items in `plan_review_card.md` (response table at the end).
- This version (`analysis_plan_v3_FROZEN.md`): applies the author's decisions (see "Decisions resolved at freezing") and replaces the four-region CPI average with the BLS CPI-U U.S. city average.

Companion files: `data_scoping.md` (data, coverage, national series, file diagnostics), `contamination_log.md`, `SHA256SUMS.txt` (data vintage), `scoping/` (scripts s01–s05 and outputs), `plan_review_card.md` (referee report).

**Scope.** The request asked for total, in-person services, retail and grocery spending, split by low- and high-income ZIPs. **Only total spending exists at county level.** Sector and income-quartile series are published only for states and the nation (`data_scoping.md` §3.1). The plan has a county confirmatory test on total spending and a descriptive state analysis (N ≤ 50) for the sector and income splits. The request is only partly feasible with public data.

---

## Decisions resolved at freezing

| Decision | Resolution | Rationale |
|---|---|---|
| Primary county file | **Monthly county file (1,972 counties) is primary.** The series derived from the daily/weekly file (1,612 counties) is a robustness check (RC2) that the verdict also requires to agree (see Verdict). The monthly file is **undocumented** by Opportunity Insights; this is disclosed in the paper together with the smoothing checks it passed. | The outcome-only diagnostics the referee asked for (M3) show **no sign of smoothing or shrinkage** in the monthly file: it is noisier than the daily file in every size decile and almost never equals the state or national value (`data_scoping.md` §3.5). Noise in the outcome lowers power but does not bias β. Coverage is wider and less size-selected. Because the file is undocumented, agreement with RC2 is required for every verdict. |
| Confirmatory window | **Y1\* = Mar–Aug 2023 vs Mar–Aug 2022** (same season, both halves after the February 2022 end of Paper 1's exposure-linked contact). | Referee M2. Avoids the Omicron dip and the last CTC payment, cancels most seasonal-factor error. Cost: it covers the second year of the surge (CPI +3.8 log points nationally), not the run-up from early 2022. |
| Equivalence margin | **±0.68 log points per SD** primary; ±0.34 strict; ±1.3 lenient. | Referee M5; anchored to Paper 1's theory benchmark rather than to inflation. |
| Contact Opportunity Insights about the monthly file | **No contact.** The provenance of the monthly file remains undocumented and is a stated limit. | Author's decision (no external contact). Referee M3.3 declined. |
| National CPI | **BLS CPI-U, not seasonally adjusted, all items:** U.S. city average (CUUR0000SA0) and the four Census regions (CUUR0100SA0–CUUR0400SA0), from the BLS public time-series file `cu.data.1.AllItems` (downloaded 2026-12-08; hash in `SHA256SUMS.txt`; `scoping/s06`). | Author's decision. BLS regional values match the FRED copies used in scoping. Margins do not depend on CPI. |
| Power | No county outcome SD is computed before freezing (task rule: national series only). MDE reported after estimation and labelled post hoc. | Referee S5 declined; see response table. |

## Question

Did U.S. counties with more local business ownership in 2019 see different growth in residents' card spending during the 2021–2023 inflation, compared with other counties in the same state?

The motivating claim is the one Paper 1 tested: if more spending recirculates as local income where businesses are locally owned, residents there should have been better able to keep up their spending as prices rose. Paper 1 found no cushioning in distress outcomes (+0.13 pp per SD in card delinquency, 95% CI −0.01 to +0.28, N = 2,958) and a small, non-significant nominal wage association (+0.35 log points per SD, Holm p = 0.32).

**Estimand.** The association, within states and conditional on Paper 1's controls, between a county's 2019 local-ownership proxy and the **nominal** growth of **card spending per active card by residents** of that county, in **covered counties** (about 94% of the U.S. population in the monthly file; 83% in the daily file). It is not real spending, not total spending, not spending at local merchants, and not causal.

**What this cannot test.** Spending is assigned to the cardholder's home ZIP, not the merchant. The data show how much residents spend, wherever they spend it. They cannot show whether spending stayed local, which is the advocacy claim itself.

## Exposure

Paper 1's 2019 proxies, unchanged in construction, read from Paper 1's analysis dataset after freezing (`lme_paper/analysis_county/clean/county_analysis_dataset.csv`). Signed so that higher = more local circulation.

| Code | Definition | Source | Role |
|---|---|---|---|
| P1 | Share of retail establishments (NAICS 44–45) not owned by enterprises with 500+ employees | SUSB 2019 | **Primary (H1)** |
| P2 | Share of private employment in enterprises with fewer than 20 employees | SUSB 2019 | **Confirmatory (H2)** |
| P3 | Share of branch deposits in institutions with assets < $10B | FDIC SOD June 2019 | Secondary |
| P4 | Nonemployer establishments per 1,000 residents | Nonemployer Statistics 2019 | Secondary |
| P5 | Dollar-store density per 10,000 residents, reversed | AllThePlaces (2026 locations) | **Descriptive only**: measured after the outcome window and plausibly caused by it (referee M8) |
| P6 | Walmart supercenters open by Jan 2006 per 100,000 residents, reversed | Holmes (2011) | Secondary |
| C | Mean of P1–P6, re-standardized | — | Reported, not tested (as in Paper 1). Also reported without P5. |

**Scaling (referee M9).** Primary: per SD **over the add-on estimation sample**. Comparison: per SD over Paper 1's full sample. A coverage table reports each proxy's mean, SD and range in covered vs uncovered counties (no outcome involved).

## Outcomes

All outcomes use `spend_all` (nominal, seasonally adjusted, indexed to January 2020). Let \( s_{ct} \) be the monthly index and \( \ell_{ct} = 100 \ln(1 + s_{ct}) \). Daily/weekly values are assigned to months by the date of each observation (week-end date after June 5, 2022); a county-month needs at least three observations (referee S4).

| Role | Outcome | Definition | National nominal (CPI-U U.S.) | Contact status |
|---|---|---|---|---|
| **Confirmatory (H1, H2)** | Y1\*: same-season year-on-year change | \( \bar\ell_{c,\text{Mar–Aug 2023}} - \bar\ell_{c,\text{Mar–Aug 2022}} \) | +1.74 (+3.88) | Not seen |
| Secondary | Y1: Paper 1-matched window | \( \bar\ell_{c,\text{Jun–Aug 2023}} - \bar\ell_{c,\text{Dec 2021–Feb 2022}} \) | +5.24 (+8.43) | **Partly contaminated**: pre window seen by tercile and in the pass-through panel |
| Secondary | Y2: level vs Jan 2020 baseline | \( \bar\ell_{c,\text{Jun–Aug 2023}} \) | +16.89 (+17.05) | Post window not seen; level path to Feb 2022 seen |
| Secondary | Y4: calendar-year change | \( \bar\ell_{c,2023} - \bar\ell_{c,2021} \) | +9.16 (+11.75) | Partly contaminated (2021 seen) |
| Descriptive | Y3: early surge | \( \bar\ell_{c,\text{Jun–Aug 2022}} - \bar\ell_{c,\text{Dec 2021–Feb 2022}} \) | +3.51 (+5.21) | Partly contaminated |
| Descriptive | Placebo P-Y: Jan–Feb 2021 → Jun–Aug 2021 | as above | — | **Fully contaminated**; not used in any verdict (referee M4) |
| Descriptive | Monthly path | \( \ell_{ct} \) on P1 × month, Mar 2022–Dec 2023, relative to Mar–Aug 2022 | — | plotted, no test |

Y2 answers "vs a Jan 2020 baseline" literally. Every outcome is already relative to the county's own January 2020 level, so each is a within-county growth measure; levels are not compared across counties.

**ANCOVA form (referee S2).** For H1 and H2, the change regression is co-reported with an ANCOVA form: \( \bar\ell_{c,\text{post}} \) on \( \bar\ell_{c,\text{pre}} \), the proxy and controls. With noisy outcomes ANCOVA is more efficient; the change form is the confirmatory one.

## Model

\[ Y_{c} = \beta \, P_{c} + X_{c}'\gamma + \text{RUCC}_c + \mu_s + \varepsilon_{c} \]

- **Estimator:** OLS, unweighted (as in Paper 1). Population-weighted results (RC1) are co-reported in the main table with Kish effective N (referee S1).
- **Controls \( X_c \), exactly Paper 1's:** log median household income (SAIPE 2019); poverty rate (SAIPE 2019); unemployment rate 2019; share with a bachelor's degree and share without a high school diploma (ACS 2015–19, B15003); share aged 65+; share people of color; log population density; housing cost burden (ACS B25106); RUCC 2013 dummies; state fixed effects \( \mu_s \).
- **Standard errors:** clustered by state. DC (one county) drops out under state FE. Wild-cluster restricted bootstrap p-values (Webb six-point, 9,999 replications) and CR2 (Bell–McCaffrey) p-values are co-reported for H1 and H2 (referee S6, S7).
- **One proxy per regression**, as in Paper 1.
- **Merge rule:** 5-digit FIPS to Paper 1's dataset; Connecticut and Virginia independent cities follow Paper 1's scheme; unmatched counties listed with counts before estimation.

## Hypotheses and verdict

**Confirmatory family (Holm, family-wise α = 0.05, 2 tests), both on Y1\*:**

- **H1:** β(P1 local retail ownership) ≠ 0.
- **H2:** β(P2 small-enterprise employment share) ≠ 0.

The cushioning hypothesis predicts β > 0. Tests are two-sided. P1 and P2 are positively correlated, so Holm over two tests is conservative; this is stated.

**Classification of each test (referee M3, M4).** In the primary file, each of H1 and H2 is classified as:

- **Positive:** β > 0 and Holm p < 0.05;
- **Negative:** β < 0 and Holm p < 0.05;
- **Equivalent:** not positive or negative, and the 90% CI lies within ±0.68;
- **Inconclusive:** otherwise.

A classification **stands** only if the same classification (same sign and Holm p < 0.05 using the other file's own Holm adjustment, or 90% CI within ±0.68) holds in (a) the other county file and (b) the 1,597 counties in both files (RC10). If it does not, the test is **"file-dependent; inconclusive."**

**Overall verdict:**

| H1 | H2 | Verdict |
|---|---|---|
| Positive | Positive, equivalent or inconclusive | **Supported** (cushioning), if H1 also keeps its sign in RC1 and RC4 and survives RC12 (fuel-exposure controls) and, for metro counties, RC6. Otherwise "positive but fragile". |
| Equivalent or inconclusive | Positive | **Mixed** |
| Negative | Negative, equivalent or inconclusive | **Contrary** |
| Equivalent or inconclusive | Negative | **Contrary for H2 only**; H1 classification reported |
| Equivalent | Equivalent | **No association of substantive size** |
| Equivalent | Inconclusive | **No association for the primary proxy; H2 inconclusive** |
| Inconclusive | Equivalent or inconclusive | **Inconclusive** |
| Positive | Negative | **Conflicting**; reported as such, no verdict |
| Negative | Positive | **Conflicting**; reported as such, no verdict |

A test classified "file-dependent" is treated as inconclusive in this table.

Placebos, contaminated outcomes and robustness checks other than those named in the table do not enter the verdict.

**Secondary family (Holm within outcome across P1, P2, P3, P4, P6):** Y1, Y2, Y4. Y1\* for P3, P4, P6 (Holm across those three). The composite is reported, not tested.

**State-level analysis (descriptive; referee M8).** Outcomes Y1\* from the state file for total, in-person services, retail including grocery, grocery, low-income-ZIP (Q1) and high-income-ZIP (Q4) spending, and the Q1 − Q4 difference. Exposure: Paper 1's state proxy **`sh_lt500_retail`** (share of retail employment in enterprises with fewer than 500 employees, SUSB 2019; the state analogue of P1), signed so higher = more local. Controls: Paper 1's state S4 set (median household income, poverty, urban share, 2019 unemployment, housing cost burden, Census region FE), but with **baseline outcome level replaced by the Mar–Aug 2022 level** of each series. OLS, HC3 SEs. N ≤ 50 (DC missing; Q1 missing for AK, HI, RI; Q4 missing for AR, ME in July 2023). **Point estimates and 95% CIs only; no p-values, no multiplicity adjustment, no verdict.** National values: Y1\* in-person +3.07, retail incl. grocery −1.74, grocery +2.03, Q1 +1.94, Q4 +1.71.

**County heterogeneity by income (exploratory).** P1 × (county 2019 median household income below its state median) on Y1\*. This is a county-income split, not the requested ZIP-income split, and is labelled so.

## Robustness (read by sign and CI only, except where named in the verdict)

- RC1 population weighting (co-reported in main table);
- RC2 the other county file (in the verdict);
- RC3 no controls; RC3b no state FE;
- RC4 drop counties under 10,000 residents;
- RC5 control for the Mar–Aug 2022 level ("conditional on the 2022 level; may absorb a channel", referee S8);
- RC6 metro counties only: outcome deflated by, and controlling for, BEA metropolitan implicit regional price deflator growth 2021→2023 (Paper 1's R8);
- RC7 Paper 1's post hoc proxy versions (employment-weighted; excluding NAICS 441 and 447; both);
- RC8 all proxies jointly (P1–P4, P6);
- RC9 Conley SEs at 100, 200 and 400 km;
- RC10 counties in both files (in the verdict);
- RC11 drop the top decile of the 2019 seasonal-housing share (ACS B25004, seasonal vacancies / housing units) (referee M2);
- RC12 fuel-price exposure controls: share driving alone to work (B08301), mean travel time (B08013), share of households with 2+ vehicles (B08201), 2019 ACS 5-year (referee M6);
- RC13 policy-exposure controls: share under 18 (B09001), share of households receiving SNAP (B22010), share 65+ as quintile dummies (referee M7);
- RC14 channel-blocking check: PPP dollars per 2019 employee, from SBA PPP loan-level data aggregated by borrower county (referee M7). Read as "how much of β runs through PPP", not as a confounder adjustment;
- RC15 inverse-probability-of-coverage weights: logit of coverage on log population, RUCC, state FE and Paper 1's controls (no outcome), trimmed at the 1st/99th percentiles (referee M9);
- RC16 drop counties with any provisional or structural-break flag in the frozen files, if such flags exist for 2022–23 (the frozen monthly file has no provisional rows in 2021–23; referee S3, S9).

## Equivalence

- **Procedure:** TOST at α = 0.05 (90% CI inside ±Δ), state-clustered SEs, for H1 and H2; reported for the composite.
- **Primary margin: ±0.68 log points per SD.** This is the upper end of Paper 1's real-income cushioning benchmark (0.34–0.68 log points per SD of P1, assuming 25–50% of income is spent at local-retail-type establishments). With a marginal propensity to spend on card of 1 or less, card spending growth should move by no more than that. The benchmark is per SD of Paper 1's full-sample P1; it is applied per SD of each proxy in the add-on sample, which is an approximation stated in the paper.
- **Strict: ±0.34. Lenient: ±1.3** (25% of the national Y1 nominal change; the draft's margin).
- **Context.** Nationally, nominal Y1\* was +1.74 and the CPI-U U.S. city average rose +3.88, so real spending per card fell about 2.1 log points. The national low- vs high-income ZIP gap in Y1\* is 0.23 log points (Q1 +1.94, Q4 +1.71).
- If equivalence at ±0.68 is not reached, the result is "inconclusive", not "no effect". The margin is not widened after estimation.
- **Y2 and Y4 margins:** ±0.68 as well (same benchmark), reported for completeness.

## Deflation

1. **The estimand is nominal.** β is an association with nominal relative growth (referee M6). State or regional CPI drops out under state fixed effects, so deflating by any state-level index leaves β unchanged; but this does **not** make β a real-spending association, because price growth differed within states.
2. **Within-state price differences are a confounder.** In 2021–23 fuel and vehicle prices rose sharply; rural, car-dependent counties spend more on them, and the proxies are higher in rural counties. Fuel is in the card basket. A positive nominal β could reflect faster local price growth rather than cushioning. RC12 (commuting and vehicle controls) and RC6 (metro deflator) address this, and both are conditions for a "supported" verdict.
3. **National context** uses the BLS CPI-U U.S. city average (CUUR0000SA0, NSA); regional CPI-U (Northeast, Midwest, South, West) is reported alongside. Over Y1\* they rose +3.88 (U.S.), +3.10, +3.62, +4.24 and +4.14 log points.
4. **Limits:** no county price index exists; the BEA metro deflator is annual, metro-only and rent-heavy; the CPI basket differs from the card basket (cards overweight retail, restaurants and travel, and miss most rent and bank-transfer bills); assortment differences across places are not priced by any index.

## Confounding: COVID, stimulus, PPP and other policies

Dates verified against official sources:

- **Economic Impact Payments.** The third round, authorized by the American Rescue Plan Act, began reaching recipients in March 2021 ([IRS, IR-2021-54](https://www.irs.gov/newsroom/irs-begins-delivering-third-round-of-economic-impact-payments-to-americans)). National low-income-ZIP spending stood at +14.7% vs Jan 2020 in April 2021 against +2.7% for high-income ZIPs (`data_scoping.md` §4). These payments precede both Y1\* windows.
- **Advance Child Tax Credit.** Monthly payments ran July through December 2021 ([IRS Publication 5537](https://www.irs.gov/pub/irs-pdf/p5537.pdf)). They end before Y1\*'s first window, which is one reason Y1\* replaced Y1; they affect the secondary Y1, Y3 and Y4. RC13 includes the child share.
- **Pandemic unemployment insurance.** 25 states announced early termination in mid-2021 ([CRS IN11679](https://www.congress.gov/crs_external_products/IN/PDF/IN11679/IN11679.2.pdf)); no federal pandemic supplement was payable after September 4, 2021 ([CRS R46687](https://www.congress.gov/crs_external_products/R/PDF/R46687/R46687.5.pdf)). State timing is absorbed by state FE and precedes Y1\*.
- **SNAP emergency allotments** ended after February 2023 issuance under the Consolidated Appropriations Act, 2023 ([USDA ERS, EIB-274](https://ers.usda.gov/sites/default/files/_laserfiche/publications/109314/EIB-274.pdf?v=55413); [USDA](https://www.usda.gov/about-usda/news/blog/snap-emergency-allotments-are-ending)). This falls inside Y1\*'s post window (Mar–Aug 2023) and lowers spending most where SNAP receipt is high; states that ended allotments earlier differ, which state FE absorb. RC13 includes the SNAP household share.
- **Social Security COLAs** of 5.9% and 8.7% took effect with benefits for December 2021 and December 2022 ([SSA](https://www.ssa.gov/OACT/COLA/colaseries.html)), raising nominal income in older counties during both Y1\* windows. Share 65+ is a control; RC13 uses quintile dummies.
- **Paycheck Protection Program.** Loans went to small firms, so county PPP intensity is likely correlated with P1 and P2. It is plausibly a channel of the exposure and is excluded from the main model; RC14 shows how much of β it accounts for.
- **COVID waves and reopening.** Y1\* avoids the Omicron winter; differential reopening of in-person services by density in 2022 remains a possible confounder, partly addressed by density and RUCC controls.
- **Payment-provider changes.** OI chain-weights around provider entries and exits and drops counties with multiple breaks; residual breaks are assumed unrelated to the proxies.

These are not causal estimates. Any association is between 2019 business structure and residents' nominal card-spending growth, conditional on Paper 1's controls and state.

## Sample

- **Expected N:** up to 1,972 counties (monthly) or 1,612 (daily) before the merge; exact N after merging is reported.
- **Coverage is selective.** 18% of counties under 10,000 residents are covered in the monthly file; median population 47,606 covered vs 9,897 not. Coverage is thin in AR (21/75), WV (18/55), KS (37/105), MO (43/115). Because proxies are higher in small counties, the covered sample likely has a compressed exposure range. The estimand is defined for covered counties; RC15 reweights toward all counties.
- **Vintage:** frozen at the hashes in `SHA256SUMS.txt`. These files are byte-identical to the ones in Paper 1's `analysis_study3/raw/oi/` (downloaded 2026-12-08 01:50 UTC). Later OI revisions are not used.

## Registration and disclosure

> **Disclosure of prior contact (corrected per referee M1).** Paper 1's pre-specified pass-through test used **the same Affinity county files** analysed here (identical SHA-256 hashes: monthly `3d200d4a…858f`, daily `dd7818ef…6c2f`). Its script (`lme_paper/analysis_study3/scripts/03_passthrough.py`) inner-merged Affinity monthly `spend_all` with Womply revenue, kept months up to February 2022, and then merged all six proxies, producing a panel of about **729 Womply-covered counties for January 2020 to February 2022** (`analysis_study3/clean/passthrough_panel.csv`). The full monthly file, including the 2022–23 months used here, sat in Paper 1's `raw/` folder, but those months were not merged with proxies. Paper 1's Figure 3, Panel B (`scripts/05_figures_tables.py`; `figures/fig3_passthrough.png`) plotted median Affinity spending for the high and low P1 terciles in those 729 counties, unadjusted. In the published figure, **the low-local-retail tercile's median spending was slightly above the high tercile's through late 2021 and in December 2021–February 2022** (by a few index points, reading the plot). The author therefore knew the raw sign of the pre-surge gap for Y1's pre window. Y1\* uses only months after February 2022, which have not been linked to any exposure. For this add-on, spending was examined only for metadata, coverage, missingness, outcome-only file diagnostics and the national series (`contamination_log.md`); Paper 1's proxy and control files were not opened.

**Steps, in order:**

1. Done at freezing: BLS CPI-U downloaded and national real figures recorded (`scoping/s06_out.txt`); author decisions resolved.
2. Register on OSF; commit to GitHub with data hashes.
3. Download RC12–RC14 inputs (ACS B08301, B08013, B08201, B09001, B22010, B25004; SBA PPP loan-level data) and record files and dates.
4. Merge spending with Paper 1's dataset; build the coverage table; estimate.

## Known limits

- **Cardholder ZIP ≠ merchant location.** The data measure spending by residents, not spending at local businesses, and cannot test whether money stays local.
- **Spending per card, not total spending,** since the March 2022 revision. Changes in card take-up or provider mix that differ by county show up as per-card growth.
- **Cards only.** Cash, checks, bank transfers (most rent, many utilities) and benefit cards are missing. Cash use is higher in low-income and rural populations, where proxies are high.
- **Not a representative panel.** Affinity's card base is not a random sample of residents.
- **Relative index.** Each county is indexed to its own January 2020 level; only growth is comparable.
- **Two county files that disagree** (correlation 0.67 in 2023; median absolute difference 3.8–8.5 log points by size decile), and the primary file is undocumented. It passed outcome-only smoothing checks (noisier than the daily file, never shrunk toward state or national values; `data_scoping.md` §3.5).
- **Nominal estimand,** with within-state price differences as a confounder.
- **Y1\* covers only the second year of the surge.** The early-2022 run-up can be measured only with a pre window already seen by exposure tercile.
- **Selective coverage** of small counties.
- **No county sector or income splits;** the state analysis is descriptive and ecological.
- **Not causal;** proxies measure firm size and chain presence, not ownership or re-spending.

## Cut, with reasons

| Item | Why cut |
|---|---|
| County in-person, retail and grocery outcomes | Not published at county level |
| County low- vs high-income ZIP outcomes | Not published at county level; county-income split kept as exploratory |
| Merchant-location ("local") spending | Not measurable with cardholder-ZIP data |
| Womply small-business revenue for 2022–23 | Series ends February 2022 |
| Y1 (Dec 2021–Feb 2022 base) as confirmatory | Pre window seen by exposure tercile; Omicron and CTC distortions; winter-to-summer seasonal factors |
| Placebo in the verdict | Placebo window fully inside the contact period |
| P5 in any tested family | Measured in 2026, after the outcome |
| State-level hypothesis tests | N ≤ 50; descriptive only |

## Deviations log rules

- Every change after freezing is entered in `deviations_log.md` with date, change, reason, and whether it was made before or after any exposure-linked estimate was seen.
- Changes to the confirmatory tests, windows, primary file, margins or verdict table after estimation are reported, but the frozen versions remain the confirmatory results.
- Added analyses are labelled "post hoc" in all tables and text.
- Merge problems (unmatched FIPS, Connecticut scheme, extra missingness) are logged with counts before estimation.
- If Opportunity Insights revises or withdraws a county file, the frozen vintage is still used; a re-run on a new vintage is a deviation.
- The national CPI figures in `scoping/s06_out.txt` are copied into the deviations log, with sources, before the merge.

---

## Response to referee (`plan_review_card.md`)

| Item | Response |
|---|---|
| M1 vintage and contact | Accepted. Hashes checked: Paper 1's monthly file is identical. Disclosure rewritten: same files, ~729 counties, pre window seen, tercile sign from Fig. 3B stated. `data_scoping.md` §3.4 corrected. |
| M2 window | Accepted. Y1\* (Mar–Aug 2023 vs Mar–Aug 2022) is confirmatory; Y1 demoted and labelled partly contaminated; RC11 added. |
| M3 monthly file | Diagnostics run (outcome-only, `scoping/s05`): no smoothing or state-like values; the monthly file is noisier. Monthly kept primary, with a symmetric two-file verdict rule. Author's decision at freezing: monthly file primary, daily-derived series as RC2, no contact with OI. |
| M4 placebo and verdict | Accepted. Placebo removed from the verdict; four-way classification and full verdict table added. |
| M5 margin | Accepted. ±0.68 primary, ±0.34 strict, ±1.3 lenient. |
| M6 deflation | Accepted. Estimand stated as nominal; RC12 added and made a condition for "supported". |
| M7 policy confounders | Accepted. RC13 (children, SNAP, 65+ quintiles), RC14 (PPP channel check); policy dates verified and cited. |
| M8 P5 and state proxy | Accepted. P5 descriptive only; state proxy named (`sh_lt500_retail`); state analysis CIs only. |
| M9 coverage estimand | Accepted. Add-on-sample SD primary; estimand defined for covered counties; RC15 IPW added. |
| S1 weighting | Accepted (RC1 co-reported, Kish N). |
| S2 ANCOVA | Accepted (co-reported). |
| S3 per card | Accepted (estimand sentence; RC16). |
| S4 frequency | Accepted (month assignment rule, ≥3 observations). |
| S5 power | Declined before freezing: computing the county SD of Y1\* goes beyond the task's contamination rule (national series only). Post hoc MDE reported. Not relaxed at freezing. |
| S6, S7 inference | Accepted (Webb wild bootstrap, CR2, Conley 400 km). |
| S8 RC5 label | Accepted. |
| S9 housekeeping | Paths updated to `lme_paper/...`; policy dates cited; provisional flag checked (none in 2021–23). BLS CPI-U U.S. city average downloaded at freezing. |
