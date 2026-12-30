# Changelog
- 2026-12-30: Preliminary package created. Fresh Socrata pull verified exact against the earlier same-vintage pull (603,133 rows, vintage 2026-12-29); CDC Aug 2026 methods page checked in full for floor documentation (none found); naive-mean damage and median falsification quantified; reproduce.sh asserts headlines offline from aggregates.
- 2026-12-30: Accessibility/house-format pass for staging (contents, key-numbers heading, glossary, figure caption/words, citation block, license scope line, requirements format, relative paths in code). No numbers or claims changed.
- 2026-12-30: Pre-publication gates: independent fresh-download rerun exact (same vintage; new-vintage drift still owed), claims/novelty audit and attacker review (21/30, fix-then-publish). Fixes applied: title 'floor' -> 'point mass', tail-weeks mean wording, mean-vs-median category decomposition (>=2-category 4.7/12.3/2.1%, SARS-CoV-2 skew control), all-sites pinned-median labelling, 2026 point-mass shares alongside pooled, FluFollower guard + Rhode Island weighted-average credits, aggregates/ rename (no data/ payload), PNG figure, reproduce status relabelled AGGREGATES_ONLY. No headline numbers changed.
- 2026-12-30 (v0.80.0): `nwss-wval` appendix update (no status/headline/record-count change):
  two-state tail concentration (VA 167 + OK 112 = 72.1% of 387 site–pathogen-week rows
  >1,000 (vintage 2026-12-29, 603,133 rows); 24/53 jurisdictions any; CA/TX/RI zero), era concentration by
  pathogen, population-weighted floor share (flu 57.2%→46.6%, RSV
  59.1%→48.4%, SARS-CoV-2 13.0%→5.9%), balanced-panel floor-by-population
  gradient, tenure sensitivity (confounded, non-causal), and a denominated
  downstream re-use receipt set (search-bounded, not a census of all
  re-users; 3 mean-type aggregators among 9 non-CDC
  products incl. California Cal-SuWers and oanor, live-verified
  2026-12-30; availability receipt only — no distorted published value
  shown). Vintage 2026-12-29 (rowsUpdatedAt 1798560187), 603,133 rows.
