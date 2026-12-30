# Preliminary: Most over-the-counter ketoconazole label documents cite monographs that do not list ketoconazole (a listing-hygiene finding, not a finding about any product's legality)

[Back to Biology Research Records](../README.md) — index of all
records and their status labels.

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.
Preliminary means internal checks are incomplete. Even this
repository's "Settled" label means internal re-run/audit gates
only — neither status is peer review, and **Settled is not peer
review**.

Produced with substantial AI assistance directed by Tanmay Patil
(see [AI-use disclosure](#ai-use-disclosure)); responsibility for
the work is Tanmay Patil's. No claim of being first, a discovery,
or priority is made. Status does not transfer or inherit through
citation, grouping, or linking.

> **Read this first — what this record does not show.** It counts
> label *documents* in a public database, not products, cartons,
> patients, shipments, or sales. A document being listed does
> not prove anything was shipped or sold, and a citation that
> does not match the ingredient does not prove any maker broke
> a rule. No individual product is asserted here to be
> unapproved or noncompliant; there has been no adjudication
> and no contact with any labeler. This qualifier is
> inseparable from every number below.

**Contents:** In plain language · Key numbers · Figure · Claim ·
Limits — read before citing · Methods in brief · Reproduce ·
AI-use disclosure · How to cite

## In plain language

**In short:** ketoconazole is an antifungal ingredient, sold
over the counter mainly in dandruff shampoo. A product can be
marketed either under its own FDA-approved application or, for
some ingredients, under a standing FDA rulebook called a
monograph — but only if that monograph actually lists the
ingredient. We counted every over-the-counter (OTC) ketoconazole
label document in the FDA's public database and read which
basis each document cites. Of 25 OTC ketoconazole label
documents effective 2024–2026, **19 documents (76.0% of
documents) cite a basis that does not list ketoconazole**:
monograph M005 (8 documents), monograph M032 (8 documents), or
section 505G(a)(3) (3 documents). The remaining documents cite
an approved application, NDA020310 (5 documents, 1 labeler), or
no application (1 document); none cites an ANDA (0 documents).
That mismatch between the cited basis and the ingredient is the
finding: a listing-hygiene / citation-mismatch problem in the
public record, not proof about any one product.

**What we counted.** OTC ketoconazole label documents effective
2024–2026 in openFDA (the FDA's public label database; data
vintage 2026-12-29, re-checked 2026-12-30). That window is the
entire OTC ketoconazole corpus in openFDA: 25 documents across
all years, with 0 documents effective in 2023 or earlier. We
read the cited application or monograph number on each
document, checked the two cited monographs' full text for the
word "ketoconazole" (0 hits in each), and joined each document
to its listing record to check listing currency.

**What the count showed.** The mismatch is not one labeler's
template copied many times. The 19 mono/505G-cited documents
effective 2024–2026 come from 12 distinct labelers, and no
labeler has both a mono-cited document and an approved-
application document, so there is no approved "twin" listing
that these documents were miscopied from. Collapsing
near-duplicate label texts into clusters makes the mismatch
share larger, not smaller (16 of 18 text clusters contain a
mono-cited document), because the near-duplicate cluster sits
in the approved-application arm (5 documents, 1 labeler, 1
brand). Even setting the 3 documents citing 505G(a)(3) aside
entirely, M005 plus M032 alone are 16 of 25 OTC documents
effective 2024–2026 (64.0% of documents).

**The biggest reason not to over-read this:** these are
documents, not products or sales, and listing records prove
only that a listing is current — not that anything was shipped,
sold, or used. Market share is unknown, and no FDA warning
letter or recall on this citation pattern was found.

**Words used here.**

- **OTC** — over-the-counter; sold without a prescription.
- **SPL (Structured Product Label)** — one submitted label
  document, the unit counted here. One product can have several
  SPLs; one SPL is not one product.
- **Monograph (e.g. M005, M032)** — a standing FDA rulebook
  (a final administrative order) that lets products meeting its
  conditions be marketed without an individual application, but
  only for the ingredients and uses it lists.
- **M005** — the monograph for certain skin antifungal
  products; its listed active ingredients are clioquinol,
  haloprogin, miconazole nitrate, povidone-iodine, tolnaftate,
  undecylenates, and clotrimazole. Ketoconazole is not among
  them.
- **M032** — the monograph for dandruff, seborrheic
  dermatitis, and psoriasis products; its listed active
  ingredients are coal tar, pyrithione zinc, salicylic acid,
  selenium sulfide, and sulfur. Ketoconazole is not among them.
- **505G(a)(3)** — a citation to section 505G(a)(3) of the
  Federal Food, Drug, and Cosmetic Act, a grandfather-style
  pathway for certain nonprescription drugs marketed without an
  approved application as of 2020-03-27 that meet further
  classification and conformity conditions.
- **ANDA / NDA** — Abbreviated / New Drug Application: an FDA
  approval application for a specific product. NDA020310 is the
  approved application under which OTC ketoconazole 1% shampoo
  reached the market (approved 1997-10-10).
- **NDC** — National Drug Code, the product listing identifier.
- **Labeler** — the company named on the listing. Counts of
  labelers here are counts of distinct labeler name strings;
  a shared listing agent or template vendor behind several
  labelers cannot be excluded, so 12 labeler strings are not
  12 proven-independent decisions.
- **openFDA / DailyMed** — public FDA label databases; DailyMed
  is the canonical label site and hosts the SPL documents.
- **Jaccard similarity** — a 0-to-1 measure of how much two
  label texts overlap in wording; 1.00 means identical word
  sets, near 0 means little overlap. Used here only to test
  whether documents are near-duplicates of each other.

## Key numbers

OTC ketoconazole SPL documents effective 2024–2026 in openFDA
(vintage 2026-12-29), retrieved 2026-12-30. Percentages are
shares of documents, never of products, sales, or patients.
Machine-readable: [`aggregates.csv`](aggregates.csv).

| Cited basis on the document | Documents | % of 25 documents |
|---|---:|---:|
| M005 (does not list ketoconazole) | 8/25 | 32.0 |
| M032 (does not list ketoconazole) | 8/25 | 32.0 |
| 505G(a)(3) (see Claim) | 3/25 | 12.0 |
| **Subtotal, mono/505G-cited** | **19/25** | **76.0** |
| NDA020310 (approved application) | 5/25 | 20.0 |
| No application cited | 1/25 | 4.0 |
| ANDA cited | 0/25 | 0.0 |

Supporting counts, same document frame throughout: the
19 mono/505G-cited documents come from 12 labelers (12 of 13
labelers in the frame have a mono-cited document); 19 of 19
are original-packager listings; 18 of 19 list ketoconazole as
the single active substance (1 also lists salicylic acid, which
is an M032 active — ketoconazole still is not). Effective-date
floors: documents effective from 2026-01-01 onward, 17 of 23
mono/505G-cited; from 2026-07-01 onward, 15 of 20.

## Figure

![Bar chart of OTC ketoconazole label documents effective
2024–2026 by cited basis, out of 25 documents in total: M005
8 documents, M032 8 documents, 505G(a)(3) 3 documents,
NDA020310 5 documents, no application cited 1 document, ANDA
cited 0 documents. The first three bars, totaling 19 of 25
documents (76.0% of documents), cite a basis that does not
list ketoconazole. Documents, not products, sales, or
patients.](figure-citation-breakdown.svg)

The same numbers are in the Key numbers table above, so the
figure is not needed to read the result.

## Claim

Among OTC ketoconazole SPL documents effective 2024–2026 in
openFDA (vintage 2026-12-29, re-checked 2026-12-30; the window
is the entire OTC corpus, 25 documents all years, 0 effective
in 2023 or earlier), 19/25 documents (76.0% of documents) cite
M005 (8 documents), M032 (8 documents), or 505G(a)(3)
(3 documents), none of which lists ketoconazole. The comparator
among the same 25 documents is NDA020310, 5 documents from
1 labeler, plus 1 document citing no application and 0 citing
an ANDA. This is a citation-mismatch / listing-hygiene claim
about public label documents. It is not a claim that any
individual product is unapproved, noncompliant, shipped, or
sold.

### The cited monographs do not list ketoconazole

- **M005** (final order OTC000017) and **M032** (final order
  OTC000021), both posted 2021-12-16 and effective 2020-03-27:
  a full-text search for "ketoconazole" returns 0 hits in each
  PDF, and neither monograph's active-ingredient list (M005.10,
  M032.10; see Words used) includes ketoconazole. OTC
  ketoconazole 1% shampoo reached the market via the approved
  application NDA020310 (approved 1997-10-10), not a monograph.
  This anchor fact already appears in December 2026 industry
  guidance; the census above is the contribution, and no
  priority claim is made.
- **The 505G(a)(3) subset (3 documents, 2 labelers)** is split
  out so the headline does not rest on it: M005 plus M032 alone
  are 16/25 OTC documents effective 2024–2026 (64.0% of
  documents). For the 3 documents themselves: section
  505G(a) covers nonprescription drugs marketed without an
  approved application as of 2020-03-27, and (a)(3)
  additionally requires a Category III classification in a
  tentative-final-monograph preamble (or Category I under a
  proposed monograph), conformity, and a dosage form in
  material use immediately before 2020-03-27. M005 and M032 are
  final monographs and neither lists ketoconazole in any
  category, so no (a)(3) classification path was found in the
  primary texts, and these listings' marketing-start dates
  (2026-01-30, 2026-07-06, 2026-07-27) are about six years
  after the statutory baseline. That is a citation-basis
  mismatch argument, not a legal adjudication of any product.

### Not a duplicate-template artifact

Label-text overlap was measured directly (word sets from the
purpose, indications, warnings, active/inactive ingredient,
dosage, and related Drug Facts fields):

- **No approved twin:** 0 labelers span both the mono-cited arm
  and the NDA arm among OTC documents effective 2024–2026, so
  no mono-cited document has a same-labeler approved-
  application counterpart it could have been miscopied from.
  (One labeler spans M032 and the no-application document —
  both non-NDA.)
- **Mono-cited documents mostly differ from each other:**
  median Jaccard similarity 0.280 across 171 pairs of
  mono-cited documents effective 2024–2026; only 4 of 171
  pairs are near-duplicates (similarity at least 0.9) — a
  3-document 505G(a)(3) group across 2 labelers, plus one
  exact-match M032 pair across 2 labelers.
- **The near-duplicate cluster is in the comparator arm:**
  the 5 NDA020310 documents (1 labeler, 1 brand) have median
  pairwise similarity 0.966, with all 10 pairs at least 0.9.
  Parallel listings inflate the approved arm, not the
  numerator.
- **Deduplication raises the share:** collapsing near-duplicate
  texts (similarity at least 0.9) into clusters gives 16 of 18
  clusters containing a mono-cited document (88.9% of
  clusters); at labeler grain, 12 of 13 labelers have a
  mono-cited document; collapsing by labeler plus brand gives
  14 of 16 units mono-cited. Every collapsed rate is higher
  than the document rate. Residual: a shared listing agent or
  template vendor behind several labelers cannot be excluded
  (the small near-duplicate groups above are consistent with
  shared templates).

### Listing currency, and what was not verified

Joining all 25 documents effective 2024–2026 to the NDC
Directory (vintage 2026-12-29, checked 2026-12-30) found
25 of 25 documents, with categories 19 OTC monograph drug /
5 NDA / 1 unapproved drug other / 0 ANDA, listing expiration
2027-12-31 for 25 of 25, and no marketing-end date for 25 of
25. DailyMed SPL XML confirms the cited basis for 19 of 19
mono-cited documents. Both sources mirror the same labeler
submission, so they prove listing currency only — not
shipment, sale, or exposure. No independent evidence that any
of these products is actually marketed was obtained; listed
does not mean shipped, at full strength.

Composition of the 19 mono-cited documents effective 2024–2026,
for context only: dandruff-shampoo label text 15, skin
antifungal cream/ointment text 3 (all citing M005), and
1 document with cold-sore template text citing M032 (a
different active appears in its active-ingredient section; it
is counted and flagged, and excluding it gives 18 of 24 OTC
documents effective 2024–2026, verdict unchanged). By dosage
form: shampoo 11, liquid 5, cream 3. Most are recent:
17 of 19 mono-cited documents are effective in 2026, with
listing marketing-start dates from 2025-03-31 to 2026-12-09.

### No enforcement receipt found

openFDA drug/enforcement (vintage 2026-12-16) holds
10 ketoconazole records, 0 of 10 concerning OTC monograph
citation (2012–2022; prescription creams, gel, and shampoo,
compounding, and bulk ingredient; sterility, manufacturing,
and potency issues). A web search on 2026-12-30 found no FDA
warning letter or recall on this citation pattern. That
absence is stated, not spun: as packaged, the consequence is
listing-record hygiene with unknown market share.

## Limits — read before citing

- **Documents ≠ products, cartons, patients, shipments, or
  sales.** Counts are of SPL documents in one database frame.
  Nothing here measures market share, exposure, or harm, and
  no document share may be quoted as a sales, shelf, or
  patient share.
- **Listed ≠ shipped; citation mismatch ≠ a per-product
  verdict.** Listing currency is all that was verified. No
  product, brand, or labeler is named, and none is asserted to
  be unapproved, illegal, noncompliant, or misbranded. Any
  such assertion would need adjudication this record does not
  attempt. Aggregate counts only.
- **Innocent explanations tested:** grandfathering (marketing
  starts after 2020, final monographs, no category listing),
  application miscoding (0 of 25 OTC documents effective
  2024–2026 cite an ANDA, while the prescription corpus in the
  same window cites ANDAs routinely; three different citations
  across 12 labelers), repackager listings (19 of 19
  original-packager), cover from a second active ingredient
  (18 of 19 single-substance), and parsing error (DailyMed XML
  agrees for 19 of 19 documents; NDC categories agree for
  25 of 25). **Not excluded:** a shared listing agent or
  template vendor; an erroneous listing for a product that is
  lawful under some basis outside the public record; and
  pre-market listings that were never shipped.
- **Small, recent corpus.** The denominator is 25 documents —
  the whole OTC ketoconazole corpus in openFDA, but still
  small — and it is dominated by a 2025–2026 entrant wave
  against a 1-labeler clone-cluster comparator. Shares will
  move as listings change; the reproduce script reports drift.
- **Same family as a related record.** This uses the same
  estimand family and query shape as a separate minoxidil
  citation-mismatch record; it is not a new method, and the
  two counts must not be pooled. What is distinct here is the
  substance, the two monographs plus a 505G subset, and the
  whole-corpus structure (no ANDA route at all).
- **Never quote:** any fraction here without its documents and
  effective-window qualifiers; package-NDC counts as products;
  strength fields from listing records (unit anomalies were
  seen); or the cold-sore-template document as a dandruff or
  cream example.

## Methods in brief

Frame: openFDA `drug/label` search for substance
"KETOCONAZOLE" and product type "HUMAN OTC DRUG", effective
2024-01-01 to 2026-12-31 (25 documents; 25 across all years,
0 effective in 2023 or earlier). The cited basis is the
document's application-number field. Label-text overlap uses
word sets from ten Drug Facts fields (purpose, indications,
warnings, active ingredient, inactive ingredient, dosage, do
not use, ask doctor, stop use, when using) and Jaccard
similarity, with near-duplicate clusters at similarity at
least 0.9. Listing currency was checked by joining product
NDCs to openFDA `drug/ndc`; the cited basis was cross-checked
against DailyMed SPL XML. Monograph anchors are the M005 and
M032 final-order PDFs (posted 2021-12-16), searched in full
text. The 505G(a)(3) reading is from 21 U.S.C. 355h. Public
data: <https://api.fda.gov/drug/label.json> and
<https://api.fda.gov/drug/ndc.json> (openFDA), DailyMed SPL
XML, and the FDA monograph order PDFs via
<https://www.accessdata.fda.gov>.

## Reproduce

One command, Python 3 standard library only, no key needed:

```sh
python3 reproduce.py
```

It re-fetches the public openFDA label data, recomputes the
document census, citation counts, labeler counts, effective-
date floors, and text-overlap statistics marked "(reproduce.py)"
in `aggregates.csv`, prints each count next to the 2026-12-30
snapshot, and ends with `PASS` (exact match, exit 0) or `DRIFT`
(live data has changed, exit 1). The monograph full-text
search, DailyMed XML check, NDC Directory join, and enforcement
search are dated manual checks, labeled as such in
`aggregates.csv`, and are not recomputed by the script.
Aggregates only; the script stores nothing and prints no
product, brand, or labeler names.

## AI-use disclosure

Screened, censused, and drafted with substantial AI assistance
(Muse) under human direction by Tanmay Patil; all counts come
from the named public APIs and documents on 2026-12-30 and are
reproducible via `reproduce.py`. No clinical recommendation.
Preliminary status; Settled, if ever reached, would mean
internal re-run/audit gates only and is not peer review.

## How to cite

Tanmay Patil, "Preliminary: Most over-the-counter ketoconazole
label documents cite monographs that do not list
ketoconazole…" (`ketoconazole-monograph-citation-mismatch`),
Biology Research Records, 2026-12-30. Cite the repository URL,
version, and commit you read; no DOI is assigned. Quote numbers
only with the documents-not-products-or-sales and
listed-is-not-shipped qualifiers above.
