# Serious-burn warning language on US over-the-counter topical methyl salicylate labels after FDA's 2012 safety communication (Preliminary)

[← Back to Biology Research Records — index](../README.md)

> **Status: Preliminary** — research record / working analysis, 2026-12-30.
> **Not peer-reviewed. Not clinical guidance** — do not use this record to decide whether any person should use a topical pain reliever.
>
> Produced with substantial AI assistance (Muse agents directed by Tanmay
> Patil); responsibility for the work is Tanmay Patil's. This record makes
> no first, discovery, or priority claim. **Preliminary and Settled are
> internal house labels: Settled ≠ peer review**, and neither label is
> journal review, FDA endorsement, or clinical validity. Status does not
> transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Denominator and methods](#denominator-and-methods) ·
[Results](#results) · [Limits — read before citing](#limits--read-before-citing) ·
[Gates owed before Settled](#gates-owed-before-settled) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## In plain language

Methyl salicylate is an ingredient in many over-the-counter (OTC) topical
pain relievers — rubs, creams, and patches applied to the skin. In 2012
FDA warned that topical pain relievers containing menthol, methyl
salicylate, or capsaicin had been linked to serious burns, based on 43
reported cases; severe burns mostly involved products with more than 3%
menthol or more than 10% methyl salicylate. The OTC monograph (the rule
book for these products) does **not** require a burn warning, so this
record measures voluntary uptake and asymmetry — **absence is not
noncompliance**. We counted serious-burn language across US OTC topical
methyl salicylate label *documents*: present — after hand-reading every burn/blister-token document and
removing one pre-existing-burn contraindication false positive — in
**13 of 332 documents (3.9%)**. The residual headline is stronger:
**122 of 332 documents carry neither serious-burn language nor the
heat prohibition**, and in the high-concentration stratum FDA's 2012
cases point to (>10% methyl salicylate and/or >3% menthol) only
**12 of 251 documents (4.8%)** name serious-burn risk. A related but weaker instruction —
do not use with heat (heating pads, bandaging, and similar) — appears in
210/332 documents; it is a conceded substitute and does not name the burn
outcome, so it must never be quoted as a burn warning. A salicylate
allergy alert appears in 70/332. These are counts of documents —
**documents ≠ products ≠ sales ≠ users** — with no sales or exposure
weighting. The monograph text itself (M017, a deemed final order) requires
neither burn nor heat language, so even the common heat prohibition
is extra-monograph voluntary template language — this is
monograph-text lag plus voluntary-template asymmetry, never
manufacturer failure. No clinical recommendation is made.

## Key numbers

Snapshot: openFDA drug/label census, labels effective 2024–2026,
original packager, OTC topical methyl salicylate documents; 332
documents, 163 labelers. Whole-label search for serious-burn language
(including OTC Drug Facts fields). Machine-readable copies:
`aggregates.csv`, `results/key_numbers.csv`, `results/summary.json`.

| Language (OTC topical label documents) | Present | Absent |
|---|---:|---:|
| **Neither serious-burn language nor heat prohibition (headline)** | **122/332** | — |
| Serious-burn risk naming (hand-adjudicated) | 13/332 (3.9%) | 319/332 |
| Serious-burn naming, high-concentration stratum (>10% MS and/or >3% menthol) | 12/251 (4.8%) | 239/251 |
| Heat prohibition (substitute, not a burn warning) | 210/332 (63%) | 122/332 |
| Salicylate allergy alert | 70/332 (21%) | 262/332 |
| Package NDC listed in SPL | 332/332 | 0/332 |

Never shorten this to "96% of methyl salicylate products lack burn
warnings" or any user-exposure statement, never quote the heat
prohibition (210/332) as burn-warning coverage, and never headline
13/332 alone without the 122/332 neither-language residual.

Qualifiers, inseparable from the headline:

- Concentration stratum closed in the publish lane: uptake is
  dose-graded (≥30% methyl salicylate: 7/74) but caps under 10% even
  at the highest concentrations; low-concentration documents are
  1/65. Patch/plaster forms sit outside the M017 counterirritant
  scope and may carry a different marketing category — form is a
  stated qualifier.
- The absent set spans 318 documents and 161 labelers, with the top
  labeler at 4.4% of the absent set, so no single template explains the
  absence.
- All 332/332 documents list a package NDC in SPL metadata. **Listed ≠
  dispensing, shipped, sold, or share.**
- DailyMed full-text relocation check: 0/40 strict-absent documents
  rescued (positive controls 14/14 recovered); carton panel text in
  SPL carries no burn/heat tokens (image-only carton text not OCR'd,
  stated residual). Dedup: 267 warning templates/332 documents,
  largest absent template 6/318. Companion frames: menthol-only
  serious-burn naming 88/1,186, capsaicin 8/158 — low naming is
  class-wide across FDA's 2012 trio, never pooled.

## Figure

![Bar chart of warning language in OTC topical methyl salicylate label documents: neither serious-burn language nor heat prohibition 122/332, serious-burn naming 13/332 (12/251 high-concentration), heat prohibition 210/332. Documents, not users; absence is not noncompliance.](figures/fig1.png)

Text-only version: `figures/fig1.txt`. Alt text: `figures/fig1-alt.txt`.

## Claim

> In an openFDA census of original-packager OTC topical methyl
> salicylate label documents effective 2024–2026 (332 documents, 163
> labelers), 122/332 documents carried neither serious-burn language
> nor a heat prohibition; hand-adjudicated serious-burn risk naming
> appeared in 13/332 (3.9%), and in 12/251 (4.8%) of the
> high-concentration stratum (>10% methyl salicylate and/or >3%
> menthol), while a heat prohibition appeared in 210/332. Monograph
> M017 (deemed final order) requires neither burn nor heat language,
> so absence is not noncompliance; documents are not products,
> sales, or users.

Anchor: FDA Drug Safety Communication, 2012-09-13, on serious burns from
topical pain relievers containing menthol, methyl salicylate, or
capsaicin (43 cases; severe burns mostly >3% menthol or >10% methyl
salicylate). OTC Monograph M017 (Final Administrative Order OTC000033,
deemed final order effective 2020-03-27) §M017.50(c) required warnings
contain neither burn nor heat-prohibition language, under the
21 CFR 330.1(c)(2) exact-language constraint; this is a
monograph-text-lag / voluntary-template-asymmetry record, not a
mandate-lag record, and no FDA encouragement to add burn language was
found. Sibling to the benzoyl-peroxide/M006 record; never pool
M006/M017 rates (salicylic acid ≠ methyl salicylate).

Novelty, exactly: no prior census of serious-burn language across US OTC
topical methyl salicylate label documents was found in this search; the
burn risk, the 2012 FDA communication, and OTC warning-lag generally are
previously documented. No genre novelty is claimed.

## Denominator and methods

Frame: openFDA drug/label, OTC topical methyl salicylate, original
packager, effective 2024–2026; 332 documents, 163 labelers. Whole-label
census for serious-burn language including OTC Drug Facts fields
(`user_safety_warnings`, `when_using_this_product`, warnings union) — a
warnings-field-only screen undercounts OTC documents, so the whole-label
census governs. Heat-prohibition and allergy-alert language counted the
same way as conceded substitutes/comparators. Marketed proxy is package
NDC listed in SPL (listed ≠ dispensing/sales). Aggregates only; no raw
label text is committed.

## Results

Serious-burn naming is rare (13/332; 12/251 high-concentration) and
its absence is diffuse (161 labelers in the strict-absent set, top
share 4.4%), while adjacent safety language is common: heat
prohibition 210/332, allergy alert 70/332 — leaving 122/332 with
neither. Some burn/blister outcome language short of serious-burn
naming appears in 33/332, so absence must never be quoted as "no burn
language." No burn-case counts or patient harm are claimed here
beyond FDA's 2012 case series.

## Limits — read before citing

- Documents ≠ products ≠ sales ≠ users; no exposure weighting.
- Absence ≠ noncompliance, violation, or overdue update: no monograph
  burn-warning requirement was retrieved. Banned readings: any
  sales/user conversion, quoting heat prohibition as burn coverage,
  quoting 13/332 alone without the residual/high-concentration split.
- Patch/plaster form qualifier (outside M017 counterirritant scope);
  image-only carton text not OCR'd.
- Class-wide pattern: menthol/capsaicin companions are also low;
  singling out methyl salicylate is justified only as the M017
  counterirritant frame, never as methyl-specific failure.
- Snapshot-dated: labels change; re-census before quoting as current.

## Gates owed before Settled

Dermatology adjudication of the serious-burn/outcome-naming boundary
(nobody contacted); marketed join beyond NDC listing; external
review; own logged promotion audit. (Independent rerun, concentration
stratum, companions, DailyMed relocation, dedup, and claims audit were
completed in the publish lane.) Settled ≠ peer review.

## Words used

- **OTC monograph**: FDA rule book specifying permitted ingredients,
  claims, and labeling for a class of over-the-counter products.
  **SPL**: structured product label document. **Drug Facts**: the
  standardized OTC label panel.

## Reproduce

`bash reproduce.sh` — runs `code/reproduce.py`, the independent
fresh-download rerun (openFDA census, concentration parsing, companion
frames, DailyMed relocation; aggregates only), and regenerates the
figure from `aggregates.csv`. Counts are snapshot-dated.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including screening, census querying, and accessibility packaging.
See `AI_DISCLOSURE.md`. Responsibility is Tanmay Patil's.

## License

Code MIT (`LICENSE-MIT`); text, figures, and aggregates CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data are not relicensed.

## How to cite

Patil, T. (2026). Serious-burn warning language on US over-the-counter topical methyl salicylate labels after FDA's 2012 safety communication (Preliminary). Biology Research Records. See `CITATION.cff`.
