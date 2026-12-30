# Benzodiazepine boxed-warning harmonization lag across US label documents after FDA's 2020 class update (Preliminary)

[← Back to Biology Research Records — index](../README.md)

> **Status: Preliminary** — research record / working analysis, 2026-12-30.
> **Not peer-reviewed. Not clinical guidance** — do not use this record to decide whether any patient should start, stop, or taper a benzodiazepine.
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

Benzodiazepines (medicines such as alprazolam, clonazepam, diazepam, and
lorazepam) can cause abuse, misuse, addiction, physical dependence, and
withdrawal. On 2020-09-23 FDA required the Boxed Warning — the most
prominent warning on a US prescription label — to be updated for **all**
benzodiazepine medicines so those risks are described consistently across
the class. We counted how far that harmonized boxed text has propagated
across US label *documents* for 11 core oral/systemic benzodiazepine
generics: present in **414 of 496 documents (83.5%)**, with a residue of
**82 of 496 (16.5%)** — 41 with no boxed warning at all and 41 whose boxed
warning carries only the older opioid co-use language (the 2016 tier, not
the 2020 tier). The split by packager type is the story: original
packagers are harmonized in **121/126** documents (residue 5/126, 4.0%),
while non-original/repackager documents carry residue in **77/370
(20.8%)**, and four repackager labelers account for **62/82** of all
residue. Read this as repackager-template drift, never as manufacturer
defiance. These are counts of documents — **documents ≠ drugs ≠
prescriptions ≠ patients** — with no dispensing or market-share weighting.
Absence is **not, by itself, named-holder noncompliance**: the 2020
change was a §505(o)(4) safety labeling change (30-day supplement
clock for application holders), while repackager residue is
listing-currency/template drift under 21 CFR Part 207 — the
obligation ran differently by holder type. Dependence language appears elsewhere in the label in 81/82 residue
documents; the 2020 requirement was specifically about boxed prominence
and consistency, so that relocation caps — but does not erase — the
finding. No clinical recommendation is made.

## Key numbers

Snapshot: openFDA drug/label census frozen 2026-12-30; 11 core
oral/systemic generics, all packagers, prescription SPL documents.
Harmonized-2020 = "physical dependence" or "abuse, misuse" in the
`boxed_warning` field. Machine-readable copies: `aggregates.csv`,
`results/key_numbers.csv`, `results/summary.json`.

| Stratum (label documents) | Harmonized-2020 boxed | Residue |
|---|---:|---:|
| **11 core generics (headline)** | **414/496 (83.5%)** | **82/496 (16.5%)** |
| — no boxed warning at all | — | 41/496 |
| — boxed, without dependence language | — | 41/496 |
| Original packagers | 121/126 | 5/126 (4.0%) |
| Non-original / repackager | 293/370 (derived) | 77/370 (20.8%) |
| Top-4 repackager labelers' share of residue | — | 62/82 (75.6%) |
| Midazolam (excluded, never pooled) | 2/46 | — |
| Remimazolam (excluded, never pooled) | 0/1 | — |

Residue by generic: clonazepam 24/97, lorazepam 21/105, diazepam 11/91,
alprazolam 10/81, temazepam 9/55, chlordiazepoxide 5/35, triazolam 2/10;
clorazepate 0/12, oxazepam 0/6, estazolam 0/3, flurazepam 0/1.

Never shorten this to "16.5% of benzodiazepine labels defy FDA" or any
patient-exposure statement. The pooled 82/496 must not be quoted without
the original-packager/repackager split (5/126 vs 77/370).

Qualifiers, inseparable from the headline:

- Residue documents are content-bearing (indications, warnings, and
  contraindications present) in 81/82, so listing-only documents explain
  at most 1. DailyMed full-text validation of 36 residue documents (all 5
  original-packager residue plus a systematic sample) agreed with the
  openFDA tier in 36/36, with no relocation/index artifact.
- Dependence language elsewhere in the label (warnings / precautions /
  drug-abuse sections): 81/82 residue — conceded substitute, see above.
- All 82/82 residue documents join to NDC Directory records as
  finished products (100 product records). **NDC-listed finished ≠
  dispensing, shipped, or share**; no dispensing weighting exists.
- Residue is not merely stale: effective dates 2022–2026 for 63/82
  (2024 alone 35/82). Effective date is the SPL version date, not proof
  of current marketing.
- Midazolam was **in** FDA's class list; it (2/46 harmonized) and
  remimazolam (0/1) are excluded from this frame by choice — a
  different boxed-warning template/indication — reported separately,
  never pooled, and never described as an FDA exclusion. Clobazam,
  also in FDA's class list, is **not in the 11-generic frame**
  (disclosed omission; a clobazam census is owed before Settled).
  Combination products enter the frame when the generic-name phrase
  matches (e.g. chlordiazepoxide/clidinium).

## Figure

![Bar chart of harmonized-2020 boxed-warning presence in benzodiazepine label documents: all 11 core generics 414/496, original packagers 121/126, repackager documents 293/370. Documents, not patients; absence is not by itself named-holder noncompliance.](figures/fig1.png)

Text-only version: `figures/fig1.txt`. Alt text: `figures/fig1-alt.txt`.

## Claim

> In an openFDA census of prescription label documents for 11 core
> oral/systemic benzodiazepine generics (frozen 2026-12-30), the
> harmonized boxed-warning text FDA required class-wide on 2020-09-23
> appeared in 414 of 496 documents; residue was 82/496 (41 no boxed
> warning, 41 boxed with only the older opioid co-use language),
> concentrated in repackager documents (77/370) rather than original
> packagers (5/126), with four repackager labelers accounting for 62/82
> of residue. Documents are not products, prescriptions, or patients;
> absence is not by itself named-holder noncompliance (obligation
> differed by holder type; repackager residue is listing-currency
> drift), clobazam is outside the 11-generic frame, and dependence
> language appears elsewhere
> in 81/82 residue labels.

Anchor: FDA Drug Safety Communication, 2020-09-23, requiring the Boxed
Warning be updated for all benzodiazepine medicines to describe abuse,
misuse, addiction, physical dependence, and withdrawal consistently
across the class:
https://www.fda.gov/safety/medical-product-safety-information/benzodiazepine-drug-class-drug-safety-communication-boxed-warning-updated-improve-safe-use

Novelty, exactly: no prior census of 2020 boxed-text propagation across
US benzodiazepine label documents was found in this search; the FDA
requirement itself and generic/repackager label lag generally are
previously documented. This is a sibling cell in this repo's label-lag
series; cross-reference the published ht-boxed-warning-lag and
boxed-warning-discordance-decomposition records, never pool rates.
No genre novelty is claimed.

## Denominator and methods

Frame: openFDA drug/label, 11 core oral/systemic generics (alprazolam,
chlordiazepoxide, clonazepam, clorazepate, diazepam, estazolam,
flurazepam, lorazepam, oxazepam, temazepam, triazolam), all packagers,
prescription SPL documents, census frozen 2026-12-30; 496 documents.
No effective-date filter (all dates in the current snapshot;
residue effective dates span 2017–2026). Tiering by the `boxed_warning` field: harmonized-2020 ("physical
dependence" or "abuse, misuse" present), boxed-without-dependence, or no
boxed warning. Packager split by `is_original_packager`. DailyMed SPL XML validation of 36 residue documents agreed
36/36 with the tier assignment; an independent fresh-download rerun
reproduced every headline cell exactly. Midazolam and
remimazolam (injectable anesthesia) were censused separately and
excluded from the headline by design. Aggregates only; no raw label text
is committed.

## Results

Propagation at original-packager level is near-complete (121/126); the
residue lives in repackager templates (77/370), concentrated in four
labelers (62/82). The five original-packager residue documents span
combination and single-agent labels effective 2023–2026. Residue tiers
split evenly (41 no boxed warning / 41 older opioid-only boxed), so this
is not only a missing-box phenomenon: half the residue carries the
pre-2020 boxed tier. No adverse-event counts or patient harm are claimed
here.

## Limits — read before citing

- Documents ≠ products ≠ prescriptions ≠ patients; no exposure weighting.
  Original-packager patient coverage could be far above 414/496.
- Absence ≠ named-holder noncompliance, violation, or defiance without
  the per-ANDA/repackager obligation check (open gate). Banned readings:
  "manufacturers failed to update" (original packagers propagated at
  121/126), any market-share or patient conversion, pooling midazolam/
  remimazolam into the headline, quoting 82/496 without the packager split.
- Dependence language elsewhere in 81/82 residue labels means the risk is
  usually described somewhere; this record measures boxed prominence and
  class consistency, the specific 2020 requirement — not total absence of
  risk communication.
- Snapshot-dated: labels change; re-census before quoting as current.

## Gates owed before Settled

Clobazam census (frame completeness); dispensing-share weighting;
external review; own logged promotion audit. (Independent rerun,
DailyMed validation, NDC finished-product join, and claims audit were
completed in the publish lane.) Settled ≠ peer review.

## Words used

- **Boxed Warning**: the most prominent warning section on a US
  prescription label. **SPL**: structured product label document.
  **Original packager**: the labeler that first packaged the product, as
  flagged in openFDA; **repackager** documents are non-original-packager
  SPLs, typically copying reference labeling.

## Reproduce

`bash reproduce.sh` — runs `code/reproduce.py`, the independent
fresh-download rerun (openFDA census + DailyMed validation + NDC join;
aggregates only, raw downloads held in memory), and regenerates the
figure from `aggregates.csv`. Counts are snapshot-dated and may drift
as labels change.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including screening, census querying, and accessibility packaging.
See `AI_DISCLOSURE.md`. Responsibility is Tanmay Patil's.

## License

Code MIT (`LICENSE-MIT`); text, figures, and aggregates CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data are not relicensed.

## How to cite

Patil, T. (2026). Benzodiazepine boxed-warning harmonization lag across US label documents after FDA's 2020 class update (Preliminary). Biology Research Records. See `CITATION.cff`.
