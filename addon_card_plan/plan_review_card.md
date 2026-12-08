# Referee review: card-spending add-on analysis plan (DRAFT)

Reviewer: anonymous referee (/root/peer_referee). Date: 2026-12-07 (EST).

**Files read:**

- `analysis_plan_DRAFT.md`, `data_scoping.md`, `contamination_log.md` and `SHA256SUMS.txt`;
- Paper 1's `analysis_study3/scripts/03_passthrough.py` and `05_figures_tables.py`, read as text, to verify the prior-contact disclosure.

**Not opened:** no spending file was merged or opened by this reviewer, and no proxy or control file was opened. The only data operation was `sha256sum` on Paper 1's raw Affinity files.

## Overall assessment

The draft is unusually candid about its limits. It is right to push sector and ZIP-income splits to the state level, to adopt Holm over two tests, and to state that cardholder-ZIP data cannot test whether money "stays local."

Four design choices, though, would let the confirmatory test fail to mean what it says:

1. **The pre-window is not clean.** It falls inside the exposure-linked contact period, the Omicron dip and the end of the monthly Child Tax Credit payments.
2. **A winter-to-summer change** relies on county 2019 seasonal factors, which are least reliable in exactly the tourist and seasonal counties where small-firm proxies are high.
3. **The primary file is undocumented** and may be smoothed or imputed in small counties. That would bias β toward zero and make "equivalence" an artefact of the file.
4. **The ±1.3 margin is anchored on national nominal growth,** which is mostly inflation. It is too wide to be informative.

A new fact matters for point 5 of the request: Paper 1's Affinity files are byte-identical to the "frozen vintage." The draft's statement that Paper 1 used "an earlier vintage" is wrong (M1).

Recommendation: **revise before freezing.** There are 9 MUST-FIX and 9 SHOULD-FIX items.

---

## MUST-FIX

### M1. Correct the prior-contact disclosure. The vintage is the same, and the contact was narrower in counties but direct for the pre window.

- `sha256sum` on `analysis_study3/raw/oi/Affinity - County - Monthly.csv` gives `3d200d4a…858f`. That is identical to the add-on's `SHA256SUMS.txt` entry, and the daily file is identical too (`dd7818ef…6c2f`). Both were downloaded 2026-12-08 at 01:50Z.
  - The plan ("an earlier vintage") and `data_scoping.md` §3.4 ("whether that vintage matches this one was not checked") must say instead that **it is the same file.**
  - This makes the contamination more direct: the Dec 2021–Feb 2022 values seen in Paper 1 are exactly the values that enter Y1's pre window.
- `03_passthrough.py` inner-merges with Womply and keeps months ≤ 202202 before merging proxies. So exposure-linked contact covered **about 729 Womply-covered counties**, not all 1,972, for January 2020 to February 2022. `passthrough_panel.csv` (Paper 1 `clean/`) still holds that merged panel. Say all of this, and say that the monthly file in Paper 1's `raw/` holds data through 2026, so the post window was on disk next to the proxies. It was not merged; the script filters before the proxy merge.
- Fig. 3B plotted median spending for the high and low P1 terciles through February 2022. **State in the disclosure which tercile was higher at Dec 2021–Feb 2022, as shown in the published figure.** A reader needs to know whether the author already knew the sign of the pre-window gap, because under mean reversion that gap predicts the sign of Y1.

### M2. Replace or demote the confirmatory window. The Dec 2021–Feb 2022 → Jun–Aug 2023 change is contaminated, Omicron-distorted, CTC-distorted and seasonally fragile.

- **Contamination.** Y1 = post − pre, and the pre half was seen linked to the exposures (M1). "Measured from the end of the contact window" does not make it uncontaminated.
- **Omicron (Dec 2021–Jan 2022)** depressed in-person spending more in dense counties. That mechanically raises Y1 where proxies are low, a negative bias in β.
- **The CTC's last monthly payment was in December 2021,** inside the pre window. Its end lowers Jan–Feb 2022 spending where there are more children.
- **Seasonality.** Winter-to-summer comparisons rest on each county's 2019 seasonal factors. In resort, seasonal and agricultural counties (high P2 and P4), post-2020 shifts in seasonality appear as Y1.

**Concrete edit.** Make the confirmatory outcome a **same-season, out-of-contact change**:

\[ Y1^{*} = \bar\ell_{c,\text{Mar–Aug 2023}} - \bar\ell_{c,\text{Mar–Aug 2022}} \]

- Both halves lie after February 2022.
- Seasonal-factor error largely cancels.
- It avoids Omicron and the CTC.
- Six-month means further reduce noise.

Keep the draft's Y1 as a pre-specified secondary outcome, labelled "partly contaminated (pre window seen by tercile in Paper 1)," because it matches Paper 1's Feb 2022 → Aug 2023 window. If the author insists on keeping Y1 confirmatory, he must at minimum:

- (a) make RC5 (pre-level control) a co-reported main column, not a robustness row;
- (b) add RC11, which drops counties in the top decile of the 2019 seasonal-housing share (ACS B25004);
- (c) state in the abstract that half of the confirmatory difference was seen.

### M3. Do not use the undocumented monthly file as sole primary until it has passed outcome-only smoothing checks. The verdict rule must require agreement across both files for "not supported" and "equivalent," not only for "supported."

The draft itself records several warning signs:

- No documentation exists, and the commit history starts in 2026.
- The correlation with the documented file is only 0.67 in 2023.
- Median absolute differences are 3–7 log points, larger than the national Y1 (5.24) and 2.5–5 times the proposed margin.
- The panel is fully balanced from 2020 to 2026 for 1,972 counties, and includes a 1,693-resident county.

The documented masking rule (average daily spending of at least $70,000 in January 2019) makes coverage that small implausible unless values are modelled, pooled or shrunk. If small-county values are pulled toward state or national means, β under state FE is attenuated toward zero, and the TOST could "establish" equivalence spuriously.

**Concrete edits:**

1. **Outcome-only diagnostics before freezing.** These use spending alone, with no exposure. Report:
   - the within-county month-to-month SD of ℓ by 2019 population decile;
   - the share of county-months exactly equal to the state or national value;
   - the first-order autocorrelation of Δℓ by size decile;
   - the correlation between the two files by size decile.

   If the small-county monthly series are visibly smoother or more state-like, treat them as model-based and make the **documented daily/weekly file primary** (1,612 counties, 83.4% of population), with the monthly file as RC2.
2. **A symmetric verdict rule.** "Supported," "contrary" (negative, Holm p < .05) and "equivalent" each require the same qualitative result in RC2 (the other file) and RC10 (the 1,597 counties in both files). If the files disagree, the verdict is "file-dependent; inconclusive."
3. Before freezing, write to Opportunity Insights about the provenance and masking of the monthly file. Record the reply, or its absence, in the deviations log.

### M4. Remove the placebo from the verdict rule, and fix the rule's undefined cases.

- **P-Y is fully inside the contact window.** It runs Jan–Feb 2021 → Jun–Aug 2021, and the exposure-linked monthly spending for those months was in Paper 1's pass-through panel. Using it as a verdict condition lets an already-seen quantity decide the confirmatory verdict. Keep P-Y as a descriptive check, labelled contaminated.
- **"Not significant at 0.05 with the same sign" is unclear and perverse.** Same sign as what? And a rule requiring a placebo to be non-significant rewards noise.
- **Undefined cases.** The rule says "Mixed = H2 supported but H1 not," but "H2 supported" is never defined, and it does not say which robustness checks apply. Also undefined:
  - H1 positive with H2 significantly negative;
  - either test significantly negative.

**Concrete edit.** Use a four-way table: H1 and H2 each classified as positive, negative, equivalent (TOST) or inconclusive, with the same robustness conditions for each. Define the overall verdict from that table in advance.

### M5. Re-anchor the equivalence margin. ±1.3 log points per SD is uninformative and is tied to inflation, not to the substance.

- **25% of the national nominal change scales with the price level.** Had inflation been twice as high, the margin would double. Under M2's Y1*, the national nominal change is small, so the rule would produce a different and arbitrary margin. The "25% of national change" rule fitted Paper 2's tenure outcome; it does not carry over to nominal spending growth.
- **±1.3 per SD is large.** By the plan's own arithmetic it equals 43% of the national real decline. It is three times the national Q1–Q4 gap, and two to four times Paper 1's theory benchmark (0.34–0.68).

**Concrete edit.** Make the **primary margin ±0.68 log points per SD**, the upper end of Paper 1's own real-income cushioning benchmark with a card MPC of 1 or less. That is a substantive "smallest effect of interest." Report ±0.34 as strict and ±1.3 as lenient.

The plan says equivalence at the strict bound is "likely unreachable." That is a reason to report the result as "inconclusive," not to widen the primary margin.

### M6. Withdraw "state deflation changes nothing." Within-state inflation differed in ways correlated with the proxies.

The algebra is right: state- and region-level CPI drops out under state FE. But the substantive claim, that "the confirmatory results are identical in nominal and state-deflated terms" and so read as real, is misleading. In 2021–23, within-state price changes differed between rural and urban counties:

- **Rural areas:** fuel and vehicle shares are larger, and car-dependent commuting is more common.
- **Urban areas:** rent is a larger share.

The proxies are higher in rural counties, and fuel is in the card basket. A positive nominal β could therefore reflect higher local price growth rather than cushioning.

**Concrete edits:**

- (a) State in the plan that β is a **nominal** relative-growth association, not a real one.
- (b) Pre-specify RC12, which adds 2019 ACS commuting exposure (share driving alone and mean travel time, B08301/B08013) and the 2019 share of households with 2+ vehicles as proxies for fuel-price exposure. Read the result by sign and CI.
- (c) Interpret a positive β as cushioning only if it survives RC6 (metro, BEA deflator) and RC12.

### M7. Pre-specify the 2021–23 policy confounders as controls or checks. The plan currently leaves them as a list of limits.

The policy dates and facts below must be cited and fact-checked; the draft's own note says so.

- **Children and the CTC:** add the 2019 share under 18 (ACS B09001) as RC13. The CTC matters only for the draft's Y1, but child share also tracks school-related spending seasonality.
- **SNAP emergency allotments,** ending in early 2023, fall inside Y1*'s post window. Add the 2019 SNAP household share (ACS B22010) to RC13.
- **Social Security COLAs (January 2022 and January 2023)** raise nominal income in older counties. Share 65+ is already a linear control; also report RC13 with share 65+ in quintile dummies.
- **PPP:** keep it out of the main model, since it may be a channel, as the draft argues. Pre-specify RC14 with PPP dollars per 2019 employee (SBA loan-level FOIA data) as a "channel-blocking" check, so readers see how much of β runs through PPP.

### M8. Fix the exposure-timing problem in the secondary family, and settle the state proxy before freezing.

- **P5 (dollar stores) is measured from 2026 locations,** after the outcome window. Dollar-store entry responds to local income and spending, which is reverse causality. Remove P5 from the Holm secondary family and report it descriptively, labelled "exposure measured after outcome."
- **The state-level primary proxy is "to be confirmed."** A plan cannot be frozen with its exposure undetermined. Name it now from Paper 1's state plan.
- **State analysis: drop "Holm across 6 outcomes."** The draft calls the analysis exploratory with N ≤ 50. A multiplicity adjustment implies hypothesis tests the analysis cannot support. Report point estimates with HC3 95% CIs only.

### M9. Put the coverage-selection problem into the estimand, not just the limits.

Coverage rises steeply with county size (18% of counties under 10,000 residents), and the proxies are higher in small counties. The draft scales β by Paper 1's full-sample SD, but the covered sample's exposure SD will be compressed. Using Paper 1's SD while the identifying variation is narrower overstates precision about the full population of counties.

**Concrete edits:**

- (a) Make the add-on-sample SD the primary scaling, with Paper 1's SD as the comparison.
- (b) Define the estimand as "covered counties (about 94% of population)."
- (c) Pre-specify inverse-probability-of-coverage weights (logit of coverage on log population, RUCC, state and Paper 1's controls) as RC15. It is a robustness check, not exploratory; the coverage model uses no outcome.

---

## SHOULD-FIX

- **S1. Population weighting.** The question concerns residents' living standards, so the natural estimand is per resident. Keep unweighted as primary for comparability with Paper 1, but co-report RC1 in the main table, not only as a verdict condition. Report the Kish effective N under weights. In Paper 2, HB1 collapsed from 1.11 to 0.14 between weighted and unweighted, which shows how much this can matter.
- **S2. Mean reversion.** Measurement error in ℓ is large: the two files differ by 3–7 log points. Any change outcome regressed on an exposure correlated with county size will pick up differential noise. Report the change outcome alongside an ANCOVA form (post level on pre level and exposure). With noise, ANCOVA is the more efficient of the two.
- **S3. The per-card measure.** Since the March 2022 revision, the index is spending per active card. If card take-up or the provider mix shifted differently in rural counties during 2022–23, per-card growth reflects composition. Say this in the estimand sentence, and drop counties OI flags for structural breaks (if flagged in the file) as an extra check.
- **S4. Weekly/daily switch in RC2.** After June 5, 2022, the daily file is weekly, so the windows mix frequencies. Define month assignment explicitly (by week-end date) and require at least three observed weeks per month.
- **S5. Power.** An exposure-free power estimate is possible without breaking the contamination rule. Compute the cross-county SD of Y1* in the documented daily file, an outcome-only statistic, and assume a 0.3–0.5 R² from the controls. Report the implied MDE per SD for N ≈ 1,600–1,970 now. A post hoc MDE is less useful.
- **S6. Holm with correlated proxies.** P1 and P2 are positively correlated, so Holm over two tests is conservative. That is acceptable, but say so, and report the wild-bootstrap (Webb) p-values for both tests in the main table.
- **S7. Inference.** With 50 clusters of very uneven size (DE 3 counties, TX 138), report the CR2/Bell–McCaffrey or the wild-bootstrap p-value as a co-primary check. Add Conley at 400 km, since card-spending shocks such as fuel and regional prices are spatially broad.
- **S8. RC5.** Controlling for the pre-window level conditions on a contaminated, possibly post-exposure quantity: 2020–21 recovery could itself be shaped by local ownership. Label it "conditional on 2021–22 level (may absorb a channel)."
- **S9. Housekeeping.**
  - The plan cites `paper1/replication/...` paths, but the files are at `lme_paper/analysis_study3/...`. Use the paths that exist.
  - Download CUUR0000SA0 before freezing, as planned.
  - Fact-check and cite every policy date (EIP, CTC, UI, SNAP EA, COLA) in the confounding section.
  - Record whether the monthly file includes OI's provisional flag for any 2022–23 month in the frozen vintage.

## Answers to the six points raised

1. **County data have total spending only.** The draft handles this correctly. The state analysis should report CIs only, without Holm, and its proxy must be named before freezing (M8).
2. **Monthly vs daily file.** Do not freeze the monthly file as sole primary until it passes outcome-only smoothing checks. Make the verdict rule symmetric across both files (M3). If the checks show model-based small-county values, make the documented daily file primary.
3. **Y1, H1 = P1, H2 = P2, Holm over 2.** The Holm family is fine. The window is not: switch to the out-of-contact, same-season Y1* (Mar–Aug 2022 → Mar–Aug 2023) and demote the draft Y1 (M2). Fix the verdict rule (M4).
4. **±1.3 margin.** Too wide, and tied to inflation. Use ±0.68 as primary, with ±0.34 strict and ±1.3 lenient (M5).
5. **Prior contact.** The vintage is identical, not earlier. Contact covered about 729 counties and included the pre window. Disclose the tercile gap shown in Fig. 3B (M1). Remove the contaminated placebo from the verdict (M4).
6. **Deflation and confounding.** Withdraw the "real = nominal under state FE" reading, because within-state rural fuel and vehicle inflation is a confounder. Add RC12–RC14 for commuting, children, SNAP, COLA and PPP (M6–M7).
