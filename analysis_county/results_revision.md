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


## Tables (post-hoc)

### Table R1. SESOI derivation (inputs and implied effect sizes)

| Quantity | Value |
|---|---|
| r_loc | 0.4800 |
| r_chain | 0.1400 |
| sd_local_share | 0.1268 |
| r_bar | 0.3919 |
| d_retention_per_SD | 0.0431 |
| d_local_income_per_dollar_per_SD | 0.1166 |
| cpi_logpts_2021_23 | 11.7317 |
| cushion_logpts_low (0.25) | 0.3420 |
| cushion_logpts_central (0.35) | 0.4787 |
| cushion_logpts_high (0.50) | 0.6839 |
| semi_elast_pp_per_logpt | -0.0217 |
| semi_elast_se | 0.0050 |
| sd_dcc | 1.9053 |
| SESOI_dcc_conventional: 0.1 SD of outcome | 0.1905 |
| SESOI_dcc_conventional: 0.2 SD of outcome | 0.3811 |
| SESOI_dcc_theory chain, spend share low (0.25) | 0.0074 |
| SESOI_dcc_theory chain, spend share central (0.35) | 0.0104 |
| SESOI_dcc_theory chain, spend share high (0.50) | 0.0149 |

### Table R2. TOST equivalence tests (post-hoc). Equivalent = both one-sided tests p < .05, i.e., 90% CI inside ±SESOI

| Study / outcome | Sample | Proxy | β | SE | 90% CI | SESOI | TOST p | Equivalent? |
|---|---|---|---|---|---|---|---|---|
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.132 | 0.074 | [0.008, 0.257] | conventional: 0.1 SD of outcome: ±0.191 | 0.218 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.132 | 0.074 | [0.008, 0.257] | conventional: 0.2 SD of outcome: ±0.381 | 0.001 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.132 | 0.074 | [0.008, 0.257] | theory chain, spend share low (0.25): ±0.007 | 0.951 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.132 | 0.074 | [0.008, 0.257] | theory chain, spend share central (0.35): ±0.010 | 0.947 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.132 | 0.074 | [0.008, 0.257] | theory chain, spend share high (0.50): ±0.015 | 0.940 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Composite (6 proxies) | 0.059 | 0.056 | [-0.034, 0.153] | conventional: 0.1 SD of outcome: ±0.191 | 0.011 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Composite (6 proxies) | 0.059 | 0.056 | [-0.034, 0.153] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Composite (6 proxies) | 0.059 | 0.056 | [-0.034, 0.153] | theory chain, spend share low (0.25): ±0.007 | 0.822 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Composite (6 proxies) | 0.059 | 0.056 | [-0.034, 0.153] | theory chain, spend share central (0.35): ±0.010 | 0.808 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Composite (6 proxies) | 0.059 | 0.056 | [-0.034, 0.153] | theory chain, spend share high (0.50): ±0.015 | 0.786 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, employment-weighted | 0.062 | 0.068 | [-0.052, 0.175] | conventional: 0.1 SD of outcome: ±0.191 | 0.032 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, employment-weighted | 0.062 | 0.068 | [-0.052, 0.175] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, employment-weighted | 0.062 | 0.068 | [-0.052, 0.175] | theory chain, spend share low (0.25): ±0.007 | 0.787 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, employment-weighted | 0.062 | 0.068 | [-0.052, 0.175] | theory chain, spend share central (0.35): ±0.010 | 0.774 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, employment-weighted | 0.062 | 0.068 | [-0.052, 0.175] | theory chain, spend share high (0.50): ±0.015 | 0.754 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, excl. NAICS 441/447 (estab.) | 0.088 | 0.059 | [-0.011, 0.186] | conventional: 0.1 SD of outcome: ±0.191 | 0.043 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, excl. NAICS 441/447 (estab.) | 0.088 | 0.059 | [-0.011, 0.186] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, excl. NAICS 441/447 (estab.) | 0.088 | 0.059 | [-0.011, 0.186] | theory chain, spend share low (0.25): ±0.007 | 0.911 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, excl. NAICS 441/447 (estab.) | 0.088 | 0.059 | [-0.011, 0.186] | theory chain, spend share central (0.35): ±0.010 | 0.903 | no |
| Study 2: Δ CC delinquency (pp) | main (unweighted, all) | Local retail ownership, excl. NAICS 441/447 (estab.) | 0.088 | 0.059 | [-0.011, 0.186] | theory chain, spend share high (0.50): ±0.015 | 0.890 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership (estab., original) [primary] | -0.016 | 0.026 | [-0.060, 0.028] | conventional: 0.1 SD of outcome: ±0.191 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership (estab., original) [primary] | -0.016 | 0.026 | [-0.060, 0.028] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership (estab., original) [primary] | -0.016 | 0.026 | [-0.060, 0.028] | theory chain, spend share low (0.25): ±0.007 | 0.628 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership (estab., original) [primary] | -0.016 | 0.026 | [-0.060, 0.028] | theory chain, spend share central (0.35): ±0.010 | 0.585 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership (estab., original) [primary] | -0.016 | 0.026 | [-0.060, 0.028] | theory chain, spend share high (0.50): ±0.015 | 0.519 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Composite (6 proxies) | -0.050 | 0.028 | [-0.096, -0.003] | conventional: 0.1 SD of outcome: ±0.191 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Composite (6 proxies) | -0.050 | 0.028 | [-0.096, -0.003] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Composite (6 proxies) | -0.050 | 0.028 | [-0.096, -0.003] | theory chain, spend share low (0.25): ±0.007 | 0.933 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Composite (6 proxies) | -0.050 | 0.028 | [-0.096, -0.003] | theory chain, spend share central (0.35): ±0.010 | 0.918 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Composite (6 proxies) | -0.050 | 0.028 | [-0.096, -0.003] | theory chain, spend share high (0.50): ±0.015 | 0.892 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, employment-weighted | -0.084 | 0.037 | [-0.145, -0.022] | conventional: 0.1 SD of outcome: ±0.191 | 0.003 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, employment-weighted | -0.084 | 0.037 | [-0.145, -0.022] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, employment-weighted | -0.084 | 0.037 | [-0.145, -0.022] | theory chain, spend share low (0.25): ±0.007 | 0.978 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, employment-weighted | -0.084 | 0.037 | [-0.145, -0.022] | theory chain, spend share central (0.35): ±0.010 | 0.974 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, employment-weighted | -0.084 | 0.037 | [-0.145, -0.022] | theory chain, spend share high (0.50): ±0.015 | 0.967 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.039 | 0.026 | [-0.083, 0.005] | conventional: 0.1 SD of outcome: ±0.191 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.039 | 0.026 | [-0.083, 0.005] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.039 | 0.026 | [-0.083, 0.005] | theory chain, spend share low (0.25): ±0.007 | 0.881 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.039 | 0.026 | [-0.083, 0.005] | theory chain, spend share central (0.35): ±0.010 | 0.857 | no |
| Study 2: Δ CC delinquency (pp) | R4 population-weighted | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.039 | 0.026 | [-0.083, 0.005] | theory chain, spend share high (0.50): ±0.015 | 0.816 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | -0.036 | 0.047 | [-0.115, 0.043] | conventional: 0.1 SD of outcome: ±0.191 | 0.001 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | -0.036 | 0.047 | [-0.115, 0.043] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | -0.036 | 0.047 | [-0.115, 0.043] | theory chain, spend share low (0.25): ±0.007 | 0.729 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | -0.036 | 0.047 | [-0.115, 0.043] | theory chain, spend share central (0.35): ±0.010 | 0.707 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | -0.036 | 0.047 | [-0.115, 0.043] | theory chain, spend share high (0.50): ±0.015 | 0.675 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Composite (6 proxies) | -0.032 | 0.045 | [-0.108, 0.044] | conventional: 0.1 SD of outcome: ±0.191 | 0.001 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Composite (6 proxies) | -0.032 | 0.045 | [-0.108, 0.044] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Composite (6 proxies) | -0.032 | 0.045 | [-0.108, 0.044] | theory chain, spend share low (0.25): ±0.007 | 0.704 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Composite (6 proxies) | -0.032 | 0.045 | [-0.108, 0.044] | theory chain, spend share central (0.35): ±0.010 | 0.682 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Composite (6 proxies) | -0.032 | 0.045 | [-0.108, 0.044] | theory chain, spend share high (0.50): ±0.015 | 0.646 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, employment-weighted | -0.043 | 0.053 | [-0.132, 0.046] | conventional: 0.1 SD of outcome: ±0.191 | 0.004 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, employment-weighted | -0.043 | 0.053 | [-0.132, 0.046] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, employment-weighted | -0.043 | 0.053 | [-0.132, 0.046] | theory chain, spend share low (0.25): ±0.007 | 0.748 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, employment-weighted | -0.043 | 0.053 | [-0.132, 0.046] | theory chain, spend share central (0.35): ±0.010 | 0.730 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, employment-weighted | -0.043 | 0.053 | [-0.132, 0.046] | theory chain, spend share high (0.50): ±0.015 | 0.702 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.044 | 0.039 | [-0.109, 0.022] | conventional: 0.1 SD of outcome: ±0.191 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.044 | 0.039 | [-0.109, 0.022] | conventional: 0.2 SD of outcome: ±0.381 | 0.000 | yes |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.044 | 0.039 | [-0.109, 0.022] | theory chain, spend share low (0.25): ±0.007 | 0.821 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.044 | 0.039 | [-0.109, 0.022] | theory chain, spend share central (0.35): ±0.010 | 0.800 | no |
| Study 2: Δ CC delinquency (pp) | R5 pop >= 10,000 | Local retail ownership, excl. NAICS 441/447 (estab.) | -0.044 | 0.039 | [-0.109, 0.022] | theory chain, spend share high (0.50): ±0.015 | 0.767 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.351 | 0.190 | [0.033, 0.669] | theory cushion, spend share low (0.25): ±0.342 | 0.519 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.351 | 0.190 | [0.033, 0.669] | theory cushion, spend share central (0.35): ±0.479 | 0.252 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | main (unweighted, all) | Local retail ownership (estab., original) [primary] | 0.351 | 0.190 | [0.033, 0.669] | theory cushion, spend share high (0.50): ±0.684 | 0.043 | yes |
| Study 3: private wage growth 21→23 (log pts ×100) | main (unweighted, all) | Composite (6 proxies) | 0.465 | 0.216 | [0.103, 0.826] | theory cushion, spend share low (0.25): ±0.342 | 0.714 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | main (unweighted, all) | Composite (6 proxies) | 0.465 | 0.216 | [0.103, 0.826] | theory cushion, spend share central (0.35): ±0.479 | 0.474 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | main (unweighted, all) | Composite (6 proxies) | 0.465 | 0.216 | [0.103, 0.826] | theory cushion, spend share high (0.50): ±0.684 | 0.157 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R4 employment-weighted | Local retail ownership (estab., original) [primary] | -0.066 | 0.197 | [-0.396, 0.263] | theory cushion, spend share low (0.25): ±0.342 | 0.084 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R4 employment-weighted | Local retail ownership (estab., original) [primary] | -0.066 | 0.197 | [-0.396, 0.263] | theory cushion, spend share central (0.35): ±0.479 | 0.021 | yes |
| Study 3: private wage growth 21→23 (log pts ×100) | R4 employment-weighted | Local retail ownership (estab., original) [primary] | -0.066 | 0.197 | [-0.396, 0.263] | theory cushion, spend share high (0.50): ±0.684 | 0.001 | yes |
| Study 3: private wage growth 21→23 (log pts ×100) | R4 employment-weighted | Composite (6 proxies) | 0.564 | 0.196 | [0.234, 0.893] | theory cushion, spend share low (0.25): ±0.342 | 0.868 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R4 employment-weighted | Composite (6 proxies) | 0.564 | 0.196 | [0.234, 0.893] | theory cushion, spend share central (0.35): ±0.479 | 0.666 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R4 employment-weighted | Composite (6 proxies) | 0.564 | 0.196 | [0.234, 0.893] | theory cushion, spend share high (0.50): ±0.684 | 0.271 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R5 >= 1,000 private jobs | Local retail ownership (estab., original) [primary] | 0.351 | 0.136 | [0.124, 0.579] | theory cushion, spend share low (0.25): ±0.342 | 0.528 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R5 >= 1,000 private jobs | Local retail ownership (estab., original) [primary] | 0.351 | 0.136 | [0.124, 0.579] | theory cushion, spend share central (0.35): ±0.479 | 0.177 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R5 >= 1,000 private jobs | Local retail ownership (estab., original) [primary] | 0.351 | 0.136 | [0.124, 0.579] | theory cushion, spend share high (0.50): ±0.684 | 0.009 | yes |
| Study 3: private wage growth 21→23 (log pts ×100) | R5 >= 1,000 private jobs | Composite (6 proxies) | 0.415 | 0.174 | [0.122, 0.707] | theory cushion, spend share low (0.25): ±0.342 | 0.661 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R5 >= 1,000 private jobs | Composite (6 proxies) | 0.415 | 0.174 | [0.122, 0.707] | theory cushion, spend share central (0.35): ±0.479 | 0.357 | no |
| Study 3: private wage growth 21→23 (log pts ×100) | R5 >= 1,000 private jobs | Composite (6 proxies) | 0.415 | 0.174 | [0.122, 0.707] | theory cushion, spend share high (0.50): ±0.684 | 0.065 | no |

### Table R3. Alternative inference for Δ CC delinquency (pp per SD): cluster (CR1, t(G−1)), wild-cluster restricted bootstrap (Webb, 1,999 reps), Conley uniform-kernel SEs

| Sample | Proxy | N | β | SE cluster | p cluster | p WCR bootstrap | SE Conley 100 km | p | SE Conley 200 km | p |
|---|---|---|---|---|---|---|---|---|---|---|
| main (unweighted, all) | Local retail ownership (estab., original) [primary] | 2,958 | 0.132 | 0.074 | 0.081 | 0.120 | 0.061 | 0.029 | 0.064 | 0.038 |
| main (unweighted, all) | Composite (6 proxies) | 2,928 | 0.059 | 0.056 | 0.292 | 0.294 | 0.067 | 0.371 | 0.052 | 0.251 |
| main (unweighted, all) | Local retail ownership, employment-weighted | 2,958 | 0.062 | 0.068 | 0.366 | 0.383 | 0.060 | 0.306 | 0.048 | 0.200 |
| main (unweighted, all) | Local retail ownership, excl. NAICS 441/447 (estab.) | 2,958 | 0.088 | 0.059 | 0.142 | 0.170 | 0.057 | 0.126 | 0.057 | 0.124 |
| main (unweighted, all) | Local retail ownership, emp.-weighted excl. 441/447 | 2,958 | 0.019 | 0.055 | 0.727 | 0.743 | 0.058 | 0.739 | 0.044 | 0.664 |
| main (unweighted, all) | Small-enterprise emp. share | 2,959 | -0.037 | 0.064 | 0.565 | 0.581 | 0.065 | 0.571 | 0.061 | 0.545 |
| main (unweighted, all) | Community-bank deposit share | 2,950 | -0.057 | 0.065 | 0.381 | 0.399 | 0.061 | 0.352 | 0.067 | 0.393 |
| main (unweighted, all) | Nonemployers per 1k | 2,959 | 0.003 | 0.050 | 0.952 | 0.955 | 0.054 | 0.955 | 0.053 | 0.955 |
| main (unweighted, all) | Dollar-store density (rev.) | 2,959 | 0.107 | 0.081 | 0.191 | 0.224 | 0.077 | 0.165 | 0.078 | 0.174 |
| main (unweighted, all) | Supercenter density 2006 (rev.) | 2,937 | -0.002 | 0.061 | 0.974 | 0.977 | 0.066 | 0.976 | 0.046 | 0.965 |
| R4 population-weighted | Local retail ownership (estab., original) [primary] | 2,958 | -0.016 | 0.026 | 0.546 | 0.578 | 0.028 | 0.560 | 0.029 | 0.578 |
| R4 population-weighted | Composite (6 proxies) | 2,928 | -0.050 | 0.028 | 0.080 | 0.114 | 0.031 | 0.106 | 0.030 | 0.098 |
| R4 population-weighted | Local retail ownership, employment-weighted | 2,958 | -0.084 | 0.037 | 0.027 | 0.051 | 0.038 | 0.027 | 0.038 | 0.029 |
| R4 population-weighted | Local retail ownership, excl. NAICS 441/447 (estab.) | 2,958 | -0.039 | 0.026 | 0.146 | 0.182 | 0.030 | 0.196 | 0.031 | 0.203 |
| R4 population-weighted | Local retail ownership, emp.-weighted excl. 441/447 | 2,958 | -0.096 | 0.037 | 0.012 | 0.024 | 0.040 | 0.016 | 0.037 | 0.011 |
| R4 population-weighted | Small-enterprise emp. share | 2,959 | -0.101 | 0.034 | 0.004 | 0.014 | 0.037 | 0.006 | 0.036 | 0.004 |
| R4 population-weighted | Community-bank deposit share | 2,950 | -0.089 | 0.032 | 0.009 | 0.013 | 0.033 | 0.007 | 0.032 | 0.005 |
| R4 population-weighted | Nonemployers per 1k | 2,959 | -0.003 | 0.021 | 0.895 | 0.914 | 0.022 | 0.898 | 0.018 | 0.878 |
| R4 population-weighted | Dollar-store density (rev.) | 2,959 | 0.050 | 0.059 | 0.397 | 0.426 | 0.054 | 0.354 | 0.054 | 0.352 |
| R4 population-weighted | Supercenter density 2006 (rev.) | 2,937 | 0.004 | 0.042 | 0.931 | 0.935 | 0.039 | 0.924 | 0.036 | 0.918 |
| R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | 2,420 | -0.036 | 0.047 | 0.445 | 0.465 | 0.044 | 0.405 | 0.044 | 0.410 |
| R5 pop >= 10,000 | Composite (6 proxies) | 2,407 | -0.032 | 0.045 | 0.485 | 0.509 | 0.049 | 0.515 | 0.040 | 0.421 |
| R5 pop >= 10,000 | Local retail ownership, employment-weighted | 2,420 | -0.043 | 0.053 | 0.420 | 0.429 | 0.048 | 0.372 | 0.045 | 0.338 |
| R5 pop >= 10,000 | Local retail ownership, excl. NAICS 441/447 (estab.) | 2,420 | -0.044 | 0.039 | 0.269 | 0.284 | 0.043 | 0.307 | 0.036 | 0.230 |
| R5 pop >= 10,000 | Local retail ownership, emp.-weighted excl. 441/447 | 2,420 | -0.053 | 0.046 | 0.249 | 0.262 | 0.046 | 0.244 | 0.041 | 0.194 |
| R5 pop >= 10,000 | Small-enterprise emp. share | 2,420 | -0.033 | 0.036 | 0.369 | 0.367 | 0.047 | 0.483 | 0.024 | 0.175 |
| R5 pop >= 10,000 | Community-bank deposit share | 2,420 | 0.009 | 0.050 | 0.864 | 0.872 | 0.052 | 0.866 | 0.048 | 0.857 |
| R5 pop >= 10,000 | Nonemployers per 1k | 2,420 | 0.034 | 0.037 | 0.369 | 0.375 | 0.045 | 0.455 | 0.040 | 0.399 |
| R5 pop >= 10,000 | Dollar-store density (rev.) | 2,420 | 0.040 | 0.052 | 0.439 | 0.441 | 0.070 | 0.562 | 0.068 | 0.552 |
| R5 pop >= 10,000 | Supercenter density 2006 (rev.) | 2,407 | -0.045 | 0.043 | 0.293 | 0.288 | 0.043 | 0.291 | 0.038 | 0.238 |

### Table R4. Romano–Wolf stepdown across the six proxies (common complete-case sample; wild-cluster bootstrap, 1,999 reps)

| Sample | Proxy | N | β | SE | p raw | p Romano–Wolf |
|---|---|---|---|---|---|---|
| main (unweighted, all) | Local retail ownership (estab., original) [primary] | 2,928 | 0.116 | 0.077 | 0.138 | 0.652 |
| main (unweighted, all) | Small-enterprise emp. share | 2,928 | -0.020 | 0.059 | 0.740 | 0.928 |
| main (unweighted, all) | Community-bank deposit share | 2,928 | -0.047 | 0.065 | 0.474 | 0.926 |
| main (unweighted, all) | Nonemployers per 1k | 2,928 | 0.027 | 0.049 | 0.593 | 0.928 |
| main (unweighted, all) | Dollar-store density (rev.) | 2,928 | 0.107 | 0.081 | 0.193 | 0.668 |
| main (unweighted, all) | Supercenter density 2006 (rev.) | 2,928 | 0.001 | 0.061 | 0.988 | 0.991 |
| R4 population-weighted | Local retail ownership (estab., original) [primary] | 2,928 | -0.020 | 0.026 | 0.455 | 0.941 |
| R4 population-weighted | Small-enterprise emp. share | 2,928 | -0.096 | 0.033 | 0.005 | 0.050 |
| R4 population-weighted | Community-bank deposit share | 2,928 | -0.086 | 0.033 | 0.011 | 0.085 |
| R4 population-weighted | Nonemployers per 1k | 2,928 | -0.004 | 0.021 | 0.861 | 0.986 |
| R4 population-weighted | Dollar-store density (rev.) | 2,928 | 0.045 | 0.059 | 0.453 | 0.941 |
| R4 population-weighted | Supercenter density 2006 (rev.) | 2,928 | 0.005 | 0.042 | 0.911 | 0.986 |
| R5 pop >= 10,000 | Local retail ownership (estab., original) [primary] | 2,407 | -0.044 | 0.047 | 0.349 | 0.864 |
| R5 pop >= 10,000 | Small-enterprise emp. share | 2,407 | -0.032 | 0.036 | 0.381 | 0.864 |
| R5 pop >= 10,000 | Community-bank deposit share | 2,407 | 0.014 | 0.051 | 0.779 | 0.864 |
| R5 pop >= 10,000 | Nonemployers per 1k | 2,407 | 0.038 | 0.037 | 0.308 | 0.864 |
| R5 pop >= 10,000 | Dollar-store density (rev.) | 2,407 | 0.030 | 0.051 | 0.559 | 0.864 |
| R5 pop >= 10,000 | Supercenter density 2006 (rev.) | 2,407 | -0.045 | 0.043 | 0.293 | 0.864 |

### Table R5. Proxy correlation matrix and principal components

| | Local retail ownership (estab., original) [primary] | Small-enterprise emp. share | Community-bank deposit share | Nonemployers per 1k | Dollar-store density (rev.) | Supercenter density 2006 (rev.) |
|---|---|---|---|---|---|---|
| Local retail ownership (estab., original) [primary] | 1.00 | 0.63 | 0.30 | 0.33 | -0.11 | 0.24 |
| Small-enterprise emp. share | 0.63 | 1.00 | 0.29 | 0.40 | -0.13 | 0.21 |
| Community-bank deposit share | 0.30 | 0.29 | 1.00 | -0.02 | -0.39 | -0.03 |
| Nonemployers per 1k | 0.33 | 0.40 | -0.02 | 1.00 | 0.14 | 0.15 |
| Dollar-store density (rev.) | -0.11 | -0.13 | -0.39 | 0.14 | 1.00 | 0.03 |
| Supercenter density 2006 (rev.) | 0.24 | 0.21 | -0.03 | 0.15 | 0.03 | 1.00 |

| Proxy | PC1 loading | PC2 loading |
|---|---|---|
| Local retail ownership (estab., original) [primary] | -0.568 | 0.047 |
| Small-enterprise emp. share | -0.578 | 0.062 |
| Community-bank deposit share | -0.336 | -0.550 |
| Nonemployers per 1k | -0.365 | 0.439 |
| Dollar-store density (rev.) | 0.178 | 0.641 |
| Supercenter density 2006 (rev.) | -0.256 | 0.297 |

Eigenvalues: 2.18 (36%), 1.43 (24%), 0.89 (15%), 0.61 (10%), 0.53 (9%), 0.36 (6%). Nyholt Meff=5.61; Li-Ji Meff=5.00; eigenvalues=[2.177, 1.426, 0.888, 0.613, 0.534, 0.361]


### Table R6. Individual-level HPS models (Study 1 revision): β on state proxy (z) × post, pp

Persons: 722,157 adults (weeks 34–39 and 46–52), 51 states; PWEIGHT (normalized within week); state FE + week FE; state-clustered CR1 SEs; Holm across 8 proxies within outcome×spec.

| Outcome | Proxy (hyp. sign) | A: FE only | B: + individual controls | C: B + state SES×post + region×post (S4 analog) | Holm p (C) |
|---|---|---|---|---|---|
| Somewhat/very difficult | weak_circ_index (+) | 0.54 (0.35), p=0.13 | 0.16 (0.25), p=0.52 | 0.29 (0.36), p=0.43 | 1.00 |
| Somewhat/very difficult | sh_lt20_all (-) | -0.27 (0.48), p=0.58 | -0.25 (0.35), p=0.48 | -0.13 (0.44), p=0.76 | 1.00 |
| Somewhat/very difficult | sh_lt500_all (-) | -0.27 (0.38), p=0.48 | -0.33 (0.27), p=0.24 | -0.27 (0.39), p=0.49 | 1.00 |
| Somewhat/very difficult | sh_lt20_retail (-) | -0.06 (0.25), p=0.82 | -0.08 (0.20), p=0.68 | -0.31 (0.28), p=0.29 | 1.00 |
| Somewhat/very difficult | sh_lt500_retail (-) | 0.26 (0.30), p=0.39 | -0.03 (0.22), p=0.91 | -0.36 (0.37), p=0.33 | 1.00 |
| Somewhat/very difficult | nonemp_per1k (-) | -0.27 (0.32), p=0.39 | 0.02 (0.17), p=0.89 | 0.15 (0.33), p=0.66 | 1.00 |
| Somewhat/very difficult | sh_gm_retail (+) | 0.76 (0.28), p=0.01 | 0.32 (0.25), p=0.19 | 0.76 (0.48), p=0.12 | 0.94 |
| Somewhat/very difficult | sh_wcs_retail (+) | 0.66 (0.31), p=0.04 | 0.21 (0.25), p=0.41 | 0.41 (0.51), p=0.43 | 1.00 |
| Very difficult | weak_circ_index (+) | 0.18 (0.21), p=0.38 | -0.00 (0.18), p=1.00 | 0.58 (0.28), p=0.04 | 0.25 |
| Very difficult | sh_lt20_all (-) | -0.01 (0.33), p=0.97 | 0.04 (0.28), p=0.89 | -0.27 (0.31), p=0.40 | 1.00 |
| Very difficult | sh_lt500_all (-) | -0.02 (0.26), p=0.93 | 0.01 (0.22), p=0.98 | -0.18 (0.26), p=0.48 | 1.00 |
| Very difficult | sh_lt20_retail (-) | -0.08 (0.18), p=0.65 | -0.12 (0.14), p=0.40 | -0.60 (0.20), p=0.00 | 0.04 |
| Very difficult | sh_lt500_retail (-) | 0.11 (0.23), p=0.62 | -0.00 (0.18), p=0.99 | -0.53 (0.24), p=0.03 | 0.22 |
| Very difficult | nonemp_per1k (-) | -0.10 (0.15), p=0.54 | 0.00 (0.12), p=0.98 | -0.20 (0.24), p=0.40 | 1.00 |
| Very difficult | sh_gm_retail (+) | 0.23 (0.24), p=0.34 | -0.11 (0.21), p=0.62 | 0.33 (0.34), p=0.33 | 1.00 |
| Very difficult | sh_wcs_retail (+) | 0.14 (0.23), p=0.55 | -0.14 (0.20), p=0.47 | 0.09 (0.34), p=0.79 | 1.00 |

### Table R7. H3: within-state variation in metro deflator growth (BEA MAIRPD, 2021→23, %), metro county sample

| Quantity | Value |
|---|---|
| n_metro_counties | 1107.0000 |
| n_cbsas | 369.0000 |
| sd_total | 2.0991 |
| sd_within_state | 1.4987 |
| share_var_within | 0.5097 |
| states_with_1_cbsa | 3.0000 |
| states | 51.0000 |
| median_cbsas_per_state | 7.0000 |
| partial_corr_irpd_p_retail_local | -0.0510 |
| partial_corr_irpd_p_small_emp | -0.0639 |
| partial_corr_irpd_p_comm_bank | 0.0205 |
| partial_corr_irpd_p_nonemp | -0.0262 |
| partial_corr_irpd_p_neg_dollar | 0.0379 |
| partial_corr_irpd_p_neg_supercenter | 0.0367 |
| irpd_coef_per_pp | 0.0042 |
| irpd_se | 0.0287 |
| irpd_mde80_per_pp | 0.0804 |
| sd_residualized_irpd | 1.4702 |
| mde80_per_withinSD | 0.1183 |
