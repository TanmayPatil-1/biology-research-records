# Changelog

## 2026-12-30 — Published Preliminary (ctgov-removed-countries)

- Published to Biology Research Records as Preliminary under explicit
  waiver of the K6 record-history hand-validation gate, with the
  limitation attached in README Caveats and How to cite. No mechanism,
  timing, or conduct language; Settled status requires K6.
- Publish-lane verification (7 workers): independent fresh pull of the
  primary cohort reproduced 62/62 aggregates exact; claims, novelty
  (EClinCloud row-grain count cited, K7 narrowed), accessibility, and
  attacker audits applied — era both-grain sensitivity (2017–22
  22.50%/6.61%), currently-multicountry sensitivity (19.39%),
  clustering, sponsor standardization, expanded rename check
  (3/4,298 = 0.07%), and denominator corrections added to code,
  results, and README.
- Full fresh-download `./reproduce.sh` run at publication: census
  download/analysis completed (≈27 min, same snapshot
  2026-12-29T10:00:05); cached rerun completed end to end with all 15
  headline checks MATCH and `REPRODUCE_STATUS=FULL`.

## 2026-12-30 — Preliminary package assembled

- Census results frozen from the 2026-12-30 run (API v2 snapshot
  dataTimestamp 2026-12-29T10:00:05): primary cohort interventional,
  StartDate 2015-2022; secondary cohorts 2010-2014 and 2023-2024
  reported separately, never pooled into the headline.
- Headline carries both grains inseparably (trial-level and
  country-instance-level) plus the excluded-mass disclosure
  (ever-single-country-removed and zero-current-country trials).
- Record-history hand-validation remains an open gate: history
  endpoints returned 404/403 and were not bypassed; extraction
  concordance (30/30) is not history confirmation. See README
  "Pending gates" before any publication decision.
- Aggregates only; no per-trial rows or NCT list shipped.
