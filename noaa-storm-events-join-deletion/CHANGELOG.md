# Changelog

## 2026-12-30 — Preliminary record

- Aggregate audit of NOAA/NCEI Storm Events bulk files, 17 sampled
  years (1996, 2000, 2005-2010, 2015, 2018-2025), pinned vintages in
  `code/analyze.py`: inner join of details to locations retains 21.4%
  of deaths pooled over sampled years from 2007 onward (9.6% in 2024),
  heat location coverage 0.0% from 2007 onward, county-designated
  location coverage breaking after 2020 to 58.4% by 2024, fatalities-join
  multiplication median 6.43x, and exact replication of a public double-merge analysis (826/137/174).
- Package aggregates-only (no raw bulk files, no person-level
  records) with figure + alt text, provenance, licenses, and
  one-command reproduction. Status: Preliminary, not peer-reviewed.
  Independent re-run (fresh download, exact) and claims/attacker/
  falsification audits completed 2026-12-30; attacker 19/30 as-is,
  flip conditions evidenced in-package (distinct-vs-summed headline,
  denominator fixes, reproducibility fixes) for conditional
  Preliminary publication. Owed before Settled: systematic uptake
  sweep, unsampled-year census, cross-tabs.
