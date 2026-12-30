# Biotin-instruction propagation across US levothyroxine labels after the 2024 Synthroid supplement (Preliminary)

[← Back to Biology Research Records — index](../README.md)

> **Status: Preliminary** — research record / working analysis, 2026-12-30.
> **Not peer-reviewed. Not clinical guidance** — do not use this record to
> decide whether any patient should stop biotin, change a levothyroxine
> dose, or time thyroid testing.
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

Levothyroxine dose is adjusted using blood tests such as TSH and T4.
Biotin, a vitamin in many supplements, can interfere with some
biotin–streptavidin immunoassays — sandwich TSH can read falsely low and
competitive T4/T3 falsely high, depending on assay architecture and biotin
dose; non-biotin–streptavidin platforms are unaffected. In February 2024
the Synthroid US label added an instruction to stop biotin supplements
before thyroid testing. We counted how far that instruction has propagated
across US oral levothyroxine label *documents* effective 2024–2026:
present in **6 of 17 documents**, absent in **11 of 17** — and the split is
by application type, not simply brand versus generic. ANDA generics carry
it in **5/7** documents; NDA authorized-generic/unbranded labels **0/4**;
other oral brands in frame (Levoxyl, Thyquidity, Tirosint, Tirosint-SOL)
**0/5**; Synthroid itself **1/1**. Deduplicated to distinct applications:
**5/13 present**. These are counts of documents — **documents ≠ drugs ≠
prescriptions ≠ patients** — with no dispensing or market-share weighting.
Absence is **not noncompliance**: no FDA class-wide deadline was retrieved,
other brands hold their own NDAs with no duty to copy Synthroid, and the
one absent ANDA references a reference listed drug whose own label lacks
the instruction. The label's 2-day stop figure is **not validated here**;
FDA's 2019 communication said information was insufficient to know whether
any stop interval prevents interference, and adequacy depends on dose and
assay. No clinical recommendation is made.

## Key numbers

Snapshot: openFDA drug/label, `meta.last_updated` 2026-12-29; labels
effective 2024–2026, original packager, generic-name search
"levothyroxine sodium" (the search also returns some intravenous
"levothyroxine sodium anhydrous" documents — see IV sensitivity below;
all 17 oral documents are exact-generic). Whole-label search for
"biotin"; hand-verified: present documents carry the actual stop-biotin
instruction (6/6), absent documents have zero "biotin" in the full
DailyMed SPL including patient information (11/11, rescue 0/11).
Machine-readable copies: `aggregates.csv`, `results/key_numbers.csv`,
`results/summary.json`.

| Stratum (oral label documents) | Biotin instruction present | Absent |
|---|---:|---:|
| **Oral levothyroxine (headline)** | **6/17** | **11/17** |
| Synthroid (NDA-021402) | 1/1 | 0/1 |
| ANDA generics | 5/7 | 2/7 |
| NDA authorized-generic / unbranded | 0/4 | 4/4 |
| Other oral brands in frame (Levoxyl, Thyquidity ×2 docs, Tirosint, Tirosint-SOL; 0/3 sponsors) | 0/5 | 5/5 |
| Distinct applications (deduplicated) | 5/13 | 8/13 |
| Tablet / capsule / solution | 6/12 / 0/2 / 0/3 | — |
| Intravenous (secondary, never pooled) | 2/12 frame; 1/4 exact-generic sensitivity | — |

Never shorten this to "65% of levothyroxine labels lack the biotin
warning" or any patient-exposure statement. The all-routes pooled count
is not a headline and must not be quoted without the route split.

Sensitivities, inseparable from the headline:

- **Levo-T update:** Levo-T (NDA021342) SUPPL-28, approved 2026-05-04,
  added identical biotin text; its authorized-generic SPL in this frame
  (effective 2026-01-08) predates that approval. Reclassifying it gives
  **7/17 present** (tablet 7/12). The cleanest lag exhibit is Synthroid
  2024-02-20 → Levo-T approved label 2026-05-04 (~26.5 months), with the
  authorized-generic SPL still lagging at snapshot.
- **Discontinued sensitivity:** one present ANDA (Aurobindo) is
  Discontinued in Drugs@FDA/Orange Book despite listed NDCs; excluding it
  gives **5/16 oral** present.
- The 11 absent oral documents list 114 product NDCs (113 unique) in SPL
  metadata, all listed/finished in the NDC Directory. **Listed/finished
  ≠ dispensing, shipped, or share.**
- Effective years of absent oral documents: 2024: 3, 2025: 1, 2026: 7.
  Effective date is the SPL version date (2026 includes future-dated
  SPLs), not proof of current marketing.
- All 11/11 absent oral documents carry "laboratory test" and
  TSH-monitoring language; the drug–laboratory section exists — the
  biotin sentence specifically is missing. This record measures one named
  analyte-interference instruction, not monitoring language generally.

## Figure

![Bar chart of biotin-instruction presence by oral levothyroxine label stratum: Synthroid 1/1, ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral brands in frame 0/5, distinct applications 5/13. Documents, not patients; absence is not noncompliance.](figures/fig1.png)

Text-only version: `figures/fig1.txt`. Alt text: `figures/fig1-alt.txt`.

## Claim

> In an openFDA census of original-packager levothyroxine sodium label
> documents effective 2024–2026 (snapshot 2026-12-29), the biotin
> stop-before-thyroid-testing instruction added to Synthroid
> (NDA-021402) on 2024-02-20 appeared in 6 of 17 oral documents —
> ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral
> brands in frame 0/5, Synthroid 1/1; 5/13 distinct applications.
> Documents are not products, prescriptions, or patients; absence is not
> noncompliance — no FDA class-wide deadline was retrieved, other brands
> hold their own NDAs, and generics referencing non-Synthroid reference
> drugs may mirror labels that themselves lack the instruction.

Anchor: FDA Drug Safety-related Labeling Changes, Synthroid NDA-021402,
2024-02-20 (SUPPL-38), §7.10/§17 (DailyMed PI also §2.2/§2.4):
"Stop biotin and biotin-containing supplements for at least 2 days prior
to thyroid testing" — the label's figure, not validated here (see above).
FDA safety communications 2017, updated 2019-11-05, cover the interaction.
**EMA/CMDh PSUSA/00001860/2022 already concluded EU levothyroxine product
information class-wide should be amended for biotin interference**,
predating the Synthroid supplement; EU obligation ≠ US obligation, and no
"first regulator" claim is made.

Novelty, exactly: no prior census of biotin-instruction propagation across
US levothyroxine labels was found in this search; the interaction, the EU
class labeling action, and generic label lag generally are previously
documented. This is a sibling cell in this repo's label-lag series
(PLLR pregnancy-letter persistence; statin pregnancy removal persistence;
HT boxed-warning lag; mandated excipient warnings, which unlike this
record have explicit mandates) — addition after a single-NDA supplement,
not removal after a class ask. No genre novelty is claimed.

## Denominator and methods

Frame: openFDA drug/label, generic-name search "levothyroxine sodium",
original packager, effective 2024–2026, snapshot 2026-12-29; 29 documents
(17 oral, 12 intravenous in frame). Whole-label "biotin" search, then
hand verification of all 17 oral documents against DailyMed full SPL XML
(present precision 6/6 with the stop instruction in dosage, interactions,
and patient information; absent validity 11/11, zero hits). Independent
fresh rerun matched every census cell. Application/RLD mapping from
Drugs@FDA/Orange Book: the only absent ANDA (ANDA215259) references
Thyro-Tabs (NDA021116), whose label also lacks biotin — no sameness
deviation; present ANDAs reference Synthroid (one original RLD not
retrieved, not assigned). FDA expects ANDA labeling updates "at the
earliest time possible" after reference-drug revision, with no fixed
deadline; searches of SrLC/§505(o)(4)/class-labeling sources retrieved no
levothyroxine class deadline (phrase: "no deadline retrieved," not proof
none exists). Marketed join: NDC Directory listed/finished for all 17
oral documents. Frame exclusions disclosed: Unithroid/Levo-T/Euthyrox
brands as such are not in frame (authorized-generic documents under those
NDAs are); "other oral brands" means the named brands in frame.
Repackager documents are excluded by design — including them inverts the
count and is a different estimand. Homeopathic and desiccated-thyroid
combination documents are excluded.

## Results

Propagation worked through the ANDA sameness channel (5/7, including one
ANDA updated about two weeks after the Synthroid supplement) and has not
propagated across independent NDAs: authorized-generic/unbranded NDA
labels 0/4 and other brands in frame 0/5 (0/3 sponsors) at snapshot,
subject to the Levo-T sensitivity above (approved label updated
2026-05-04; authorized-generic SPL lagging). Formulation split: tablet
6/12, capsule 0/2, solution 0/3. Intravenous documents (different
clinical context, never pooled): 2/12 in the search frame, 1/4 under an
exact-generic-name sensitivity. A falsely-low-TSH / falsely-high-T4
pattern mimicking over-replacement, with inappropriate dose reduction, is
a plausible pathway described in the literature — not measured harm, and
no adverse-event counts are claimed here.

## Limits — read before citing

- Documents ≠ products ≠ prescriptions ≠ patients; no exposure weighting.
  Synthroid-plus-ANDA patient coverage could be far above 6/17.
- Absence ≠ noncompliance, violation, or overdue update. Banned readings:
  "generics failed to update" (ANDA generics propagated best), any
  market-share or patient conversion, pooling IV into the headline.
- Small denominator (17 documents, 13 applications); one reclassification
  (Levo-T) moves the headline to 7/17.
- Carton images were not OCR'd; DailyMed SPL text rescue was 0/11.
- Snapshot-dated: labels change; re-census before quoting as current.

## Gates owed before Settled

Fully blind second coding; carton-image check; current DailyMed check of
the Levo-T authorized-generic SPL; exposure proxy if any patient-level
framing is ever attempted; later-vintage rerun. Settled ≠ peer review.

## Words used

- **ANDA**: abbreviated new drug application (generic referencing a
  reference listed drug, RLD). **NDA**: new drug application (brand or
  authorized generic under the brand's application). **SPL**: structured
  product label document. **SrLC**: FDA Safety-related Labeling Changes.

## Reproduce

`bash reproduce.sh` — reruns the openFDA census counts
(`code/reproduce.py`) and regenerates the figure from committed
aggregates. Application/RLD strata are hand-mapped aggregates in
`aggregates.csv` with provenance in `DATA_PROVENANCE.md`; the census
cells they partition are reproduced by the script. Aggregates only; no
raw label text is committed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including independent rerun, claims audit, and attacker rescore
lanes. See `AI_DISCLOSURE.md`. Responsibility is Tanmay Patil's.

## License

Code MIT (`LICENSE-MIT`); text, figures, and aggregates CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data are not relicensed.

## How to cite

Patil, T. (2026). Biotin-instruction propagation across US levothyroxine
labels after the 2024 Synthroid supplement (Preliminary). Biology
Research Records. See `CITATION.cff`.
