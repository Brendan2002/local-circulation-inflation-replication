# Contamination log: Paper 1 add-on (card spending)

Rule (from the task): the spending data may be downloaded and its metadata, coverage, missingness and national series examined. Spending must not be merged with any exposure, and no correlation, regression or plot linking them may be computed.

## Touched

| When (UTC) | Item | What was done |
|---|---|---|
| 2026-12-08 ~04:23 | `raw/Affinity - County - Monthly.csv`, `raw/Affinity - County - Daily.csv` | Downloaded; hashed. Counted counties, dates, missingness, provisional flags (`s01`, `s04`). |
| 2026-12-08 | Same two files | **Outcome-to-outcome check (`s02`)**: compared monthly values with monthly means of the daily file for the same county-months (correlation by year, median absolute difference) and checked monthly-only counties against the national mean. This is a data-quality check on the outcome alone; it goes slightly beyond "metadata" and is disclosed here. No county outcome distribution (mean, SD, quantiles of the plan's Y1/Y2) was computed. |
| 2026-12-08 | `raw/Affinity - State - Daily.csv` | Counted states non-missing per series in July 2023 only. No state outcome values were summarized. |
| 2026-12-08 | `raw/Affinity - National - Daily.csv` | Monthly means, window changes and within-window SD (`s03`). Allowed (national series). |
| 2026-12-08 | `raw/GeoIDs - County.csv`, `raw/GeoIDs - State.csv` | Used OI's own `county_pop2019` and state codes for coverage shares. These are OI crosswalk files, not Paper 1 files. Population is a Paper 1 control ingredient but was not linked to any proxy. |
| 2026-12-08 | FRED regional CPI-U (`CUUR0100SA0`–`CUUR0400SA0`) | Downloaded; national-window changes computed. |
| 2026-12-08 | OI documentation, data dictionary, revisions log | Read. |
| 2026-12-08 (after review) | County monthly and daily files, OI state and national files, OI GeoIDs population | **Outcome-only smoothing diagnostics (`s05`)** requested by the referee (M3): month-to-month SD, autocorrelation, equality with state/national values, deviation from state series and between-file correlation, by 2019 population decile. No exposure or control. Disclosed as going beyond "metadata". The cross-county SD of the plan's outcomes was **not** computed. |
| 2026-12-08 (after review) | National series, plan windows v2 (`s03`, appended) | National values for Y1\*, Y3, Y4. |
| 2026-12-08 (after review) | Paper 1 published Figure 3 (`lme_paper/analysis_study3/figures/fig3_passthrough.png`) | Viewed to state in the disclosure which tercile was higher before Feb 2022 (low-local-retail tercile slightly higher). This is already-published Paper 1 output. |
| 2026-12-08 (after review) | `sha256sum` of Paper 1's `analysis_study3/raw/oi/Affinity - County - {Monthly,Daily}.csv` | Identical to this add-on's files. Not opened. |
| 2026-12-08 (after review) | `lme_paper/analysis/results.md` and the header and outcome column of `analysis/output/all_estimates.csv` (Paper 1 state analysis) | Read to name the state proxy (`sh_lt500_retail`). No state spending was linked. |
| 2026-12-08 (freezing) | BLS public CPI-U file `https://download.bls.gov/pub/time.series/cu/cu.data.1.AllItems` (hash in `SHA256SUMS.txt`) | Downloaded at the author's request; national (CUUR0000SA0) and regional (CUUR0100SA0–CUUR0400SA0) CPI-U plan-window changes computed (`scoping/s06`). This is a price series only, not an outcome–exposure merge. BLS blocks anonymous downloads, so the request carried a descriptive User-Agent header naming the project with a placeholder address; no message was sent to BLS. Earlier attempts (FRED national series, BLS API) failed. |
| Before and during drafting | `paper1/manuscript/paper_v2.md`; `paper1/replication/analysis_study3/PREREGISTRATION.md`; `scripts/03_passthrough.py`; `scripts/05_figures_tables.py`; `paper2/analysis_plan_v3_FROZEN.md` | Read as text only, to copy controls, proxies, format and to document Paper 1's prior contact with Affinity data. No script was run. |

## Not touched

- `paper1/replication/analysis_county/clean/county_analysis_dataset.csv` (proxies and controls): **not opened.**
- `paper1/replication/analysis_study3/clean/study3_analysis_frame.csv`: **not opened.**
- Any other file containing local-ownership proxies, controls or Paper 1 outcomes: not opened.
- No figure was produced.

## Prior contact by the project (not by this scoping)

Paper 1 already merged Affinity county `spend_all` (monthly file, **the same file, identical hash**) with all six proxies for January 2020 to February 2022 in its pre-specified pass-through test (about 729 Womply-covered counties), and Paper 1's figure script plots median Affinity spending by local-retail tercile through February 2022. The author and project agents have therefore seen exposure-linked spending for 2020 to February 2022. This is disclosed in the plan and is the reason the confirmatory outcome is a change measured from the end of that window.
