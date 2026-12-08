# Paper 2: results for Studies A and B

Results of the confirmatory analyses in the frozen plan (`paper2_plan/`, registered on OSF at https://osf.io/yxkvr).

- `results.md`, `results_narrative.md`: estimates and their interpretation.
- `results_audit.md`: an independent referee audit that re-ran both confirmatory models. It lists 7 must-fix items, and all of them are applied.
- `DEVIATIONS.md`: every departure from the plan. §E gives an honest timeline with file timestamps. The analysis frames were built before the OSF submission, but no exposure–outcome statistic was computed before it. Entries D1–D28 can't be verified as written before the merge.
- `scripts/`, `output/`, `figures/`: code to reproduce, output tables and figures. Raw and cleaned data are not included (all are public; see the download logs and scripts).

Summary: HA1 (homeownership) is positive and significant after Holm correction, but its size is inconclusive. HB1 (2007–10 job loss) is significant as registered, but it is not robust: it is ~0 in a post-hoc model that controls for 2007 employment, unweighted, or without the top-50 metros. The results are associations, not causal effects, and firm size is not the same as ownership.
