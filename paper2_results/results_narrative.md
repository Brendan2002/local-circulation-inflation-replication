# Paper 2 — Results in plain English

This document reports Studies A and B, run as specified in the frozen plan (`analysis_plan_v3_FROZEN.md`, GitHub commit 7228a15; OSF registration https://osf.io/yxkvr). Every number below appears in `results.md` and `output/*.csv`. Every departure from the plan is logged in `../DEVIATIONS.md`. This version applies the referee audit's must-fixes M1–M7 (`results_audit.md`).

**What these results can and cannot say.**
- These are cross-county associations, conditional on controls and state fixed effects (plus, in Study A, the baseline level). They are not causal estimates.
- The exposures measure local firm-size structure:
  - E1 is the share of establishments belonging to firms with fewer than 500 employees (SUSB 2008).
  - E2 is the share of establishments with fewer than 20 employees (CBP 2007).
- Firm size is a proxy for local or independent ownership, not a measure of it.
- The paper's title question ("Does Local Ownership Build Community Wealth?") is kept by plan decision. The evidence speaks to neither ownership nor wealth. It covers firm size, tenure, employment and descriptive income measures only.

## Confirmatory results (Holm family of two)

### HA1: homeownership

**Headline.** Homeownership fell nationally between 2005–09 and 2018–22 (−2.07 pp). It declined less in counties with a higher small-firm establishment share in 2008.
- One SD of E1 (5.2 points) is associated with a 0.68 pp smaller decline in the homeownership rate (SE 0.17; Holm p = 0.0003).
- The sample is 3,091 county units in 50 state clusters.
- The wild-cluster bootstrap (p = 0.010), two-way state × commuting-zone SEs, and Conley SEs at 100–400 km all agree.

**Magnitude.** The result is positive and statistically significant, but its size is uncertain.
- Equivalence to zero is not shown: the TOST test at ±0.5 pp fails.
- An effect larger than 0.5 pp is not shown either. The 90% CI (0.41–0.96) includes the +0.5 pp margin.
- By the plan's equivalence rule, the result is therefore inconclusive about magnitude, though positive.

**Rival explanation: ageing and composition.** The same counties also changed in other ways:
- They aged faster: the share of residents aged 65+ rose 0.52 pp more per SD of E1 (T6). Older households own their homes at higher rates.
- Measured as owner-occupied units per adult, the estimate roughly halves, to 0.34.
- Establishment exits rose more there, and business applications grew less (see the secondary outcomes).

An ageing, slower-growing population explains this whole pattern at least as well as asset building does. The data do not distinguish the two.

**Stability.** HA1 is stable within the population-weighted, baseline-controlled specification. It holds unweighted, after dropping the 50 largest metros, after dropping energy counties, with inverse-variance weights, with E2 or E1-pre as the exposure, over the 2019–23 window, and in the Saiz subsample.

It depends on how the baseline level is handled:
- Without the baseline level and unweighted, the estimate is 0.22 (CI includes zero).
- With the baseline instrumented by 2000 tenure and unweighted, it is 0.30 (CI 0.02 to 0.57).

It is concentrated in the earlier part of the window:
- On the later window (2011–15 → 2018–22), E1 gives 0.13 (CI −0.25 to 0.50), and Paper 1's retail measure gives 0.03 (CI −0.32 to 0.39).
- The nonemployer exposure E3 gives 0.32 (CI includes zero).

**Oster bound.** Selection on unobservables would need to be about twice as strong as selection on observables to explain the estimate away (δ ≈ 2.0). At δ = 1 the bias-adjusted β is 0.34.

### HB1: employment in the Great Recession (not robust)

**Headline.** In population-weighted estimates, which describe the average resident rather than the average county, counties with a higher share of establishments under 20 employees lost less private employment from 2007 to 2010.
- One SD of E2 (3.6 points) is associated with a 1.11 pp smaller percentage decline (SE 0.31; Holm p = 0.0007; N = 3,055; wild bootstrap p = 0.025).

**The largest metropolitan counties drive this association.**
- The top-50 CBSAs carry 54% of the regression weight.
- The Kish effective sample size is about 276 of 3,055.

The association is near zero in each of these variants:
- unweighted: 0.14 (CI −0.48 to 0.75);
- outside the top-50 CBSAs: −0.01 (CI −0.49 to 0.46);
- measured peak-to-trough: 0.15–0.18.

**Equivalence test.** TOST fails at both ±0.5 and the lenient ±1.0.

**The coefficient depends on the controls.** It more than doubles, from 0.46 to 1.11, when market-size and industry controls are added. The Oster δ is therefore negative (−1.24), and the bias-adjusted β at δ = 1 is 2.00. Rather than reassuring, this is a sign of a control-dependent estimate.

**Post-hoc check (not part of the confirmatory family).** The plan said Study B uses "the same controls as Study A," which include a baseline level. Deviation D10 omitted a baseline-level control on the stated ground that 2007 employment is collinear with log population. That ground is false: the correlation is 0.97, and the model estimates without difficulty (D32).
- Adding ln 2007 private employment as a baseline-level analog gives β = −0.03 (SE 0.44; CI −0.91 to 0.84).
- Adding 2007 private employment per 100 residents gives 0.35 (SE 0.39).

These checks were run after the results and the audit, and they do not replace the confirmatory estimate. Read together with the weighting and metro results, **HB1 is not robust.**

## Placebos

Neither pre-period placebo point estimate suggests the exposure predicted the outcome before the period of interest:
- **Homeownership change 1990→2000:** β = −0.06 (p = 0.70).
- **Employment change 2002→06:** β = −0.64 (p = 0.47).

These placebos are weak tests:
- The 95% CI for the employment placebo (−2.40 to 1.12) contains the HB1 estimate, so it cannot rule out a pre-trend as large as the main effect.
- Both placebos condition on some controls dated after their outcome windows (D25).

## Secondary outcomes (Holm within study)

### Study A

- **Proprietors' income (H2a):** not significant (β = 13.2 IHS points ×100; SE 9.1; Holm p = 0.15). The CI is wide.
- **Proprietors' share of employment, 2007–14:** grew more in high-E1 counties (+0.48 pp; Holm p < 0.001).
- **Establishment exit rate, 2007–19:** rose relatively more in high-E1 counties (+0.39 pp; Holm p < 0.001). The 90% CI lies inside the pre-set ±0.51 pp margin, so the difference is statistically nonzero but small by the plan's standard.
- **Business applications, 2007–22:** grew less in high-E1 counties (−7.0 log points ×100; Holm p < 0.001).

### Study B

Neither outcome is significant, and neither is equivalent to zero, so both are inconclusive:
- Recovery 2010–14: β = 0.46 (Holm p = 0.39).
- Community-bank branch density as the exposure: β = 0.51 (Holm p = 0.39).

## Descriptives and Appendix C (no tests)

- **IRS dividends and interest per return:** grew more in high-E1 counties, with β of +8.4 and +5.1 (×100 log points). This measure was demoted to descriptive status because the 2007 and 2022 IRS county compilations are not comparable: 2007 covers about 95–98% of returns, and that coverage can vary by county. Per-return measures also shift with the ageing composition of filers. These numbers should not be read as evidence of wealth building.
- **Share of residents aged 65+:** rose 0.52 pp more per SD of E1.
- **House prices, 2006–09 (FHFA):** no informative association (β = −0.22; CI −2.79 to 2.34).
- **Opportunity Insights measures:** modest positive cross-sectional associations, about 0.2–0.4 SD of the outcome per SD of E1:
  - economic connectedness: 0.037 against a county SD of 0.18;
  - kfr_p25: 0.019 against a county SD of 0.062.
- **Exposure persistence:** high. The correlation is 0.87 for E2 (2007 vs 2022) and 0.92 for E1 (2008 vs 2014).
- **Appendix C:** reports the presence and density of consumer-lending, liquor, drinking, gambling, banking and credit-union establishments. These counts measure presence, not practices or harm.

## Bottom line

Both confirmatory associations are positive and survive Holm correction, but neither is shown to be equivalent to zero or larger than its margin.

In counties with a higher small-firm establishment share:
- homeownership declined less;
- the population aged more;
- establishment exits rose more;
- business applications grew less.

The recession-employment association holds only per resident. It is carried by the largest metros, it disappears peak-to-trough, and it disappears once 2007 employment size is controlled post hoc.

Nothing here identifies a causal effect of local ownership.
