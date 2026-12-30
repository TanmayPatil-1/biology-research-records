# Recumbent-vs-standing length gap stepped up around 2015 in NHANES toddlers: ~0.9 cm through 2013–14, ~1.35 cm in 2015–18, 1.64 cm in 2021–23 (ages 2–3)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking. Settled
is an internal reproducibility/claims status, not peer review.

**Plain summary:** NHANES measures both recumbent (lying-down)
length and standing height in children aged 2–3 years at
screening. The paired gap between the two measurements was
about **0.9 cm** in every cycle from 1999 to 2014, stepped up
to about **1.35 cm** in 2015–2018, and was **1.64 cm** in
2021–2023 (small n=197, fragile endpoint). All of these exceed
the standard WHO 0.7 cm length-to-height correction, and the
recent values are roughly double it. Which measurement a study
uses — and in which era — therefore changes toddler BMI labels
materially. Mechanism (technique, device, training, or
population) is inseparable in public data; do not read this as
"children changed".

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Supporting checks](#supporting-checks) · [Methods](#methods) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) ·
[Files in this package](#files-in-this-package) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

Recumbent length is protocol for birth to 47 months and standing
height from age 2, so ages 2–3 at screening are measured both
ways in the same exam. The paired difference
(recumbent − standing) by cycle is in Table 1. It is flat
around 0.8–1.1 cm for eight cycles (1999–2014), then 1.34 cm
(2015–16) and 1.37 cm (2017–18), then 1.64 cm in 2021–23.
The pre-pandemic combined file (2017–Mar 2020, overlapping
2017–18) gives 1.42 cm, between the 2017–18 and 2021–23
values. The shape is a level shift around 2015 plus a further
2021–23 rise — the signature of a measurement-protocol change
more than gradual population drift, though public data cannot
prove that.

![Preliminary line chart. Horizontal axis: NHANES cycle from
1999-00 to 2021-23. Vertical axis: paired recumbent minus
standing length in centimetres, ages 2 to 3 at screening. Points
sit near 0.8 to 1.1 centimetres through 2013-14, rise to 1.34 in
2015-16 and 1.37 in 2017-18, and reach 1.64 in 2021-23 with a
wider interval. A dashed horizontal line at 0.7 centimetres
marks the WHO correction, below every cycle estimate. Error
bars are approximate 95 percent intervals.](figures/fig1_gap_by_cycle.png)

*Figure 1 (Preliminary). Paired recumbent−standing gap by cycle.
Values, SEs, n, medians, and completeness are in
[`results/gap_by_cycle.csv`](results/gap_by_cycle.csv).*

Consequence: BMI computed from standing height is higher than
BMI from recumbent length, by 0.28 kg/m² in 1999–00 and
0.56 kg/m² in 2021–23. At an illustrative fixed threshold
(BMI ≥18 — not a clinical definition at this age), the share
labelled differs by measurement choice, increasingly so in
recent eras (Table 2). The real-world bite is at the
length-to-height transition (WHO charts under 2, CDC charts
from 2) and in any study converting with the 0.7 cm constant:
in NHANES terms that constant now under-corrects.

## Claim

In NHANES children aged 2–3 years at screening with paired
measurements, the recumbent−standing gap was ~0.9 cm through
2013–14, ~1.35 cm in 2015–18, and 1.64 cm in 2021–23
(n=197). The WHO 0.7 cm correction is below every cycle point
estimate and well below 2015–23 estimates; the comparison is
illustrative (WHO derived it at 18–30 months; this sample is
24–47 months at screening). Claim is the NHANES cycle pattern
only — not that the WHO constant is wrong everywhere, and not
that children changed.

## Headline results

Survey-weighted (WTMEC2YR), Taylor-linearised SEs, t-based
intervals. Full tables: [`results/gap_by_cycle.csv`](results/gap_by_cycle.csv),
[`results/headline.csv`](results/headline.csv).

Table 1. Paired gap (cm) by cycle, ages 2–3 at screening.

| Cycle | n paired | Gap (SE) |
|---|---|---|
| 1999–00 | 382 | 0.83 (0.11) |
| 2001–02 | — | 0.92 (0.09) |
| 2003–04 | — | 1.03 (0.08) |
| 2005–06 | 501 | 0.92 (0.09) |
| 2007–08 | — | 0.76 (0.10) |
| 2009–10 | — | 1.06 (0.06) |
| 2011–12 | — | 1.01 (0.09) |
| 2013–14 | — | 1.01 (0.10) |
| 2015–16 | 403 | 1.34 (0.04) |
| 2017–18 | — | 1.37 (0.05) |
| 2021–23 | 197 | 1.64 (0.09) |

Era means: 1999–2014 ~0.9 cm; 2015–18 ~1.35 cm; endpoint
change 1999–00 → 2021–23 is +0.81 cm (SE 0.14), but endpoints
are the two noisiest cycles — the era contrast is the headline.
2021–23 is flagged fragile: n=197, paired completeness ~85%,
and 21.8% of paired gaps exceed 2.5 cm (vs 3.7% in 1999–00,
8.9% in 2015–16); its median (1.6 cm) still doubles the
1999–00 median (0.7 cm).

Table 2. Illustrative BMI ≥18 share by measurement choice
(paired, consistent age definition; sensitivity, not clinical).

| Era | Standing | Recumbent | Recumbent −0.7 cm | Standing − recumbent |
|---|---|---|---|---|
| 1999–2006 | 12.1% | 9.2% | 11.6% | +2.93 pp (SE 0.63) |
| 2007–18 | 12.8% | 8.8% | 11.0% | +4.06 pp (SE 0.54) |
| 2015–23 | 15.0% | 9.0% | 10.9% | +6.07 pp (SE 0.99) |
| 2021–23 | 19.7% | 9.6% | 12.4% | +10.05 pp (SE 2.28) |

Threshold sensitivity (≥17 / ≥19) and the corrected-constant
column are in `results/headline.csv`. A CDC BMI-for-age
percentile reclassification is owed before this record leaves
Preliminary; fixed thresholds are density-dependent and are
shown only as a sensitivity.

## Supporting checks

- **Age composition does not explain it.** Mean age and the
  age-3 share are stable across cycles; the gap rises within
  age 2 (0.68 → 1.55 cm) and age 3 (0.96 → 1.75 cm)
  separately, and within every age bin and BMI tertile in
  adversarial checks. Age/sex/BMI/height adjustment barely
  moves the era contrast.
- **Whole distribution shifts.** Median 0.7 → 1.6 cm;
  negative gaps collapse from ~15–20% to ~2.5%; trimmed and
  winsorised variants still roughly double.
- **Completeness** is ~85–92% of eligible children each cycle
  with no era trend that manufactures a median doubling;
  2021–23 selection (post-COVID response) remains a qualifier
  for the endpoint.
- **Design SEs** were ~0.04–0.05 in 2015–18 vs ~0.09–0.11 in
  most earlier cycles (2009–10 already 0.06; 2021–23 back to
  0.09). The unweighted SD does not halve, so this is
  consistent with — but does not establish — between-team
  variance collapse / technique tightening. No protocol change
  was found in the CDC BMX codebooks searched; that absence is
  bounded by what was searched.

## Methods

Public CDC NHANES BMX + DEMO files, 11 cycles 1999–00 to
2021–23, plus pre-pandemic P_BMX/P_DEMO disclosed separately
(it overlaps 2017–18 and is not in the main series). Domain:
RIDAGEYR 2–3 (age at screening, protocol-aligned). Paired
difference BMXRECUM − BMXHT; BMI from BMXWT. Era pools rescale
weights by number of cycles and use cycle-unique strata.
Independent rerun from fresh downloads reproduced the series
exactly after correcting one truncated-download point
(2005–06: 0.92 cm, n=501 — an earlier package value of
0.88/n=371 was a truncated file and is superseded).
Reproduction asserts endpoint and 2005–06 values and checks
downloaded row counts as a truncation guard.

## Limitations

Mechanism inseparable (recumbent extension vs standing slump
vs board/device vs examiner training); decomposition and
examiner/device era checks are owed. BMI ≥18 is illustrative
only. WHO comparison is to a conversion constant derived at
younger ages, not an age-matched expectation; even 1999–00
(0.83 cm) already exceeded 0.7 — the claim is drift/step away
from the constant within NHANES. Novelty search-bounded: no
NHANES paired-gap-by-cycle study was located; generic
gap/BMI consequences are published (below). No priority claim.

## Prior work

- Buyken, Hahn & Kroke (DONALD, ages 2–3) — paired
  stature−length ≈ −0.45 to −0.53 cm, BMI +0.14–0.17,
  overweight reclassification: the phenomenon at this age is
  published; NHANES recent gaps are roughly triple that range.
  https://agris.fao.org/search/en/providers/122535/records/65def91f4c5aef494fded3b6
- WHO Child Growth Standards / MGRS — children 18–30 months
  measured both ways, mean difference 0.73 cm; 0.7 cm applied
  as the length↔height conversion.
- CDC BMX documentation — recumbent 0–47 months, standing
  2 years+, overlap by design; >2.5 cm differences flagged.
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/BMX_C.htm

## Reproduction

```bash
bash reproduce.sh
```

Downloads public CDC XPTs to scratch outside the package,
recomputes results and figure, asserts headlines, prints
`REPRODUCE_STATUS=MATCH`. Data: CDC NHANES public files,
https://wwwn.cdc.gov/nchs/nhanes/ .

## Files in this package

- `README.md` — this record.
- `code/analysis.py` — download + analysis + figure.
- `results/gap_by_cycle.csv`, `results/headline.csv`,
  `results/results.json` — aggregates and source hashes.
  No participant rows.
- `figures/fig1_gap_by_cycle.png` — Figure 1.
- `reproduce.sh`, `requirements.txt`, `CHANGELOG.md`,
  `LICENSE-MIT`, `LICENSE-CC-BY-4.0`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed
by Tanmay Patil), including independent rerun, claims audit,
and adversarial review by separate agents in the same
programme. "Independent" means separate audit team within the
programme, not external peer review.

## How to cite

> Patil, T. (2026). Recumbent-vs-standing length gap stepped
> up around 2015 in NHANES toddlers: ~0.9 cm through 2013–14,
> ~1.35 cm in 2015–18, 1.64 cm in 2021–23 (ages 2–3)
> [Preliminary, not peer-reviewed; produced with substantial
> AI assistance (Muse agents directed by Tanmay Patil);
> licenses: code MIT, written notes/figures/derived aggregate
> results/data CC BY 4.0] (`recumbent-standing-gap/`). Biology
> Research Records, GitHub repository
> https://github.com/TanmayPatil-1/biology-research-records
> (cite the commit you read). December 30, 2026.

## License

Code: [MIT](LICENSE-MIT). Written notes, figures, and derived
aggregate results: [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under CDC/NHANES terms and are not relicensed here.
