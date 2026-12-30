# Salicylic-acid wart removers: diabetes/circulation warning in label documents

## Plain-language summary

About 1 in 6 over-the-counter (OTC) salicylic-acid wart-remover label
documents in this census — **34 of 217 (15.7%)** in the openFDA document — **33 of 217 (15.2%)**
after a DailyMed full-text check rescued 1 — contained no diabetes or
poor-circulation language anywhere in the document, even though the federal
wart-remover monograph requires a warning not to use the product "if you are
a diabetic, or if you have poor blood circulation." **That qualifier is part
of the headline, not a footnote:** monograph eligibility (concentration and
vehicle) has not yet been frozen document by document, product cartons were
not checked, and a label *document* is not a product on a shelf, a sale, or a
patient. Absence in this dataset is therefore **not proof that any product
lacks the warning on its packaging or breaks the law** — it is a preliminary
signal that a residue of documents warrants the eligibility and carton
checks listed under Limitations.

**Status: Preliminary. AI-assisted, not peer reviewed.** This record was
prepared with AI assistance from public aggregate data. It has not been
peer reviewed, and no regulator, manufacturer, or clinician has adjudicated
the documents counted here. Do not use it as medical advice; people with
diabetes or poor circulation should follow the warning on their own product
and their clinician's advice.

## Key numbers

Frame: openFDA drug-label documents, effective time 2024–2026, original
packager, OTC, salicylic acid substance, "wart" in indications and usage.

| Measure | Count |
|---|---|
| Label documents in frame (N) | 217 |
| Diabetes/circulation language in warnings fields (original coding, excl. *when using*) | 172/217 (79.3%) |
| Warnings-sections union incl. *when using* (corrected) | 183/217 (84.3%) |
| Diabetes/circulation language anywhere in whole label | 183/217 (84.3%) |
| No such language anywhere in openFDA document (residue) | 34/217 (15.7%) |
| Residue after DailyMed full-text rescue (1/34) | 33/217 (15.2%) |
| All packagers (incl. repackagers): whole-label present | 185/219 (residue still 34) |
| Effective-2026 stratum: whole-label present | 147/172 (residue 25/172) |
| Acne-indication control: diabetes/circulation language | 0/622 |
| Residue hand census | 34/34 documents, 23 labelers, package NDC listed 34/34, brand present 34/34 |
| DailyMed full-text relocation check on residue | terms found 1/34 |

"Diabetes/circulation language" is the union of the phrases *diabetes,
diabetic, poor blood circulation, poor circulation,* and *circulation
problems*. Percentages are of label documents, never of products sold or
people exposed.

## Figure

![Bar chart: of 217 OTC salicylic-acid wart-remover label documents, 172 (79.3%) have diabetes/circulation language in warnings fields as originally coded (183/217 including the when-using section), 183 (84.3%) have it somewhere in the whole label, and 34 (15.7%) have none anywhere in the openFDA document (33/217 after DailyMed rescue). Preliminary; monograph eligibility not yet frozen per document.](figures/fig1_wart_diabetes_warning.png)

Alt text: [figures/fig1_alt-text.txt](figures/fig1_alt-text.txt).
Text/data version: [figures/fig1_data.csv](figures/fig1_data.csv) — warnings
fields 172/217 (79.3%, original coding); whole label 183/217 (84.3%); no language anywhere
34/217 (15.7%), 33/217 (15.2%) after DailyMed rescue.

Salicylic acid here is not methyl salicylate (a different compound, covered in a separate record).

## Why this warning exists

21 CFR 358.150(c)(1)(ii) requires wart-remover labeling to contain: "Do not
use this product on irritated skin, on any area that is infected or
reddened, if you are a diabetic, or if you have poor blood circulation."
Monograph actives (21 CFR 358.110) are salicylic acid 12–40% plaster, 5–17%
collodion-like vehicle, and 15% karaya/glycol plaster. The harm pathway is
keratolytic injury to skin with impaired healing/sensation, e.g. diabetic
foot ulceration. The acne control (0/622, same-frame definition; the benzoyl-peroxide record's 612 is a different frame) shows the warning is
wart-indication-specific by design, so salicylic-acid labels must never be
pooled across indications for this question.

## Results

- The residue is not a repackager artifact: including all packagers leaves
  the residue at 34 documents (185/219 present).
- It is not confined to older labels: in the effective-2026 stratum,
  25/172 documents still have no diabetes/circulation language anywhere.
- It is not one labeler's template: the 34 residue documents span 23
  labelers, all with a listed package NDC and a brand name; they are mostly
  generic salicylic-acid / 40% wart-remover liquids and patches, plus one
  skin-tag remover and one salicylic-acid + chlorhexidine combination
  (both are frame-freeze items — see Limitations). A present-frame sample
  of 100 documents spanned 51 labelers with NDC listed 100/100.
- It is mostly not a field-placement artifact: searching the full DailyMed
  SPL text of all 34 residue documents found diabetes/circulation terms in
  only 1/34, leaving a corrected residue of 33/217 (15.2%). The bare 34 must never be quoted as "no language anywhere" without this decomposition, and 183/217 present is token presence, not exact-text compliance (the exact CFR phrase appears in only 54/217).

## Methods

Counts come from the public openFDA drug-label API (Structured Product
Labeling documents) with the frame above; "warnings fields" is the union of
boxed warning, warnings and cautions, warnings, precautions, do not use,
ask doctor, stop use, ask doctor or pharmacist, contraindications, user
safety warnings, and when using this product. Whole-label counts search all
fields. The residue and a present-frame sample were hand-checked in
aggregate (labelers, package-NDC listing, brand presence), and every
residue document was re-searched in its DailyMed SPL full text. Aggregates
only are published here; no raw label text is redistributed. See
[code/reproduce.py](code/reproduce.py) for the exact queries.

## Limitations and qualifiers (inseparable from the headline)

1. **Monograph eligibility is not yet frozen per document.** Concentration
   and vehicle were not checked against 21 CFR 358.110 for each document,
   and non-monograph items (e.g. the skin-tag remover and the combination
   product noted above) are still in the frame. The headline must survive
   an eligible-only recount before any stronger claim.
2. **Documents ≠ drugs ≠ patients.** Counts are label documents. A listed
   package NDC is not dispensing, sales, or exposure.
3. **SPL ≠ carton.** The printed carton/Drug Facts panel was not checked;
   a warning could appear there without appearing in the SPL document, and
   vice versa.
4. No formulation-level deduplication or marketed/dispensing join has been
   done yet; near-duplicate documents from one formulation may inflate
   either side.
5. Phrase-union search can miss unusual wording; the DailyMed full-text
   check bounds, but does not eliminate, that risk.
6. Effective-time 2024–2026 includes documents with 2026 effective dates;
   live openFDA totals drift as labels are added or revised, so a rerun may
   not match the canonical aggregates exactly (the reproduction script
   reports drift rather than overwriting).

## Reproduce

One command (Python 3, standard library for counts; matplotlib only for the
figure):

```sh
./reproduce.sh
```

This reruns the openFDA/DailyMed aggregate queries, writes
`results/reproduced_aggregates.json`, prints a match/drift comparison
against the canonical [aggregates.json](aggregates.json), and regenerates
the figure. Canonical aggregates are also in
[aggregates.csv](aggregates.csv).

## Data sources

- openFDA drug-label API: https://open.fda.gov/apis/drug/label/
- DailyMed (SPL full text): https://dailymed.nlm.nih.gov/
- 21 CFR 358.150: https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol5/xhtml/CFR-2025-title21-vol5-sec358-150.html
- 21 CFR 358.150 (Cornell LII): https://www.law.cornell.edu/cfr/text/21/358.150

## Licenses

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written text, figure, and derived
aggregate results: CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)).
Third-party source data remain under their own terms and are not
relicensed here.
