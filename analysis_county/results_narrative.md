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

{{PREREG}}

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

{{TABLES}}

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
