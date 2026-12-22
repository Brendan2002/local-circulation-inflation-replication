# Paper 2: exploratory checks on the homeownership result

Code, county data and results for checks on aging, civic groups, and metro versus non-metro counties. These are **exploratory**, not part of the registered plan. They were rerun on December 22, 2026, after the main results and earlier figures for the same checks were known. The `draft` column in the scripts holds those earlier figures, for comparison.

Small-firm share (SUSB 2008, establishments in firms under 500 employees) is a proxy based on firm size. It does not measure local ownership.

## Run

Python 3 with pandas, numpy, scipy, openpyxl and xlrd. From this folder, using the county file provided (seconds, no downloads):

```
mkdir -p out && cp data/county_frame.csv out/
python3 scripts/02_estimate.py out
python3 scripts/03_reconcile.py out
python3 scripts/04_paper2_v4_spec.py out
```

This gives every row except the civic ones. For those, or to rebuild from the original files (about 1 GB):

```
bash scripts/00_download.sh raw
python3 scripts/01_build.py raw out
python3 scripts/02_estimate.py out
python3 scripts/03_reconcile.py out
python3 scripts/04_paper2_v4_spec.py out raw
```

| Script | What it does |
|---|---|
| `00_download.sh` | Downloads public files from Census, USDA ERS, BEA, FHFA and Penn State (NERCRD) |
| `01_build.py` | Builds the county file, following `../paper2_results/scripts/03_build_frame.py` but only for the variables needed here |
| `02_estimate.py` | Reproduces the registered result first (0.684, 95% CI 0.352 to 1.016, N = 3,091), then runs the checks, using `../paper2_results/scripts/estlib.py` |
| `03_reconcile.py` | Written after seeing those results: other forms of the age controls, and the civic rows without population weights or the 50 largest metros |
| `04_paper2_v4_spec.py` | The age checks exactly as the paper defines them. **Use these for the age results.** |
| `05_public_file.py` | Writes `data/county_frame.csv` from a full rebuild |

## Data and results

- `data/county_frame.csv`: 3,110 county units (Virginia independent cities merged into BEA areas, Connecticut included but not used in estimates), derived from US government files: Census Bureau, USDA Economic Research Service, Bureau of Economic Analysis and FHFA.
- The Penn State (NERCRD) civic measures are **not** in that file, because their terms ask for a citation but do not give permission to repost. `00_download.sh` fetches them from the source: Rupasingha, A., Goetz, S. J., & Freshwater, D. (2006, with updates). The production of social capital in US counties. *Journal of Socio-Economics*, 35, 83-101. https://doi.org/10.1016/j.socec.2005.11.001
- `output/`: `ch9_results.csv` (from `02`), `reconcile.csv` (from `03`) and `paper2_v4_spec.csv` (from `04`), all from the full rebuild.

| Main columns | Meaning |
|---|---|
| `E1` | % of establishments in firms under 500 employees, 2008 |
| `ho09`, `d_ho` | Homeownership rate 2005-09 (%); change to 2018-22 (points) |
| `opa09`, `d_opa` | Owner-occupied homes per 100 adults 2005-09; change to 2018-22 |
| `mix`, `within` | Age-mix and within-age parts of `d_ho` |
| `ma07`, `d_ma` | Median age 2007; change to 2022 |
| `pct65_07`, `d_pct65` | % aged 65+ in 2007; change to 2022 |
| `hs1534` to `hs65p` | % of householders in each age band, 2005-09 |
| `oXXXX_YY`, `hXXXX_YY` | Owner households and all households by householder age band and period |
| `pop07` | 2007 population (weight) |

## Two versions of the age checks

`02_estimate.py` was written before the paper's exact definitions were located, so its combined-age rows (A1, A2, A4, A5, A7, A8) use different controls. They are kept because they were run. `04_paper2_v4_spec.py` follows the paper: median age in 2007, householder shares 65+ and 15-34, and the changes in the 65+ share and in median age. It reproduces the paper's figures to three decimals (age-standardized: within 0.001) once one unit (15901, Maui and Kalawao, Hawaii) is left out of the rows that use median age, which is why those rows have N = 3,090. Keeping it moves no estimate by more than 0.005.

## Choices

- Every row uses the registered sample rules, controls, 2007 population weights, state fixed effects and state-clustered errors. Effects are per one SD of small-firm share in that row's sample.
- In `02_estimate.py`, householder age shares use bands 15-34, 35-44, 45-54, 55-64 and 65+ (ACS table B25007). The age split uses period-average weights.
- Non-metro means 2003 rural-urban continuum codes 4 to 9.
- Civic outcomes are associations per 1,000 people (2005) and the Penn State social capital index (2005 and 2009), without a baseline level as a control.
- Controls measured during the period, such as the change in the 65+ share, can absorb part of a real association.
