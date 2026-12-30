# Reported foods drop at the 12th birthday when the NHANES dietary-recall helper disappears (Preliminary)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) · [Headline results](#headline-results) · [Supporting checks](#supporting-checks) · [Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

In NHANES dietary recalls, a parent helps report a child's food until age 12, when the child answers alone. Right at the 12th birthday the helper share collapses and the number of foods reported drops by about 1.8 items, with no matching jump in measured height or BMI. Reported energy also drops, but its size depends on the exact age definition and bandwidth. This is a reporting-regime change, not evidence that children suddenly eat less on their birthday, and it does not show which side reports true intake.

![Preliminary figure. Two panels against exam age in months (120-168), dashed line at 144 months, NHANES 2005-10 Day-1 recalls. Left: share with no helper is about 1-13% before 144 months and about 74-98% after. Right: foods reported average about 15-16 before 144 months and mostly 13-15 after. Headline RD (screening age, bandwidth 24 months): no-helper +76.2 percentage points (SE 2.9), foods -1.79 (SE 0.49).](figures/fig1_dietary_respondent_rd.png)

Reported intake is not measured intake; the discontinuity is in the reporting protocol.

## Claim

NHANES respondent rules: under 6 proxy alone; 6-8 proxy-led; 9-11 child-led with proxy assisting; 12+ child alone. Assignment follows screening age, so screening age is the primary running variable (exam age, on average ~0.85 months later, smears the jump and attenuates estimates). Only the 12th-birthday rule is sharp: no-helper share jumps +76.2pp (SE 2.9) at 144 screening months (2005-10, bandwidth ±24 months), and reported foods fall -1.79 (0.49). The 6- and 9-year rules transition gradually (no-helper jumps -3 to -4pp; main-respondent share rises ~+17pp at 9) with no outcome discontinuity.

## Headline results

Survey-weighted (WTDRD1), Taylor-linearised SEs over SDMVSTRA/SDMVPSU, local-linear RD. Full table: [`results/headline_results.csv`](results/headline_results.csv).

| Spec (144 months, bw ±24) | n | No-helper jump (pp) | Foods jump | Energy jump (kcal) |
|---|---|---|---|---|
| Screening age (primary), 2005-10 | 2,262 | **+76.2 (SE 2.9)** | **-1.79 (SE 0.49)** | -234 (SE 89) |
| Exam age (attenuation check), 2005-10 | 2,262 | +70.0 (SE 4.4) | -1.23 (SE 0.55) | -192 (SE 107) |

- Foods is the robust outcome: screening-age foods jump ranges -1.79 to -3.35 across bandwidths 6-36 months (all |t| ≥ 2.37). Energy magnitude is spec-fragile: screening-age -174 to -411 kcal across bandwidths 6-36, weaker and placebo-prone under exam age. Quote energy as a range, not a point.
- Age-11 means are 2,069 kcal and 15.0 foods, so the foods drop is ~12% of reported items.
- Composition: sugar share of energy is flat (+0.78pp, SE 1.19, exam months); fat share falls -1.83pp (0.92) and protein share dips borderline. Level/completeness moves most; mix does not stay exactly still.
- Year-level age profile (integer ages, 2005-23, which pools the 2021-23 telephone era) corroborates the foods level shift (15.3 at 11 → 13.2 at 12) but is descriptive only: local-linear year RD extrapolates through growth curvature (height falsification fails at wider bandwidths), so no year-level kcal headline is claimed.

## Supporting checks

- **Falsification at 144 months:** height -0.24 cm (SE 0.78), BMI +0.08 (0.66), female -0.2pp (6.1), weekend +1.7pp (5.3), PIR -0.10 (0.27) — all null.
- **Placebos:** foods jumps are null at non-overlapping placebo cutoffs (84/96/108/180/192 months, |t| ≤ 0.89). Energy is placebo-prone: +341/+376 kcal jumps at 180 months (t≈3), disclosed — age-profile curvature manufactures kcal discontinuities elsewhere. Earlier 126/162-month placebos overlap the true cutoff at bandwidth 24 and are not clean placebos.
- **Donut:** exam-age donut strengthens (-374 kcal at donut 2); screening-age donut attenuates to null (-23 kcal at donut 6). Both are what screening-age assignment predicts; donut is not generic robustness here.
- **2021-23 telephone era:** first stage vanishes (+1pp, SE 9; parent help at 12 is ~62% vs ~8% in 2017-18) — that part is solid. Outcome jump is +7 kcal (SE 128), consistent with the mechanism but underpowered (CI includes the earlier effect) and period-confounded (COVID schooling, mode, selection). Not claimed as disappearance.
- **Selection:** reliable-recall inclusion jump -2.0pp (SE 2.0); month density smooth, no heaping at 144.
- Independent rerun from fresh CDC downloads reproduced every headline exactly (2026-12-30); adversarial bandwidth/donut/placebo checks are folded in above.

## Methods

NHANES 2005-06 to 2021-23 public files DEMO, DR1TOT, BMX from CDC. Day-1 recall, reliable status, WTDRD1 > 0. Months-level age (RIDAGEMN screening, RIDAGEEX exam) exists 2005-10 only; later cycles are year-level. Help variables DR1HELPD/DR1HELP harmonised across the 2015 code change; refused/don't-know (77/99) treated as missing. Local-linear RD, separate slopes, Taylor SEs with cycle-specific strata. Aggregates only in `results/`; no participant data redistributed.

## Limitations

- Which side reports true intake is unidentified: parent help may recover forgotten foods or over-report.
- Energy magnitude is bandwidth- and age-definition-sensitive; foods/completeness is the defensible headline.
- Post-2010 months replication is impossible (age in months suppressed); Day-2 recall replication and an uptake census of pooling across age 12 are owed.
- 2021-23 contrast is period-confounded and underpowered for outcomes.

## Prior work

- Skinner et al., Pediatrics 2012 (NHANES 2001-08) reported energy intake rising smoothly with age "even at ages where the reporter type changed" — the birthday-RD quantification here contradicts smoothness at 12 specifically (https://publications.aap.org/pediatrics/article/130/4/e930/30309). No birthday regression-discontinuity quantification of the respondent rule was found in searches on 2026-12-30 (search-bounded, not a priority claim).
- CDC NHANES dietary interview protocol documentation: https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/manuals.aspx

## Reproduction

```bash
bash reproduce.sh
```

Downloads public CDC files to scratch, regenerates `results/headline_results.csv`, asserts the screening-age foods headline (MATCH/MISMATCH), prints `REPRODUCE_STATUS=FULL`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, prior-art search, analysis code, and drafting were AI-assisted; responsibility for the work is Tanmay Patil's. Independent rerun, claims audit, accessibility audit, and adversarial checks were recorded 2026-12-30 and their fixes applied; Day-2 replication and uptake census remain owed, so the record stays Preliminary.

## How to cite

Patil T. Reported foods drop at the 12th birthday when the NHANES dietary-recall helper disappears. Biology Research Records, Preliminary record, 2026-12-30. https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and aggregate results: CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public CDC data, downloaded at reproduction time and not redistributed here.
