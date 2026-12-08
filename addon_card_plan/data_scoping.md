# Data scoping: Paper 1 add-on (card spending)

Brendan Couzens · scoping notes for `analysis_plan_DRAFT.md` · prepared 2026-12-08 (UTC)

This file records what the Opportunity Insights Economic Tracker card-spending data contain, how much of the country they cover, and what the national series show. It was written under the contamination rules in the task: only metadata, coverage, missingness and national series were examined. **No spending file was merged with any exposure (local-ownership proxy) or control file, and no correlation, regression or plot linking spending to exposure was computed.** The full log is in `contamination_log.md`.

---

## 1. Files

All files were downloaded on 2026-12-08 at about 04:23 UTC from the Opportunity Insights GitHub repository (`https://raw.githubusercontent.com/OpportunityInsights/EconomicTracker/main/data/` and `.../main/docs/`). The data page is https://opportunityinsights.org/data/. The October 2020 PDF documentation is https://opportunityinsights.org/wp-content/uploads/2020/10/oi_tracker_data_documentation.pdf. SHA-256 hashes are in `SHA256SUMS.txt`; the plan freezes this vintage.

| File (in `raw/`) | Content | Rows / units |
|---|---|---|
| `Affinity - County - Monthly.csv` | year, month, day_endofmonth, countyfips, freq, `spend_all`, `spend_s_all`, provisional | 155,788 rows; 1,972 counties; Jan 2020 to Jul 2026 |
| `Affinity - County - Daily.csv` | year, month, day, countyfips, freq, `spend_all`, provisional | 1,616,585 rows; 1,637 county codes (1,612 ever non-missing); 2018-12-31 to 2024-06-16; 7-day moving average to 2022-06-05, weekly after that |
| `Affinity - State - Daily.csv` | state series incl. sector (`spend_inperson`, `spend_retail_w_grocery`, `spend_grf`, …) and income-quartile (`spend_all_q1`…`q4`) series | through 2024-06 |
| `Affinity - National - Daily.csv` | national versions of the same series | 2018-01 to 2024-06-16; freq `d` then `w` |
| `GeoIDs - County.csv`, `GeoIDs - State.csv` | OI crosswalk; county 2019 population (`county_pop2019`) | 3,142 counties |
| `oi_tracker_data_documentation.pdf` / `.md`, `data_dictionary.md`, `oi_tracker_data_revisions.md` | documentation (2020 PDF; current GitHub docs; revisions log) | — |
| `fred_CUUR0{1,2,3,4}00SA0.csv` | CPI-U, all items, not seasonally adjusted, Northeast / Midwest / South / West (FRED) | monthly |

The national CPI-U series could not be downloaded: FRED returned HTTP 502/404 for CUUR0000SA0 and CPIAUCSL, and the BLS public API rejected the request (daily quota). National deflation figures below use the **unweighted average of the four regional CPI-U indexes**, labelled "avg4". This is an approximation and must be replaced by CUUR0000SA0 at freezing (see plan, step 1 of registration).

Scripts and outputs: `scoping/s01_coverage.py` (→ `s01_coverage_out.txt`), `s02_monthly_vs_daily.py` (→ `s02_out.txt`), `s03_national.py` (→ `s03_out.txt`), `s04_monthly_coverage.py` (→ `s04_out.txt`).

## 2. What the spending index is

From the documentation (`oi_tracker_data_documentation.md`; Chetty et al., tracker paper, https://opportunityinsights.org/wp-content/uploads/2020/05/tracker_paper.pdf):

- **Source:** aggregated credit and debit card transactions from Affinity Solutions.
- **Geography:** transactions are assigned to the **cardholder's residential ZIP code**, not the merchant's location. A county value is spending by residents of that county wherever it occurs, including online and outside the county.
- **Index:** seasonally adjusted change relative to January 6 to February 2, 2020. Each value is divided by the corresponding 2019 value (indexed to January 7 to February 3, 2019), with holidays aligned to the same holiday in 2019. So 0.17 means spending 17% above the January 2020 level after removing the 2019 seasonal pattern. The index is **nominal**.
- **Per card, not total:** since the March 15, 2022 revision, spending is measured per card outside February to August 2020, to strip out growth in payment providers' customer bases (revisions log). The series therefore tracks spending per active card, not total resident spending, and does not respond to population change or card adoption.
- **Masking and suppression:** counties with average daily spending below $70,000 in January 2019 are masked; counties with multiple structural breaks (provider entries/exits) are dropped; cells with fewer than 5 transactions are suppressed.
- **Frequency:** daily (7-day moving average) to June 5, 2022, weekly afterwards (revisions log, August 12, 2022).
- **Provisional data:** the last three weeks are provisional and revised.
- **Revisions relevant to 2021–23:** March 15, 2022 (per-card method; downward revision mainly in 2H 2021), June 15, 2022 (2019 base re-estimated), September 9, 2022 (chain-weighting error corrected), July 21, 2023 and March 14, 2024 (holiday alignment), August 15, 2023 ("larger sample of consumer spending data from 2022 to present, resulting in small revisions"). The window used in the plan sits across several of these, which is one reason the plan freezes a single vintage.
- **Sector definitions (state and national only):** in-person services = ACF, HCS, AER, TWS, REN, REP, PLS; retail including grocery = BLD, CLO, ELC, FBS, FUR, GEN, SPO plus grocery; `grf` = grocery and food stores.
- **Income quartiles (state and national only):** based on the cardholder ZIP's median household income (ACS 2014–18); Q1 below about $46k, Q4 above about $78k.

## 3. Coverage and missingness

### 3.1 Which breakdowns exist at county level

| Series | County | State | National |
|---|---|---|---|
| Total (`spend_all`) | yes | yes (50 of 51; DC missing in Jul 2023) | yes |
| In-person services, retail, grocery | **no** | yes (50) | yes |
| Low- vs high-income ZIP (`q1`, `q4`) | **no** | Q1: 47 (AK, DC, HI, RI missing); Q4: 48 (AR, DC, ME missing), Jul 2023 | yes |

**The requested county breakdowns by sector and by ZIP income do not exist in the public files.** At county level only total spending is available. Sector and income-quartile paths can be studied only at state level (N ≤ 50) or nationally.

### 3.2 Monthly county file (proposed primary)

- 1,972 of 3,142 counties; every covered county is non-missing in every month from January 2020 to July 2026 (balanced panel). July 2026 is flagged provisional; the last non-provisional month is June 2026.
- Covered counties hold **93.9% of the 2019 population**. Median 2019 population: 47,606 covered vs 9,897 not covered. The smallest covered county has 1,693 residents.
- Coverage falls steeply with size: 18.0% of counties under 10,000 residents are covered, 34.8% under 25,000, 47.2% under 50,000.
- By state (covered/total): AK 10/29, AL 37/67, AR 21/75, AZ 14/15, CA 53/58, CO 45/64, CT 7/8, DC 1/1, DE 3/3, FL 65/67, GA 94/159, HI 3/5, IA 54/99, ID 30/44, IL 74/102, IN 53/92, KS 37/105, KY 47/120, LA 43/64, MA 12/14, MD 23/24, ME 15/16, MI 70/83, MN 71/87, MO 43/115, MS 31/82, MT 23/56, NC 79/100, ND 31/53, NE 42/93, NH 10/10, NJ 21/21, NM 24/33, NV 10/17, NY 56/62, OH 70/88, OK 34/77, OR 28/36, PA 58/67, RI 4/5, SC 39/46, SD 31/66, TN 53/95, TX 138/254, UT 22/29, VA 105/133, VT 8/14, WA 31/39, WI 62/72, WV 18/55, WY 19/23. Lowest shares: AR 28%, MO 37%, KS 35%, WV 33%, AK 34%, KY 39%.
- Connecticut: 7 of the 8 county codes in the OI GeoIDs file are covered. Which county scheme (legacy counties or planning regions) the Paper 1 merge needs is a pre-merge check in the plan.

### 3.3 Daily/weekly county file

- 1,612 counties ever non-missing (about 1,608 on any date); 83.4% of 2019 population; median population 54,092 covered vs 12,588 not.
- Series ends 2024-06-16. Weekly from June 2022.
- Thinner in small-county states than the monthly file (e.g., AR 7/75, KS 18/105, MO 19/115, KY 34/120, DC 0/1).

### 3.4 The two county files disagree

This is the most important data-quality finding.

- County sets: 1,597 counties in both; **375 only in the monthly file**; 15 only in the daily file.
- For overlapping county-months, the monthly value and the mean of the daily/weekly values in the same month correlate 0.870 (2020), 0.733 (2021), 0.689 (2022), 0.667 (2023) and 0.648 (2024). Median absolute differences are 0.033 to 0.077 index points, which is as large as the national change being studied (Section 4).
- The monthly-only counties are not a copy of the national series (1.5% of their rows equal the national monthly mean).
- The monthly county file is **not described in `data_dictionary.md` or the documentation**, and its commit history starts in 2026 (updates April to August 2026, after the daily file's last update on 2024-06-25). It appears to come from a different, later processing run with a different masking rule, but no public document says so.
- **Same vintage as Paper 1 (corrected after referee review).** Paper 1's `lme_paper/analysis_study3/raw/oi/Affinity - County - Monthly.csv` and `... Daily.csv` (downloaded 2026-12-08 01:50 UTC) have the same SHA-256 hashes as the files here (`3d200d4a…858f`, `dd7818ef…6c2f`). Paper 1's pass-through test therefore used exactly these values for January 2020 to February 2022 (about 729 Womply-covered counties).

Implication for the plan: pre-specify one file as primary (monthly), report the other as a robustness check, and treat a sign change between them as a fragility flag. The undocumented origin of the monthly file is a stated limit. (Asking Opportunity Insights about it is an option for the author; no external contact was made here.)

### 3.5 Outcome-only smoothing diagnostics (added after referee review)

Requested by the referee (M3) to check whether the undocumented monthly file is modelled or shrunk toward state or national values in small counties. Script `scoping/s05_smoothing_checks.py`; uses spending and OI's 2019 population only; Jan 2021–Dec 2023; deciles of 2019 population over all 3,142 counties.

| Pop. decile | Monthly: counties | Monthly: median SD of Δℓ | Daily: counties | Daily: median SD of Δℓ | Corr. between files | Median abs. diff. (log pts) |
|---|---|---|---|---|---|---|
| 1 (smallest) | 30 | 9.16 | 17 | 5.82 | 0.737 | 8.46 |
| 3 | 104 | 9.70 | 80 | 7.20 | 0.716 | 6.09 |
| 5 | 186 | 8.47 | 150 | 6.20 | 0.688 | 6.07 |
| 8 | 300 | 6.77 | 260 | 4.72 | 0.639 | 5.14 |
| 10 (largest) | 312 | 4.69 | 281 | 2.43 | 0.762 | 3.76 |

Full table in `scoping/s05_out.txt`. Findings:

- The monthly file is **noisier, not smoother**, than the daily file in every size decile (month-to-month SD of Δℓ about 1.3 to 1.9 times larger).
- County-months exactly equal to the state or national value: 0.0–0.1% in both files and all deciles.
- First-order autocorrelation of Δℓ is about −0.3 to −0.44 in both files, similar across deciles (consistent with month-level noise, not smoothing).
- The SD of a county's deviation from its state series is larger in the monthly file (3.9–7.9) than the daily file (2.0–6.0).
- The monthly file has no provisional rows in 2021–23.

So there is no sign that small-county values in the monthly file are pulled toward state or national means. Its extra noise lowers precision but would not bias a slope. Why the two files differ remains unexplained.

### 3.6 Selection

Covered counties are larger and more urban. Paper 1's local-ownership proxies are higher in small, rural counties, so the covered sample is likely to under-represent high-exposure counties and to have a compressed exposure range. This could not be checked without opening the exposure file, which was not done. The plan specifies how to report it after freezing.

## 4. National series (anchors for equivalence margins)

Monthly means of the daily/weekly national file (`scoping/s03_out.txt`). Index units = proportional change vs January 2020.

| Month | Total | In-person | Retail incl. grocery | Grocery | Q1 (low-income ZIPs) | Q4 (high-income ZIPs) |
|---|---|---|---|---|---|---|
| Jan 2020 | 0.000 | 0.001 | −0.007 | −0.007 | −0.001 | 0.002 |
| Apr 2021 | 0.075 | −0.070 | 0.210 | 0.124 | 0.147 | 0.027 |
| Oct 2021 | 0.114 | 0.019 | 0.197 | 0.106 | 0.163 | 0.075 |
| Feb 2022 | 0.152 | 0.077 | 0.233 | 0.131 | 0.203 | 0.112 |
| Jun 2022 | 0.171 | 0.121 | 0.221 | 0.157 | 0.224 | 0.129 |
| Dec 2022 | 0.161 | 0.109 | 0.171 | 0.157 | 0.219 | 0.118 |
| Jun 2023 | 0.182 | 0.136 | 0.208 | 0.180 | 0.238 | 0.138 |
| Dec 2023 | 0.171 | 0.164 | 0.134 | 0.158 | 0.221 | 0.131 |

Regional CPI-U (NSA) relative to January 2020: by August 2023, Northeast 1.158, Midwest 1.190, South 1.206, West 1.194.

**Plan windows** (100 × log points; pre = mean of Dec 2021–Feb 2022, post = mean of Jun–Aug 2023):

| Series | Y1: nominal change, pre → post | Y2: nominal level vs Jan 2020, post |
|---|---|---|
| Total | +5.24 | +16.89 |
| In-person services | +9.15 | +12.52 |
| Retail incl. grocery | −0.35 | +17.83 |
| Grocery | +4.49 | +15.19 |
| Q1 (low-income ZIPs) | +5.42 | +21.35 |
| Q4 (high-income ZIPs) | +4.99 | +13.23 |
| CPI-U, avg4 | +8.28 | +16.78 |
| CPI-U by region (NE / MW / S / W) | +7.15 / +8.34 / +9.08 / +8.51 | +14.32 / +17.14 / +18.26 / +17.37 |

Readings:

- Nominal card spending per card rose about 5.2 log points over the surge window while prices rose about 8.3, so **real spending per card fell about 3.0 log points nationally**. Relative to January 2020, nominal spending in mid-2023 (+16.9) roughly matched cumulative inflation (+16.8).
- The low- vs high-income gap in the surge-window change is small (Q1 +5.42 vs Q4 +4.99; gap 0.43 log points). Most of the Q1–Q4 difference built up in 2020–21 (stimulus period), not during the surge.
- The month-to-month SD of national log spending within Mar 2022–Aug 2023 is 1.22 log points, which is why the plan averages three months at each end.
- Regional inflation differs by about 1.9 log points over the surge window (NE 7.15 vs S 9.08). Under state fixed effects this variation is absorbed.

Earlier exploratory windows (Sep 2021–Feb 2022 → Mar 2022–Aug 2023) gave a nominal change of +4.74 and a real change of −2.01 (avg4); they are kept in `s03_out.txt` for transparency and are not used.

**v2 windows (after referee review).** 100 × log points, national monthly means (`s03_out.txt`, "V2 WINDOWS"):

| Series | Y1\*: Mar–Aug 2022 → Mar–Aug 2023 | Y3: Dec 2021–Feb 2022 → Jun–Aug 2022 | Y4: 2021 → 2023 |
|---|---|---|---|
| Total | +1.74 | +3.51 | +9.16 |
| In-person services | +3.07 | +5.66 | +18.14 |
| Retail incl. grocery | −1.74 | +0.79 | +0.56 |
| Grocery | +2.03 | +2.92 | +4.00 |
| Q1 (low-income ZIPs) | +1.94 | +3.59 | +8.52 |
| Q4 (high-income ZIPs) | +1.71 | +3.31 | +9.40 |
| CPI-U avg4 | +3.78 | +5.16 | +11.55 |
| CPI-U NE / MW / S / W | +3.10 / +3.62 / +4.24 / +4.14 | +4.63 / +5.48 / +5.56 / +4.96 | +10.14 / +11.44 / +12.65 / +11.92 |

Over Y1\*, real national card spending per card fell about 2.0 log points (1.74 − 3.78, using the four-region average).
