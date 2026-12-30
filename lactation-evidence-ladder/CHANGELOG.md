# Changelog

## 2026-12-30 — gated Preliminary draft assembled (status: Preliminary, gated)
- Package built by HUNT-D2 worker 7 from HUNT-D worker 7 ladder cheap test
  and HUNT-A workers 1/4/5/6/7 reports. Feasibility counts frozen in
  results/feasibility_counts.json (openFDA snapshot 2026-12-29).
- Headline "X% lack lactation data" explicitly killed on prior art
  (Byrne 2020; 422-NME study); replication/update + ladder framing adopted.
- results/dedupe_summary.json and results/handval_summary.json are gated
  placeholders pending HUNT-D2 workers 1–2. No ingredient-level rate claimed.
- reproduce.sh exits 3 (PARTIAL) by design until gates clear.
- "Independent" programme checks are separate AI agents, not peer review.

## 2026-12-30 — Preliminary (PUBLISH-D2 worker 1)
- Blinded validation completed: v1 FAILED (weighted R1 accuracy 85.2%);
  classifier v2 frozen + fresh blinded holdout (weighted R1 accuracy 91.6%,
  weighted kappa 0.815, collapsed 86.0% descriptive-with-caveat).
  Validation-adjusted substance-set R1 67.5% (95% CI 62.8-72.3) vs
  classified 63.4% (1,102/1,739). Sole AI coder disclosed.
- Headlines supersede hunt numbers (v1 classifier): label 38.8%, generic
  57.0%, substance-set 63.4%, single-substance 67.9%. Corrected phrase
  co-carry 7,468/19,591 = 38.1% replaces 7,486/38.2% everywhere.
- LactMed cross-check n=12 added (1/10 monographs discordant).
- Figure with alt text added; reproduce.sh now asserts headline counts
  exactly (exit 0 FULL / 2 drift / 1 failure). Placeholders replaced.
- Status: gated-draft -> Preliminary. Not peer-reviewed.
