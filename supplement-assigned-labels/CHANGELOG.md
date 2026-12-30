# Changelog

## 2026-12-30 — Preliminary package assembled (not yet published)

Accessibility/package build from the HUNT-H2 supplement skeleton
(scripts + results, previously no README). Added: full README with
plain-language summary first, supplement-only primary denominator
(16.9% of reports / 31.2% of users; supplement+antacid secondary),
results tables, Figure 1 with alt text, one-command reproduce.sh
with download-to-scratch and numeric comparison, requirements,
MIT + CC BY 4.0 licenses scoped to NHANES, data provenance, and
AI disclosure. One code change versus the skeleton:
scripts/analysis.py no longer falls back to an internal absolute
data path; it reads only data/ (the scratch copy in reproduce).
No numbers changed. Status remains Preliminary; the full
download reproduction was not rerun in this accessibility build
(independent rerun is a Settled/publish gate, owned by the rerun
lane). Novelty downgrade stands: the 2021–23 report-level match
distribution was already published by NCHS (Mar 2025 whitepaper
Fig. 3); headline residue is user-level rates, nutrient shares
with SEs, and UL-reclassification sensitivity.

## 2026-12-30 — Publish-lane fixes applied, Preliminary publish

Independent fresh-download rerun (exact), claims/novelty audit, and
attacker review applied before publishing: supplement-only primary
denominator throughout (nutrient shares and UL recomputed on it;
calcium share 12.6% → 14.7%); reasonable/default (4–5) split from
no-match (6); adult-user rate stated beside 60+; all five DSQ
cycles included with expected-report-count assertions (2013–14
23.8%, 2015–16 21.8% assigned reports — in-home cycles were not
stable); age-specific calcium UL; incomplete-days persons no
longer zero-filled in UL analysis; non-response wording corrected
(weighted missing 0.35%); B6 demoted (wide CI); iron top-product
concentration disclosed. Report share credited as replication of
NCHS Mar 2025 whitepaper Fig. 3. Status: Preliminary.
