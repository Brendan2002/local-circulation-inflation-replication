# Paper 2 — Results audit

Auditor: anonymous referee (/root/peer_referee). Date: 2026-12-07 (EST).

Files reviewed:
- `analysis_plan_v3_FROZEN.md` (byte-identical to GitHub commit `7228a15`, committed 2026-12-08 03:51:56Z; verified by diff against the GitHub copy);
- `DEVIATIONS.md`;
- `analysis/results.md` and `analysis/results_narrative.md`;
- `analysis/output/*`;
- `analysis/scripts/00–06` and `estlib.py`;
- the GitHub commit history of `Brendan2002/local-circulation-inflation-replication`.

The audit wrote nothing to `analysis/output/`. Its re-run scripts live outside the project (`/tmp/audit/rerun.py`, `sens.py`, `miss.py`); they read `analysis/clean/frame_bea.csv` and call the project's own `estlib.py`.

## Verdict

- **The numbers reproduce.** HA1, HB1, Holm, TOST and N are all reproduced exactly, and an independent statsmodels implementation agrees to six decimals.
- **No results-driven change to a confirmatory specification was found.** However, the log's timing claims cannot be verified, and one pre-merge deviation (D10) rests on a factually wrong rationale and matters a great deal for HB1.
- **The narrative is mostly careful,** but it overclaims in four places and misstates two descriptive results.
- There are 7 MUST-FIX items, 7 SHOULD-FIX items and 4 OPTIONAL items.

---

## 1. Reproduction of the confirmatory family

Both models were re-run from `frame_bea.csv` with CT excluded and the exact control lists from `04_estimate.py`: WLS with pop07 weights, state fixed effects, CR1 standard errors clustered by state, and t(G−1) p-values.

| | Reported | Reproduced (`estlib`) | Independent (statsmodels WLS, cluster) |
|---|---|---|---|
| HA1 β (per SD of E1, SD = 5.228) | 0.684 | 0.684033 | 0.684032 |
| HA1 SE | 0.165 | 0.165092 | 0.165090 |
| HA1 p / Holm p | 0.000135 / 0.00027 | 0.000135 / 0.000270 | — |
| HA1 90% CI; TOST ±0.5 | 0.407–0.961; p = 0.865, not equivalent | identical | — |
| HA1 N, clusters | 3,091, 50 | 3,091, 50 | 3,091 |
| HB1 β (per SD of E2, SD = 3.630) | 1.109 | 1.109272 | 1.109271 |
| HB1 SE | 0.305 | 0.304860 | 0.304861 |
| HB1 p / Holm p | 0.000659 / 0.000659 | 0.000659 / 0.000659 | — |
| HB1 90% CI; TOST ±0.5; ±1.0 | 0.598–1.620; p = 0.974; p = 0.639, neither equivalent | identical | — |
| HB1 N, clusters | 3,055, 50 | 3,055, 50 | 3,055 |

**Other checks.**

- **Holm on wild-bootstrap p-values.** Using the bootstrap p-values (0.0103 and 0.0249) instead, the Holm-adjusted values are 0.021 and 0.025. Both tests still pass at a family-wise α of 0.05.
- **TOST implementation.** `estlib.tost` uses the 90% CI and the maximum of the two one-sided p-values, which matches the plan.
- **Holm implementation.** `estlib.holm` is the standard step-down procedure with monotonicity enforced.
- **Oster formula.** It matches Oster's closed-form approximation (see S3).
- **HB1 N.** The 47 units lost from 3,102 non-CT units are mostly small counties: QCEW suppression removes 22 and an empty Bartik removes 19, overlapping. This is more than the plan's "12–14 suppressed rows." Update the expected-N statement.

## 2. Audit-only diagnostics (exploratory; not for the paper unless logged as deviations)

These were run only to gauge how much the deviations and the weighting matter. They are not results of the paper.

| HB1 variant (pop-weighted, all other controls as primary) | β | SE | N |
|---|---|---|---|
| Primary | 1.109 | 0.305 | 3,055 |
| Without the three QCEW suppression dummies (D16) | 1.101 | 0.295 | 3,055 |
| Without the 2007 industry shares and dummies | 0.994 | 0.265 | 3,055 |
| SD defined as the pop-weighted SD (D9 alternative; SD = 2.89) | 0.883 | 0.243 | 3,055 |
| **+ ln 2007 QCEW private employment (a baseline-level analog; see D10)** | **−0.034** | 0.437 | 3,055 |
| Drop the 10 most populous counties | 0.484 | 0.268 | 3,045 |
| Top-50 CBSA counties only | 1.890 | 0.407 | 402 |

| Weight concentration (HB1 sample) | Value |
|---|---|
| Population share of the 402 top-50-CBSA units | 53.8% |
| Kish effective sample size under pop07 weights | ≈ 276 (of 3,055) |
| Weight share of the 10 largest counties | 12.7% |

| HA1 variant | β | SE |
|---|---|---|
| SD defined as the pop-weighted SD (SD = 4.40) | 0.575 | 0.139 |

Under either SD definition the TOST conclusions do not change. HA1 at 0.575 is still not equivalent at ±0.5, and HB1 at 0.883 is not equivalent at ±0.5 or ±1.0.

---

## 3. Deviations D1–D31 against the plan

Key: **C** = changes a confirmatory estimate, SE or test. **Timing** = what the log claims about when the entry was written and whether that can be verified.

Some general facts frame the table:

- `DEVIATIONS.md` has one modification time, 04:23:09Z, and was never committed to GitHub before estimation. No individual entry carries a timestamp.
- The log says D1–D14 were written before any merge. The header of section C says D8–D31 were all "fixed before any merge." D29 and D30, however, quote estimates.
- None of D15–D31 states whether results had been seen, although the log's own header promises that later entries will say so.

| # | Matches plan? | C? | Results-driven risk | Assessment |
|---|---|---|---|---|
| D1 1990 tenure from STF1C, not NHGIS | Same tabulation, different distributor | No (placebo P-A only) | None | Acceptable |
| D2 2000 SF1 from the national file, not the API | Same table | No (IV, placebo) | None | Acceptable |
| D3 sources of the 2000 controls | The plan named none | **Yes** (both) | Low | Acceptable. State that the ERS bachelor's share is Census 2000 SF3. |
| D4 2010 land area for 2007 density | Minor | **Yes** (both) | None | Acceptable |
| D5 top-50 CBSA ranking | Resolved | No | None | The code uses the Nov-2007 delineation (`list3.xls`), so the "otherwise 2020" fallback was not used. Update D5 to say so. |
| D6 CZ file address | Same file | Inference variant only | None | Acceptable |
| D7 EIA shapefile | As planned | Robustness only | None | Acceptable |
| D8 primary SE = CR1 by state, t(G−1) | The plan names state-clustered SEs only for TOST; Holm's basis is unstated | **Yes** (p, Holm) | Low | A defensible reading. Report Holm on the bootstrap p-values as well (both pass; §1). |
| D9 per-SD = unweighted SD in each sample | The plan is silent | **Yes** (scale of β and the meaning of the per-SD TOST margin) | Low | Defensible, but the margins are per SD, so the choice moves the TOST reading. Report β per 10 points next to the margins per 10 points in T1, and the pop-weighted-SD version (§2). |
| **D10 no baseline-outcome control in Study B** | **Departs from the plan text.** The plan says Study B controls are "the same as Study A," and Study A includes "the baseline level of the outcome." | **Yes** (HB1) | Not results-driven if the timing claim holds, but **the stated rationale is false** | The log says a 2007 employment level "is collinear with log pop." It is not: r(ln QCEW private emp 2007, ln pop 2007) = 0.971, and the model estimates without trouble. Adding it moves HB1 from 1.11 to −0.03 (§2). MUST-FIX M2. |
| D11 Conley, wild bootstrap, two-way details | Implementation choices | Inference variants | Low | Acceptable. The Conley SE uses a uniform kernel with no small-sample correction beyond n/(n−k); say so. |
| D12 Oster closed-form approximation | The plan said "δ … and bias-adjusted β" without naming an estimator | No (robustness) | Low | The approximation can be poor when β moves away from zero as controls are added (HB1). Also report the exact δ (psacalc-equivalent). SHOULD-FIX S3. |
| D13 peak-to-trough definition | Faithful | Robustness | Low | Acceptable |
| D14 B3 truncation | Faithful | Robustness | None | Acceptable. Note that B3's N is 1,072, so the comparison with HB1 is across samples. |
| D15 Bartik construction (normalized over disclosed cells; zero weight if undisclosed) | Fills plan gaps | **Yes** (HB1) | Not results-driven (a construction step) | The normalization drops 19 small counties with no disclosed cells. Report HB1 with un-normalized shares as a check. |
| D16 suppressed sector cells set to 0, plus three suppression dummies | Adds three regressors not in the plan | **Yes** (HB1, slightly: 1.109 vs 1.101 without them) | Low | Acceptable for HB1. For the energy rule, though, 1,336 of 3,102 units have a suppressed 2007 mining cell, all treated as "not >5%," so the energy-county drop is under-inclusive. SHOULD-FIX S4. |
| D17 sector-swing flag adds a ≥5%-of-employment condition | **Changes a pre-stated rule** after counting flags in QCEW sector changes for 2007–10, which are components of the outcome | Robustness only | Moderate (outcome data were inspected, though not against exposure) | Even modified, the rule flags 1,566 of 3,102 units (50%), so the "drop flagged counties" check discards half the sample. Disclose that sector-level outcome changes were inspected, and report the original rule too. |
| D18 VA aggregation; HPI weighted by occupied units | Fills plan gaps | **Yes** (both) | None | Acceptable. The unaggregated scheme gives 0.69 / 1.00. |
| D19 Alaska splits; FIPS recodes | Data necessity | **Yes** (both, through N) | None | Acceptable |
| D20 B2 merge counts | Data revision | Secondary only | None | Acceptable |
| D21 B25079 coverage | Data limit | Companion only | None | Acceptable |
| D22 sources of population and % 65+ | Fills a gap | **Yes** (both, through the pct65_07 control and the weights) | None | Acceptable |
| D23 IRS "capitalization" = Δln income per return | Mathematically correct: a single national yield cancels in log changes | Descriptive only | None | The label "capitalized" in T6 is misleading because nothing was capitalized. Rename it (S6). |
| D24 CT rebuilt from towns, not tracts | Better than planned | Appendix only | None | Acceptable |
| D25 placebo controls | The plan is silent | No (placebos) | Low | **Bad-control problem in the placebos.** P-A (1990→2000) and P-B (2002→06) condition on 2007 covariates and on HPI growth for 2000–06, which overlaps P-B's outcome window and comes after P-A's. SHOULD-FIX S2. |
| D26 gig outcome per 100 residents | Fills a gap | Robustness | None | Acceptable |
| D27 ×100 units for log outcomes | Faithful | Secondary | None | Acceptable |
| D28 no p-values for robustness rows; BH not computed | The plan says "may" | No | None | Acceptable |
| D29 explanation of the residualized exposure | Explanation only | No | Written after results (it quotes β) | The algebra is correct: by the FWL theorem, the per-point β is identical. Label the entry as written after results. |
| D30 Figure 3 added | An addition | No | Written after results | Label it exploratory and post-results. |
| D31 halfway note | Process only | No | None | Not a deviation from the plan. Move it to the process log. |

**Undocumented departures (they belong in the log):**

- **U1. Merge before registration.** The plan's step order is: register on OSF, commit, then "merge outcomes with exposures and estimate." The combined exposure-and-outcome frames (`frame_bea.csv` and `frame_county2007.csv`) were first built before the 04:14Z pause, which was before the OSF submission. The GitHub commit of the plan (03:51:56Z) does predate the merge. Estimation ran at about 04:20Z, roughly one minute after the OSF link was committed (04:18:38Z), while the OSF approval window was still pending. No estimate predates either record, but the step order was not followed, and the README sentence "before any outcome data were merged" is inaccurate for OSF.
- **U2. The plan's "Reporting: β with and without Bartik in the main table" was not followed.** The without-Bartik row appears only in T3. Move it into T1.
- **U3. HB1's N exceeds the plan's suppression expectation** (§1).
- **U4. Script history can't be verified.** `04_estimate.py` was last modified at 04:20:48Z and the outputs were written at 04:20:54Z. Nothing records whether the script ran more than once, or with what edits. The claim "No specification was changed after results were seen" therefore rests on the author's word.

---

## 4. Does `results_narrative.md` overclaim?

**What is done well:**

- The non-causal disclaimer and the size-is-not-ownership disclaimer are at the top.
- HB1's fragility is reported candidly.
- The secondary results in the unfavourable direction are given equal prominence.
- Appendix C wording follows the framing rule.

**Problems:**

1. **"The estimate is positive and not negligible by the pre-set standard" (HA1).** This is wrong. Failing TOST means effects of ±0.5 pp cannot be ruled out. It does not show that the effect exceeds 0.5 pp. The 90% CI lower bound (0.41) is below the margin, so a minimum-effect test against +0.5 also fails. "Lies mostly above the margin" is a descriptive spin that invites the wrong inference. (For HB1 the 90% CI does lie entirely above +0.5, but not above the lenient +1.0, and only in the fragile primary specification.)
2. **"Homeownership change more favourably."** This is normative. The facts are that homeownership fell nationally (−2.07 pp) and fell less in high-E1 counties. The same counties aged faster (Δ % 65+: +0.52 pp per SD, T6), and older households own at higher rates. On owner-occupied units per adult the estimate halves, to 0.34. Exits rose and business applications fell in the same counties. A compositional reading (an ageing, slower-growing population) fits the whole pattern at least as well as asset building. The narrative must name this rival explanation next to HA1, not just list % 65+ among the descriptives.
3. **"HA1 is fairly stable."** It is stable under the pop-weighted, baseline-controlled specification. But two of the three variants that drop the baseline-level treatment collapse when unweighted (0.22, CI includes zero; IV 0.30). And on the 2015→22 sub-window E1 itself gives 0.13 (CI −0.25 to 0.50), so the association does not appear in the later period. Say that the association is concentrated in the earlier part of the window and depends on how the baseline level is handled.
4. **HB1's headline sentence** ("Counties with a higher share … lost less private employment") states a general county regularity. It holds only per resident (pop-weighted), with a Kish effective N of about 276 and 54% of the weight in the top-50 CBSAs. It does not hold unweighted, outside the top-50 CBSAs, peak-to-trough, or (audit diagnostic) once 2007 private-employment size is controlled. The qualifier belongs in the headline sentence, not three paragraphs below it.
5. **Oster for HB1.** The narrative omits the bias-adjusted β at δ = 1, which is 2.00 (T5). It should state plainly that the coefficient more than doubles when market-size and industry controls are added (0.46 → 1.11). That makes HB1 a control-dependent estimate, which is the opposite of reassurance.
6. **Placebos.** "Neither pre-period placebo shows the exposure predicting the outcome" is true for the point estimates. But P-B's 95% CI (−2.40 to 1.12) contains the HB1 estimate (1.11), so P-B cannot rule out a pre-trend as large as the main effect. Both placebos also include post-window controls (D25).
7. **Descriptive misstatements.**
   - **Opportunity Insights, "near-zero."** kfr_p25 β = 0.019 per SD, against a county SD of 0.062 (0.042 pop-weighted), which is 0.3–0.44 SD. EC β = 0.037 against an SD of 0.177, about 0.2 SD. Both CIs exclude zero. These are modest positive associations, not near-zero ones.
   - **"A slightly weaker 2006–09 house-price path."** β = −0.22 with a CI of −2.79 to 2.34. That is uninformative, not "slightly weaker."
   - **Dividends and interest.** The narrative reports their growth without repeating the reason the plan demoted the measure: the 2007 and 2022 IRS compilations are not comparable, and 2007 coverage (95–98%) can vary by county. The measure is also "per return," and the composition of filers shifts with ageing.
8. **The title.** "Does Local Ownership Build Community Wealth?" is kept by plan decision. Given the results, the narrative should say that the evidence does not speak to ownership or to wealth: the measures are firm size, tenure and descriptive income only.

---

## MUST-FIX

- **M1. Correct the HA1 TOST sentence** (narrative, HA1 bullet 3). Replace it with: "The 90% CI (0.41–0.96) includes the +0.5 pp margin, so the data neither rule out effects of ±0.5 pp nor show an effect larger than 0.5 pp; by the plan's equivalence rule the result is inconclusive about magnitude, though positive."
- **M2. Fix D10.**
  - Correct the rationale: the two variables are not collinear (r = 0.97).
  - State plainly that the plan text called for a baseline-level control in Study B and that D10 departs from it.
  - Add, as a logged post-results robustness variant, HB1 with ln 2007 QCEW private employment (equivalently, the 2007 employment/population ratio), and report it in T3 and in the narrative. In the audit run it gives β = −0.03 (SE 0.44).
  - Do not substitute it for the confirmatory model.
- **M3. Rewrite the HB1 headline** to carry its scope. Suggested: "In population-weighted (per-resident) estimates, counties with a higher share of establishments under 20 employees lost less private employment 2007–10 (β = 1.11 pp per SD). The association is driven by the largest metropolitan counties (54% of the weight; effective N ≈ 276). It is near zero unweighted (0.14), outside the top-50 CBSAs (−0.01) and peak-to-trough (0.15–0.18)." Add the Oster β* at δ = 1 (2.00) and say that the coefficient depends on the controls.
- **M4. Name the rival explanation next to HA1:** differential ageing and composition. Cite the T6 % 65+ result and the per-adult outcome (0.34). Drop "more favourably" and say "declined less." In the bottom line, describe the pattern (less decline in homeownership, more ageing, more exits, fewer business applications) without valence.
- **M5. Fix the descriptive misstatements** in point 7 of §4:
  - Opportunity Insights: "modest positive associations, about 0.2–0.4 SD of the outcome per SD of E1";
  - HPI 2006–09: "no informative association";
  - dividends and interest: add the non-comparability caveat.
- **M6. Make the deviations log truthful about timing.**
  - Remove the section C header claim "fixed before any merge" for D15–D31, or state each entry's status.
  - Mark D29 and D30 as written after results.
  - Add U1 (merge before the OSF submission), U2 (the without-Bartik row not in T1), U3 (HB1's N) and U4 (no run history).
  - Record the exact OSF submission timestamp. "About 23:20 EST" (04:20Z) is later than the logged resume at 04:18:47Z and the OSF-link commit at 04:18:38Z.
  - Correct the README sentence on merging.
- **M7. Make the "no specification changed after results" claim checkable.**
  - Commit `analysis/scripts/`, `DEVIATIONS.md`, `analysis/clean/build_report.json` and `analysis/output/` to the replication repository now, with a note that no earlier commit exists.
  - In the paper, state that the log was compiled at 04:23Z, after estimation, from contemporaneous notes, and that the only externally time-stamped pre-estimation records are commit `7228a15` and the national margins file (local modification time 03:57Z).
  - Do not describe D1–D14 as verifiably pre-merge.

## SHOULD-FIX

- **S1.** Move the "without Bartik" HB1 row into T1, as the plan requires, and add β per 10 points next to the margins per 10 points.
- **S2.** Re-run both placebos with controls dated no later than the start of each window (1990/2000 values for P-A; 2000–02 values and HPI growth 1995–2001 for P-B) or with minimal controls. Report that P-B cannot exclude a pre-trend the size of HB1.
- **S3.** Report the exact Oster δ (solve the cubic, as psacalc does) alongside the approximation, and β* at δ = 1 for both studies in the narrative.
- **S4.** Repair the energy rule for suppressed mining cells: 1,336 units are treated as "not >5%." Use CBP 2007 NAICS 21 employment ranges or BEA CAEMP25N line 200 to classify them, and re-run the energy-drop rows.
- **S5.** Disclose that D17 was set after counting sector-level 2007–10 changes, which are outcome components. Report the check under both the original and the modified rule. Note that the modified rule still drops 50% of units.
- **S6.** Rename the T6 IRS rows "Δln dividends (interest) per return" and drop "capitalized = same up to a constant" from the label. Keep the explanation in D23.
- **S7.** Report Holm on the wild-bootstrap p-values (0.021 and 0.025) as an inference variant in T1, since the plan lists bootstrap p-values "for the two confirmatory tests."

## OPTIONAL

- **O1.** A figure of the HB1 β under leave-one-CBSA-out within the top 50, to show which metros carry it.
- **O2.** For the Appendix C ≥3 indicators, report the raw difference rather than "per SD of a binary"; the per-SD scale is hard to read.
- **O3.** Report HA1 with the 2007 % 65+ interacted with RUCC, or by age-standardized tenure, if ACS age-by-tenure tables (B25007) are available. Label it exploratory.
- **O4.** Update the plan's expected-N wording and D5's "otherwise the 2020 list" fallback. The Nov-2007 delineation was used.
