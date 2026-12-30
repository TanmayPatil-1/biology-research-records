# Preliminary: Some over-the-counter minoxidil label documents omit the cardiac "stop use" wording, and the listings that omit it often cite drug monographs that do not cover minoxidil (a listing-hygiene finding, not a finding about any product's legality)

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
> label *documents* in a public database, not products sold,
> cartons on shelves, or patients. Wording missing from a label
> document does not prove the wording is missing from the printed
> carton (cartons were not checked — see Limits), and it does not
> prove any maker broke a rule. No individual product is asserted
> here to be unapproved or noncompliant. This qualifier is
> inseparable from every number below.

**Contents:** In plain language · Key numbers · Figure · Claim ·
Limits — read before citing · Methods in brief · Reproduce ·
AI-use disclosure · How to cite

## In plain language

**In short:** minoxidil is the hair-regrowth ingredient in
products such as Rogaine. The standard Drug Facts label tells
users to stop use and ask a doctor if they get "chest pain, rapid
heartbeat, faintness, or dizziness." We counted how many
over-the-counter (OTC) minoxidil label documents in the FDA's
public database contain that cardiac wording. Most do
(193 of 231 documents, 83.5%), but 38 documents contain none of
the four phrases. Among the 26 of those 38 that are still
"active-listed" (see Words used), **15 cite a monograph or
505G(a)(3) basis that does not cover minoxidil** (M016: 9;
505G(a)(3): 6; M032: 0) — that intersection, 15 documents, is
the headline count. The other 11 active residue documents cite
an ANDA (7, unresolved) or no application number (4). That
mismatch between the cited basis and the ingredient is the
finding: a listing-hygiene / citation-mismatch problem in the
public record, not proof about any one product.

**What we counted.** OTC minoxidil label documents effective
2024–2026 in openFDA (the FDA's public label database; data
vintage 2026-12-29, re-checked 2026-12-30). We searched the full
text of each document for the cardiac phrases, then joined each
document to its listing record to read the cited application or
monograph number, marketing dates, and strength.

**What the count showed.** Absence is concentrated, not random.
Only 7 of the 38 documents missing the wording are in the
standard hair-regrowth purpose class at all; the rest use
nonstandard purpose wording (for example beard or generic "hair"
templates). In the active-listed set, documents citing the M016
skin-protectant monograph contain the wording only 2 of 11 times
(18.2%), and documents citing "505G(a)(3)" 17 of 23 times
(73.9%), while ANDA-cited documents contain it 137 of 144 times
(95.1%). 25 of the 26 active-listed documents missing the wording
are full 5% strength.

**The biggest reason not to over-read this:** these are
documents, not cartons or patients, and the printed carton —
which is what a buyer actually sees — was not checked and could
contain the wording even where the document does not.

**Words used here.**

- **OTC** — over-the-counter; sold without a prescription.
- **SPL (Structured Product Label)** — one submitted label
  document, the unit counted here. One product can have several
  SPLs; one SPL is not one product.
- **Drug Facts** — the standard OTC label panel (uses, warnings,
  directions).
- **Cardiac stop-use cluster** — the four phrases "chest pain,"
  "rapid heartbeat," "faintness," and "dizziness" in the
  stop-use-and-ask-a-doctor warning. "Present" below means
  "chest pain" appears somewhere in the document; every document
  missing "chest pain" was also missing the other three phrases
  (0 of 38 for each).
- **Active-listed** — the listing shows at least one package with
  no marketing-end date and a listing expiration on or after
  2026-12-31. Active-listed does not mean shipped or sold.
- **Residue** — the 38 documents missing the whole cluster.
- **ANDA / NDA** — Abbreviated / New Drug Application: an FDA
  approval application for a specific product.
- **Monograph (e.g. M016, M032)** — a standing FDA rulebook that
  lets products meeting its conditions be marketed without an
  individual application, but only for the ingredients and uses
  it lists.
- **505G(a)(3)** — a citation to section 505G(a)(3) of the
  Federal Food, Drug, and Cosmetic Act, used for marketing under
  a tentative-final monograph (Category III).
- **GRASE** — "generally recognized as safe and effective," the
  standard a monograph ingredient must meet.
- **NDC** — National Drug Code, the product listing identifier.
- **openFDA / DailyMed** — public FDA label databases; DailyMed
  is the canonical label site and hosts the SPL documents.

## Key numbers

Documents effective 2024–2026 in the frame defined in Methods,
retrieved 2026-12-30. "Present" = "chest pain" in the document
text. Machine-readable: [`aggregates.csv`](aggregates.csv).

| Subset | Present | % |
|---|---:|---:|
| All OTC minoxidil documents | 193/231 | 83.5 |
| Hair-regrowth purpose class | 193/200 | 96.5 |
| — ANDA/NDA cited | 142/143 | 99.3 |
| — monograph cited | 28/34 | 82.4 |
| — other/no citation | 23/23 | 100 |
| Active-listed documents | 191/217 | 88.0 |
| — ANDA cited | 137/144 | 95.1 |
| — NDA cited | 4/4 | 100 |
| — M032 cited | 8/8 | 100 |
| — no application number | 23/27 | 85.2 |
| — 505G(a)(3) cited | 17/23 | 73.9 |
| — M016 cited | 2/11 | 18.2 |
| Residue (cluster absent), active-listed | 26/38 | 68.4 |
| Active residue at 5% strength | 25/26 | 96.2 |
| Effective 2024 / 2025 / 2026 | 33/33, 47/60, 113/138 | 100, 78.3, 81.9 |

## Figure

![Bar chart of the percent of active-listed documents containing
the cardiac "chest pain" wording, by citation in the
application-number field: ANDA cited 95.1% (137 of 144), NDA
cited 100% (4 of 4), M032 cited 100% (8 of 8), no application
number 85.2% (23 of 27), 505G(a)(3) cited 73.9% (17 of 23), and
M016 cited 18.2% (2 of 11). Documents, not products or
patients.](figure-active-by-citation.svg)

The same numbers are in the Key numbers table above, so the
figure is not needed to read the result.

## Claim

Among OTC minoxidil SPL documents effective 2024–2026 in openFDA
(vintage 2026-12-29, re-frozen 2026-12-30), the cardiac stop-use
cluster is present in 193/231 documents; the 38-document residue
lacks the entire cluster (0/38 on every cluster phrase, and a
DailyMed SPL XML re-check rescued 0/38). Denominator flow: 231 documents → 217 active-listed → 42
active-listed citing a monograph/505G(a)(3) basis (M032 8 +
505G(a)(3) 23 + M016 11) → **15 of those 42 also lack the
cluster** (M016 9 + 505G(a)(3) 6 + M032 0). The other 27
monograph/505G-cited active documents contain the wording, so
presence is not a proxy for citation validity in either
direction. Active residue overall is 26 (the 15 above plus
7 ANDA-cited, unresolved, and 4 with no application number),
of which 25 are 5% minoxidil. This is a
citation-mismatch / listing-hygiene claim about public label
documents. It is not a claim that any individual product is
unapproved, noncompliant, or missing the wording on its carton.

### Why an earlier, larger contrast is not the headline

An earlier partition of the same frame contrasted all ANDA/NDA
documents with all monograph-cited documents (142/149 vs 28/55)
— **that contrast must never be quoted without this qualifier:**
it is largely manufactured by indication mix, because only 7 of
the 38 residue documents are in the hair-regrowth purpose class
while all 193 present documents are. Within the hair-regrowth
class the contrast shrinks to 142/143 vs 28/34 (Key numbers
table). The rescoped claim above therefore rests on the
citation mismatch and the active residue, not on that partition.

### The cited monographs do not cover minoxidil

- **M032** is a real final administrative order (OTC000021,
  posted 2021-12-16), but it covers dandruff, seborrheic
  dermatitis, and psoriasis; its active ingredients are coal
  tar, pyrithione zinc, salicylic acid, selenium sulfide, and
  sulfur — minoxidil is not among them.
  <https://www.accessdata.fda.gov/drugsatfda_docs/omuf/Order/Final%20Administrative%20Order%20OTC000021_M032-Drug%20Products%20for%20Dandruff%20Seborrheic%20Dermatitis%20Psoriasis.pdf>
- **M016** is the skin-protectant monograph (allantoin,
  calamine, cocoa butter, dimethicone, glycerin, petrolatum,
  zinc oxide, etc.) — minoxidil is not among its actives either.
  <https://www.accessdata.fda.gov/scripts/cder/omuf/index.cfm?event=monograph&OTC=M016>
- **21 CFR 310.527**: no ingredient is GRASE for OTC external
  hair-grower / hair-loss-prevention use; such products are new
  drugs requiring an approved application.
  <https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol5/pdf/CFR-2025-title21-vol5-sec310-527.pdf>
- A **"505G(a)(3)"** citation denotes marketing under a
  tentative-final monograph (Category III) or a Category I
  proposed monograph, subject to conformity conditions;
  hair-grower ingredients were determined non-GRASE, not
  Category III or I, so that citation does not on its face
  cover minoxidil hair-growth marketing. (Intended use
  matters: 21 CFR 310.527 addresses hair-grower/hair-loss
  use specifically.)
  <https://www.accessdata.fda.gov/scripts/cder/omuf/index.cfm?event=faqs>
- FDA warning letter 320-25-36 (2025-01-29) treated two
  minoxidil hair-regrowth products without approved applications
  as unapproved new drugs and noted M032 non-conformance for a
  seborrheic-dermatitis claim. (Consistent enforcement context;
  it says nothing about the specific listings counted here.)

So no valid monograph pathway for OTC minoxidil hair-growth
labeling was found in these documents, and monograph citations
on the residue listings are citation mismatches on their face.
Per-product legal status is not asserted here.

### Active-listed vs ended listings

All 38 residue documents were found in the NDC directory.
12 of 38 have all packages with a marketing-end date set
(all 12 monograph-cited; one labeler accounts for 10 of the
12), versus 2 of 193 present documents. Those end dates are
in the future (2027–2031) with listing expiration missing, so
they are delisted/future-end and uncertified — not proven
gone from sale — and 26 is a lower bound on marketed residue
(which could be up to 38). They are separable from the
active-listed residue of 26 (ANDA 7, M016 9, 505G(a)(3) 6,
no application number 4, M032 0). The active residue is
concentrated: 9 labelers, 20 brands, top two labelers 16 of 26
(the 9 M016 residue documents are a single labeler/template,
not 9 independent products; 6 of 7 ANDA residue share one
labeler),
and 24 of 26 effective in 2026. That concentration qualifier is
inseparable from the count, and active-listed still does not
mean shipped or sold. A small spot-check (4 distinctive active-residue brands,
selection rule not pre-registered, brands withheld) found
public online-retail evidence for 3 of 4 and the cardiac
cluster in 0 of 4 retail snippets; snippets are not cartons
and this check carries no weight in the claim.

## Limits — read before citing

- **Documents ≠ products, cartons, or patients.** Counts are of
  SPL documents in one database frame. Nothing here measures
  sales, exposure, or harm.
- **Cartons unchecked.** DailyMed SPL XML for all 38 residue
  documents was fetched (38/38); the cluster was rescued in 0/38
  and no embedded carton graphic elements were present (0/38),
  so carton images are not publicly checkable this way. The
  printed carton could contain the wording and rescue individual
  products. Any product-level claim would need carton
  verification first.
- **Absence ≠ noncompliance.** Missing wording in a document,
  and a mismatched citation, do not by themselves prove a maker
  broke a rule; data-entry and join errors are possible. The
  7 active ANDA-cited residue documents (2 labelers,
  4 applications, only 1 of 7 hair-regrowth purpose) are
  unresolved: approved-label variance, off-template marketing
  under an ANDA listing, and join error are all still open.
- **No per-product assertions.** No product, brand, or labeler
  is named, and none is asserted to be unapproved. Aggregate
  counts only.
- **Frame limits.** openFDA substance/product-type search,
  effective 2024–2026; documents outside that frame (older
  effective dates, other product types) are not counted.
  Field-restricted counts differ (warnings-field-only "chest
  pain" count is 132) and must not be substituted for the
  full-text count.
- **Snapshot.** Listings change; numbers are as of 2026-12-30
  and the reproduce script reports drift if live data moves.
- **Classifier and co-actives.** Hair-regrowth class coding is
  single-coder and rule-dependent: a broader indication rule
  (hair growth/loss/thinning) moves the other/no-citation cell
  from 23/23 to 23/27, so that cell must not be quoted without
  its coding rule. Co-active/combination composition by
  citation stratum was not tabulated; a combination product
  could cite M032/M016 for another component, which is one
  more reason no per-listing legal assertion is made.
- **"Present" asymmetry.** "Present" means only "chest pain"
  appears somewhere; the other cluster phrases are less
  universal in the present group (rapid heartbeat 182,
  heart disease 167 of 231). Absence (0/38 on every phrase and
  on alias variants including spaced "rapid heart beat") is
  the strong direction.
- **Cohort, not trend.** Residue is an entry-cohort
  phenomenon: documents with marketing start in 2026 supply
  24 of 26 active residue; effective-year shares are
  survivorship-confounded and are not a trend.
- **One estimand.** A related internal analysis (heart-disease
  ask-a-doctor wording, residue 51) overlaps this one — the
  chest-pain residue is a subset of heart-disease absence.
  At most one minoxidil estimand should be staged; this
  citation-mismatch frame is the one staged here.

## Methods in brief

Frame: openFDA `drug/label` search
`openfda.substance_name:"MINOXIDIL"` and
`openfda.product_type:"HUMAN OTC DRUG"`, effective_time
2024-01-01 to 2026-12-31 (231 documents). Present = "chest pain"
in the concatenated full text of the document (all fields except
the openfda metadata block), case-insensitive. Each document was
joined by product NDC to openFDA `drug/ndc` for application /
monograph citation, packaging marketing dates, listing
expiration, and strength. Hair-regrowth class = "hair regrowth"
or "regrow" in purpose or indications text. A second, server-side
openFDA count matched the client census exactly (frame 231,
"chest pain" 193, "rapid heartbeat" 182, "heart disease" 167,
effective-2026 138 with 113 present). Anchor label: Rogaine Drug
Facts on DailyMed,
<https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ccaecec5-5348-4b24-9190-5464c50f6d80>.
Public data: <https://api.fda.gov/drug/label.json> and
<https://api.fda.gov/drug/ndc.json> (openFDA), DailyMed SPL XML.

## Reproduce

One command, Python 3 standard library only, no API key:

```sh
python3 reproduce.py
```

It re-fetches the public openFDA label and NDC data, recomputes
every stratum in `aggregates.csv` that is marked
"(reproduce.py)", prints each count next to the 2026-12-30
snapshot, and ends with `PASS` (exact match, exit 0) or `DRIFT`
(live data has changed, exit 1). The DailyMed XML and retail
spot-check rows are dated manual checks, labeled as such in
`aggregates.csv`, and are not recomputed by the script.

## AI-use disclosure

Screened, censused, and drafted with substantial AI assistance
(Muse) under human direction by Tanmay Patil; all counts come
from the named public APIs and documents on 2026-12-30 and are
reproducible via `reproduce.py`. No clinical recommendation.
Preliminary status; Settled, if ever reached, would mean
internal re-run/audit gates only and is not peer review.

## How to cite

Tanmay Patil, "Preliminary: Some over-the-counter minoxidil
label documents omit the cardiac 'stop use' wording…"
(`minoxidil-spl-citation-mismatch`), Biology Research Records,
2026-12-30. Cite the repository URL, version, and commit you
read; no DOI is assigned. Quote numbers only with the
documents-not-cartons-or-patients and absence-is-not-
noncompliance qualifiers above.
