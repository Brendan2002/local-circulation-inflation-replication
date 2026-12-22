# Replication files: Does Local Economic Circulation Cushion Households Against Inflation?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24963387.svg)](https://doi.org/10.5281/zenodo.24963387)

Cite this package: Couzens, B. (2026). Replication package (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.24963388 (all versions: https://doi.org/10.5281/zenodo.24963387). The Paper 2 plan is registered on OSF: https://osf.io/yxkvr.

Brendan Couzens (2026). *Does Local Economic Circulation Cushion Households Against Inflation? County Evidence on Financial Distress and Local Income, 2021–2023.* Working paper, not peer reviewed.

- Author: Brendan Couzens, independent researcher, Connecticut, USA · hello@brendancouzens.com · ORCID [0009-0008-6313-1266](https://orcid.org/0009-0008-6313-1266)
- Paper: [`paper/Couzens_Local_Circulation_Inflation_2026.pdf`](paper/Couzens_Local_Circulation_Inflation_2026.pdf) (Markdown source: `paper/paper_v2.md`)
- Project page: https://brendancouzens.com/research/local-multiplier-effect

## Contents

| Folder | Study in the paper | What's inside |
|---|---|---|
| `analysis_county/` | County outcome test (H1), Sections 4–5.3 | Pre-specified analysis plan (`PREREGISTRATION.md`), build and analysis scripts, clean county dataset, estimates, figures, results |
| `analysis_county/revision/` | Post hoc robustness requested in review (Section 5.3, Tables B3, B6, B7) | Equivalence tests (TOST/SESOI), wild-cluster bootstrap, Conley SEs, Romano–Wolf, alternative proxies, individual-level Household Pulse Survey model |
| `analysis_study3/` | Income mechanism test (H4), Section 5.4 | Pre-specified analysis plan, scripts, clean dataset, estimates, figures, Walmart event study (exploratory) |
| `analysis/` | State-level survey analysis (Section 5.5) and M2 velocity context (Appendix A.4) | Scripts, clean state panel, estimates, figures |
| `paper2_exploratory_checks/` | Paper 2, exploratory checks on homeownership | Aging, civic-group and metro/non-metro checks: scripts, county data, results |
| `data/` | Appendix A.4 | FRED M2V snapshot (271 quarterly observations, 1959Q1–2026Q3) |

Each analysis folder has `scripts/` (run in numeric order), `clean/` (analysis-ready data), `output/` (estimates as CSV), `figures/`, and `results.md`.

## Raw data

Raw source files are **not** included because of their size (about 1 GB). All of them are free and public. Each `raw/SOURCES.md` lists every file with its exact download URL and retrieval date (December 2026). To reproduce from scratch, download those files into the matching `raw/` folder and run the scripts in order. The `clean/` datasets let you rerun every estimate without the raw files.

Main sources: Urban Institute *Debt in America*; Census SUSB, County Business Patterns, Nonemployer Statistics, ACS, Household Pulse Survey; FDIC Summary of Deposits; BLS QCEW; BEA regional accounts and price parities; USDA FNS and ERS; Opportunity Insights Economic Tracker; Holmes (2011) Walmart openings; AllThePlaces; FRED.

## Analysis plans

The county and mechanism tests each follow an analysis plan written and time-stamped before estimation, but **not filed with a public registry**. The state analysis has no dated plan. All analyses added in review are labeled post hoc. See the paper's Section 4.1 and Table B5.

## Software

Python 3.12. Package versions are in `requirements.txt`.

## Use of generative AI

Generative AI tools were used under the author's direction for literature search, data retrieval, code generation, analysis and drafting. The author reviewed the output and is responsible for the content. See the paper's declaration.

## Licenses

Code: MIT (see `LICENSE`). Paper, documentation and derived datasets: CC BY 4.0. Source data remain under their providers' terms.

## How to cite

Couzens, B. (2026). *Does local economic circulation cushion households against inflation? County evidence on financial distress and local income, 2021–2023* [Working paper]. https://brendancouzens.com/research/local-multiplier-effect
