# A hearing-loss trend that is really a change in who was tested

> **Preliminary record — not peer reviewed.** This is a short,
> reproducible audit note. It has not been through journal peer
> review, and its numbers should be checked against the linked
> sources before reuse.

## Plain-language summary

A 2024 paper reported that 19.1% of US adults aged 20 and over had
hearing loss between 1999 and 2018, that hearing loss became less
common over time, and that its severity increased.

Those combined numbers cannot be right, because of who was tested.
In the underlying survey (NHANES, a large US health survey), hearing
tests alternated by survey cycle: some cycles tested only adults
aged 20–69, and other cycles tested only adults aged 70 and over.
No cycle in the series tested all adults aged 20 and over.

Older adults have far more hearing loss (about 65–80% in these
cycles) than younger adults (about 14–16%). So when the paper pools
the cycles together, the "overall" percentage mostly reflects how
many young-adult cycles versus old-adult cycles were included — not
the hearing of US adults in any year. The reported trends over time
have the same problem: the series jumps up and down because the age
group tested keeps switching.

Mo et al. did disclose the alternating age bands in their Methods
and flagged non-continuous age as a limitation; the problem is that
the pooled headline and pooled trend/severity/subgroup quantities
were still presented as adult-population results. Read within each
age group separately: hearing loss at ages 20–69 was 15.6% in
1999–2000 and 14.9% in 2015–16 (crude endpoints, overlapping
intervals — no clear change is established here, and this is not a
trend test), and at ages 70+ it was lower in 2017–18 (64.5%)
than in 2005–06 (79.9%), though the testing equipment changed in
2017, so that drop should not be read as pure population change.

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
45.1%, 40.8%, 12.0%, 12.3%, 40.8%), which is why the paper's claim
that severity increased by cycle is also an artifact of who was
tested.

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
- **The pooled 19.1%** is a mixture of five young-adult cycles and
  three old-adult cycles. It is not the prevalence for adults aged
  20+ in any year or period, and pooled trend/severity/subgroup
  quantities (the paper reports P < 0.001 for the overall trend,
  severity increase, and several subgroup increases, including
  women, non-Hispanic White participants, high-school and college
  groups, middle/high income-ratio groups, and the
  non-occupational-noise group) do not estimate change in a fixed
  adult population, because the age group tested alternates.
  Note: the sign of the paper's overall pooled trend is not
  reproduced from its published cycle cells under its stated
  univariate model, so this record does not claim the overall
  trend sign is explained by ordering alone; the invalid set is
  the pooled 19.1% level, pooled severity-by-cycle, and pooled
  non-age subgroup increases as adult-population quantities.
  Age-decade trends and band endpoints are not artifacts.

## How far off is the headline? A sensitivity check

This is an illustration, not a corrected national estimate. If
adults aged 70+ make up a share *s* of all adults aged 20+, a
combined prevalence built from the two age bands is
(1 − *s*) × (ages 20–69 %) + *s* × (ages 70+ %).

| Band cells used | If 70+ is 12% of adults | If 70+ is 15% of adults |
|---|---:|---:|
| Early (15.6% and 79.9%) | 23.3% | 25.2% |
| Late (14.9% and 64.5%) | 20.9% | 22.3% |

Under either assumption, a combined adult level would be roughly
21–25% — about 1.8 to 6.1 percentage points above the published
19.1% headline (early cells +4.2/+6.1 points at 12%/15% shares;
late cells +1.8/+3.2 points). The 12% and 15% shares are assumed,
unsourced illustrations, the band cells paired here are not
contemporaneous, and no confidence interval is attached. A proper corrected estimate would need age standardisation
from the individual-level survey data, which is out of scope here.
This record claims only that the pooled denominator is invalid and
that the age-band-specific cells above are the quotable numbers.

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

The age-band rotation itself is documented by the CDC, and correct
band-combining was already in the literature (above). The only new
claim in this record is that the 2024 paper's pooled headline and
trends are invalid because of the alternating denominator, and were
with no correction or critique found in sources searched on
2026-12-30 (DOI/title/PMID searches, PubMed record, journal full
text; paywalled letters are not provably excluded).

## Limitations

- Aggregate cells only: no re-analysis of individual-level data, and
  no new pooled prevalence is estimated.
- The 70+ comparison spans the 2017 equipment change; the size of
  any instrument effect is not estimated here.
- Confidence intervals are quoted only where the source package
  recorded them (the four endpoint cells); the CSV leaves the
  others blank rather than inventing values.
- No correction/critique of Mo et al. (2024) was found in sources
  searched 2026-12-30; if one exists that this search missed, the
  novelty claim above should be revised.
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
