# Preliminary: Most menopausal hormone-therapy labels in a defined openFDA frame still carried the old "probable dementia" boxed warning on 2026-12-30, over a year after FDA asked for its removal (lag is not noncompliance)

[Back to Biology Research Records](../README.md) — index of all records
and their status labels.

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.
Preliminary means internal checks are incomplete; even this
repository's "Settled" label means internal re-run/audit gates only —
neither status is peer review, and Settled is not peer review.

Produced with substantial AI assistance directed by Tanmay Patil
(see [AI-use disclosure](#ai-use-disclosure)); responsibility for the
work is Tanmay Patil's. No claim of being first, a discovery, or
priority is made. Status does not transfer or inherit through
citation, grouping, or linking.

> **Lag is not noncompliance.** On 2025-11-10 the FDA (U.S. Food and
> Drug Administration) asked makers of menopausal hormone therapy
> (HT) to submit revised labels removing cardiovascular,
> breast-cancer and probable-dementia language from the boxed
> warning. Each label changes when its revision is approved (first
> six products 2026-02-12; nine named products by 2026-10-30; FDA said on 2026-02-12, and HHS repeated on 2026-10-30, that 29 companies had submitted proposed changes). A label still carrying the old box is a
> label whose revision has not landed — nothing here says any maker
> broke a rule, and nothing here is advice about whether to use
> hormone therapy. This qualifier is inseparable from every number
> below.

**Contents:** In plain language · Key numbers · Figure · Claim ·
Limits — read before citing · Methods in brief · Reproduce ·
AI-use disclosure · License · How to cite

## In plain language

**In short:** about 1 year after FDA asked for the old warning to
come out of the boxed warning, most labels in our count still had
it — 153 of 179 labels (85.5%) on 2026-12-30. That is a count of
label documents, not of products sold or patients, and a label
still carrying the old box is not evidence its maker broke a rule:
each label changes only when its own revision is approved.

**What we counted.** U.S. prescription menopausal
hormone-therapy labels in a defined search frame (not every such label — see the frame misses below) in openFDA, the
FDA's public label database, retrieved 2026-12-30. openFDA is built
from the same Structured Product Labels (SPLs — the submitted label
documents) shown on DailyMed, the canonical label site. We checked
whether the words "probable dementia" appear inside each label's
boxed warning — the most prominent warning on a drug label.

**What the count showed.** The lag is near-total for vaginal labels
(34/35, 97.1%) and for original-packager oral labels with an
application number (21/21), while original-packager
transdermal/topical labels split evenly (16/32, 50.0%, still carry the old box).
Repackager labels — duplicate labels for the same product from a
company that repackages it — are almost all still old (90/93,
96.8%), which inflates the headline; counting each product once
still leaves about 79–80% old (see Limits).

**The biggest reason not to over-read this:** it is a census of
*labels* in one defined search frame, including repackager
duplicates — not of products sold, prescriptions, or patients
exposed. Quote it as "of labels in this frame," with the date.

**Words used here.** A **boxed warning** is the strongest warning
on a U.S. prescription label, set off in a box. **Hormone therapy
(HT)** here means prescription estrogen/progestogen products for
menopausal symptoms. An **SPL** (Structured Product Label) is one
submitted label document. The **original packager** is the company
that first packaged the product; a **repackager** relabels another
company's product, creating a duplicate label. An **application
number** (NDA/ANDA) identifies the FDA approval application behind
a product. **Route** is how the product is given: oral (by mouth),
vaginal, transdermal (through the skin, e.g. a patch), topical (on
the skin), intramuscular (injection). **`effective_time`** is the
label version's effective date in the database — not the date a
revision was approved. **NDC** is the National Drug Code, the
product listing identifier. **WHIMS** is the Women's Health
Initiative Memory Study, whose description legitimately remains in
revised labels.

## Key numbers

Labels in the frame defined in Methods, retrieved 2026-12-30 from
openFDA. "Old box" = "probable dementia" inside `boxed_warning`.
Machine-readable: [`results/key_numbers.csv`](results/key_numbers.csv)
and [`results/results.json`](results/results.json).

| Subset | Old box | % old |
|---|---|---|
| All labels in frame | 153/179 | 85.5 |
| Vaginal | 34/35 | 97.1 |
| Oral | 82/90 | 91.1 |
| Transdermal | 22/32 | 68.8 |
| Topical | 10/17 | 58.8 |
| Intramuscular | 5/5 | 100 |
| Original-packager | 63/86 | 73.3 |
| Repackager | 90/93 | 96.8 |
| Original + application | 60/77 | 77.9 |
| Original oral + application | 21/21 | 100 |
| Original transdermal/topical | 16/32 | 50.0 |
| Era pre-2025-11-10 | 84/85 | 98.8 |
| Era 2025-11-10 → 2026-02-11 | 16/17 | 94.1 |
| Era ≥2026-02-12 | 53/77 | 68.8 |
| Era ≥2026-02-12, original | 21/42 | 50.0 |
| Era ≥2026-02-12, repackager | 32/35 | 91.4 |
| Broader frame | 159/185 | 85.9 |
| Distinct applications (any / all old) | 51/59, 47/59 | 86.4, 79.7 |

Era is by label version date (`effective_time`), which is not a
revision-approval date (see Limits). Lag is not noncompliance.

## Figure

![Bar chart of the share of labels still carrying "probable dementia" in the boxed warning, by subset: all labels 153/179 (85.5%), vaginal 34/35 (97.1%), oral 82/90 (91.1%), transdermal 22/32 (68.8%), original-packager 63/86 (73.3%), repackager 90/93 (96.8%), original oral with application 21/21 (100%), original transdermal/topical 16/32 (50.0%), post-2026-02-12 original 21/42 (50.0%), post-2026-02-12 repackager 32/35 (91.4%), broader frame 159/185 (85.9%). Lag is not noncompliance; not clinical guidance.](figures/old_box_share.svg)

Figure 1. Source: [`results/key_numbers.csv`](results/key_numbers.csv)
(openFDA snapshot retrieved 2026-12-30). Preliminary. Regenerate
with `python3 code/04_figure.py` (standard library only).

## Claim

> **Preliminary.** In the frame defined in Methods, retrieved
> 2026-12-30 from openFDA, **153/179 labels (85.5%)** contain
> "probable dementia" in `boxed_warning`. Co-headlines, same
> retrieval: vaginal **34/35 (97.1%)**; oral 82/90 (91.1%);
> transdermal 22/32 (68.8%); original-packager 63/86 (73.3%) vs
> repackager 90/93 (96.8%); original-packager oral with application
> number **21/21 (100%)**; original-packager transdermal/topical
> 16/32 (50.0%); labels whose version date (`effective_time`) is
> on/after the first relabels (2026-02-12): 53/77 (68.8%) old,
> split original 21/42 (50.0%) vs repackager 32/35 (91.4%).
> Distinct applications: 51/59 (86.4%) have at least one old-box
> label, 47/59 (79.7%) have only old-box labels. Route denominators:
> vaginal 35 + oral 90 + transdermal 32 + topical 17 (10/17 old) +
> intramuscular 5 (5/5 old) = 179. The oral figures are
> frame-selected: this frame contains none of FDA's four clean oral
> named products (Prometrium, Bijuva, Cenestin, Enjuvia), no
> progesterone-alone labels, and no oral Premarin; the only clean
> oral labels in frame are 8 esterified-estrogens/methyltestosterone
> labels without an application number. Do not quote 82/90 or 21/21
> as the state of oral hormone therapy generally. Lag is not
> noncompliance, and this is not clinical guidance.

Prior work / novelty ceiling: the lag and its denominator are
already published. MenoCost's daily openFDA census
(https://menocost.com/boxed-warning, read 2026-12-30) reports
60/82 labels still carrying the full warning excluding repackagers
and 198/229 (86.5%) including them, with form splits — close to
this record's original-packager 63/86 (73.3%) and all-label
153/179 (85.5%) under a different frame and marker (their frame
includes progesterone-alone labels this frame misses; percentages
agree). FDA, VevaMD (https://vevamd.com/hrt/fda-label-change),
The HRT Index
(https://thehrtindex.com/research/fda-hrt-label-change-tracker/)
and Kindr
(https://kindr.health/journal/hormone-therapy-boxed-warning-label-changes-what-to-ask)
publish the numerator story (six, then nine, named relabeled
products). Search-bounded residue of this record: reproducible
code and aggregate tables for a stated frame, packager/era/
application/dedup splits, field-level relocation checks, and
DailyMed hand-validation. No priority, first, or discovery claim
is made.

## Limits — read before citing

- **Not noncompliance, not delay by any named maker.** FDA requested
  submissions; approval timing is product-by-product. No deadline
  claim is made.
- **Not a marketed-product, prescription, or patient-exposure
  share.** Labels ≠ sales. An NDC listing-currency join found all
  179 labels "marketed-listed" — that proxy excludes nothing and
  cannot weight by use.
- **Not a risk claim.** Whether the old warning was right is FDA's
  determination, not this census's. Cardiovascular and
  breast-cancer risks legitimately remain in the body of revised
  labels (in the 18 clean application labels, cardiovascular appears in `warnings_and_cautions` in 17 and breast cancer in 18; see `results/relocation_fields.json`, whose `n_clean: 26` counts all clean labels while the dementia field counts are the 18 with an application number); the endometrial-cancer box stays for systemic
  estrogen-alone products. Low-dose vaginal products differ in
  systemic exposure — do not pool risk claims across routes.
- **Not "of all HT products."** Quote as "of labels in this frame."
  Compounded products have no FDA label and are outside any label
  census.
- **Frame/denominator:** generic-name + menopause-indication +
  prescription frame (exact query in `results/results.json`),
  including repackagers (93/179). A broader frame adding
  generic-name variants gives 159/185 (85.9%), vaginal unchanged
  34/35 — the headline is not a frame-manufacture artifact, but the
  frame is still not the universe: e.g. Prometrium (clean) falls
  outside it, and Cenestin/Enjuvia/Bijuva return no openFDA label
  under brand name. Missing revised brands would lower the old
  share; missing Premarin variants raise it; the broader frame
  bounds it at 85.9%.
- **Duplication:** deduplicated denominators do not collapse the
  result — unique boxed-warning texts 66/83 (79.5%) old; one vote
  per application×route 60/76 (78.9%); brand×manufacturer 82/103
  (79.6%); manufacturer×route×generic 85/99 (85.9%, retains
  repackager manufacturers, so it does not deduplicate
  repackaging). The all-label headline sits ~12 points above the
  original-packager-only share (85.5% vs 73.3%) and ~6 points
  above the unique-boxed-text share (79.5%); duplication inflates
  the headline, it does not create it.
- **Marker = warning removal, verified at field level:** among the
  18 clean labels with an application number, "probable dementia"
  is absent from the `warnings_and_cautions` and `warnings`
  fields in 18/18 and from `precautions` in 17/18 (sole exception:
  Estring, in WHIMS-study context), while retained in Clinical
  Studies in 18/18 (the WHIMS study description) and recorded in
  Recent Major Changes in 17/18. So "clean box" means the boxed
  warning was removed, not that the words were erased from the
  label or moved into another warnings field.
- **Timing:** `effective_time` is the label version (SPL effective)
  date, verified equal to the DailyMed SPL effective date in 32/32
  sampled labels — it is **not** a revision-approval date. A
  post-Feb-2026 old-box label can be an unrelated supplement or a
  repackager reissue. Date-stamp every quote; openFDA moves as
  revisions land, and this snapshot will decay — which is the
  point. Re-pull before quoting.
- DailyMed validation checks the openFDA field pipeline against its
  upstream SPL source, not label content against FDA approval
  letters; clean generic labels (12 distinct applications) beyond FDA's nine named products
  are corroborated by their own Recent Major Changes sections
  (17/18) but not yet against approval letters. One coder for the
  hand sample.

## Methods in brief

Source: openFDA `drug/label` public API (FDA Structured Product
Label derived; DailyMed is the canonical presentation), retrieved
2026-12-30; NDC join via openFDA `drug/ndc`; DailyMed SPL XML for
validation. Frame: `openfda.generic_name` in {estradiol, conjugated
estrogens, esterified estrogens, progesterone,
medroxyprogesterone acetate, norethindrone acetate, drospirenone}
AND indication mentions menopause/vasomotor/vulvar/vaginal atrophy
AND human prescription drug. Marker: "probable dementia"
(case-insensitive) inside `boxed_warning` only. Packager class:
repackager if `original_packager_product_ndc` present and differing
from product NDC. Eras by `effective_time`: pre-2025-11-10 request;
2025-11-10–2026-02-11; ≥2026-02-12 first relabels.

Hand-validation: fresh sample n=32 (seed 20261231, 16 old + 16
clean, route-stratified, zero overlap with an earlier same-day
sample): indication and boxed text read for all 32 — 32/32
menopausal-HT indications; DailyMed SPL boxed-warning section
(LOINC 34066-1, the section code for the boxed warning) agrees with
the marker 32/32. Aggregate summary:
[`results/validation_summary.json`](results/validation_summary.json).
Kill criteria set before the recompute (denominator collapse,
marker disagreement >10%, stub-label share, relocation, published
denominator census): none triggered on the recompute; the
published-denominator-census criterion is now met by MenoCost
(above), which demotes the novelty claim but does not change the
counts.

Self-attacks run and refuted: stub labels (0/153 old labels have
boxed text <200 chars or <8 sections; median boxed length 3,651
chars); denominator manufacture (broader frame 85.9%); repackager
duplication (dedup 78.9–85.9% across keys); relocation (above);
effective-date confusion (SPL match 32/32, approval-date caveat
retained).

Clean labels are not all revisions: 18/26 carry an application
number (12 distinct applications, all estradiol
transdermal/topical/vaginal, effective ≥2026-02-19 — across 12 distinct applications, more applications than FDA's nine named products, though several are brand+generic pairs on one application); the other 8 are
esterified-estrogens/methyltestosterone labels whose current boxes do not carry the dementia language and which are not counted here as revisions.

Aggregates only are shipped. Row-level label rows are not in this
package; the scripts hold them in memory and write only aggregate
results (the hand-validation sample rows a re-run generates locally
are not part of the shipped package).

## Status gates (Preliminary → Settled)

Settled requires all of: (1) independent re-run from source data,
(2) claims audit of this README against `results/`, (3)
record-specific gates below, (4) promotion logged in
`CHANGELOG.md`. Passing (1)+(2) alone does not make this record
Settled, and Settled is not peer review.

- [x] Independent re-run 2026-12-30 by a second agent (fresh
  openFDA/DailyMed pull, own code): every headline MATCH, zero
  drift; fresh validation sample 32/32 DailyMed agreement.
- [x] Claims audit 2026-12-30 (MenoCost novelty fix applied).
- [ ] Second coder on a fresh hand sample.
- [ ] Clean generic labels verified against FDA approval letters.
- [ ] Stronger marketed/exposure denominator (sales or prescription
  data) if any exposure-adjacent claim is ever made — otherwise
  the label-census framing stands as-is.

## Reproduce

Prerequisites: Python 3 (standard library only; see
`requirements.txt`), internet access to api.fda.gov and
dailymed.nlm.nih.gov. No API key needed. From this directory:

```sh
bash reproduce.sh
```

This re-pulls the census (`code/01_census.py`), re-checks a fresh
hand sample against DailyMed (`code/02_validate_dailymed.py`),
rebuilds the relocation breakdown (`code/03_relocation_fields.py`)
and the figure (`code/04_figure.py`), then compares rebuilt key
numbers against the shipped snapshot and prints
`REPRODUCE_STATUS=MATCH` or `REPRODUCE_STATUS=DRIFT` (exit 2 on
drift). Expected runtime ~6–10 minutes (openFDA is slow per
record).

REPRODUCE_STATUS, honestly: FULL for a same-day re-pull. On a later
date numbers will legitimately drift as labels are revised —
compare against `results/key_numbers.csv` and report drift; do not
expect exact match. One known difference on any public re-run: the
shipped hand sample also excluded labels from an earlier same-day
sample (not shipped), so a re-run draws its sample from the full
pool and the sample rows differ, while the agreement procedure is
the same. Raw downloads are not saved; aggregates only are written
(the locally generated sample rows are not shipped — see
`ALLOWLIST.txt`).

## AI-use disclosure

Produced with substantial AI assistance (analysis, code, and
drafting) directed and reviewed by Tanmay Patil; responsibility for
the work is Tanmay Patil's. Checking recorded: independent re-run 2026-12-30 by a second
agent (fresh pull, own code, every headline MATCH, zero drift;
fresh hand sample 32/32 DailyMed agreement); claims audit and
attacker review 2026-12-30 (both FIX-then-publish, fixes applied;
attacker 20/30). Not done: second coder, approval-letter
verification, external peer review. Status labels
(Preliminary/Settled) follow the repository definitions; status
does not transfer through citation or linking.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Text, tables, and figure:
CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Source data
are U.S. government / public API data (openFDA, DailyMed); label
text excerpts remain their owners' and are not relicensed here.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for
any specific number: Tanmay Patil, "Most menopausal hormone-therapy labels in a defined openFDA frame still carried the old 'probable dementia' boxed warning on 2026-12-30, over a year after FDA asked for its removal (lag is not noncompliance)," Biology
Research Records,
https://github.com/TanmayPatil-1/biology-research-records —
Preliminary record, December 30, 2026. Cite the version and commit
you read; no DOI is assigned. Quote any number with its qualifiers:
labels in this frame on 2026-12-30, including repackager
duplicates; lag is not noncompliance; not clinical guidance.

## Files in this package

- `README.md` — this file. `CHANGELOG.md` — corrections and
  changes, dated. `ALLOWLIST.txt` — the explicit file allowlist
  this package was assembled from.
- `code/01_census.py` — census, splits, dedup, stubs, relocation,
  NDC join, hand sample.
- `code/02_validate_dailymed.py` — DailyMed SPL validation of the
  sample.
- `code/03_relocation_fields.py` — field-level relocation
  breakdown.
- `code/04_figure.py` — figure from `results/key_numbers.csv`.
- `results/` — `key_numbers.csv`, `results.json`,
  `relocation_fields.json`, `validation_summary.json` (aggregates
  only).
- `figures/old_box_share.svg` — Figure 1 (alt text above).
- `reproduce.sh`, `requirements.txt`, `LICENSE-MIT`,
  `LICENSE-CC-BY-4.0`.
