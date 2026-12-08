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
