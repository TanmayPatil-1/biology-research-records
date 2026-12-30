# Data provenance — polysorbate-vaccine-own-naming

Snapshot: 2026-12-30 census; DailyMed database published
2026-12-29.

## Sources
- DailyMed SPL repository; frame: drug_name=vaccine search (81
  documents) − 21 repackager − 3 homeopathic = 57 original-packager
  documents, 54 brands. Retrieval/classification code in code/
  (authoritative). Frame audit: wider query-bounded frame 79
  documents, polysorbate 30, own-named 0/30; frame remains
  name-search-bounded, not exhaustive.
- European anchor (primary): EMA/CHMP/190743/2016 polysorbates
  guideline https://www.ema.europa.eu/en/scientific-guidelines/polysorbates
  (parenteral, zero threshold, allergic-reactions statement plus
  amount; annex entry April 2024, phased implementation — policy
  text vs US documents, not an EU label census).
- US rule caveat: 21 CFR 610.61(l),(n) sensitizing-substance /
  inactive-ingredient package-label rule, satisfiable by reference
  to the enclosed circular:
  https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol7/xhtml/CFR-2025-title21-vol7-sec610-61.html
  No polysorbate-specific own-naming mandate found (search-bounded).
- Amount corroboration: CHOP Vaccine Education Center polysorbate
  ingredient table,
  https://www.chop.edu/vaccine-education-center/vaccine-safety/vaccine-ingredients/polysorbate-80
  (lists amounts, not warning naming).

## Exclusion cascade (census)
81 name-search hits → −21 repackager → −3 homeopathic → 57 documents
/ 54 brands (3 display-panel-only stubs) → polysorbate-containing
25/57 (43.9%) → own-named 0/25 (0.0%), generic substitute
22/25 (88.0%), amount stated hand-checked 22/25 (88.0%).
Latex named anywhere 48/57 (84.2%); latex in warning sections
3/57 (5.3%). Stub-excluded: 54 documents, polysorbate 24,
own-named 0/24, generic 22/24, amount 22/24.

## Definitions
Own-named: polysorbate inside Contraindications/Warnings/
Precautions sections (Highlights checked: 0/25). Generic
substitute: loose "any component/ingredient"-type hypersensitivity
language in those sections (strict phrasing alone 6/25). Amount:
quantity of polysorbate itself, hand-checked in all 25 (proximity
regex 23/25 overcounts; screen 25/25 falsified, never quote).
Dedup unit: brand (documents reported alongside).

## What is NOT redistributed
Raw SPL text, excerpts, per-document absence lists — scratch only,
outside the package. Committed data = aggregates in results/ only.
