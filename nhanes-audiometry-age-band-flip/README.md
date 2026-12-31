# Hearing-loss estimates depend on the ages and frequencies included

> **Preliminary record — not peer reviewed.** This is a short,
> reproducible audit note. It has not been through journal peer
> review, and its numbers should be checked against the linked
> sources before reuse.

> **31 December 2026 review.** A [reconstruction from the public files](../reviews/evidence/hearing/README.md) recovers the published pooled percentage. A [severity analysis](../reviews/evidence/hearing_severity/README.md) shows that requiring measurements outside the outcome also changes who is included within the same age group. The [8 kHz range check](../reviews/evidence/hearing_device/README.md) substantially weakens the historical comparison. The original aggregate script below covers only the first audit.

## Plain-language summary

A 2024 paper reported that 19.1% of US adults aged 20 and over had
hearing loss between 1999 and 2018, that hearing loss became less
common over time, and that its severity increased.

The published 19.1% reproduces for the tested mix of ages and years.
Its interpretation as an estimate for all adults requires additional
assumptions. Five survey cycles tested adults aged 20–69. Three others
tested adults aged 70 or older. Mo et al. described the age bands and
flagged the discontinuous ages as a limitation. Because hearing loss is
more common at older ages, comparing the pooled results across these
cycles also compares different groups of people.

Within ages 20–69, the crude estimates were 15.6% in 1999–2000 and
14.9% in 2015–16. Their intervals overlap. Among adults 70 and older,
the published estimates fell from 79.9% in 2005–06 to 64.5% in
2017–18. Eligibility rules and an equipment change complicate that
comparison. The [review](../reviews/evidence/README.md) examines the
additional effect of requiring seven numeric frequencies when only
four enter the outcome. The authors’ exact selection code is unknown.

## Results

Hearing loss here means a pure-tone average (see Definitions) of
20 decibels or more in the better ear — the World Health
Organization's threshold for mild hearing loss. Percentages are the
survey-weighted values published by Mo et al. (2024), Tables 3–4;
`n` is the number of people tested in that cycle.

| Cycle | Ages tested | n | Hearing loss |
|---|---|---:|---:|
| 1999–2000 | 20–69 | 1,655 | 15.6% |
| 2001–2002 | 20–69 | 1,861 | 15.3% |
| 2003–2004 | 20–69 | 1,750 | 14.8% |
| 2005–2006 | 70+ | 663 | 79.9% |
| 2009–2010 | 70+ | 872 | 79.1% |
| 2011–2012 | 20–69 | 3,818 | 14.2% |
| 2015–2016 | 20–69 | 4,263 | 14.9% |
| 2017–2018 | 70+ | 616 | 64.5% |

Total tested: 15,498 people, of whom 3,756 had hearing loss by this
definition. The same alternation appears in the severity breakdown
(for example, "mild" hearing loss by cycle: 12.9%, 12.4%, 12.3%,
45.1%, 40.8%, 12.0%, 12.3%, 40.8%), so a pooled comparison of severity also mixes different age groups.
A within-age comparison still depends on which examinations qualify.

![Bar chart of hearing-loss percentage by survey cycle. Cycles that
tested ages 20–69 (1999–2004, 2011–12, 2015–16) sit at about
14–16%. Cycles that tested ages 70 and over (2005–06, 2009–10,
2017–18) sit at about 65–80%. The large jumps between neighbouring
cycles line up exactly with the change in age band tested, not with
any plausible change in population hearing.](figure.svg)

*Figure: the published "overall prevalence" for each cycle, coloured
by the age band actually tested that cycle. Data:
[`data/aggregates.csv`](data/aggregates.csv).*

## What survives, restated by age band

- **Ages 20–69:** 15.6% (95% confidence interval 12.9–18.4%) in
  1999–2000 and 14.9% (13.2–16.6%) in 2015–16. Crude endpoints
  differ by −0.7 percentage points with overlapping intervals; no
  clear change is established here (this is not a trend test, and
  age-decade results within the band are a separate, valid set of
  quantities not audited here).
- **Ages 70+:** 79.9% (76.1–83.8%) in 2005–06 and 64.5%
  (58.8–70.2%) in 2017–18. The 2017–18 cycle used different testing
  equipment (audiometer and headphones changed, as stated in the
  paper), so do not attribute the full drop to population change
  without a calibration bridge between the instruments.
- **The pooled 19.1%** describes a mixture of five younger and three
  older cycles. The reconstructed weight share for ages 70+ is 6.95%,
  versus 12.40% among all examined adults in the same periods.
  The [reviewed regression](../reviews/evidence/hearing/METHODS.md)
  gives a positive pooled slope with loss as the event under three
  calendar codings. Neither a pooled slope nor a P value resolves
  the direction in a population with stable age coverage. The original
  model specification would help resolve the reported direction.

## Sensitivity to the assumed age mix

This is an illustration, not a corrected national estimate. If
adults aged 70+ make up a share *s* of all adults aged 20+, a
combined prevalence built from the two age bands is
(1 − *s*) × (ages 20–69 %) + *s* × (ages 70+ %).

| Band cells used | If 70+ is 12% of adults | If 70+ is 15% of adults |
|---|---:|---:|
| Early (15.6% and 79.9%) | 23.3% | 25.2% |
| Late (14.9% and 64.5%) | 20.9% | 22.3% |

These assumed shares illustrate how much a mixed-age figure can move.
The component estimates in each row come from different years. The
numbers cannot identify a corrected national prevalence. See the
[public-file replay](../reviews/evidence/hearing/README.md) for the
actual survey weights and a separate check of endpoint eligibility.

## Please do not quote

- "19.1% of US adults had hearing loss (1999–2018)" — no cycle
  tested all adults 20+.
- "Hearing-loss severity increased by cycle" — severity cells
  alternate with the age band tested.
- Subgroup increase claims from the pooled cycles — same alternating
  denominator.

## Definitions

- **NHANES** — the National Health and Nutrition Examination Survey,
  a recurring US survey that interviews and physically examines a
  sample of the population. Each two-year round is a "cycle".
- **Audiometry** — a hearing test in which tones at different
  pitches are played through headphones and the quietest level a
  person can hear is recorded.
- **Pure-tone average (PTA)** — the average hearing threshold across
  tones at 500, 1000, 2000, and 4000 hertz (pitches). Here it is
  taken in the better ear, and 20 decibels or more counts as
  hearing loss.
- **Prevalence** — the percentage of a group who have the condition.
- **Denominator** — the group a percentage is calculated over. The
  problem in this record is that the denominator's age range
  alternates between cycles.
- **95% confidence interval** — a range that plausibly contains the
  true population value, given sampling uncertainty.
- **Survey-weighted** — percentages adjusted so the sample
  represents the US population, rather than raw counts of those
  tested.

## Reproduce this record

One command, Python 3 standard library only, no downloads:

```bash
python3 reproduce.py
```

It reads [`data/aggregates.csv`](data/aggregates.csv), checks the
totals and every percentage quoted above, prints the results and
sensitivity tables, and regenerates `figure.svg`.

## Sources and data

All numbers here are published aggregates transcribed from the
paper's tables; no individual-level data is redistributed in this
repository.

- Mo et al., *BMC Public Health* 2024 — the paper audited here,
  including its Tables 3–4:
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC11000291/>
- CDC NHANES audiometry procedures manual — documents which age
  groups were eligible for hearing testing in each cycle:
  <https://wwwn.cdc.gov/nchs/data/nhanes/public/2019/manuals/2019-Audiometry-Procedures-Manual-508.pdf>
- Earlier correct handling for comparison: a 2016 *American Journal
  of Public Health* analysis that explicitly combined the 20–69 and
  70+ bands instead of pooling them as one adult series:
  <https://ajph.aphapublications.org/doi/10.2105/AJPH.2016.303299>

The CDC documents the age-band rotation and earlier analyses address
how age groups can be combined. High-frequency nonresponse is also
known. [Prior work](../reviews/evidence/hearing_quality/PROTOCOLS.md)
limits any novelty claim to the specific comparisons evaluated here.
A targeted search cannot rule out earlier work or private corrections.

## Limitations

- This folder's script uses aggregate cells. The separate review
  reanalyzes public survey files and ships only aggregate results.
- The 70+ comparison spans the 2017 equipment change; the size of
  any instrument effect is not estimated here.
- Intervals in this folder are quoted only where the source package
  recorded them (the four endpoint cells); the CSV leaves the
  others blank rather than inventing values.
- A 30 December 2026 search found no directly resolving correction.
  Independent review and author confirmation remain pending.

- Omitted cycles: 2007–08 tested adolescents only and 2013–14 had
  no audiometry in this series, so neither enters the adult cells.
  Pooling weights across cycles are not disclosed in the paper;
  19.1% is a disjoint-band mixture, with no implication that it is
  a simple five-eighths/three-eighths average.
- Distinct from this repository's `auq191-tinnitus-age-band-flip`
  (questionnaire tinnitus, two cycles, uptake census, pooled level
  barely biased by cancellation — here it is not) and
  `audiometry-retest-capture` (retest completeness, ≤0.14-point
  substitution impact, separate from these denominator swings).
  No 'first age-band flip' claim is made.

## License

Text and data in this record: Creative Commons Attribution 4.0
(CC BY 4.0). Code (`reproduce.py`): MIT. See
[`LICENSE.md`](LICENSE.md). Source data remains under its original
terms; cite Mo et al. (2024) and the CDC manual for the underlying
numbers.

## AI disclosure

This record was prepared with AI assistance (literature screening,
arithmetic checks, figure and text drafting) under human direction.
All quoted numbers were checked against the linked published
sources, and `reproduce.py` re-derives the derived values from the
transcribed aggregates. It is a preliminary audit note, not
peer-reviewed research, and not medical advice.
