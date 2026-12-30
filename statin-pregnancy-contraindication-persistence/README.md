# Statin pregnancy contraindication persistence: a decomposition

**Status: Preliminary** — not peer reviewed, not clinical guidance.
AI-assisted analysis (Muse agents directed by Tanmay Patil) under human
direction. This is a label-text measurement audit: persistence of old
wording is **not** evidence of noncompliance, defiance, error, or harm by
anyone — the FDA's 2021-07-20 Drug Safety Communication *requested* removal and stated no deadline (individual supplement-request letters were not audited; see qualifiers, inseparable from every number). As-of: openFDA snapshot last_updated 2026-12-29, NDC Directory 2026-12-30, Orange Book EOBZIP_2026_11; counts go stale as sources update.
[Back to all records](../README.md)

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Headline results](#headline-results-2026-12-30-snapshot) ·
[Decomposition](#decomposition-where-the-residue-sits) ·
[Exact claim and qualifiers](#exact-claim-qualifiers-inseparable) ·
[Terms](#terms) · [Methods in brief](#methods-in-brief) ·
[Prior work](#prior-work-search-bounded-no-priority-claim) ·
[Pending before Settled](#pending-before-settled) ·
[Reproduction](#reproduction) · [How to cite](#how-to-cite) ·
[Licensing](#licensing) · [Sources](#sources)

## Plain-language summary

On 2021-07-20 the FDA *requested* removal of the pregnancy
contraindication — its strongest warning — from the whole statin class,
while still advising most pregnant patients to stop statins; the Drug
Safety Communication stated no deadline (individual supplement-request
letters were not audited). About 5.5 years later, in the openFDA
snapshot last updated 2026-12-29, 195 of 747 single-ingredient statin
label documents (26.1%; 195/743 = 26.2% of content-bearing documents;
combination products excluded, combo-inclusive 199/771) still listed
pregnancy in Contraindications. That pooled figure is **not** by itself
evidence of defiance or noncompliance, and it must be quoted only with
its decomposition into independent units — 37 distinct normalized
whole-Contraindications-section texts, 35 distinct ANDA numbers, and 11
original-packager documents: (a) packager structure — 184/195 residue
documents (94.4%) are structurally classified repackager/relabeler
documents (declared source/original-packager NDC differs from the
document's own product NDC), vs 11 original-packager residue documents;
residue rates are 184/634 (29.0%) among repackager/relabeler documents
and 11/113 (9.7%; 11/109 content-bearing) among original-packager
documents. Original-packager is not the same as application holder.
(b) two immediate-release forms with no updated document in this census
— lovastatin tablets 55/55 documents (70/70 listed product rows, 19
labeler names, 4 original-packager documents) and fluvastatin capsules
7/7 — while extended-release counterparts updated (fluvastatin ER 0/4
residue documents, Lescol XL revised 11/2023; Altoprev lovastatin ER
removed pregnancy/lactation contraindications 03/2024, marketing ended
2025-11-30, absent from the current census). (c) all 195 residue
documents carry an ANDA and none carries an NDA (of 8 NDA documents in
the census, 7 carry the updated pregnancy wording and 1 is
content-empty).

The residue is NDC-listed, not merely archival: each of the 195/195
residue documents has at least one product NDC listed in the FDA NDC
Directory file dated 2026-12-30 (exact SPL-document join also 195/195;
194/195 with at least one listing certified through ≥2026-12-31;
191/195 with all product NDCs current; zombie-listing caveats: 3
atorvastatin repackager documents remain listed under wholly
discontinued Orange Book applications and 1 residue document's listing
certification is not current). "Listed" means listed for commercial
distribution in labeler-submitted directory data — not dispensing
volume and not FDA-verified. At NDC-Directory product-row level
(labeler × product code; single-substance prescription products listed
on 2026-12-30), 244/1,146 rows (21.3%; 244/1,126 = 21.7% of rows
classifiable from the label census; 871 updated-wording, 11
content-empty, 20 not in census) carry a residue label — including
**70/70 lovastatin rows** (19 labeler names; 192 listed package NDCs)
and 9/9 fluvastatin capsule rows vs 0/4 extended-release rows. Product
rows and packages are not prescriptions or dispensing volume. This record is about label text, not about whether
statins should be used in pregnancy. Preliminary, AI-assisted, not peer
reviewed, not clinical guidance.

## Headline results (2026-12-30 snapshot)

openFDA drug/label snapshot `last_updated` 2026-12-29, fetched
2026-12-30; FDA NDC Directory file dated 2026-12-30; Orange Book
EOBZIP_2026_11. "§4" = the Contraindications section of the label;
"updated wording" = contains "when pregnancy is recognized" anywhere in the document and no pregnancy in Contraindications (both-templates = 0); it is a phrase proxy, not a verified §8.1 location. Documents ≠ product rows ≠ packages ≠ dispensing.

| Substance | Label documents | Pregnancy in Contraindications | Updated wording* | Neither† | Residue docs with ≥1 listed product NDC | Residue / listed product rows |
|---|---|---|---|---|---|---|
| atorvastatin | 261 | 39 (14.9%) | 221 | 1 | 39/39 | 50/397 (12.6%) |
| fluvastatin | 11 | 7 (63.6%) | 4 | 0 | 7/7 | 9/13 (69.2%) |
| lovastatin | 55 | 55 (100%) | 0 | 0 | 55/55 | 70/70 (100%) |
| pitavastatin | 15 | 0 | 13 | 2 | — | 0/42 |
| pravastatin | 119 | 31 (26.1%) | 87 | 1 | 31/31 | 40/181 (22.1%) |
| rosuvastatin | 175 | 42 (24.0%) | 133 | 0 | 42/42 | 49/284 (17.3%) |
| simvastatin | 111 | 21 (18.9%) | 90 | 0 | 21/21 | 26/159 (16.4%) |
| **Total** | **747** | **195 (26.1%)** | **548** | **4** | **195/195** | **244/1,146 (21.3%)** |

† The 4 "neither" documents are content-empty listing-only label
documents (no contraindications or pregnancy sections on DailyMed
either); residue among content-bearing documents is 195/743 (26.2%).
Combination products, counted separately: amlodipine/atorvastatin 1/15 residue, ezetimibe/simvastatin 3/9; combo-inclusive residue is 199/771. No document carries both templates.
Machine-readable versions: `results/tables.csv`,
`results/product_level.csv`, `results/marketed.csv`,
`results/formulation.csv`, `results/aggregates.json`,
`results/supplement.json` (aggregates only; no row-level data shipped).

![Horizontal bar chart of the share of statin labels still listing pregnancy as a contraindication on 2026-12-30, by substance, for label documents and for listed products. Lovastatin 55 of 55 documents and 70 of 70 products (100 percent); fluvastatin 7 of 11 documents and 9 of 13 products; pravastatin 31 of 119 and 40 of 181; rosuvastatin 42 of 175 and 49 of 284; simvastatin 21 of 111 and 26 of 159; atorvastatin 39 of 261 and 50 of 397; pitavastatin 0 of 15 and 0 of 42. Preliminary, AI-assisted, not peer reviewed; persistence is not noncompliance because the FDA set no deadline.](figures/decomposition.png)

*Figure: residue share by substance, documents vs listed products (see
table). Preliminary, AI-assisted, not peer reviewed. The pooled shares
are template-persistence measurements, never noncompliance findings.*

## Decomposition: where the residue sits

- **Packager structure.** By structural source-NDC classification (declared source/original-packager NDC differs from own product NDC; concordant 747/747 with the `is_original_packager` field — two openFDA structural fields agreeing, not external validation), 184/195 residue documents (94.4%) are repackager/relabeler documents and 11 are original-packager documents; residue rates 184/634 (29.0%) vs 11/113 (9.7%). Original-packager residue is 11 documents under the structural classifier (10 under the hand-built name-marker proxy, 185/195 = 94.9% repackager share); 9 of the 11 are applicant-holder documents after manual alias correction and 2 have a labeler different from the Orange Book applicant. Classifier choice does not change the decomposition. Repackager listing-update duties exist (FDA material: update at minimum twice yearly), but where the source/holder label itself retains pregnancy in Contraindications, faithful copying reproduces residue; this decomposition locates the residue and does not assign or absolve fault per document.
- **Formulation orphaning (descriptive, not causal).** The only two forms at 100% residue in this census are
  lovastatin immediate-release tablets (55/55 documents, 70/70 products)
  and fluvastatin immediate-release capsules (7/7 documents, 9/9
  products). Their extended-release counterparts updated: fluvastatin ER
  0/4 residue documents (Lescol XL revised 11/2023, still marketed);
  lovastatin ER (Altoprev) updated 03/2024, then marketing ended
  2025-11-30 and it is absent from current listings — so no updated
  immediate-release lovastatin label exists in current listings to copy.
  Both forms' reference listed drugs are discontinued (Mevacor for lovastatin tablets, Lescol for fluvastatin capsules; Orange Book EOBZIP_2026_11), and their
  reference-standard products themselves carry residue labels (a
  bioequivalence designation, not a labeling authority). Necessary
  counterexample, kept in frame: pravastatin's reference drug is also
  discontinued, yet 87/119 of its documents updated — a discontinued
  reference does not by itself orphan a template, and a route exists to update ANDA labeling after a reference drug is withdrawn (FDA generic-labeling resources; MODERN Labeling Act §503D). Orphaning language here is descriptive of the snapshot, not a proven cause.
- **Templates and applications.** 37 distinct normalized whole-Contraindications-section texts (statin/form/salt words, digits, punctuation stripped; whitespace-only normalization gives 71, alphanumeric 47 — never quote 37 without the normalization definition); 35 distinct ANDA numbers listed across the residue documents (one document lists two); all 195 residue documents carry an ANDA and none carries an NDA (of 8 NDA documents, 7 carry updated wording, 1 content-empty).
- **Listed, three ways.** Primary join (≥1 product NDC listed in the NDC Directory on 2026-12-30): 195/195 residue documents (listing is near-universal here: 747/747 census documents are listed). Exact label-document join: 195/195. Listing certification through ≥2026-12-31: 194/195. Orange Book: 192/195 residue documents list at least one application with ≥1 non-discontinued Orange Book product (2026_11 file); 3 atorvastatin repackager documents remain NDC-listed although every application they list is wholly discontinued in the Orange Book — NDC listing and Orange Book application status answer different questions. Listed package NDCs under residue-classified products: 627 (lovastatin 192), not dispensing volume. 125/195 residue documents have effective_time in 2024–2026 while retaining the pregnancy contraindication FDA asked to remove in 2021.

## Exact claim (qualifiers inseparable)

- **Never quote 195/747 (26.1%) of documents or 244/1,146 (21.3%) of
  products as defiance or noncompliance.** The FDA *requested* removal
  on 2021-07-20; the Drug Safety Communication stated no deadline (individual supplement-request letters were not audited), which is not blanket absolution: generics are expected to follow an updated reference label "at the earliest time possible" under nonbinding guidance, and lovastatin/fluvastatin immediate-release have no updated immediate-release reference in this census. 94.4% of residue documents are structurally repackager/relabeler documents; original-packager residue is 11 documents.
- **Documents ≠ product rows ≠ packages ≠ dispensing volume ≠ labelers/companies ≠ applications ≠ patients exposed.** "Listed" means listed in the FDA NDC Directory for commercial distribution on 2026-12-30. Listing content is labeler-submitted and
  not FDA-verified. No dispensing-volume claim is made or available
  from these sources.
- **"No updated lovastatin label" is scoped:** true for
  immediate-release lovastatin in the current census/listings; the Altoprev ER label updated 03/2024 and its marketing ended 2025-11-30 (absent from the current census; a DailyMed PDF remains retrievable by set ID, so "delisted" is listing-scoped).
  The same formulation split holds for fluvastatin IR (capsule) vs ER.
- **Dates:** a label's effective date is its SPL
  certification/listing date, not its content-revision date.
- **Do not double-count or merge:** lactation contraindication co-occurs in the same Contraindications templates; this record counts pregnancy only and must not be added to a lactation count (FDA position on breastfeeding during statin treatment also differs). Pregnancy Category X (90/747 documents) is
  a template-era marker in this record; letter-format persistence is
  the separate `pllr-pregnancy-letter-persistence` record — do not merge the rates; most residue documents are not letter-format and neither rate substitutes for the other.
- **Clinical scope:** the FDA still advises most pregnant patients to
  stop statins. This record measures label text — strongest where no
  updated immediate-release label exists to consult — and says nothing
  about whether any patient should take or stop a statin.

## Terms

- **SPL** — Structured Product Labeling, the FDA's electronic label
  format; one label document per SPL set.
- **§4 / §8.1** — label section 4 (Contraindications) and section 8.1
  (Pregnancy) in the standard prescription-label format.
- **Residue** — this record's shorthand for a document still listing
  pregnancy/pregnant in §4 after the 2021 removal request.
- **NDC Directory** — FDA's register of listed drug products; a listing
  is labeler-submitted, not FDA approval or verification.
- **Repackager/relabeler** — a labeler distributing another firm's
  product under its own NDC, typically inheriting the source label text.
- **ANDA / NDA** — generic / brand marketing applications.
- **RLD / RS** — reference listed drug / reference standard in the
  Orange Book (FDA's approved-products list; RX = marketed prescription,
  DISCN = discontinued).

## Methods in brief

Denominator: single-ingredient label documents for the 7 statins in the
FDA's 2021 action, by exact `generic_name` variants in openFDA
drug/label; combinations counted separately; deduplicated by SPL set
ID. Residue = pregnancy/pregnant in the contraindications field,
cross-checked at document level by an independent count-query census
(both routes agree on every headline cell). Updated wording = whole-label phrase "when pregnancy is recognized" with no pregnancy in Contraindications (phrase proxy). Listed (primary) = ≥1 product
NDC in the FDA NDC Directory finished-drug file with marketing start
reached, no end date reached, exclude flag ≠ Y, as of 2026-12-30;
sensitivities: exact-SPL-document join, certification-current, Orange
Book application marketed. Repackager (primary) = declared
original-packager (source) NDC differing from the document's own product
NDC. Formulation from NDC dosage-form names joined by product NDC, plus
Orange Book dosage-form/RLD status. Aggregates only in this package;
row-level joins and raw downloads stay in `/tmp` at reproduction time.
Full definitions as predeclared before the pulls: `PRESTATE.md`;
provenance and snapshot dates: `DATA_PROVENANCE.md`.

## Prior work (search-bounded, no priority claim)

Searches on 2026-12-30 (10 queries across literature and GitHub: statin pregnancy-contraindication label persistence census, lovastatin Category X persistence, generic/repackager label lag, PLLR statin census, Altoprev update) found no published SPL census or decomposition
of statin pregnancy-contraindication persistence after the 2021 action,
and no lovastatin-specific census — a search-bounded negative, not
proof of priority; no "first" claim is made. Adjacent priors, cited and
differentiated: the FDA 2021 Drug Safety Communication itself (the
removal *request*, no deadline); a repackager stale-label audit of renal
dosing text (Frostbyrne, drug-label-dosing-audit); FDA material on
repackager listing duties and source-NDC errors; FDA generic-labeling
resources including the route for updating ANDA labeling after a
reference drug is withdrawn; and a 2020 JAMA Network Open census of
pregnancy-letter (PLLR) format, a different object. Prior work covers the 2021 rationale, PLLR letter format, generic-label inconsistency in general, repackager stale-listing mechanics, or single-label lovastatin wording (anecdotally visible, e.g. drug monographs noting the lovastatin label still contraindicates pregnancy); this record decomposes one substantive contraindication across all single-ingredient statin documents in the snapshot by packager structure, formulation, and NDC-listed status. URLs in Sources.

## Pending before Settled

External review and a logged promotion. Done in the publish lane and
shipped in-package: independent fresh-download rerun matching every
headline cell, claims/novelty audit fixes, a 48-document DailyMed SPL
hand-validation (24 residue + 24 updated, 0 misclassifications), and a
rendered-DailyMed hand-check log for all 11 original-packager residue
documents plus lovastatin/fluvastatin repackager examples
(`results/hand_check.csv`). Dispensing-volume weighting is
out of scope (no public source found — not estimated). Status does not
transfer through citation, grouping, or linking. Corrections welcome
via this repository's issue tracker.

## Reproduction

`./reproduce.sh` — one command. It downloads the FDA NDC Directory text
file (`ndctext.zip`) and the Orange Book data files into `/tmp`
(override with `STATIN_TMP`; raw files are never written into this
record), queries the openFDA label API, runs `code/census.py` and
`code/supplement.py`, writes aggregates only to `results/`
(`aggregates.json`, `supplement.json`, `tables.csv`,
`product_level.csv`, `marketed.csv`, `formulation.csv`), regenerates
`figures/decomposition.png` with `code/make_figure.py`, and prints
MATCH or DRIFT against the shipped 2026-12-30 headlines. All three
sources update (NDC Directory daily, openFDA regularly, Orange Book
monthly), so a later rerun is expected to drift rather than match;
`SNAPSHOT_DATE=YYYYMMDD` re-anchors the "marketed as of" date.
Requires python3 (standard library for the census) plus matplotlib for
the figure (pinned in `requirements.txt`). The openFDA census takes a
few minutes; no API key needed at this volume.

## How to cite

Patil, T. (2026). *Statin pregnancy contraindication persistence: a
decomposition* [Preliminary, not peer-reviewed; AI-assisted]. Biology
Research Records,
https://github.com/TanmayPatil-1/biology-research-records
(`statin-pregnancy-contraindication-persistence/`), version and commit
as read. No DOI assigned. Quote numbers only with their qualifiers —
in particular, never as noncompliance.

## Licensing

Code MIT (`LICENSE-MIT`); text/figures/aggregates CC BY 4.0
(`LICENSE-CC-BY-4.0`). GitHub may not auto-detect the split license;
the two files govern. Source data (FDA/openFDA, NDC Directory, Orange
Book, DailyMed) under their own terms, not relicensed and not shipped.

## Sources

- FDA Drug Safety Communication, 2021-07-20 (removal request, no
  deadline): https://www.fda.gov/safety/medical-product-safety-information/statins-drug-safety-communication-fda-requests-removal-strongest-warning-against-using-cholesterol
- openFDA drug/label API (snapshot `last_updated` 2026-12-29):
  https://api.fda.gov/drug/label.json
- FDA NDC Directory (definitions; daily text file `ndctext.zip`):
  https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory
  and https://www.accessdata.fda.gov/cder/ndctext.zip
- FDA Orange Book data files (EOBZIP_2026_11):
  https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files
  and https://www.fda.gov/media/76860/download
- FDA generic-labeling resources (incl. updating ANDA labeling after a
  reference drug is withdrawn):
  https://www.fda.gov/drugs/fdas-labeling-resources-human-prescription-drugs/generic-drugs-specific-labeling-resources
  and https://www.fda.gov/regulatory-information/search-fda-guidance-documents/updating-anda-labeling-after-marketing-application-reference-listed-drug-has-been-withdrawn-guidance
- Frostbyrne, drug-label-dosing-audit (repackager stale-label
  mechanism): https://raw.githubusercontent.com/Frostbyrne/drug-label-dosing-audit/main/README.md
- FDA repackager listing material:
  https://www.fda.gov/media/154505/download?attachment
- JAMA Network Open 2020 PLLR letter-format census (different object):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7489861/
- DailyMed (neither-document and Altoprev checks):
  https://dailymed.nlm.nih.gov/dailymed/
