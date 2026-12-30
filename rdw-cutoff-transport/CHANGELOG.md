# Change log — rdw-cutoff-transport

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance.

"Independently rerun" means checked by a separate team/agent within the
same AI-assisted programme that produced the record — not external peer
review.

## 2026-12-30 — Initial package (Preliminary)

- Origin claim: Chu, Liu & Kuang, *Open Medicine* 2025 (NHANES 2003–04):
  RDW >12.7% for early kidney injury, claimed AUC 0.86, sensitivity
  87.5%, specificity 71.42%.
- Independent rerun from fresh public NHANES downloads (2003–04,
  2015–16, 2017–18, 2021–23), paper case-vs-control definition plus
  screening denominator, strict >12.7% headline with ≥12.7% variant for
  reconciliation, CKD-EPI 2021 primary / 2009 sensitivity, survey-weighted
  proportions with Taylor SEs, PSU-cluster bootstrap AUC CIs,
  adjusted-model attribution test, subgroup and net-benefit checks, and
  the NLR/UHR appendix null bundle.
- Correction vs the internal hunt summary that seeded this package: that
  summary's modern sensitivity/specificity/flag-rate (0.945 / 0.095 /
  91%) used RDW ≥12.7%; the claimed cutoff is >12.7%, giving
  0.918 / 0.128 / 87.8% (85.7% weighted). AUC 0.600 is unchanged. The
  hunt summary's origin AUC 0.616 was the screening denominator; the
  paper's case-vs-control denominator gives 0.633. Conclusions unchanged.
- House packaging: plain-language summary first, Preliminary label, AI-use
  disclosure, MIT (code) + CC BY 4.0 (text/figures/aggregates) licenses,
  `reproduce.sh` with scratch outside the package and headline asserts,
  pinned `requirements.txt`, aggregate-only `results/` (no
  participant-level data), figure with alt text.
