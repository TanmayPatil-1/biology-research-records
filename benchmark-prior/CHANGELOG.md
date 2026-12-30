# Changelog — benchmark-prior

## 2026-12-30 — Preliminary package draft (not published)
- Independent rerun from a fresh Zenodo download (record 20047324 v1.0.0;
  MD5/SHA256 verified): JAMA C=496/1,314 (37.7%), NEJM balanced (p=0.68),
  zero model-output files among 118, 80 JAMA + 90 NEJM referenced local
  result files absent. All headline counts asserted in code.
- **Correction vs the earlier draft report:** the field
  table previously conflated modal-letter share with C share. Oncology
  C=30.6% (B modal, 36.1%) and Diagnostic Test Interpretation C=25.4%
  (B modal, 33.8%); "every field stratum C>=33.8%" is false. Correct core
  statement: n>=47 strata C range 25.4-47.9%, C sole-modal 7/10,
  tied-modal 1/10. Overall claim unchanged.
- Field label for the n=215 stratum is the deposited label
  "Clinical Challenge" (not inferred "JAMA Otolaryngology").
- House package assembled: plain-language README (Preliminary + AI
  disclosure), key-numbers/field tables, Figure 1 PNG+PDF with alt text
  and figure_data.csv, reproduce.sh with hash/count asserts,
  DATA_PROVENANCE.md, LICENSE-MIT + LICENSE-CC-BY-4.0, requirements.txt.
  No CITATION.cff (house records do not use one; citation block in README).
- Not published, not pushed, no outreach. Held material excluded;
  aggregate counts only.
