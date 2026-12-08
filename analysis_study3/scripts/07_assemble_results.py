from pathlib import Path
B = Path(__file__).resolve().parents[1]
s = (B/"results_narrative.md").read_text() + "\n\n## Tables\n\n" + (B/"output"/"tables.md").read_text()
s += "\n\n## Figures\n\n" + "\n\n".join(f"![{f}](figures/{f})" for f in ["fig1_coefplot_all_outcomes.png", "fig2_binscatter_primary.png", "fig3_passthrough.png", "fig4_walmart_event_study.png"])
s += "\n\n---\n\n## Appendix: pre-registration (verbatim)\n\n" + (B/"PREREGISTRATION.md").read_text()
(B/"results.md").write_text(s); print(len(s))
