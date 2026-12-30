# Self-reported rheumatoid arthritis in NHANES is a 4% label with a 0.4% DMARD-concordant core (1999–2018)

[Back to Biology Research Records — index of all records and their
status labels](../README.md)

**Status: Preliminary** — research record / working analysis,
2026-12-30. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

**Inseparable caveat — quote it with every number:** DMARD non-use
does not mean false rheumatoid arthritis (RA). Remission off
therapy, contraindication or intolerance, access/cost, patient
preference, seronegative or mild disease, infused biologics missed
by a 30-day prescription window, and non-DMARD management all sit
inside the gap. The estimand (the quantity estimated) is a
treatment-concordance gap for a self-reported label,
with bounds — never a misdiagnosis rate and never a clinical RA
prevalence.

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Supporting checks](#supporting-checks) · [Methods](#methods) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) · [Glossary](#glossary) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

About 4 in 100 US adults in NHANES (the National Health and
Nutrition Examination Survey) say a doctor told them they have
rheumatoid arthritis (RA) — this is the "RA label". But only about
1 in 10 of those adults reported taking a disease-modifying RA
drug (a DMARD) in the past 30 days. So the group that both carries
the label and takes RA treatment is about 0.4 in 100 adults —
That figure is not an RA prevalence estimate: it misses true RA off DMARDs and includes some DMARD use for other conditions.

That does **not** mean the other 9 in 10 labels are wrong: people
can have RA and not be on a DMARD for many legitimate reasons (see
the caveat above). What it does mean is that the survey label
is not treatment-concordant for most people who carry it; how many of those labels are true RA cannot be determined from treatment alone (see scenario bounds).

A second finding: in 2011 the survey flipped the RA / osteoarthritis
(OA, "wear-and-tear" arthritis) answer-code order, so pooling
cycles using one era's codes swaps the two diseases.

![Preliminary figure. Two bar panels, pooled NHANES 1999–2018,
adults aged 20 and over, interview-weighted, standard errors in
parentheses. Left panel, percent of all adults with known
arthritis status (n=54,966): RA label 4.13% (SE 0.12), osteoarthritis
label 10.20% (SE 0.21), don't-know arthritis type 7.43% (SE 0.18),
DMARD-concordant core — RA label and broad DMARD use — 0.43%
(SE 0.04). Right panel, percent taking a broad DMARD in the past
30 days within each label group: among RA-labelled adults
(n=2,952) 10.31% (SE 0.86); among osteoarthritis-labelled adults,
the negative control (n=5,233), 1.12% (SE 0.24); narrow-set DMARDs
among RA-labelled 7.16% (SE 0.74). DMARD non-use does not mean
false RA; this is a treatment-concordance gap, not a misdiagnosis
rate. The same numbers are in the Headline results table below;
the figure is never the only source.](figures/fig1_ra-dmard-concordance.png)

*Figure 1. RA label vs DMARD-concordant core, NHANES 1999–2018,
adults 20+. Preliminary, not peer-reviewed, not clinical guidance.
DMARD non-use ≠ false RA. Data:
[`results/results.json`](results/results.json),
[`results/results2.json`](results/results2.json).*

## Claim

Pooled NHANES 1999–2018, adults aged 20+, interview-weighted:
the self-reported RA label is 4.13% (SE 0.12) of adults with known
arthritis status, while broad DMARD use in the past 30 days among
RA-labelled adults is 10.31% (SE 0.86), giving a DMARD-concordant
core of 0.43% (SE 0.04) of adults. Under generous undertreatment
assumptions most RA labels still cannot be confirmed by treatment
(bounds below). Separately, the 2011 answer-code flip means naive
single-code pooling swaps RA and OA.

## Headline results

Pooled NHANES 1999–2018, adults 20+, interview weights,
Taylor-linearised SEs. SE = standard error. Denominators are named
in each row — read them before quoting. Tidy copy:
[`results/headline.csv`](results/headline.csv).

| Estimand (denominator named) | n (denominator) | % (SE) |
|---|---:|---:|
| RA label, % of adults with known arthritis status | 54,966 | 4.13 (0.12) |
| OA label, % of adults with known arthritis status | 54,966 | 10.20 (0.21) |
| Don't-know arthritis type, % of known-status adults | 54,966 | 7.43 (0.18) |
| Broad DMARD use, % of RA-labelled adults | 2,952 | 10.31 (0.86) |
| Broad DMARD use, % of OA-labelled adults (negative control) | 5,233 | 1.12 (0.24) |
| DMARD-concordant core (RA label and broad DMARD), % of known-status adults | 54,966 | 0.43 (0.04) |
| Narrow DMARD set (MTX/LEF + biologic/JAK, excl. HCQ/SSZ) concordance, % of RA-labelled adults | 2,952 | 7.16 (0.74) |
| Broad DMARD + systemic steroids, % of RA-labelled adults | 2,952 | 13.29 (0.99) |
| Any RA-indication medication 2013–18, % of RA-labelled adults | — | 15.24 (1.77) |
| Union broad DMARD ∪ RA-indication medication 2013–18, % of RA-labelled adults | — | 17.69 (1.88) |
| Prescription NSAID use, % of RA-labelled adults (positive control) | 2,952 | 17.58 (0.80) |
| Prescription NSAID use, % of OA-labelled adults (positive control) | 5,233 | 16.73 (0.80) |

"Broad DMARD" and "core-only" are defined in Methods and the
Glossary. The broad + systemic-steroids row uses the systemic-drug
sensitivity (`results/results2.json`), which supersedes the
topical-inclusive set in `results/results.json` (14.07%) —
consolidation is owed before Settled; do not mix the two.

Both coding eras show the gap (broad DMARD concordance among
RA-labelled: 1999–2010, 8.75%; 2011–18, 12.62%). By sex, the
label female-to-male ratio is 1.34, while the concordant core is
0.58% of women vs 0.26% of men (ratio of unrounded estimates 2.3; this pattern is consistent with, but does not by itself establish, the expected female predominance of clinical RA).

Scenario bounds (point estimates; not confidence bounds): if 40% of true RA within the label reported a DMARD in a 30-day window, the implied PPV of the label would be about 24% (26% using the no-arthritis background rate instead of the OA control), implying true RA inside the label equal to about 1.0% of adults — not total RA prevalence, which also includes any true RA outside the label. At 55–75% assumed 30-day capture, scenario-implied PPV is about 12–17%. Sampling uncertainty widens these scenarios (e.g. ≈29% at c=40% using CI endpoints). These are scenarios under stated capture assumptions, not estimates of misdiagnosis.

Questionnaire map: MCQ190 (1999–2008) and MCQ191 (2009–10) code
1 = RA, 2 = OA; MCQ195 (2011+) flips to 1 = OA/degenerative,
2 = RA. Naive single-code pooling gives RA 6.23% / OA 8.09% vs
harmonised 4.13% / 10.20%. The 2021–23 cycle collected no drug
names; label-only RA there is crude 4.46% (SE 0.39; age-standardized 4.24%), not trend-comparable to the pooled estimate.

## Supporting checks

- **Negative control:** broad DMARD use among OA-labelled adults
  is 1.12% (SE 0.24) — low, as expected if DMARD capture is
  RA-specific.
- **Positive control:** prescription-listed NSAID (pain-reliever) use (over-the-counter use not captured) is
  similar in RA- and OA-labelled adults (17.58% vs 16.73%), so
  RA-labelled adults do report prescriptions — the DMARD gap is
  not a generic "reports no drugs" artefact.
- **Both eras:** the concordance gap appears in 1999–2010 and
  2011–18 separately, so it is not created by the code flip.
- **Sensitivity ladder:** narrow-set 7.16% < broad 10.31% <
  broad + systemic steroids 13.29% < any RA-indication medication
  15.24% indication-coded alone and 17.69% for the union of broad DMARD with RA-indication medication (2013–18) — wider drug definitions narrow but do not close the gap. 15.24% is not a maximum capture.
- Independent fresh-download rerun 2026-12-30 reproduced every headline exactly (69 cells, max diff 0.0); claims/novelty audit and attacker review same day, fixes applied. Preliminary pending consolidated one-command full rerun and external review.

## Methods

Public CDC NHANES files (DEMO / MCQ / RXQ_RX, 1999–2018, plus
2021–23 label-only), downloaded at reproduction time. Adults 20+.
Interview weights primary; Taylor-linearised domain-ratio SEs. Denominators are adults ≥20 with known arthritis status (n=54,966 of 55,081; missing/refused arthritis type remains in denominators where stated); population is civilian noninstitutionalized US adults. Pooled weights: WTINT4YR 1999–2002, WTINT2YR thereafter, scaled by cycle share; cycle-offset strata. The scenario calculation assumes p = PPV·c + (1−PPV)·b, where c is 30-day DMARD capture among true RA within the label and b is DMARD report among false labels, proxied by OA-labelled (1.12%) and no-arthritis (0.12%) rates. Neither c nor b is identified by NHANES; c is transported from external cohorts with different windows and populations.
Broad DMARD = methotrexate, leflunomide, hydroxychloroquine,
sulfasalazine, biologics, and JAK inhibitors, from past-30-day
generic drug names. The narrow set excludes hydroxychloroquine and
sulfasalazine (which have non-RA uses). Aggregates only in
[`results/`](results/README.md); code in
[`code/`](code/README.md). No raw participant data are
redistributed in this package.

Caution on small cells: per-cycle DMARD numerator counts in
[`results/per_cycle.csv`](results/per_cycle.csv) are small
(broad DMARD among OA-labelled: 0–9 per cycle). Quote pooled
estimates, not single-cycle cells, and flag any cell with
numerator < 10.

## Limitations

- Undertreatment is real and unequally distributed; it sits inside
  the gap and cannot be separated from label error here.
- The 30-day prescription window misses infused biologics and
  intermittent therapy.
- Hydroxychloroquine / sulfasalazine have non-RA indications;
  narrow-set concordance is the floor.
- "Ever told" label vs current disease: remission and resolved
  labels remain in the denominator.
- The pooled estimate is a 20-year average, not a current value.
- DMARD-concordant core includes DMARD use for non-RA indications (external PPV of label+DMARD ≈62–76%); true RA may sit in don't-know/other/OA/no-arthritis groups, so no total-prevalence bound is estimated. Subgroup concordance differences may reflect access/prescribing, not label validity. PsA concordance was not estimated at useful precision (90 labelled adults).
- Script consolidation (`analysis.py` vs `analysis2.py` drug sets)
  plus independent rerun and claims audit are owed before Settled.

## Prior work

Novelty (search-bounded, searched 2026-12-30; not a systematic
review): RA/OA label prevalence and trends ([Park 2018](https://pubmed.ncbi.nlm.nih.gov/29267054/)),
subtype distribution including don't-know ([Foster 2025](https://www.cdc.gov/pcd/issues/2025/24_0393.htm)),
low PPV of self-reported RA (14.7% WHI, [PubMed 18398940](https://pubmed.ncbi.nlm.nih.gov/18398940/);
0.05–0.16 HRS–Medicare, [PMC8063145](https://pmc.ncbi.nlm.nih.gov/articles/PMC8063145/))
and higher PPV when DMARD use is also required (62% WHI; 76% Black
Women's Health Study, [PubMed 20191523](https://pubmed.ncbi.nlm.nih.gov/20191523/)),
and claims RA prevalence ~0.4–0.6% are all published — none is
claimed here. Published DMARD receipt among claims-defined RA ranges
from about 55% ever receiving a DMARD after incident diagnosis in
commercially insured patients ([PMC6251837](https://pmc.ncbi.nlm.nih.gov/articles/PMC6251837/))
and 63% in Medicare managed care 2005–08, to 75% in a HEDIS
measurement year and 87% in longstanding RA; these are ever/annual
receipt in insured cohorts, not 30-day capture in a general-population
survey, so they anchor scenarios, not a coverage floor. No prior
NHANES pooled label-vs-past-30-day-DMARD concordance audit with
negative controls across the 2011 questionnaire change was found.
No priority claim.

## Reproduction

```bash
bash reproduce.sh
```

This regenerates Figure 1 from the committed aggregates, asserts
the headline values (RA label 4.13%, broad DMARD concordance
10.31%, concordant core 0.43%), prints `MATCH`, and ends with
`REPRODUCE_STATUS=AGGREGATES_ONLY`.

Honest limit: a one-command full rerun from fresh CDC downloads is
**not yet consolidated** — `code/analysis.py` and
`code/analysis2.py` expect pre-downloaded files in a relative
`data/` directory, write to `tables/` instead of `results/`, and
carry two drug-set definitions that must be consolidated (see
[`CHANGELOG.md`](CHANGELOG.md)) before this can claim
`REPRODUCE_STATUS=FULL`. Do not quote FULL until that rerun is
recorded.

## Glossary

- **RA / OA:** rheumatoid arthritis (autoimmune) / osteoarthritis
  ("wear-and-tear" arthritis).
- **Label:** self-report that a doctor ever told the person they
  have the condition — not a clinical diagnosis in this record.
- **DMARD:** disease-modifying antirheumatic drug, treatment that
  targets RA itself rather than only pain.
- **Broad DMARD:** methotrexate, leflunomide, hydroxychloroquine,
  sulfasalazine, biologics, JAK inhibitors (past 30 days).
- **Narrow DMARD set:** broad set minus hydroxychloroquine and
  sulfasalazine (methotrexate/leflunomide + biologics/JAK).
- **Concordance:** share of RA-labelled adults reporting a DMARD.
- **DMARD-concordant core:** adults with both the RA label and DMARD use.
- **PPV:** positive predictive value — share of labels that are
  true cases, here only as an assumption-dependent bound.
- **NSAID:** non-steroidal anti-inflammatory pain reliever.
- **SE:** standard error, sampling uncertainty of an estimate.
- **Negative / positive control:** a comparison that should be
  near-zero / clearly non-zero if measurement works as intended.
- **Preliminary:** not peer-reviewed, quote only with qualifiers; not peer-reviewed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, prior-art search, analysis
code, figure, and drafting were AI-assisted; responsibility for
the work is Tanmay Patil's. Independent rerun, claims audit, and attacker review were recorded 2026-12-30 and their fixes applied; the record remains Preliminary pending consolidated reproduction and external review.

## How to cite

Patil T. Self-reported rheumatoid arthritis in NHANES is a 4%
label with a 0.4% DMARD-concordant core (1999–2018). Biology
Research Records, Preliminary record, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records — cite
the version and commit you read. Not peer-reviewed; AI-assisted.
Quote the DMARD-non-use caveat with any number from this record.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and
aggregate results: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public
CDC data, downloaded at reproduction time and not redistributed
here. No participant-level data in this package.
