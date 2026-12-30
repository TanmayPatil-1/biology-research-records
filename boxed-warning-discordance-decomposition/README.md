# Preliminary: Boxed-warning discordance in US labels mostly decomposes into artifacts — with a small real residue

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance. Preliminary means internal checks
are incomplete; even this repository's "Settled" label means internal
re-run/audit gates only — neither status is peer review.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking. Label inconsistency counted here is not
evidence of fraud, misconduct, or noncompliance by any labeler.

**Contents:** [In plain language](#in-plain-language) · [Key numbers](#key-numbers) ·
[Figure](#figure) · [Claim](#claim) · [Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## In plain language

**In short:** about 1 in 6 comparable label groups looked inconsistent about
boxed warnings, but most of that was paperwork artifacts — empty "stub" label
documents from one labeler, warnings filed in a different section, and
legitimate differences between products. After removing artifacts and
hand-checking every remaining group, only 8 of 68 look like real disagreement,
and even that is not proof any company broke a rule.

**The problem.** A boxed warning is the strongest warning in a US prescription
drug label. Generic labels are generally supposed to match the brand (reference)
label's boxed warning, with permitted differences. So if two current labels for
the same ingredient, route, and dosage form disagree about whether a boxed
warning exists, that looks like an inconsistency worth counting.

**What we counted.** On December 30, 2026, we took human prescription,
original-packager label documents with effective dates in 2024–2026 from
[openFDA](https://open.fda.gov/apis/drug/label) (14,328 distinct set_ids),
kept those joined to a marketed finished product (ANDA/NDA/BLA, original
packager, no marketing end date, listing unexpired; 12,416 labels), and grouped
products into units of identical active-ingredient set + route + dosage form.
Of 758 multi-label units where at least one label had a `boxed_warning` field,
121 (16.0%) also had a label without that field. Field presence is not the same
as a real boxed warning — that gap is most of what follows. The raw number is
**not** the finding.

**What the decomposition showed.** The largest single artifact was "stub" label
documents — submitted records with neither an indications nor a warnings
section in openFDA. Zydus Lifesciences Limited was a non-boxed labeler in 60 of
121 units (sole non-boxed labeler in 52); 61 of the 62 stub labels were
Zydus's. Removing all 62 stub labels eliminated 53 units, leaving 68. We then
hand-read **all 68** remaining units: only **8 were real** boxed-presence
discordance; 30 were format-era relocation (warning present, filed in a
different section/field); 7 were "pharmacy bulk package" notices occupying the
boxed-warning field; 13 were legitimate indication, sub-formulation, or
strength splits our grouping could not see; and 10 were other artifacts
(empty/header-only boxed fields, administration notices, fragments, or boxed
text mis-filed into another field).

**Examples we checked by hand.** Of the 8 real units, 3 are past-grace, 3 are
recent-addition lag, 1 is reverse removal lag with the removal date not yet
established, and 1 (fludarabine IV) has no boxed-addition date checked yet.
Past-grace: liraglutide injection — Saxenda (effective Dec 23, 2026) carries
the thyroid C-cell boxed warning while two Hybio generic labels (effective Jun
and Dec 2024) have no boxed section, the warning appearing only in
warnings/contraindications. Lenalidomide capsules: 14 boxed generic labels vs
one Exelan label (effective Jun 12, 2024) without, after stub removal.
Glipizide/metformin is the third past-grace case. Reverse direction (removal
lag, date not established — not counted as past-grace): Prometrium
(progesterone, effective Jul 23, 2026) has no boxed warning while some generic
labels (effective May 2026, predating that revision) still retain the older
estrogen+progestin boxed warning. Three further real units (tranexamic acid IV
in two dosage forms, fluorouracil IV) are recent boxed-warning additions (Aug
and Nov 2025) where the non-boxed labels predate or barely postdate the change
— propagation lag, not past-grace discordance. Fludarabine IV: a modern-format
Hisun generic label (effective Sep 20, 2026) lacks the boxed section a Fresenius
label carries, with warning text in Warnings and Precautions; its
boxed-addition date is unchecked, so it is not added to the past-grace list.

**What this does not show.** Discordance in submitted label documents is not
proof of noncompliance, fraud, or misconduct, and a missing boxed section does
not mean the warning text is absent from the label (in several real cases it is
present in other sections). This record counts where boxed-warning fields
exist; it does not judge any individual product's labeling. Full limits below.

**Words used here.** An **SPL** (Structured Product Label) is one submitted
label document — counted here by distinct set_id, not a drug. The **original
packager** is the company that first packaged the product (as opposed to a
repackager); only original-packager labels are counted. A **stub** label
document is a near-empty SPL with no indications or warnings sections. **RLD**
(reference listed drug) means the brand product generics are approved against —
here "RLD-anchored" is a proxy: the boxed side includes a brand application
(NDA/BLA) and the non-boxed side a generic application (ANDA); it does not
verify they share the same RLD. **Past-grace** means a boxed change is old
enough that both labels should plausibly carry it; both labels being effective
in 2024+ is only a recency floor, not proof of past-grace status.

## Key numbers

Label documents (distinct set_ids) and ingredient+route+form units, not drugs
or patients. Snapshot: openFDA, last updated December 29, 2026; queried
December 30, 2026. Eligible labels: human Rx, original packager,
effective_time 2024-01-01 to 2026-12-31, joined to marketed finished
ANDA/NDA/BLA products (no marketing end date, listing unexpired as of
2026-12-30). "Boxed" = `boxed_warning` field present in the openFDA record.

| Stage | Count |
|---|---:|
| Eligible label documents (distinct set_ids) | 14,328 (4,562 with boxed_warning field) |
| Marketed products kept after join | 25,205 (12,416 distinct labels) |
| Ingredient+route+form units | 3,876 |
| Multi-label units with ≥1 label with boxed_warning field | 758 |
| Raw discordant units (field presence) | 121 (16.0% of 758) |
| After removing 62 stub labels | 68 (14 RLD-anchored, post-exclusion recomputed) |
| Hand-validated all 68: real discordance | 8 (11.8%) |
| Hand-validated all 68: format-era relocation | 30 |
| Hand-validated all 68: pharmacy-bulk pseudo-boxed | 7 |
| Hand-validated all 68: legit split | 13 |
| Hand-validated all 68: other artifact | 10 |

- RLD-anchored raw (boxed side brand NDA/BLA, non-boxed side generic ANDA):
  36 of 121; reverse direction 9 of 121.
- Route-only grouping (ignoring dosage form) gives 120 of 514 (23.3%) raw — a
  similar discordant count on a smaller denominator; neither raw rate is
  interpretable without artifact removal.
- Montelukast and ciprofloxacin do not appear among the 68 post-stub
  discordant units; route/original-packager stratification is the working
  explanation.
- Per-unit classifications: [`results/hand_validation_all68.csv`](results/hand_validation_all68.csv).
  Machine-readable counts: [`results/summary.json`](results/summary.json),
  [`results/tables.csv`](results/tables.csv).

## Figure

[![Preliminary two-panel bar chart, openFDA snapshot December 29, 2026. Left: boxed-warning-discordant ingredient-route-form units fall from 121 raw (of 758 multi-label units with at least one boxed-warning field) to 68 after removing stub label documents, with 8 real units directly validated. Right: hand-validated classification of all 68 post-stub units — 8 real, 30 format-era relocation, 7 pharmacy-bulk pseudo-boxed, 13 legitimate splits, 10 other artifacts. Label documents and units, not drugs or patients; discordance is not proof of noncompliance.](figures/fig1-decomposition.png)](figures/fig1-decomposition.png)

Figure 1. Source: [`results/tables.csv`](results/tables.csv) /
[`results/summary.json`](results/summary.json) (openFDA snapshot December 29,
2026). Preliminary. Regenerate with `python3 code/figure.py` (matplotlib).

## Claim

> **Preliminary.** Among human prescription, original-packager US label
> documents effective in 2024–2026 and joined to marketed finished products
> (openFDA snapshot December 29, 2026), grouped into ingredient+route+form
> units, 121 of 758 multi-label units with at least one label carrying a
> `boxed_warning` field (16.0%) also contained a label without that field —
> but this raw discordance mostly decomposes into artifacts: stub label
> documents (neither indications nor warnings section; one labeler is the
> non-boxed labeler in 60 of 121 units, sole in 52, and 61 of 62 stub labels
> are that labeler's) account for the largest share (removing all 62 stub
> labels eliminates 53 units, leaving 68), and hand-validation of all 68
> remaining units found only 8 real boxed-presence discordances (3 past-grace,
> 3 recent-addition lag, 1 reverse removal lag with date unestablished, 1 with
> boxed-addition date unchecked), the rest being format-era field relocation
> (30), pharmacy-bulk-package notices (7), legitimate
> indication/sub-formulation/strength splits (13), or other field artifacts
> (10). Discordance of submitted label documents is not evidence of
> noncompliance, fraud, or misconduct for any individual product.

Prior work: [Duke, Friedlin & Li (2013)](https://pubmed.ncbi.nlm.nih.gov/23042584/)
indexed adverse reactions in the Adverse Reactions and Post-Marketing sections
of 9,105 SPLs (not boxed-warning presence) and found ADR-labeling discrepancies
in 68% of multi-manufacturer drugs (doi:10.1002/pds.3351). Cheng, DeLizza &
Kapusnik-Uner, in a [2013 First Databank poster](https://www.fdbhealth.com/-/media/documents/form-not-required/us/posters/poster---characterizing-high-risk-medications.ashx?sc_lang=en&hash=7CB124D919CD2DDEF7DA097935CC5AE5)
on DailyMed SPLs downloaded 2012-07-03, already reported that boxed-warning
presence "may be inconsistent among SPLs from different manufacturers of the
same drug," with 594 of 9,153 SPLs lacking a boxed section judged to require
one (6.5% of SPLs without a boxed section; sensitivity 89.6%); their
[2014 journal paper](https://pubmed.ncbi.nlm.nih.gov/30227516/)
(doi:10.1177/2168479013496091) reported 35% of labels and drug groups carrying
a validated boxed warning. SPL section mis-assignment is a recognized FDA
data-quality problem (FDA CDER, 2019, https://www.fda.gov/media/134020/download),
and an ingredient-level census of boxed warnings appeared in 2026 (Bindel &
Seifert, https://pmc.ncbi.nlm.nih.gov/articles/PMC13197949/). So inconsistency
itself is not new, and exact grouping is not unprecedented (Cheng grouped by
ingredient + route, splitting form/strength when boxed status differed). What
this record adds, search-bounded and with no priority claim, is a December 2026
census under an original-packager, marketed, effective-2024+ floor with
always-on exact ingredient-set + route + form grouping and RLD anchoring, and a
hand-validated decomposition of raw discordance into stub-SPL, format-era
relocation, pharmacy-bulk pseudo-boxed, legitimate-split, and other-artifact
classes versus a small real residue. The stub-SPL concentration was not found
in the prior literature searched; that is a search-bounded statement, not a
first-reported claim.

## Limits — read before citing

- **Do not quote 121 or 16.0% without the decomposition.** The raw rate is
  dominated by artifacts; the defensible statement is the decomposition and
  the small hand-validated residue (8 of 68).
- **The 8 count depends on the format-era definition.** Most format-era units
  involve a genuine boxed warning whose text sits in an old-format label's
  Warnings section. Counting every genuine boxed-presence discordance
  regardless of format era would give roughly 34 real units instead of 8.
  Quote 8 only with the format-era definition attached.
- **Discordance ≠ noncompliance, fraud, or missing warning text.** These are
  submitted SPL documents as parsed by openFDA, not FDA-approved labeling or
  dispensed products. In several real cases the warning text is present in
  other sections; only the boxed section is absent. Patent/exclusivity
  carve-outs were not excluded case-by-case.
- **Strength, indication, and inactive ingredients are not in the unit.**
  Legitimate splits (everolimus transplant vs oncology, denosumab, imiquimod
  5% vs 3.75%, preservative splits, etc.) show why.
- **"Marketed" is a specific floor.** Finished original-packager ANDA/NDA/BLA
  products with no marketing end date and listing unexpired on 2026-12-30;
  1,912 of 14,328 eligible labels joined no such product and are outside every
  denominator. NDC-listed is not proof a product is actively marketed.
- **Boxed-addition dates mostly unknown.** Past-grace status is established
  only for the 3 hand-checked cases; tranexamic acid and fluorouracil are
  recent-addition lag and progesterone is removal lag — none of those must be
  cited as stale-label failures. FDA Safety-related Labeling Changes dates for
  fludarabine and progesterone are owed before any stronger claim.
- **Pre-stated gate miss, stated plainly.** The pre-stated survive bar was
  ≥10 validated real units including ≥3 RLD-anchored; full validation found 8
  real units. This record is published as Preliminary artifact decomposition,
  not as meeting that bar. See [`PRESTATE.md`](PRESTATE.md).
- **Independent re-run done; blinded holdout not.** A separate team re-ran the
  census from a fresh openFDA pull on 2026-12-30 and reproduced every census
  headline exactly (snapshot unchanged). Hand classification was unblinded.
- Ingredient names are NDC strings uppercased, with no salt/name normalization;
  route/form are NDC product fields, not label fields.

## Reproduce

Prerequisites: Python 3.12 (verified on 3.12.3), internet access to
[api.fda.gov](https://open.fda.gov/apis/drug/label). No API key needed. Census
scripts use only the standard library; the figure script needs matplotlib
(`pip install -r requirements.txt`). From this directory:

```bash
bash reproduce.sh
```

This re-pulls eligible/boxed set_ids and NDC products (`code/pull.py`),
recomputes units and discordance (`code/analyze.py`), and re-checks stub
documents (`code/stubcheck.py`), caching under `code/data/` and printing counts
to stdout for comparison. It does **not** rewrite the shipped `results/` files;
those and the figure are the snapshot artifacts (figure regenerates separately
via `code/figure.py`). `code/pull.py` reuses cached set_id lists under
`code/data/` if present — delete that cache for a fresh pull. It takes several
minutes and counts will drift as labels change; compare against the snapshot
numbers in Key numbers rather than expecting exact equality later. The
hand-validation classification of all 68 units is a human step recorded in
[`results/hand_validation_all68.csv`](results/hand_validation_all68.csv) and
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md), not automated. Raw label text is
not redistributed; see [`data/README.txt`](data/README.txt).

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including candidate generation, prior-art searching, querying,
hand-validation assistance, and drafting. Responsibility for the work is
Tanmay Patil's. Census counts were produced by the shipped scripts against
openFDA and independently re-run from a fresh pull by a separate team on
2026-12-30, reproducing every census headline exactly; the hand-validation
classification, summary tables, and figure were assembled from script output
and hand checks and are not regenerated by `reproduce.sh`.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Text and figures: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Source data are FDA label/NDC
documents via openFDA; they are not relicensed here. Attribute openFDA/FDA as
the source.

## How to cite

Patil, T. Boxed-warning discordance in US labels mostly decomposes into
artifacts — with a small real residue. Biology Research Records
(https://github.com/TanmayPatil-1/biology-research-records), Preliminary record,
December 30, 2026. Cite the repository URL, version, and commit you read; no DOI
assigned. Quote the claim with its qualifiers: raw discordance decomposes into
artifacts; 8 real units of 68 hand-validated, format-era definition attached;
label documents and units, not drugs; discordance is not proof of
noncompliance, fraud, or misconduct.
