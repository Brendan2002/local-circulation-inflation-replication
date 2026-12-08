"""Assemble results.md from narrative + verbatim pre-registration + generated tables."""
from pathlib import Path
B = Path(__file__).resolve().parents[1]
pre = (B / "PREREGISTRATION.md").read_text().replace("# County study — pre-specified analysis plan", "## Pre-registration (verbatim; written before estimation)")
pre = pre.replace("\n## ", "\n### ").replace("### Pre-registration (verbatim", "## Pre-registration (verbatim")
txt = (B / "results_narrative.md").read_text().replace("{{PREREG}}", pre).replace("{{TABLES}}", (B / "output" / "tables.md").read_text())
(B / "results.md").write_text(txt); print(len(txt))
