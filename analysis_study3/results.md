# Study 3 — Testing the mechanism: does local circulation turn rising prices into local income?

**Status:** pre-registered analysis, estimated after `PREREGISTRATION.md` was written (reproduced in full at the end).

**Timestamp note:** the plan is a local, time-stamped file. It is **not** registered with a public registry, and there is no git history. File mtimes (UTC):
- `PREREGISTRATION.md` 2026-12-08 01:52:41. A one-line date-typo correction was made at that time, right after the plan was first written.
- `01_build_dataset.py` 01:53:02, which merged the outcomes with the proxies for the first time.
- `02_analysis.py` 01:53:24, the first estimation.

The only script run before the plan was `00_extract_qcew.py` (01:51:37), which only filters the raw QCEW files.

## Bottom line (honest summary)

1. **Primary pre-registered test: not significant.**
   - The primary proxy (local retail ownership) has the predicted positive sign on surge-period private wage growth, 2021→23: **β = 0.35 log points ×100 per SD, SE 0.19, p = .064, Holm p = .32, N = 3,102**.
   - The size is economically tiny. Average county private wages rose 9.8 log points over the period (SD 5.8), so a 1-SD more "local" county saw about one-third of a point more nominal wage growth.
   - By the pre-registered rule the primary test **fails**.
2. **Rule-based overall verdict: "Mixed" — the weakest form of mixed.** Two secondary results pass Holm with the predicted sign:
   - local retail ownership → private wage growth 2019→23 (β = 0.53, Holm p = .047);
   - small-enterprise employment share → private wage-bill growth 2021→23 (β = 1.07, Holm p = .003).
   - The composite index is positive on the primary outcome (0.46, p = .031; not in the Holm family).
3. **The most direct tests of the recirculation channel are null:**
   - retail wage growth (S1), accommodation/food wage growth (S2);
   - nonfarm proprietors' income growth, 2019→23 and 2021→23 (S5, S5b);
   - the Opportunity Insights pass-through test. All six Holm p = 1.00. Even the baseline revenue–spending slope is not detectably different from zero once county and state×month fixed effects are included.
4. **Real income is unchanged by deflation.**
   - Deflating by a *state* price index cannot change any within-state coefficient (the state FE absorbs it).
   - Deflating metro counties by the BEA metro price index leaves the coefficients essentially unchanged (Table 2, R7). Local price growth is not systematically related to these proxies within states, so "real" and "nominal" answers coincide.
5. **The Walmart event study (exploratory background) cannot identify leakage.**
   - Walmart entered counties that were already growing: there are strong pre-trends in population and proprietors' income per capita.
   - After entry there is no break *downward* in local proprietors' income or wages per capita. The leakage story would predict one, but the selection problem means this cannot be read causally either way.

**Overall:** the data give, at best, weak and non-specific support for the claim that counties with more local circulation saw slightly stronger nominal wage growth over 2019–23. They give **no support** for the specific channel the thesis names: price increases flowing back as local business-owner income or as small-business revenue that tracks local spending. The mechanism is not shown to be false (power for some tests is limited; see threats), but it is not demonstrated.

## Data and construction

- **Wages (QCEW).** Wage outcomes come from BLS QCEW annual county averages for the private sector, from unemployment-insurance administrative records. Suppressed cells (disclosure "N") are set to missing. This drops, for example, Tolland and Windham CT total-private 2022–23 and about 800 counties for NAICS 72.
- **Income (BEA CAINC4).** Personal income, per-capita personal income, and nonfarm proprietors' income come from BEA CAINC4 (released through 2025). Proprietors' income changes are scaled by 2019 personal income because proprietors' income can be negative.
- **Proxies, controls, FE and inference** are identical to Study 2: six proxies, each z-scored within the estimation sample and signed so that higher = more local circulation; nine controls plus RUCC dummies; state FE; state-clustered SEs; Holm across six proxies within each outcome.
- **Pass-through test.**
  - Womply small-business revenue (weekly, averaged to months) is regressed on Affinity resident card spending, both measured as % vs January 2020, plus spending × proxy.
  - The specification uses county FE and state×month FE: 18,954 county-months, 729 counties, Jan 2020–Feb 2022. Womply data end in Feb 2022.

## Results

**Table 1 and Figure 1** (all outcomes, main specification):
- Only two coefficients pass Holm: S3 retail-local and S6 small-employment, both with the predicted sign.
- The placebo P0, pre-surge 2017→19 wage growth, is clean: no proxy is significant, and the composite is −0.05.
- The surge-period wage association is therefore not just a continuation of pre-existing trends. An exploratory surge-minus-pretrend difference gives retail-local 0.52 (p = .042, Holm .25) and composite 0.52 (p = .001).

**Figure 2** (binned scatter of the primary outcome): the within-state relationship is nearly flat. The fitted line rises about 1 log point across 3 SD of the proxy, while county-level scatter is about ±6 points.

**Robustness of the primary (Table 2):**
- The primary-proxy sign is positive in five of six alternative specifications, plus the metro-real version.
- It **turns negative (−0.07) when weighted by employment (R4)**: in large labor markets local retail ownership predicts nothing.
- It shrinks to 0.22 when entered jointly with the other proxies (R6).
- It reaches nominal significance only without controls (R1) or after dropping small counties (R5, p = .010, Holm .058).
- By the pre-registered criteria this is not a robust positive result.

**Composition caution:** average-wage growth is affected by which jobs come back. Adding 2021→23 employment growth (R3) barely moves the estimates (0.33 → retail-local; composite 0.42), so composition is not driving the small positive associations.

**Proprietors' income (S5/S5b):**
- These are the outcomes closest to the thesis: "rising prices come back as local owners' income."
- No proxy passes Holm. The only nominally significant coefficients are nonemployer density, 2019→23 (+0.25 pp of PI, p = .036), and supercenter density reversed, 2021→23 (+0.08 pp, p = .028).
- Retail-local ownership, the proxy most directly tied to "owners live here," has β = 0.10 (SE 0.11) and 0.04 (SE 0.07).

**Pass-through (Table 3, Figure 3):**
- The interaction γ is indistinguishable from zero for every proxy. The confidence intervals rule out moderate positive effects: for retail-local the 95% CI is [−0.06, 0.16] on a base slope of 0.05.
- Panel B shows that in the raw medians small-business revenue lagged resident spending *more* in high-local-retail counties in 2021, which is the opposite of the hypothesis. That comparison has no controls.
- **Main caveat:** within state-month and county, Womply revenue barely tracks Affinity spending at all. This test therefore has little power to detect a difference in slopes, and its window is COVID and early inflation, not the 2022–23 surge.

**Walmart event study (Figure 4, Table 4; exploratory):**
- **Population:** rises steadily from −5.7 at t−5 to +11.5 at t+10, a clear pre-trend reflecting site selection.
- **Nonfarm proprietors' income per capita:** also rises before entry (−3.9 at t−5) and continues rising after (+4.4 at t+10).
- **Wages per capita:** flat before entry and up about 0.5–1.6 after.
- **Interpretation:** nothing here resembles a post-entry collapse of local owners' income. Staggered-timing TWFE with selection on growth cannot be interpreted causally, so this neither supports nor refutes the leakage mechanism. It mainly shows that a naive "Walmart drains local income" reading is not visible in BEA aggregates.

## Connecticut and western Massachusetts (Table 5)

- **CT counties had below-median surge-period private wage growth.** Hartford was +6.7 log points, New Haven +7.2 and Fairfield +6.3, against a US county median of +9.7. Tolland and Windham are suppressed for 2022–23.
- **Western MA counties:**
  - Franklin +10.5 — high local-retail share (76.5%), composite +0.41;
  - Berkshire +9.5;
  - Hampden +8.1 — composite −0.20;
  - Hampshire +6.7 — composite +0.35, despite high local-retail share.
- Per-capita personal income growth 2019→23 was below the national median (23.3) everywhere in CT and western MA except Fairfield (27.2).
- These local contrasts are consistent with the flat national relationship: local circulation does not sort these counties' income growth in any visible way.

## Threats to validity (correlational, not causal)

- **Confounding:** local-ownership proxies track rurality, industry mix, age structure and pre-pandemic trajectories. State FE and controls cannot remove unobserved local shocks, such as tourism rebounds or remote-work in-migration.
- **Reverse causality / selection:** chains locate where income is growing (Figure 4 shows this directly), which biases toward finding *less* local ownership where income grows.
- **Ecological fallacy:** county averages say nothing about which households gained; proprietors' income accrues to a small share of residents.
- **Measurement:**
  - QCEW average wages mix rate and composition effects.
  - BEA county proprietors' income is partly modeled from IRS data and is noisy in small counties.
  - Womply covers about 730 counties and only card-accepting small businesses; Affinity measures resident spending, which may occur outside the county.
  - Proxies are 2019 (supercenters 2006) snapshots.
- **Power:** the primary SE (0.19 log points) means effects of about 0.55 per SD would be detected with 80% power. Effects as small as the point estimate (0.35) would not be — and are economically negligible relative to roughly 12 points of cumulative 2021–23 inflation.
- **Deflation:** state price indices are absorbed by FE; metro IRPD is available only for metro counties and is itself built from regional price parities that change slowly.

## Deviations from the pre-registration

None in the estimated models. Additions, all labeled exploratory:
- the surge-minus-pretrend difference row in Table 2;
- the raw tercile series in Figure 3B;
- the population row in the event study.

The optional Walmart event study was run as pre-specified, with event window −5..+10 and endpoint bins.

## Reproduction

```
python3 scripts/00_extract_qcew.py; python3 scripts/01_build_dataset.py; python3 scripts/02_analysis.py
python3 scripts/03_passthrough.py; python3 scripts/04_walmart_event.py; python3 scripts/05_figures_tables.py
python3 scripts/06_tables.py; python3 scripts/07_assemble_results.py
```

Figures:
- `figures/fig1_coefplot_all_outcomes.png`
- `fig2_binscatter_primary.png`
- `fig3_passthrough.png`
- `fig4_walmart_event_study.png`

All are 300 dpi.


## Tables

### Table 1. Main specification: β (SE) per 1 SD of proxy, by outcome

Outcome units: log points ×100 (growth) or pp of 2019 personal income (S5/S5b). `*` raw p<.05; `**` Holm p<.05 (6 proxies; composite not in family).

| Outcome | N | Mean (SD) | Local retail ownership [P] | Small-enterprise emp. | Community-bank dep. | Nonemployers/1k | Dollar stores (rev.) | Supercenters 2006 (rev.) | Composite |
|---|---|---|---|---|---|---|---|---|---|
| PRIMARY `g_wk_priv_21_23` | 3,119 | 9.79 (5.76) | 0.35 (0.19) | 0.41 (0.17)* | 0.15 (0.15) | 0.11 (0.16) | -0.08 (0.48) | 0.16 (0.11) | 0.46 (0.22)* |
| S1 `g_wk_ret_21_23` | 3,058 | 6.87 (6.71) | 0.09 (0.20) | 0.07 (0.25) | -0.24 (0.18) | -0.29 (0.20) | 0.35 (0.25) | 0.15 (0.09) | 0.01 (0.19) |
| S2 `g_wk_food_21_23` | 2,315 | 10.53 (7.58) | 0.08 (0.44) | 0.07 (0.41) | 0.72 (0.46) | -0.15 (0.29) | 0.34 (0.41) | 0.03 (0.16) | 0.29 (0.31) |
| S3 `g_wk_priv_19_23` | 3,120 | 20.47 (7.01) | 0.53 (0.20)** | 0.56 (0.28)* | 0.34 (0.15)* | 0.65 (0.28)* | 0.62 (0.41) | 0.11 (0.09) | 0.87 (0.21)* |
| S4 `g_pcpi_19_23` | 3,086 | 24.32 (7.03) | 0.23 (0.24) | 0.13 (0.25) | 0.20 (0.23) | 1.01 (0.52) | -0.03 (0.20) | 0.27 (0.12)* | 0.63 (0.26)* |
| S5 `d_nfpi_19_23` | 3,086 | 1.16 (3.88) | 0.10 (0.11) | -0.07 (0.11) | -0.02 (0.12) | 0.25 (0.12)* | -0.03 (0.14) | 0.09 (0.06) | 0.16 (0.14) |
| S5b `d_nfpi_21_23` | 3,086 | -0.23 (3.15) | 0.04 (0.07) | -0.03 (0.08) | -0.06 (0.08) | -0.09 (0.09) | 0.01 (0.08) | 0.08 (0.04)* | 0.01 (0.08) |
| S6 `g_bill_priv_21_23` | 3,119 | 14.31 (10.29) | 0.50 (0.30) | 1.07 (0.31)** | 0.44 (0.31) | 0.17 (0.37) | -0.59 (0.65) | 0.23 (0.12) | 0.78 (0.45) |
| P0 `g_wk_priv_17_19` | 3,120 | 6.27 (4.82) | -0.13 (0.20) | 0.09 (0.23) | 0.23 (0.16) | 0.07 (0.16) | -0.29 (0.17) | 0.01 (0.16) | -0.05 (0.21) |

Holm-adjusted p-values, main spec:

| Outcome | Local retail ownership [P] | Small-enterprise emp. | Community-bank dep. | Nonemployers/1k | Dollar stores (rev.) | Supercenters 2006 (rev.) |
|---|---|---|---|---|---|---|
| PRIMARY | 0.321 | 0.103 | 0.951 | 0.996 | 0.996 | 0.671 |
| S1 | 1.000 | 1.000 | 0.681 | 0.681 | 0.681 | 0.609 |
| S2 | 1.000 | 1.000 | 0.695 | 1.000 | 1.000 | 1.000 |
| S3 | 0.047 | 0.140 | 0.092 | 0.092 | 0.256 | 0.256 |
| S4 | 1.000 | 1.000 | 1.000 | 0.265 | 1.000 | 0.159 |
| S5 | 1.000 | 1.000 | 1.000 | 0.217 | 1.000 | 0.496 |
| S5b | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.166 |
| S6 | 0.398 | 0.003 | 0.469 | 0.726 | 0.726 | 0.281 |
| P0 | 1.000 | 1.000 | 0.762 | 1.000 | 0.585 | 1.000 |

### Table 2. Robustness checks on the primary outcome (and metro real-income versions)

| Spec | Local retail ownership [P] | Small-enterprise emp. | Community-bank dep. | Nonemployers/1k | Dollar stores (rev.) | Supercenters 2006 (rev.) | Composite |
|---|---|---|---|---|---|---|---|
| main (N=3,119) | 0.35 (0.19) | 0.41 (0.17)* | 0.15 (0.15) | 0.11 (0.16) | -0.08 (0.48) | 0.16 (0.11) | 0.46 (0.22)* |
| R1_no_controls (N=3,119) | 0.52 (0.13)** | 0.57 (0.12)** | 0.68 (0.14)** | -0.26 (0.13)* | -0.48 (0.26) | 0.07 (0.09) | 0.40 (0.15)* |
| R2_no_stateFE (N=3,119) | 0.23 (0.20) | 0.56 (0.20)** | 0.09 (0.15) | 0.34 (0.16)* | -0.06 (0.44) | 0.08 (0.12) | 0.45 (0.24) |
| R3_emp_growth_ctrl (N=3,119) | 0.33 (0.20) | 0.32 (0.18) | 0.11 (0.14) | 0.10 (0.16) | -0.01 (0.46) | 0.15 (0.12) | 0.42 (0.22)* |
| R4_emp_weighted (N=3,119) | -0.07 (0.20) | 0.72 (0.29)* | 0.05 (0.17) | 0.30 (0.17) | 1.00 (0.39)* | 0.37 (0.16)* | 0.56 (0.20)* |
| R5_drop_lt1000jobs (N=2,769) | 0.35 (0.14)* | 0.26 (0.15) | 0.00 (0.10) | 0.14 (0.17) | 0.29 (0.18) | 0.13 (0.11) | 0.41 (0.17)* |
| R6_joint (N=3,058) | 0.22 (0.21) | 0.43 (0.20)* | 0.14 (0.14) | -0.08 (0.17) | -0.06 (0.41) | 0.10 (0.11) | — |
| R7 metro REAL private wage 21→23 (N=1,151) | 0.13 (0.33) | 0.14 (0.32) | 0.34 (0.25) | 0.24 (0.26) | -0.01 (0.33) | 0.02 (0.18) | 0.32 (0.29) |
| R7 metro nominal, same sample (N=1,151) | 0.06 (0.33) | 0.06 (0.32) | 0.39 (0.25) | 0.20 (0.29) | 0.05 (0.37) | 0.07 (0.19) | 0.31 (0.31) |
| R7 metro REAL per-capita PI 19→23 (N=1,117) | 0.39 (0.24) | 0.01 (0.29) | 0.20 (0.24) | 0.92 (0.29)** | -0.04 (0.28) | 0.32 (0.14)* | 0.68 (0.27)* |
| R7 metro nominal PCPI, same sample (N=1,117) | 0.41 (0.21) | 0.12 (0.28) | 0.21 (0.21) | 0.83 (0.27)** | -0.06 (0.27) | 0.33 (0.13)* | 0.71 (0.25)* |
| EXPLORATORY: (21→23) − (17→19) wage growth (N=3,112) | 0.52 (0.26)* | 0.31 (0.33) | -0.11 (0.17) | 0.04 (0.19) | 0.23 (0.53) | 0.14 (0.15) | 0.52 (0.16)* |

### Table 3. Pass-through test (Womply revenue on Affinity spending × proxy), county×month Jan 2020–Feb 2022

| Proxy | Base slope β_spend (SE) | Interaction γ (SE) | p | Holm p | 95% CI | N obs | Counties |
|---|---|---|---|---|---|---|---|
| Local retail ownership [P] | 0.052 (0.059) | 0.051 (0.057) | 0.366 | 1.00 | [-0.060, 0.162] | 18,954 | 729 |
| Small-enterprise emp. | 0.053 (0.058) | 0.028 (0.041) | 0.486 | 1.00 | [-0.051, 0.108] | 18,954 | 729 |
| Community-bank dep. | 0.050 (0.062) | -0.002 (0.036) | 0.961 | 1.00 | [-0.072, 0.069] | 18,954 | 729 |
| Nonemployers/1k | 0.054 (0.058) | 0.020 (0.044) | 0.650 | 1.00 | [-0.067, 0.107] | 18,954 | 729 |
| Dollar stores (rev.) | 0.033 (0.063) | -0.060 (0.054) | 0.261 | 1.00 | [-0.166, 0.045] | 18,954 | 729 |
| Supercenters 2006 (rev.) | 0.045 (0.064) | -0.023 (0.044) | 0.596 | 1.00 | [-0.109, 0.063] | 18,824 | 724 |
| Composite | 0.053 (0.060) | 0.012 (0.048) | 0.808 |  | [-0.083, 0.106] | 18,824 | 724 |

### Table 4 (exploratory). Walmart event study coefficients (log points ×100 vs year −1)

| Event year | Nonfarm proprietors' inc. p.c. | Wages & salaries p.c. | Population |
|---|---|---|---|
| -5 | -3.94 (0.73) | -0.38 (0.6) | -5.66 (0.73) |
| -4 | -0.97 (0.39) | 0.16 (0.29) | -2.23 (0.3) |
| -3 | -0.84 (0.37) | 0.29 (0.3) | -1.49 (0.21) |
| -2 | -0.29 (0.25) | 0.2 (0.21) | -0.75 (0.11) |
| -1 | 0.0 (0.0) | 0.0 (0.0) | 0.0 (0.0) |
| 0 | 0.43 (0.2) | 0.53 (0.1) | 0.76 (0.09) |
| 1 | 0.26 (0.36) | 0.78 (0.19) | 1.56 (0.21) |
| 2 | 0.63 (0.43) | 0.63 (0.27) | 2.26 (0.3) |
| 3 | 0.77 (0.44) | 0.51 (0.34) | 2.93 (0.39) |
| 4 | 1.44 (0.44) | 0.65 (0.34) | 3.59 (0.48) |
| 5 | 2.03 (0.56) | 0.91 (0.38) | 4.28 (0.57) |
| 6 | 2.7 (0.66) | 1.13 (0.45) | 5.11 (0.7) |
| 7 | 2.6 (0.72) | 1.14 (0.49) | 5.9 (0.82) |
| 8 | 3.05 (0.85) | 1.23 (0.58) | 6.72 (0.95) |
| 9 | 3.38 (0.9) | 1.18 (0.63) | 7.44 (1.09) |
| 10 | 4.4 (1.39) | 1.59 (0.99) | 11.47 (1.96) |

### Table 5. Connecticut and western Massachusetts counties

| County | Private wage Δln 21→23 | Retail wage Δln 21→23 | Private wage Δln 19→23 | PCPI Δln 19→23 | ΔNFPI 19→23 (pp PI) | Private wage Δln 17→19 | Local retail share 2019 (%) | Composite (SD) |
|---|---|---|---|---|---|---|---|---|
| Fairfield (09001) | 6.29 | 0.21 | 19.17 | 27.23 | 7.42 | 4.71 | 71.58 | 0.20 |
| Hartford (09003) | 6.72 | 7.70 | 14.29 | 17.31 | -0.41 | 5.65 | 65.13 | -0.30 |
| Litchfield (09005) | 9.27 | 7.89 | 22.51 | 15.44 | 0.01 | 5.88 | 81.18 | 0.53 |
| Middlesex (09007) | 8.87 | 11.17 | 17.31 | 20.36 | 0.15 | 6.83 | 67.78 | 0.09 |
| New Haven (09009) | 7.19 | 8.53 | 19.19 | 16.00 | 0.17 | 3.97 | 68.93 | -0.17 |
| New London (09011) | 6.51 | 7.64 | 19.53 | 16.84 | -0.09 | 5.31 | 66.32 | -0.20 |
| Tolland (09013) | n/a (suppressed) | 5.96 | n/a (suppressed) | 17.92 | 0.06 | 5.17 | 73.55 | 0.04 |
| Windham (09015) | n/a (suppressed) | 6.95 | n/a (suppressed) | 13.04 | -0.73 | 6.07 | 69.82 | -0.18 |
| Berkshire (25003) | 9.47 | 5.69 | 22.84 | 20.71 | 1.22 | 4.81 | 70.75 | 0.09 |
| Franklin (25011) | 10.49 | 10.92 | 21.86 | 19.36 | 0.28 | 4.93 | 76.52 | 0.41 |
| Hampden (25013) | 8.06 | 6.78 | 18.09 | 19.35 | -0.01 | 3.54 | 67.53 | -0.20 |
| Hampshire (25015) | 6.69 | 6.41 | 18.53 | 14.10 | 0.35 | 8.35 | 75.51 | 0.35 |


## Figures

![fig1_coefplot_all_outcomes.png](figures/fig1_coefplot_all_outcomes.png)

![fig2_binscatter_primary.png](figures/fig2_binscatter_primary.png)

![fig3_passthrough.png](figures/fig3_passthrough.png)

![fig4_walmart_event_study.png](figures/fig4_walmart_event_study.png)

---

## Appendix: pre-registration (verbatim)

# Study 3 — Mechanism test: does local circulation turn rising prices into local income?

Written 2026-12-07, **before any outcome was regressed on any proxy**. At the time of writing, outcome files had been downloaded and checked only for structure: column names, years present, CT county codes (legacy 8 counties are present in QCEW 2017–2023 and BEA CAINC4), and suppression flags (QCEW: 4,174 of 49,004 county×industry×year rows flagged "N"). Anything not listed here is labeled **exploratory** in results.

## Hypothesis (from the paper's thesis)
Where money recirculates locally, rising prices come back as local income, partly offsetting inflation. Testable implication **H3**: counties with more 2019 local circulation show **stronger local nominal income growth** during the 2021–23 surge than other counties in the same state with similar demographics. H3 predicts **β > 0** for income-growth outcomes. Tests are two-sided.

## Sample, proxies, controls, inference (identical to Study 2 unless stated)
- **Units.** US counties, 2019 boundaries, CT legacy counties. Proxy and control data are reused from `analysis_county/clean/county_analysis_dataset.csv`.
- **Six proxies,** each standardized and signed so that higher = more local circulation:
  - local retail ownership (SUSB) [PRIMARY]
  - small-enterprise employment share
  - community-bank deposit share
  - nonemployers per 1,000
  - dollar-store density, reversed
  - Walmart supercenter density 2006, reversed
- **Composite:** the mean of the six proxies, re-standardized. Reported, but not in the Holm family.
- **Controls:** log median household income 2019, poverty, unemployment 2019, % BA+, % less than high school, % 65+, % people of color, log density, % housing-cost-burdened, RUCC dummies.
- **Estimation:** state fixed effects; OLS, unweighted; SEs clustered by state.
- **Multiple testing:** Holm across the 6 proxies within each outcome.

## Primary outcome
**ΔlnW_priv = 100 × [ln(avg weekly wage 2023) − ln(avg weekly wage 2021)]**, total private sector, BLS QCEW annual county file.
Why: QCEW comes from near-census unemployment-insurance administrative records, and 2021→2023 is the surge window.
Known limitation: average wages shift with employment composition, e.g. low-wage hospitality workers returning in 2021–22. The robustness checks control for employment growth.

## Secondary outcomes (Holm within each)
- **S1.** Δln avg weekly wage, retail trade (NAICS 44-45), 2021→2023, QCEW.
- **S2.** Δln avg weekly wage, accommodation & food services (NAICS 72), 2021→2023, QCEW.
- **S3.** Δln avg weekly wage, total private, 2019→2023, QCEW (full pre-pandemic → post-surge window).
- **S4.** Δln per-capita personal income, 2019→2023, BEA CAINC4. 2019 is used as the base because 2021 personal income is inflated by pandemic transfers.
- **S5. Nonfarm proprietors' income** (local business-owner income, the most direct recirculation channel), BEA CAINC4 line 72: change 2019→2023 as a share of 2019 personal income, 100 × (NFPI₂₀₂₃ − NFPI₂₀₁₉)/PI₂₀₁₉, in pp. A level-based change is used because proprietors' income can be ≤ 0. **S5b:** the same for 2021→2023.
- **S6.** Δln total private QCEW wage bill (total annual wages), 2021→2023. This is aggregate local labor income and includes employment growth.
- **Real versions (R-real).** Under state fixed effects, deflating by a *state* price index subtracts a state constant, so coefficients are **mathematically identical** to the nominal ones. This is stated rather than estimated. For metro counties, the primary and S4 are re-estimated as **real** growth: nominal log growth minus log growth of the BEA metro implicit regional price deflator (MAIRPD 2021→2023, and 2019→2023 for S4).
- **Placebo / pre-trend (P0).** Δln avg weekly wage, total private, 2017→2019 (QCEW). Before the surge, proxies should not predict wage growth, or should predict it no more strongly than during the surge.

## Pass-through test (Opportunity Insights Economic Tracker), pre-specified
- **Panel:** county × month, Jan 2020 – Feb 2022 (Womply ends Feb 2022). The outcome is the Womply small-business net revenue index (`revenue_all`, % change vs Jan 2020, monthly mean of weekly values). The regressor is the Affinity card-spending index (`spend_all`, % change vs Jan 2020, monthly).
- **Model:** revenue_ct = μ_c + δ_{state×month} + β·spend_ct + γ·(spend_ct × Proxy_c) + ε, with SEs clustered by state.
- **H3-PT:** γ > 0. Small-business revenue tracks local consumer spending more closely where ownership is local. Holm is applied across the 6 proxies' γ.
- **Caveats stated in advance:**
  - The window is the COVID shock and early surge, not 2022–23.
  - Affinity measures spending *by residents* (cardholder location) and Womply measures revenue *of small businesses located in* the county, so γ is exactly the "spending stays local" channel.
  - Both series are noisy in small counties, and coverage is limited to counties OI publishes.

## Pre-specified robustness (primary outcome)
- **R1:** no controls, state FE.
- **R2:** no state FE.
- **R3:** + 2021 private employment growth (2021→2023 Δln employment) as a composition control. Because this is a "bad control" risk, it is reported as a robustness check, not as the main spec.
- **R4:** weighted by 2021 private employment.
- **R5:** drop counties with < 1,000 private jobs.
- **R6:** all six proxies jointly.
- **R7:** metro counties, real growth (MAIRPD-deflated), plus the same sample in nominal terms.

## Optional (exploratory if done)
**Walmart-entry event study, background evidence (pre-2006).**
- **Data and sample:** Holmes (2011) store openings; BEA CAINC4 1969–2005; counties whose first Walmart opened between 1975 and 2000.
- **Outcomes:** log nonfarm proprietors' income per capita, and log wages & salaries per capita.
- **Specification:** event-time dummies from −5 to +10 years around first entry (−1 omitted); county FE and state×year FE. The not-yet-treated and later-treated counties serve as controls.
- **Interpretation limits:** this is staggered-adoption TWFE, so heterogeneity bias is possible. Results are reported descriptively.

## Verdict rule (fixed in advance)
- **Supported:** primary proxy β > 0 with Holm p < 0.05 on the primary outcome; the sign holds in R1–R7 (significance may be lost in at most two); the placebo P0 is not equally strong.
- **Mixed:** some Holm-significant proxies with the predicted sign on primary/secondary outcomes or the pass-through test, but the primary rule fails, or there are significant results of both signs.
- **Not supported:** no proxy is Holm-significant on the primary outcome, and there is no consistent pattern of predicted-sign Holm-significant results across secondary outcomes.
