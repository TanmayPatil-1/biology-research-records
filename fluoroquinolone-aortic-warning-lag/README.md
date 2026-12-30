# Eight years after FDA required it, a small residue of fluoroquinolone labels still lacks the aortic warning

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Words used](#words-used) · [How this was counted](#how-this-was-counted) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

**What changed.** Fluoroquinolones are a family of antibiotics (examples:
ciprofloxacin, levofloxacin, moxifloxacin). On December 20, 2018, the US
Food and Drug Administration (FDA) announced that fluoroquinolones taken
by mouth or given intravenously (into a vein) may raise the risk of an
aortic aneurysm (a bulge in the aorta, the body's main artery) rupturing,
or an aortic dissection (a tear in the aorta's wall). FDA said it was
**requiring** this risk to be added to the prescribing information and
the patient Medication Guide for all such fluoroquinolones. Reference
labels added a warnings section titled "Risk of Aortic Aneurysm and
Dissection" in May 2019.

**What we counted.** On December 30, 2026, we checked the current
official label documents for oral and intravenous fluoroquinolones in
openFDA (FDA's public label database) and asked a narrow question: does
the warning part of the label mention the aortic-aneurysm warning? Eye
drops and ear drops were left out on purpose — the 2018 FDA action
covered only products taken by mouth or given intravenously. We counted
label *documents*, not medicine cartons, prescriptions, or patients.

**What we found.** Most labels carry the warning, but a small residue
does not, eight years on. Of 252 oral/intravenous label documents,
215 (85.3%) carry the warning. Among the 120 such documents whose
current version took effect in 2026, 114 (95.0%) carry it and 6 do not.
Counting by drug application instead of by document (one application can
have many documents, including repackager copies), 39 of 41 applications
have at least one document carrying the warning — and 2 applications
have none at all: ANDA208682 (moxifloxacin tablets; all 3 of its
documents lack the warning, including repackager documents effective in
September and October 2026) and ANDA076126 (ciprofloxacin tablets; all
15 of its documents lack it, including repackager documents effective in
October and November 2026). We double-checked the full official label
text for these cases in DailyMed (the National Library of Medicine's
label repository): the words "aortic", "aneurysm", and "dissection"
appear nowhere in them (0 of 3 checked lines rescued).

**Why it matters.** A required safety warning only helps if it is
actually in the label a clinician or patient reads. The residue is
small, but it is concentrated: two whole applications have no document
carrying the warning, and both still have active finished-product listings with no marketing-end
date in FDA listing data (ANDA076126: 18/18 products, 7 listing records
expiring December 31, 2026; ANDA208682: 3/3, expiring December 31,
2027).

**What this does not show.** A label document is not a carton, a
prescription, or a patient, so these counts say nothing about how many
people received a product whose label lacks the warning. A product
*listed* in the NDC Directory is not proof it was shipped or dispensed;
market share and dispensing volume are unknown. And the warning's
absence from a label document is not, by itself, proof that a company
broke the rules — that would require checking each product's marketing
status and label-update history, which this record does not do. The full
limits are under [Limits](#limits--read-before-citing) below; please read
them before quoting any number.

## Key numbers

Census date December 30, 2026; openFDA vintage (last updated)
December 29, 2026. Every count below is a count of label documents or
applications — never cartons, prescriptions, or patients.

| Group (systemic = oral or intravenous) | Carrying the warning | Share |
|---|---|---|
| All systemic documents | 215/252 | 85.3% |
| — oral | 198/234 | 84.6% |
| — intravenous (any-listed route) | 18/19 | 94.7% |
| Systemic documents effective 2025 or later | 167/182 | 91.8% |
| Systemic documents effective 2026 | 114/120 (6 absent) | 95.0% |
| — original-packager-flag, effective 2026 | 13/13 | 100% |
| — not flagged original-packager, effective 2026 | 101/107 | 94.4% |
| Applications with at least one document carrying it (any-listed) | 39/41 | 95.1% |
| Applications with no document carrying it | 2/41 | 4.9% |
| Applications whose latest document carries it | 38/41 | 92.7% |

By molecule (systemic documents): ciprofloxacin 115/139,
levofloxacin 72/81, moxifloxacin 25/29, ofloxacin 2/2,
delafloxacin 1/1, gemifloxacin 0/0 (no systemic documents in the frame).

The two all-absent applications:

| Application | Product | Documents lacking the warning |
|---|---|---|
| ANDA208682 | moxifloxacin hydrochloride tablets 400 mg | 3/3 — original document effective 2019-04-20; repackager documents effective 2026-09-04 and 2026-10-15 |
| ANDA076126 | ciprofloxacin tablets | 15/15 — original Carlsbad Technology document effective 2025-02-05; repackager documents effective 2026-10 and 2026-11 included |

Two further stale-document cases sit inside applications that otherwise
carry the warning: under NDA205572 (moxifloxacin intravenous), an
Hp Halden Pharma labeler document effective 2024-07-17 lacks the warning
while the Fresenius Kabi document under the same application carries it;
and under ANDA202801 (levofloxacin), one document effective
2026-04-13 lacks it in the warning fields (aortic bullet in
patient-counseling text only) while the application's other documents
carry it.

DailyMed full-text check: for the latest absent document of each of the
three residue lines above (ANDA208682, ANDA076126, and the NDA205572
Hp Halden Pharma document), the full label XML contains zero occurrences
of "aortic", "aneurysm", or "dissection" — 0/3 lines rescued, so the
warning is not hiding in a part of the label openFDA does not index.

## Figure

![Horizontal bar chart of the share of systemic fluoroquinolone label documents carrying the aortic-aneurysm warning: all systemic oral/IV documents 215 of 252 (85.3%); documents effective in 2026, 114 of 120 (95.0%); original-packager-flag documents effective 2026, 13 of 13 (100%); documents not flagged original-packager effective 2026, 101 of 107 (94.4%); applications with at least one document carrying the warning, 39 of 41 (95.1%). Documents are not cartons or patients; listed is not shipped; absence is not proven noncompliance.](figures/fig1_warning_presence.png)

*Figure 1. Presence of the required aortic-aneurysm warning in systemic
(oral/intravenous) fluoroquinolone SPL documents, openFDA census
2026-12-30 (vintage 2026-12-29), Preliminary. The grey remainder of each
bar is the share lacking the warning. Documents ≠ cartons or patients;
listed ≠ shipped; absence ≠ proven noncompliance.*

## Limits — read before citing

- **Documents are not cartons, prescriptions, or patients.** One product
  can have many label documents (original plus repackager copies), so
  document counts overstate any per-product or per-patient exposure.
  That is why the application-level count (39/41 with at least one
  document carrying the warning) is reported alongside the
  document-level counts; neither measures how much medicine anyone
  received.
- **Listed is not shipped.** Both all-absent applications have active
  finished-product listings with no marketing-end date (ANDA076126
  18/18 products, 7 listing records expiring 2026-12-31; ANDA208682
  3/3, expiring 2027-12-31), so the residue is not obviously
  discontinued-only — but a listing is not proof of shipment,
  dispensing, or market share, all of which are unknown here.
- **Absence is not proven noncompliance.** Whether a specific product's
  label was legally required to carry the warning by a specific date
  depends on its marketing status and supplement history. This record
  measures harmonization residue in the public label database, not
  rule-breaking by any named company.
- **Route pooling manufactures a scarier number.** Pooling all routes
  gives 215/407 documents carrying the warning, but that denominator
  includes ophthalmic (eye) labels (0/97 carrying it) and otic (ear)
  labels (0/58) that the 2018 oral/intravenous action never covered.
  Never quote 215/407 without that qualifier; the systemic figure is
  215/252.
- **Phrase matching has a trap.** The label wording is "aortic aneurysm
  and dissection", so searching the exact phrase "aortic dissection"
  returns nothing and must never be quoted. This census matched
  "aneurysm" or any word beginning "aort" in the warning fields, and the
  DailyMed full-text check (0/3 rescued) guards against the warning
  sitting outside those fields for the residue lines.
- **Any-listed assignment.** Route and application counts use every
  listed value: one dual-route (oral+intravenous) present document is
  counted in both route rows (oral 198/234, intravenous 18/19; rows sum
  past the systemic 215/252), and two dual-application documents bring
  the application frame to 41 (39/41 any-present; latest document per
  application 38/41). First-listed assignment instead gives
  intravenous 17/18 and applications 37/39 (36/39 latest) — the same
  two all-absent applications either way.
- **Warning fields vs anywhere in the label.** The headline counts the
  warning fields only. Counting the terms anywhere in the document
  gives 217/252 systemic and 115/120 effective-2026: one effective-2026
  document (ANDA202801, 2026-04-13) carries the aortic bullet in
  patient-counseling text only, with no Medication Guide warning —
  partial harmonization, not counted as carrying the warning here.
  The two all-absent applications are absent everywhere (DailyMed
  full-text rescue 0/18 documents for the pair in independent checking).
- **Concentration, not spread.** The 37 warning-field-absent systemic
  documents sit in 8 applications; the two all-absent applications
  alone account for 18/37 (48.6%). All 6 effective-2026 absent
  documents are not flagged original-packager (flagged-original
  effective-2026 documents are 13/13 present), so the effective-2026
  row measures label-copy currency, not 2026 holder behaviour; SPL
  effective date is a document version date, not an approval date.
  Rising presence by effective year is last-touch selection plus
  listing churn, not a compliance gradient.
- **A census of one database vintage.** Counts are as of the
  2026-12-30 census (openFDA vintage 2026-12-29) and will drift as
  labels are updated. "Effective 2026" means the document's current
  version took effect in 2026; it does not mean the document was
  reviewed for this warning in 2026.
- **Preliminary.** This record has not been peer-reviewed and has not
  completed the checks required for a Settled label in this repository.
  Numbers may change as checking continues.

## Words used

- **Fluoroquinolone** — a family of antibiotics, including
  ciprofloxacin, levofloxacin, and moxifloxacin.
- **Systemic** — reaching the whole body; here, taken by mouth (oral) or
  given into a vein (intravenous), as opposed to eye drops (ophthalmic)
  or ear drops (otic).
- **Aortic aneurysm / dissection** — a bulge in the aorta (the body's
  main artery) that can rupture, or a tear in the aorta's wall.
- **SPL (Structured Product Labeling)** — the official, machine-readable
  format of a US prescription drug label; one SPL document is one label
  version from one labeler.
- **Application (ANDA / NDA)** — FDA's approval file for a drug product:
  NDA for a brand-name (new drug) application, ANDA for a generic
  (abbreviated new drug) application. One application can have many SPL
  documents.
- **Repackager / labeler** — a company that repackages or relabels
  another company's product and files its own SPL document; these copies
  inflate document-level counts, which is why application-level counts
  are reported too.
- **Original packager** — openFDA's flag for the company that originally
  packaged the product, as opposed to a repackager.
- **Effective date** — the date a label document's current version took
  effect.
- **NDC Directory** — FDA's National Drug Code Directory of listed drug
  products; a listing records that a product is listed, not that units
  were shipped or dispensed.
- **openFDA / DailyMed** — FDA's public API for label data, and the
  National Library of Medicine's repository of official label documents,
  respectively.

## How this was counted

Frame: all openFDA label documents whose substance list includes
ciprofloxacin, levofloxacin, moxifloxacin, ofloxacin, gemifloxacin, or
delafloxacin, restricted to systemic routes (oral/intravenous) — the
routes covered by FDA's December 20, 2018 Drug Safety Communication,
which required the aortic aneurysm/dissection risk in prescribing
information and the patient Medication Guide for all fluoroquinolones
administered orally or intravenously. Reference-label supplements added
Warnings §5.9 "Risk of Aortic Aneurysm and Dissection" on May 3, 2019
(for example Cipro, NDA020780 SUPPL-46; moxifloxacin injection,
NDA205572 SUPPL-6).

A document counts as carrying the warning if its warning fields
(`boxed_warning`, `warnings_and_cautions`, `warnings`,
`contraindications`) contain "aneurysm" or a word beginning "aort".
Route and application counts use any-listed values (see Limits).
The DailyMed rescue check searched the full SPL XML of the latest absent
document of each residue line for "aortic", "aneurysm", and
"dissection" (all zero; 0/3 rescued). Only aggregate counts are stored
in this package (`aggregates.json`); no label text is reproduced.
No prior SPL-presence census of this warning was found in searches on
December 30, 2026; the nearest prior art is generic-label inconsistency
research (Duke et al. 2013) and prescribing-impact studies of the 2018
warning (BMJ Open Quality 2024), cited in `sources.md`.

## Reproduce

One command (Python 3, standard library only; network required, about
two minutes):

```bash
python3 reproduce.py
```

This re-counts every headline number live from the public openFDA API
(count queries only — no label documents are downloaded or stored),
re-runs the DailyMed full-text rescue check, and prints each live count
next to the packaged census value, flagging drift if openFDA's vintage
has moved since 2026-12-29. Two rows are labelled definition variants
(any-listed vs first-listed route/application; see Limits). For an
offline consistency check of the packaged aggregates:

```bash
python3 reproduce.py --offline
```

Public data: openFDA drug label API
(<https://open.fda.gov/apis/drug/label/>) and DailyMed
(<https://dailymed.nlm.nih.gov/>). Figure: `python3 make_figure.py`
(requires matplotlib) redraws `figures/fig1_warning_presence.png` from
`aggregates.json`.

## AI-use disclosure

This record was produced with substantial AI assistance: Muse agents
directed by Tanmay Patil designed the census, ran the counts, and drafted
this text. Responsibility for the work is Tanmay Patil's. It is
Preliminary and not peer-reviewed; treat every number as provisional
until the record's status changes.

## License

Code (`reproduce.py`, `make_figure.py`) is licensed under the MIT License
(see `LICENSE-MIT`). Written notes, the figure, and the derived counts
and aggregate results authored for this package are licensed under
CC BY 4.0 (see `LICENSE-CC-BY-4.0`). Source data from FDA/openFDA and
DailyMed remain under their providers' terms and are not relicensed
here; no raw label text is included in this package.

## How to cite

Tanmay Patil, "Eight years after FDA required it, a small residue of
fluoroquinolone labels still lacks the aortic warning"
(`fluoroquinolone-aortic-warning-lag`), Biology Research Records,
Preliminary, December 30, 2026. Cite the repository URL, the version,
and the commit you read; quote numbers only with their qualifiers
(documents ≠ cartons/patients; listed ≠ shipped; absence ≠ proven
noncompliance). Sources are listed in `sources.md`.
