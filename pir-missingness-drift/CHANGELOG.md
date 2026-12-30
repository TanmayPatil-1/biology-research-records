# Changelog — pir-missingness-drift

**Status: Preliminary** (not peer-reviewed; Settled requires
independent rerun + claims audit + record gates + logged promotion).

## 2026-12-30 — Preliminary record created (accessibility-corrected copy)

- Headline: PIR missing among adults 20+, interview-weighted —
  3.93% (SE 0.30, n=4,979) in 2005–06 trough to 17.87% (SE 0.92,
  n=7,809) in 2021–23, exactly as in README.
- Wounded survivor: point-estimate bias modest; claim is
  identification loss + decomposition + loss of public decomposition.
- Accessibility pass: house-shape README (plain language first,
  figure + standalone alt text, headline tables with n/SE, glossary,
  How to cite, license links), Figure 1 from committed aggregates,
  `results/headline.csv`, filled license years.
- Reproduction: `bash reproduce.sh` → headline MATCH,
  `REPRODUCE_STATUS=AGGREGATES_ONLY`. Full CDC rerun consolidation
  (out-of-package scratch, no `data/all.pkl` in tree) still owed —
  do not claim FULL.
- Independent rerun: not yet recorded. Claims audit: not yet recorded.
- Exclusion screen: aggregates only, no participant rows found in
  package at audit (2026-12-30); final publish screen still owed.

- 2026-12-30: independent rerun exact, claims/attacker fixes applied, Preliminary publish.
