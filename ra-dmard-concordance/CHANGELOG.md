# Changelog — ra-dmard-concordance

**Status: Preliminary** (not peer-reviewed; Settled requires
independent rerun + claims audit + record gates + logged promotion).

## 2026-12-30 — Preliminary record created (accessibility-corrected copy)

- Headline: pooled NHANES 1999–2018, adults 20+ — RA label 4.13%
  (SE 0.12, n=54,966 known status); broad DMARD concordance among
  RA-labelled 10.31% (SE 0.86, n=2,952); DMARD-concordant core
  0.43% (SE 0.04), exactly as in README. Inseparable caveat:
  DMARD non-use ≠ false RA.
- Accessibility pass: house-shape README (plain language first,
  caveat at top, figure + standalone alt text, headline table with
  named denominators/n/SE, glossary, How to cite, license links),
  Figure 1 from committed aggregates, `results/headline.csv`,
  filled license years.
- Known inconsistency retained, not hidden: broad + steroids is
  13.29% (systemic, `results2.json`, quoted) vs 14.07%
  (topical-inclusive, `results.json`); script consolidation owed.
- Reproduction: `bash reproduce.sh` → headline MATCH,
  `REPRODUCE_STATUS=AGGREGATES_ONLY`. Full CDC rerun consolidation
  (download step, `data/`/`tables/` paths, single drug-set
  definition) still owed — do not claim FULL.
- Independent rerun: not yet recorded. Claims audit: not yet recorded.
- Exclusion screen: aggregates only, no participant rows found in
  package at audit (2026-12-30); per-cycle small numerator cells
  flagged in README/results README; final publish screen still owed.

- 2026-12-30: independent rerun exact, claims/attacker fixes applied, Preliminary publish.
