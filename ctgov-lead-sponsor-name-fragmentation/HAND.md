# Hand coding: 60 sponsor name pairs/clusters/controls, two AI coders

Source names/counts: stats field-values top-250 exact lead-sponsor names
plus Essie search counts (aggregates.json), frozen 2026-12-30. Items are
pairs, clusters, triples, and clean controls drawn as a convenience set,
not a random sample. Categories in the original pass were not mutually
exclusive.

Categories: SAME = same entity, name variant/rename/acronym;
SUB = subsidiary or internal subunit/center/office (corporate-group
rollup); HIST = ownership-changing acquisition/spin-off/split lineage;
DISTINCT = separately governed legal entity, distinct campus/city/
institute, including affiliated-but-separate university hospitals;
COLLISION = search term or generic string mixing distinct entities.
Search-term expansion gaps (Sanofi, Astellas, AbbVie, Janssen) are
upper-bound universes including subsidiaries, not exact-name SAME
fragments, regardless of the underlying rename history.

## Counts

| Category | Original coder | Independent second coder |
|---|---:|---:|
| SAME | 14 | 12 |
| SUB | 16 | 14 |
| HIST | 8 | 7 |
| DISTINCT | 18 | 23 |
| COLLISION | 4 | 4 |

Agreement 50/60 = 83.3%, Cohen's kappa 0.78. All 10 disagreements are at
category boundaries; none is SAME versus DISTINCT. Clean controls and
triples inflate agreement; statistics describe this set only. A human
coder is owed before any stronger status.

## Disagreements (original -> second, with reason)

1. Novartis Pharmaceuticals/Novartis: SAME -> SUB. US subsidiary versus
   generic group name; group rollup legitimate, same-legal-entity not.
2. VA Office of Research and Development/US Department of Veterans
   Affairs: SAME -> SUB (office within department).
3. Tongji Hospital/Tongji Medical College: SAME -> SUB (affiliated
   teaching hospital versus the college).
4. Janssen R&D/Johnson & Johnson Pharmaceutical R&D: SUB -> SAME
   (rename/predecessor pair; strengthens that cluster as fragmentation).
5. Vanderbilt University Medical Center/Vanderbilt University:
   SUB -> DISTINCT (legally separate since April 2016).
6. University of Sao Paulo/USP General Hospital: SUB -> DISTINCT
   (state autarchy hospital, associated not subunit).
7. Seoul National University Hospital/Seoul National University:
   SUB -> DISTINCT (independent special corporation since 1978).
8. University Hospital Zurich/University of Zurich: SUB -> DISTINCT
   (separate public-law institutions).
9. McGill University Health Centre/McGill University: SUB -> DISTINCT
   (separate legal entity, affiliation contract).
10. Johnson & Johnson/Janssen: HIST -> SUB (subsidiary since 1961).

## Trial-weighted kill check

Non-largest-fragment trials in the five quantified clusters:
714 + 527 + 918 + 465 + 523 = 3,147. Legitimately distinct under a
corporate-group rollup definition, upper bound: Vanderbilt 523 plus
Upjohn/Viatris 434 = 957, i.e. 30.4%, below the pre-stated 40% kill
threshold. Lower bound (Vanderbilt only) 16.6%. Under a
separate-legal-entity definition including subsidiaries the share
would be 47.2%, so the rollup definition must be stated with every
cluster. DISTINCT controls (separate campuses/cities/institutes and
clean single-name sponsors such as Bayer) show raw-name grouping is
correct there; rollup must be entity-aware, which is the missing
public identifier.
