# Preliminary: About 1 in 6 supplement reports in NHANES 2021–23 rests on a reasonable, default, or no-match label — 16.9% of supplement reports, 31.2% of supplement users

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

## In plain language

When people in a national health survey (NHANES, defined below) report
a dietary supplement, survey staff try to match what they took to a
specific product label, because the label says how much of each
vitamin or mineral it contains. Sometimes the exact product cannot be
identified. Staff then assign a stand-in label: a "reasonable" match
(the most common or most basic product of that brand), a "default"
(the most frequently reported product of that type), or no match at
all. We call those three outcomes **assigned labels**. Assigned does
not mean wrong — it is the survey's best available estimate — but the
nutrient amounts in published totals then rest partly on a stand-in
rather than on the product the person actually took. The no-match
outcome assigns nothing and contributes about zero nutrients, so this
record splits it out: reasonable-or-default labels (the
nutrient-carrying assigned labels) are 15.0% of supplement reports
and reach 28.9% of supplement users; no match is a further 1.9% of
reports and 4.1% of users.

In August 2021–August 2023, counting supplement reports only (the
primary denominator in this record; antacid-section reports excluded),
**16.9% of supplement reports had an assigned label, and 31.2% of
supplement users had at least one assigned-label product** (32.7% of
users aged 60 and over; 32.3% among adult users aged 20+, so the
60+ rate is not elevated relative to adults generally — the age
signal is at 80+ and in product count). Assigned-label products carry a material
share of estimated supplement nutrient intake (supplement-only
denominator) — for example 19.7% of selenium, 19.1% of iron, and
17.1% of zinc from supplements. Iron is concentrated: the single
top assigned product carries 35.8% of assigned iron weight, and
excluding it the iron share falls to 13.1% — still material. For iron
and zinc, a small share of adult users crosses the tolerable upper
intake level (UL, defined below) from supplements alone only because
an assigned label is counted; dropping assigned labels entirely (an
extreme bound, not a corrected estimate) reclassifies 0.7 percentage
points of adult users for iron (95% CI 0.1–1.2; about 17% of iron
exceeders) and 0.9 points for zinc (95% CI 0.5–1.3). This record
measures how much of the published estimate depends on assigned
labels. It does not show that assigned amounts are biased, and it is
not a prevalence estimate of excess intake.

![Horizontal bar chart, NHANES August 2021 to August 2023: share of estimated mean-daily supplement nutrient intake carried by assigned-label products, with 95% confidence interval whiskers — selenium 19.7%, iron 19.1%, zinc 17.1%, folate 16.8%, iodine 16.6%, vitamin B6 20.4% with a wide interval. Survey-weighted. Preliminary.](figures/assigned-labels.png)

*Figure 1 (Preliminary). Assigned-label share of mean-daily
supplement nutrient intake, 2021–23. Source:
[results/results.json](results/results.json); regenerate with
`python3 scripts/make_figure.py`. The same numbers are in Table 2.*

## Contents

- [Key numbers](#key-numbers)
- [Claim](#claim)
- [Words used](#words-used)
- [Methods](#methods)
- [Limits — read before citing](#limits--read-before-citing)
- [Prior work](#prior-work)
- [Reproduce](#reproduce)
- [Gates before Settled](#gates-before-settled)
- [Files](#files)
- [AI-use disclosure](#ai-use-disclosure)
- [License](#license)
- [How to cite](#how-to-cite)
- [Sources](#sources)

## Key numbers

Primary denominator: supplement reports/users only, antacid-section
reports excluded (909 reports excluded; 10,466 supplement reports,
3,762 supplement users). Secondary denominator, for comparability
with the NCHS whitepaper: supplements plus antacids (11,375 reports,
4,017 persons). All percentages are survey-weighted; SE is the
standard error (sampling uncertainty); intervals are 95% confidence
intervals using the survey design (see Methods).

Table 1. Assigned-label shares, NHANES August 2021–August 2023.

| Denominator | Assigned share | 95% CI |
|---|---:|---:|
| Supplement reports (primary) | **16.9%** (SE 1.2) | 14.4–19.3 |
| Supplement users with ≥1 assigned product (primary) | **31.2%** (SE 1.7) | 27.5–34.8 |
| Supplement users aged 60+, ≥1 assigned (primary) | 32.7% (SE 1.8) | 28.9–36.5 |
| Supplement + antacid reports (secondary) | 16.0% (SE 1.1) | 13.6–18.4 |
| Supplement + antacid users, ≥1 assigned (secondary) | 29.8% (SE 1.7) | 26.2–33.5 |
| Supplement + antacid users aged 60+ (secondary) | 32.3% (SE 1.5) | 29.1–35.5 |
| Supplement + antacid users aged 80+ (secondary) | 40.9% (SE 3.3) | 33.9–47.9 |

The 60+ user rate is driven by users aged 80+ and by older users
reporting more products, not by a higher per-report assigned share at
ages 60–79. Match detail (secondary denominator): exact 54.8%,
probable 5.1%, generic 24.1%, reasonable 5.9%, default 8.4%,
no match 1.7%.

Table 2. Assigned-label share of estimated supplement nutrient
intake, 2021–23, mean-daily basis (amount × days taken / 30),
supplement-only denominator (antacid-section reports excluded;
calcium is the only share that moves materially versus the
supplement-plus-antacid basis, 12.6% → 14.7%, because antacids
carry calcium).

| Nutrient | Assigned share | 95% CI |
|---|---:|---:|
| Selenium | 19.7% (SE 1.6) | 16.3–23.0 |
| Iron | 19.1% (SE 2.5) | 13.7–24.5 |
| Zinc | 17.1% (SE 1.7) | 13.4–20.7 |
| Folate (DFE) | 16.8% (SE 0.8) | 15.1–18.4 |
| Iodine | 16.6% (SE 1.1) | 14.3–18.9 |
| Vitamin B6 (wide CI; do not rank first) | 20.4% (SE 4.0) | 11.8–29.0 |
| Copper | 16.0% (SE 1.4) | 13.0–18.9 |
| Vitamin C | 12.9% (SE 1.4) | 10.0–15.9 |
| Calcium | 14.7% (SE 1.3) | 11.8–17.5 |
| Magnesium | 12.0% (SE 1.2) | 9.5–14.5 |
| Vitamin D | 9.4% (SE 0.7) | 8.0–11.0 |
| Vitamin B12 | 6.9% (SE 1.1) | 4.6–9.2 |

Table 3. Era contrast (secondary denominator, supplements +
antacids). Association only — see Limits.

| Cycle | Mode | Reports | Assigned reports | Users ≥1 assigned |
|---|---|---:|---:|---:|
| 2011–12 | in-home | 8,269 | 26.9% (SE 1.2) | 41.7% (SE 1.8) |
| 2013–14 | in-home | 9,117 | 23.8% (SE 0.8) | 38.9% (SE 1.3) |
| 2015–16 | in-home | 9,559 | 21.8% (SE 0.5) | 40.1% (SE 1.1) |
| 2017–18 | in-home | 9,984 | 25.5% (SE 1.1) | 41.9% (SE 1.3) |
| 2021–23 | telephone | 11,375 | 16.0% (SE 1.1) | 29.8% (SE 1.7) |

Upper-level dependence (adult supplement users aged 20+,
supplement-alone mean-daily intake; dropping assigned labels is an
extreme bound): iron above the UL falls 3.8% → 3.2% (0.7 percentage
points reclassified, SE 0.3); zinc 4.5% → 3.6% (0.9 points,
SE 0.2); vitamin D 10.2% → 9.9% (0.3 points). Selenium, iodine, and
calcium (age-specific UL: 2,500 mg under 51, 2,000 mg at 51+) are
about 0% above the UL from supplements alone either way.
ULs apply to total intake from food plus supplements, so this is a
dependence measure for a classification, not a prevalence of excess
intake.

## Claim

In NHANES August 2021–August 2023, 31.2% (SE 1.7; 95% CI
27.5–34.8) of supplement users (n=3,762, all ages) reported at
least one product whose label NCHS assigned as a reasonable,
default, or no match (match codes 4–6) rather than an exact,
probable, or generic match; 32.7% (SE 1.8) among users aged 60+ and
32.3% among adult users. Reasonable-or-default alone (codes 4–5,
the nutrient-carrying assigned labels) reach 28.9% of users;
no match alone reaches 4.1%. On the supplement-plus-antacid
denominator, assigned reports were 16.0% (SE 1.1) — a replication
of the match-quality distribution already published by NCHS
(March 2025 whitepaper, Figure 3), not a new finding. Assigned-label
products carried an estimated 19.7% (SE 1.6) of mean-daily selenium
intake from supplements, 19.1% (2.5) of iron, 17.1% (1.7) of zinc,
16.8% (0.8) of folate DFE, and 16.6% (1.1) of iodine
(supplement-only denominator). Under an extreme bound that drops
assigned-label contributions entirely, supplement-alone mean-daily
intake above the adult UL among adult supplement users falls from
3.8% to 3.2% for iron (0.7 pp reclassified) and 4.5% to 3.6% for
zinc (0.9 pp) — a dependence of the classification on assigned
labels, not a prevalence of excess intake (ULs apply to total
intake). The assigned share was higher in the in-home cycles
(26.9% of reports in 2011–12, 23.8% in 2013–14, 25.5% in 2017–18,
secondary denominator — not stable across in-home cycles) than in
the 2021–23 telephone cycle (16.0%); that contrast is a confounded
association with a measurement-era break, not proven causation.
Assigned does not mean wrong: NCHS assignment is the best available
estimate. No priority claim is made.

## Words used

- **NHANES** — National Health and Nutrition Examination Survey, a
  US survey run by the National Center for Health Statistics (NCHS)
  at the Centers for Disease Control and Prevention (CDC). Public-use
  data files are free to download.
- **Report** — one supplement (or antacid) product a participant
  said they took in the past 30 days. One user can have several
  reports.
- **Match code (`DSDMTCH`)** — how the reported product was matched
  to a label: 1 exact, 2 probable, 3 generic (product type and
  strength known), 4 reasonable, 5 default, 6 no match,
  7/9 refused or don't know.
- **Assigned label** — match codes 4–6 in this record: a stand-in
  label (reasonable or default) or no matched label. Codes 1–3 are
  not assigned; generic (3) knows the strength, so it is excluded.
- **SE / 95% CI** — standard error / 95% confidence interval:
  sampling uncertainty around the weighted percentage.
- **Survey-weighted** — each participant counts in proportion to how
  many US residents they represent, using NHANES weights.
- **Mean-daily amount** — label amount × days taken in the past
  30 days, divided by 30.
- **UL** — tolerable upper intake level: a daily intake level above
  which risk of adverse effects may rise. ULs are defined for total
  intake (food + supplements), not supplements alone.
- **DFE** — dietary folate equivalents, the unit for folate.
- **Percentage points (pp)** — the arithmetic difference between two
  percentages.

## Methods

Public NHANES 30-day dietary supplement files (`DSQIDS_G/H/I/J/L`)
merged with demographics (`DEMO_G/H/I/J/L`) for 2011–12, 2013–14,
2015–16, 2017–18, and August 2021–August 2023, plus `DSQTOT_L`
for the person frame. The analysis asserts the expected report
count per cycle (8,269 / 9,117 / 9,559 / 9,984 / 11,375) and fails
loudly on a partial download. Assigned = `DSDMTCH` 4–6. Weights: interview weight
`WTINT2YR` for the in-home cycles and Dietary Day-1 weight `WTDRD1`
for 2021–23, following the NCHS mode-change whitepaper (the
supplement questions moved to a telephone interview after the Day-1
dietary recall). Standard errors use Taylor linearization over the
masked strata and primary sampling units (`SDMVSTRA`/`SDMVPSU`),
with domain estimation and t-based intervals (design degrees of
freedom 15 in 2017–18 and 2021–23, 17 in 2011–12). Nutrient shares
are ratio estimators on the mean-daily basis; "days taken" don't-know
code 9999 is set to missing before that calculation. The primary
denominator excludes antacid-section reports (`DSDANTA` = 2; 909
reports); the secondary denominator includes them. Six 2021–23 reports (four persons) carry a zero Day-1 weight and
contribute nothing; refused/don't-know match codes stay in
denominators. Full
aggregates are in [results/results.json](results/results.json); no
participant-level data are redistributed.

## Limits — read before citing

- Assigned ≠ wrong. Reasonable and default labels are modal (most
  common) stand-ins chosen by NCHS; no validation of assigned versus
  true labels was found. This record does not estimate bias or its
  direction.
- The 2021–23 report-level match distribution was already published
  by NCHS (March 2025 whitepaper, Figure 3); the 16.0% secondary
  report share is a replication, not a new finding. The residue is
  the user-level rates, nutrient shares with standard errors, and
  UL-reclassification sensitivity.
- The era drop (about 24–27% in-home → 16.0% of reports) coincides
  with the move to telephone interviews; interviewer type, removal
  of the prescription question, response rates, supplement mix,
  container-seen definition, and the weight change
  (WTINT2YR → WTDRD1) also changed. In-home cycles were not stable
  (26.9% → 23.8% → 25.5%). Do not attribute the drop causally to any one change, and
  treat cross-cycle supplement-intake trends as crossing a
  measurement-era break.
- UL analysis is supplement-alone and uses an extreme drop bound.
  It is not a prevalence of excess total intake. No
  estimated-average-requirement or usual-intake claim is made.
- Amounts are label amounts, not laboratory-measured content.
  No-match products contribute about zero nutrients in the files;
  refused/don't-know reports stay in the denominator.
- Supplement-use non-response in 2021–23 is already handled by the
  Day-1 weight (non-respondents' weights are zeroed); the weighted
  missing share is 0.35%, and worst-case bounds move the user rate
  by at most about half a percentage point.

## Prior work

Match codes and default construction are documented in every cycle
codebook, and analysts are warned that reasonable/default amounts
may not match the product taken; the dependence is documented but
invisible in supplement totals unless the analyst merges the
report-level file. The 2021–23 report-level distribution is in the
NCHS March 2025 whitepaper (Figure 3). A 2011–14 adult report-level
distribution was published earlier (reasonable/default 24.8% of
mentions, unweighted). Bounded searches found no prior user-level
any-assigned rates, nutrient-intake shares by match code with
standard errors, or UL-reclassification sensitivity for any cycle.
That absence is search-bounded, not a priority claim.

## Reproduce

```bash
python3 -m pip install -r requirements.txt
bash reproduce.sh
```

One command after installing requirements: downloads the public
NHANES files (five cycles of supplement and demographics, plus
DSQTOT_L)
from CDC/NCHS into a scratch directory outside this package (or
`$OPENBIOLOGY_SCRATCH` if set), reruns
[scripts/analysis.py](scripts/analysis.py) there so the committed
results are not overwritten, and compares every numeric field
against [results/results.json](results/results.json). Exit 0 and
`REPRODUCE_STATUS=FULL` mean a match within rounding tolerance;
exit 1 means a mismatch or failure. Raw downloads are never written
into this package. Figure only (no downloads):
`python3 scripts/make_figure.py`. Snapshot: analysis run
2026-12-30, independently rerun from fresh downloads by a separate
audit lane the same day (all headline numbers exact); see the
changelog.

## Gates before Settled

1. Food-plus-supplement usual-intake modelling before any
   requirement/UL prevalence claim.
2. Claims/accessibility audit of this package as published.
   (Independent fresh-download rerun and the 2013–16 cycles were
   completed before this Preliminary publish.)

## Files

- [README.md](README.md) — this record.
- [scripts/analysis.py](scripts/analysis.py) — full analysis
  (design-based standard errors, all tables above).
- [scripts/download_data.py](scripts/download_data.py) — downloads
  the public NHANES files to scratch.
- [scripts/make_figure.py](scripts/make_figure.py) — Figure 1 from
  committed results.
- [results/results.json](results/results.json) — all aggregate
  results with standard errors and intervals (no participant data).
- [figures/assigned-labels.png](figures/assigned-labels.png) —
  Figure 1.
- [DATA_PROVENANCE.md](DATA_PROVENANCE.md),
  [CHANGELOG.md](CHANGELOG.md), [reproduce.sh](reproduce.sh),
  [requirements.txt](requirements.txt), licenses, and
  [data/README.txt](data/README.txt) (why no raw data ship here).

## AI-use disclosure

This record was produced with substantial AI assistance (internal
AI-assisted teams, not outside reviewers): candidate generation,
literature search, code, analysis, audit, and drafting. Numbers were
computed by the included code from the public files above.
Responsibility for the published content rests with the repository
owner. No priority claim is made. Corrections are welcome via
repository issues.

## License

Code MIT ([LICENSE-MIT](LICENSE-MIT)); text, figure, and derived
aggregate results CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)).
NHANES data are public-use files from CDC/NCHS, remain under their
own terms, and are not redistributed here.

## How to cite

Patil, T. (2026). *Preliminary: About 1 in 6 supplement reports in
NHANES 2021–23 rests on an assigned label.* Biology Research Records
(TanmayPatil-1/biology-research-records), Preliminary record,
December 30, 2026. Cite with status and date accessed; do not cite
the headline without its denominator and qualifiers.

## Sources

- [NHANES 2021–23 supplement file codebook (match codes, telephone mode, weights)](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DSQIDS_L.htm)
- [NCHS whitepaper: dietary supplement mode changes, March 2025 (Stierman & Mishra)](https://wwwn.cdc.gov/NCHS/data/Nhanes/Public/2021/Whitepapers/Aug2023-Dietary-Supplement-Mode-Changes-Whitepaper.pdf)
- [NHANES public-use data files (download portal)](https://wwwn.cdc.gov/nchs/nhanes/)
- [Earlier report-level match distribution, 2011–14 adults (Table 5)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7138661/)
- [Generic/default matching by instrument, 2007–10 (Nicastro/Bailey)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478953/)
- [Bailey et al. on supplement measurement error](https://pmc.ncbi.nlm.nih.gov/articles/PMC6374152/)
- [NCHS Data Brief 561: 2021–23 supplement use prevalence](https://www.cdc.gov/nchs/products/databriefs/db561.htm)
