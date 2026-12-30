# Changelog

## 2026-12-30 — Initial preliminary record

- Package prepared as a preliminary research record: NASEM summed-PFAS
  tier shares, medians, and represented-adult counts for NHANES
  2017–2018 vs August 2021–August 2023 (adults ≥20).
- Headline numbers independently rerun from fresh public NHANES
  downloads (PFAS_J/DEMO_J, PFAS_L/DEMO_L, TCHOL_L) with survey-weighted,
  Taylor-linearized SEs; all headline assertions in `code/analysis.py`
  passed against the discovery-stage values.
- Added detection-limit fill sensitivities (0 vs LLOD), analyte
  detection rates, Woodruff median CIs, and completeness accounting.
  Status: **Preliminary**, not peer-reviewed, not clinical guidance.

## 2026-12-30 — Appendix added (Preliminary)

- Added bounded uptake-census appendix: whether published NHANES papers sum
  PFOS/PFOA linear+branched isomers (38 codable papers; misuse is the minority,
  absence of a statement is not misuse). Per-paper coding in
  `data/coded_papers.csv`; consequence inputs in `data/consequence_numbers.csv`.
  Status remains **Preliminary**, not peer-reviewed, not clinical guidance.
