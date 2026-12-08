# Study 2 (county) and Study 1 (state) — post-hoc revision analyses

**Every analysis in this file is POST-HOC robustness, written in response to the referee report (comments 3.1d, 3.2a/e, 3.4a–d, 3.5a, 3.6b, 3.7b). None of it was pre-specified, and none of it changes the pre-registered verdicts.**

- Study 2 primary: **not supported**.
- Study 1: mixed to weakly unsupportive.
- Study 3 primary: fails; the rule-based verdict is "mixed" (weak).

Code is in `revision/scripts/r00–r04`, outputs in `revision/output/`, and the full tables are below the narrative.

## Status of the analysis plans (timestamp note)

The Study 2 analysis plan (`analysis_county/PREREGISTRATION.md`) and the Study 3 plan (`analysis_study3/PREREGISTRATION.md`) are **local, time-stamped files written before estimation**. They were **not registered with a public registry** (no OSF, AsPredicted or AEA entry). The project is not under version control, so no git commit hash exists. Last-modified times from the file system (UTC, 2026-12-08):

| File | mtime (UTC) | Role |
|---|---|---|
| `analysis_county/PREREGISTRATION.md` | 01:19:57 | Study 2 plan, final edit = Amendment 1 |
| `analysis_county/clean/county_analysis_dataset.csv` | 01:22:53 | first merge of outcomes with proxies |
| `analysis_county/scripts/02_analysis.py` | 01:23:23 | first estimation |
| `analysis_study3/PREREGISTRATION.md` | 01:52:41 | Study 3 plan, a one-line date fix right after writing |
| `analysis_study3/scripts/01_build_dataset.py` | 01:53:02 | first merge of outcomes with proxies |
| `analysis_study3/scripts/02_analysis.py` | 01:53:24 | first estimation |
| `analysis/scripts/03_analysis.py` (Study 1) | 01:08:31 | no separate Study 1 plan file exists |

Limits of what these timestamps show:
- mtimes record the *last* modification, so they show ordering but are not third-party verifiable.
- The gaps are minutes, which is exactly the referee's concern.
- For Study 1 there is **no** dated plan document, so the claim that "S4 was designated primary before estimation" cannot be documented and should be dropped or softened in the paper.

**Recommended wording:** "pre-specified analysis plan (written before estimation; not publicly registered)".

## (a) Smallest effect size of interest and TOST equivalence tests

**Theory-derived SESOI (Table R1).** The derivation uses the multiplier logic \(k = 1/(1-r)\):
- **Retention shares.** Take the advocacy retention shares at face value: \(r = 0.48\) for independents and \(0.14\) for chains. This is a generous upper bound.
- **Spending mapping.** Assume, generously, that the local-retail establishment share equals the local share of retail spending.
- **Effect of 1 SD.** One SD of local retail ownership (12.7 pp) raises blended retention by 0.043. Local income generated per extra dollar of spending, \(r/(1-r)\), rises by 0.117.
- **Real-income cushion.** CPI-U rose 11.7 log points between 2021 and 2023 (annual averages, FRED CPIAUCSL). Suppose 25% / 35% / 50% of household income is spent at local-retail-type establishments (an explicit assumption). The implied real-income cushion per SD is then **0.34 / 0.48 / 0.68 log points** (×100).

**Delinquency translation.** Within states, a 1-log-point (×100) higher median household income is associated with a 0.022 pp lower February 2022 delinquency level (cross-sectional semi-elasticity). The theory-implied effect on Δ delinquency is therefore **about 0.01 pp per SD**. That is 0.005 SD of the outcome. It is 5–20 times smaller than the design's minimum detectable effect (80% power: 0.07 pp/SD in the population-weighted R4 to 0.21 pp/SD in the main specification), and smaller than a quarter of the half-width of even the narrowest 90% CI (±0.044 pp).

**What the TOST tests show (Table R2):**
- **The theory-implied delinquency effect is far below what the county design can resolve.** No specification can establish equivalence at ±0.01 pp; every TOST p is above 0.5. Read correctly, the Study 2 null is **uninformative about the multiplier mechanism at advocacy magnitudes**. It can only speak to much larger "cushioning" effects.
- **Conventional SESOI of ±0.1 SD (±0.19 pp):**
  - Equivalence is established for the composite in all three samples (main, population-weighted R4, R5 pop ≥ 10,000).
  - It is also established for the primary proxy in R4 and R5.
  - It is **not** established for the primary proxy in the main specification: TOST p = 0.22, 90% CI [0.008, 0.257]. The upper (harmful-direction) bound exceeds 0.19.
  - On the protective side, every 90% lower bound across samples and proxy versions is above −0.15 pp/SD. The most negative is −0.146, for the employment-weighted proxy in R4.
  - **Revised precision statement:** across main/R4/R5, a protective association larger than about 0.15 pp per SD (≈0.08 SD; ≈9% of the mean rise) lies outside the 90% CI. The earlier "−0.013" bound held only for the unweighted all-county specification and should be dropped.
- **Study 3 income outcome (QCEW private wage growth 2021→23), SESOI in log points:**
  - Point estimates are about the theory-implied size: primary 0.35, composite 0.46.
  - The composite's 90% CI [0.10, 0.83] excludes zero and contains all three theory values.
  - Equivalence (effect smaller than the theory value) can be established only against the high bound, or in the employment-weighted sample where the primary is −0.07.
  - **Conclusion:** the income data are *consistent with* an effect of about the size the advocacy multipliers imply. That effect is half a log point of wages on about 12 points of inflation, and it implies a negligible change in distress.

## (b) Wild-cluster bootstrap and Conley SEs (Table R3)

**Wild-cluster restricted bootstrap (WCR, Webb 6-point weights, 1,999 reps, 51 state clusters)** gives p-values slightly larger than CR1 throughout.
- Primary, main specification: p = 0.081 → 0.120.
- Population-weighted R4 small-enterprise share remains significant (p_WCB = 0.014), as does R4 community-bank share (p_WCB = 0.013). Both have the protective sign, both appear only under population weighting, and both disappear in R5. These are the same non-robust patterns as in the original results.

**Conley SEs** (uniform kernel; 100 km and 200 km; residualized on controls + RUCC + state FE):
- In the main specification they are *smaller* than state-clustered SEs for the primary: 0.061 and 0.064 vs 0.074. The wrong-sign (harmful) primary estimate becomes nominally significant: p = 0.029 at 100 km and 0.038 at 200 km.
- This should be read as "not protective," not as evidence of harm. It disappears under weighting (R4 −0.016) and in R5 (−0.036).
- No other conclusion changes.

## (c) Romano–Wolf stepdown and composite as single summary (Tables R4, R5)

**Romano–Wolf** (common complete-case sample, N = 2,928; wild-cluster bootstrap):
- Main specification: no proxy is significant. The smallest adjusted p is 0.65 (primary).
- R4 population-weighted: small-enterprise share reaches adjusted p = 0.050 and community-bank share p = 0.085, compared with Holm 0.016 / 0.03 on slightly different samples.
- R5: all adjusted p ≥ 0.86.

**Composite as the single summary.** The composite of the six proxies (mean of z-scores, re-standardized, defined in the original plan) is proposed as the main confirmatory summary for the revision:

| Sample | β (pp per SD) | SE | p (CR1) | p (WCB) | Equivalent at ±0.1 SD? |
|---|---|---|---|---|---|
| Main | +0.060 | 0.056 | 0.29 | 0.29 | yes |
| R4 | −0.050 | 0.028 | 0.08 | 0.11 | yes |
| R5 | −0.032 | 0.046 | 0.48 | 0.51 | yes |

**Dependence among proxies.** The proxies are only moderately correlated:
- PC1 explains 36% of variance, loading on local retail ownership, small-enterprise share, nonemployers and community-bank share.
- PC2 (24%) separates dollar-store density and community banking.
- The effective number of independent tests is 5.0–5.6 of 6 (Li–Ji; Nyholt).
- Holm is therefore only mildly conservative here. The "sign consistency" argument should still be removed (referee 3.6b).

## (d) Franchise and weighting checks on the primary proxy (Table R3, rows 3–5 per sample)

Three alternative versions of the primary proxy were built from SUSB 2019. Each correlates 0.81–0.90 with the original.
1. **Employment-weighted:** the share of retail *employment* not in 500+ employee enterprises.
2. **Franchise-excluded:** the establishment share excluding NAICS 441 (motor-vehicle dealers, mostly franchised) and 447 (gasoline stations/convenience).
3. **Both combined.**

Food service (722) is not in retail (44-45), so it was never in the proxy. The 3-digit SUSB file cannot separate convenience stores within 445; this limitation is noted.

**Results:**
- **Main specification:** all three versions shrink the wrong-sign primary toward zero (+0.062, +0.088, +0.019; all p ≥ 0.14). Part of the original wrong-sign estimate reflects counting small franchised dealers and gas stations as "local."
- **R4 population-weighted:**
  - the employment-weighted version is −0.084 (p = 0.027, WCB p = 0.051);
  - the combined version is −0.096 (p = 0.012, WCB p = 0.024; Conley p ≈ 0.01–0.02).
  - These are the **first protective-signed, nominally significant estimates for a retail-ownership measure**. They are post-hoc, found only under population weighting, not present in R5 (−0.043, −0.053; p ≥ 0.25), and would not survive a correction for the added versions.
- **Overall:** proxy measurement matters at the margin and plausibly attenuates estimates. These checks do not overturn the null, but they argue that the revised paper should treat the employment-weighted, franchise-adjusted measure as a better proxy and say so.

## (e) Study 1: individual-level HPS model (Table R6)

**Data and model:**
- **Sample:** 722,157 adult respondents with valid expense-difficulty answers, from HPS PUF weeks 34–39 (Jul–Oct 2021) and 46–52 (Jun–Dec 2022), re-downloaded from Census.
- **Outcome:** 100 × (somewhat or very difficult to pay usual expenses), plus "very difficult."
- **Regressor:** state proxy (z) × post. The interaction is the individual-level analog of the Study 1 change regression.
- **Fixed effects and weights:** state FE, week FE, PWEIGHT normalized within week, state-clustered CR1 SEs (51 clusters).
- **Individual controls** (each also interacted with post): income bracket (incl. not reported), age group, race/ethnicity, education, tenure (incl. missing), household size, sex at birth.
- **Spec C** additionally includes state SES controls × post and region × post, the analog of S4.

**Results:**
- **Composite weak-circulation index**, hypothesized + (higher = more hardship growth):
  - 0.54 pp/SD with FE only (p = 0.13);
  - **0.17 (p = 0.52) with individual controls**;
  - 0.29 (p = 0.43) in the S4 analog.
  - For comparison, the state-level S4 estimate is 0.76 unweighted and 0.40 population-weighted.
  - Roughly two-thirds of the (non-significant) raw contextual association is compositional: who lives in those states, not the place.
- **General-merchandise share:** the strongest Study 1 proxy is 0.76 (p = 0.009) with FE only, falls to 0.33 (p = 0.19) with individual controls, and is 0.76 (p = 0.12) in spec C.
- **Holm across the 8 proxies:** no proxy is Holm-significant for the main outcome in any specification.
- **"Very difficult" outcome:** one Holm-significant coefficient out of 48 — retail employment share in firms < 20, spec C: −0.60 pp/SD, hypothesized sign, Holm p = 0.037. It does not appear in spec B (−0.12, p = 0.40), so it depends on the state-control set.
- **Caveats:**
  - The HPS response rate was low (single digits in 2022).
  - Replicate weights were not used; CR1 by state is the uncertainty measure.
  - The proxies are still state-level, so the contextual coefficient has only 51 independent units of variation.

## (f) H3 ("same inflation, different pain") in the county sample (Table R7)

**Does measured inflation vary within states?** Yes, more than the referee assumed:
- Among 1,107 metro counties (369 CBSAs), metro deflator growth 2021→23 has a total SD of 2.10 pp and a **within-state SD of 1.50 pp**.
- About 51% of the variance is within states. The median state contains 7 CBSAs; only 3 states have a single CBSA.

**Why R8 and R8b are identical.** R8 is the main model + IRPD-growth control on the metro sample; R8b is the same sample without the control. Their identity does **not** mean that IRPD lacks within-state variation. Within states and conditional on controls, IRPD growth is almost orthogonal to every proxy: partial correlations range from −0.06 to +0.04. By the omitted-variable formula, adding a regressor uncorrelated with the proxy cannot move the proxy's coefficient. The original text called R8 a replication of the "same inflation" result; that was a mis-description.

**The informative test is the IRPD coefficient itself.**
- Within state, IRPD growth predicts Δ CC delinquency at 0.004 pp per pp (SE 0.029).
- The minimum detectable effect (80% power) is 0.08 pp per pp, or 0.12 pp per within-state SD (≈0.06 SD of the outcome).
- So measured metro price growth does not predict delinquency growth within states, and the test is reasonably powered. It is subject to the referee's 3.1e caveat: MAIRPD is housing-heavy and not weighted toward food and gasoline, so classical measurement error would also produce a zero.
- **Recommended wording:** "measured (BEA) price growth does not predict distress within states; this is consistent with felt ≠ measured, but is equally consistent with measurement error in the price index."

## What changes in the paper's conclusions

1. **Drop "precise null."** At advocacy-level multipliers, the theory-implied delinquency effect (≈0.01 pp/SD) is 5–20 times below the county design's minimum detectable effect. Instead, say that the data rule out protective associations larger than about 0.15 pp/SD (≈0.08 SD) across weighting choices, and that they are uninformative about multiplier-sized effects.
2. **Study 3's income results are consistent with small, multiplier-sized income effects.** Composite ≈ +0.46 log points per SD against a theory value of 0.34–0.68. The direct owner-income and pass-through channels are null.
3. **Proxy measurement matters.** Employment-weighted, franchise-adjusted retail ownership removes the wrong-sign primary result and yields the only protective, nominally significant retail-ownership estimates (population-weighted only).
4. **Ecological concern:** individual controls absorb about two-thirds of Study 1's contextual association. No state-level proxy is Holm-significant at the individual level.
5. **H3:** describe it as a well-powered null on BEA-measured price growth with a measurement-error caveat. Do not describe it as a replication via R8 vs R8b.
