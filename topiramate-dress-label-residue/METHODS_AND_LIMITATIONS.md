# Methods and limitations — topiramate hypersensitivity label record

Status: Preliminary draft, 2026-12-31. Not peer-reviewed, not clinical
guidance. This file expands the README's Methods and Limits sections.
All cells were independently re-pulled 2026-12-31 as described in
the README's "Verification status" section is done.

## Question

After the FDA's 2025-10-24 section 505(o)(4) safety-labeling
notification for topiramate (DRESS, anaphylaxis, angioedema,
hypersensitivity) and the 2026-03-06 approval of brand supplements
carrying the new wording, how many current US prescription label
documents for topiramate contain that wording, counted in partitions
that are never pooled?

## Duty timeline (transcribed from hunt report; re-verify before use)

- 2025-10-24: FDA 505(o)(4) notification letter for topiramate
  products.
- 2026-03-06: brand supplements approved — Topamax NDA020505/S-068 and
  NDA020844/S-059, Trokendi XR NDA201635/S-039, Qsymia (phentermine/
  topiramate) NDA022580/S-031. Brand holders owed updated Structured
  Product Label (SPL) submission within 14 days of the approval letter.
- No ANDA-specific conformance deadline was retrieved by the hunt.
  Therefore absence of the wording is reported as lag/discordance,
  never as noncompliance.

Source links are in `DATA_PROVENANCE.md`.

## Data and frame

- Source: openFDA drug/label endpoint, hunt vintage 2026-12-31.
  openFDA republishes DailyMed label content.
- Frame: prescription (Rx) labels, effective date on or after
  2025-10-24.
- Unit of count: label documents, except the latest-per-application
  row, whose unit is applications. The two units are never mixed in
  one rate.

## Marker and attack variants

Primary marker, normalized for spacing and punctuation:
"anaphylaxis and angioedema have occurred".

The hunt's attack step re-ran the frame with four wording variants and
reports identical cells (35/40 in the headline partition) for each:

1. "angioedema have occurred"
2. "drug reaction with eosinophilia and systemic symptoms"
3. "multiorgan hypersensitivity has been reported"
4. "hypersensitivity reactions including anaphylaxis and angioedema"

Variant identity was independently re-pulled 2026-12-31; the
verification lane should re-run all five phrases.

## Partitions

- Original-packager: no `original_packager_product_ndc` in the openFDA
  record. Repackager: field present. This field can misclassify
  labelers; sponsor-level hand-checking was not done in this draft.
- Single-ingredient topiramate and phentermine/topiramate combination
  are separate partitions. The combination was explicitly inside the
  duty (Qsymia letter) but is never pooled with single-ingredient.
- Latest-per-application: one (most recent) label per application,
  derived in the hunt from application counts plus miss metadata.
  Derivation independently re-run 2026-12-31.
- Post-approval subframe: effective date on or after 2026-03-06.

## Results (independently re-pulled cells (2026-12-31))

| Partition | Hit | Miss |
|---|---|---|
| Single-ingredient, original-packager documents | 35/40 (87.5%) | 5/40 (12.5%) |
| Single-ingredient, latest per application | 29/33 (87.9%) | 4/33 (12.1%) |
| Single-ingredient, repackager documents | 38/68 (55.9%) | 30/68 (44.1%) |
| Phentermine/topiramate, original-packager documents | 4/4 (100%) | 0/4 |
| Single-ingredient, original-packager, effective ≥2026-03-06 | 34/37 (91.9%) | 3/37 (8.1%) |

Miss applications (latest label lacking the marker; hunt reports
ever-hit 0/4): ANDA217795 Ascend (2 documents, effective 2026-03-13);
ANDA218482 Ascend (2025-12-18); ANDA217694 Upsher-Smith (2026-06-18);
ANDA217231 Dr. Reddy's (2026-02-01). Two of five miss documents predate
2026-03-06; three postdate it.

DailyMed rescue: the hunt checked all 5 miss SPLs on DailyMed and
reports the marker and the word "angioedema" entirely absent, effective
dates agreeing — 0/5 rescued. Unverified in this draft.

Never quote a pooled original-plus-repackager rate (the hunt explicitly
warns against a bare pooled figure); partitions answer different
questions and repackager lag is context, not the independence
denominator.

## Limitations

1. Documents ≠ lives: no patients, prescriptions, dispensing, or sales
   data; listed ≠ shipped; no exposure denominator.
2. Absence ≠ noncompliance: no ANDA deadline in hand; pending
   supplements, discretion, exemptions, and listing artifacts are
   unexcluded explanations.
3. Recency: duty Oct 2025 / brand approval Mar 2026; convergence may
   still be in progress. The hunt's kill rule: if miss SPLs update
   before a publish decision, kill or re-date the record.
4. Small numerator of misses: 4 applications; one label update moves
   the headline materially.
5. Partition field risk: `original_packager_product_ndc` is a database
   flag, not a hand-verified sponsor classification.
6. Phrase-search risk: differently worded warnings would be missed;
   mitigated only for the 5 miss documents via DailyMed full text.
7. Snapshot risk: 2026-12-31 vintage; labels revise continuously.
8. Novelty search (hunt, 2026-12-31) found only FDA Safety Labeling
   Changes entries and label mirrors; not repeated for this draft, and
   no priority claim is made.

## What would strengthen or kill this record

- Strengthen: a January-or-later re-pull showing the 4 miss
  applications still lack the wording; an NDC dispensing/marketed
  receipt for the miss products; sponsor-level partition verification.
- Kill/shrink: miss SPLs updating before publication; discovery that a
  miss application is discontinued/not marketed in a way that empties
  the frame; a wording variant that rescues the misses on re-pull.
