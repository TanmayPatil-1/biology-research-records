# NHANES income-ratio (PIR) missingness: 12.4% (1999–00) → 3.9% trough (2005–06) → 17.9% (2021–23), the series high

[Back to Biology Research Records — index of all records and their
status labels](../README.md)

**Status: Preliminary** — research record / working analysis,
2026-12-30. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

**Wounded survivor:** point-estimate bias is modest. The record is
identification loss (what can no longer be pinned down without extra
assumptions), decomposition of why PIR is missing, and loss of the
public files needed for that decomposition — not a large-bias
headline.

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Supporting checks](#supporting-checks) · [Methods](#methods) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) · [Glossary](#glossary) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

PIR — the poverty income ratio, family income relative to the
poverty line — is the standard socioeconomic (income-related)
variable in NHANES, the US National Health and Nutrition Examination
Survey. Among adults aged 20 and over, the share with no usable PIR
was 12.4% in 1999–2000, fell to a low of 3.9% in 2005–06 (about
1 in 26 adults), then rose to 17.9% in 2021–23 (about 1 in 6; +13.9 pp vs trough and +5.5 pp vs 1999–00). 2021–23 exceeds every prior cycle including 1999–00.

Analyses that simply drop people with missing PIR ("complete-case"
analyses) now discard about 1 in 6 interviewed adults (MEC-examined denominator: 13.78% missing in 2021–23, reported side by side below), and the discarded group
is not a random slice: missingness is higher at age 80+, and differs
by race/ethnicity and education (see Headline results).

Among the estimands examined in 2021–23, MAR-conditional corrections move socioeconomic quantities by up to about 0.9 percentage points (pp — the arithmetic difference
between two percentages). But worst-case bounds assuming nothing about the missingness mechanism and ignoring partial income information (sampling uncertainty would widen them further) widened from about 15 pp to about 41 pp for the income–health gradient (fair/poor health %, PIR<1 minus PIR≥2). By 2021–23, even the sign (direction)
of the income–health gradient cannot be pinned down without an
assumption about missingness.

In the public-use P_DEMO (2017–Mar 2020) and DEMO_L (2021–23) files, INDFMIN2/INDHHIN2 are no longer released (collection documented in the RDC DEMO_K_R), so annual PIR missingness can no longer be decomposed into refused/don't-know/screener-only/section-missing from public data; monthly brackets cover only a minority.

![Preliminary figure. Line chart of the interview-weighted percent
of NHANES adults aged 20 and over with missing poverty income ratio
(PIR), by survey cycle, with standard-error bars. Values: 1999–2000
12.40% (SE 1.40, n=4,880); 2001–02 7.14% (SE 0.98, n=5,411);
2003–04 5.63% (SE 0.75, n=3,626); 2005–06 trough 3.93% (SE 0.30,
n=4,979); 2007–08 7.90% (SE 0.84, n=5,935); 2009–10 8.15% (SE 0.87,
n=6,218); 2011–12 6.48% (SE 0.70, n=5,560); 2013–14 6.68%
(SE 0.53, n=5,769); 2015–16 8.45% (SE 0.67, n=5,719); 2017–18
11.88% (SE 0.87, n=5,569); 2021–23 17.87% (SE 0.92, n=7,809).
The overlapping 2017–March 2020 prepandemic file, shown as a hollow
diamond and not part of the trend line, is 12.73% (SE 0.75,
n=9,232). Trough to 2021–23 rise is 13.95 percentage points. The
same numbers are in the Headline results table below; the figure
is never the only source.](figures/fig1_pir-missingness.png)

*Figure 1. Missing PIR among adults 20+, by cycle. Preliminary,
not peer-reviewed. Hollow diamond = overlapping 2017–March 2020
prepandemic file, shown for reference only — do not pool it with
2017–18. Data: [`results/by_cycle.csv`](results/by_cycle.csv).*

## Claim

Among NHANES adults aged 20+, interview-weighted PIR missingness
fell from 12.40% (SE 1.40) in 1999–2000 to a trough of 3.93%
(SE 0.30) in 2005–06, then rose to 17.87% (SE 0.92) in 2021–23
(+13.95 pp from trough; +5.47 pp vs 1999–00). The missing group is demographically
selected. Model-based corrections move headline socioeconomic
quantities modestly (up to ~0.9 pp), while worst-case bounds (nothing assumed about the missingness mechanism, partial income information ignored, sampling uncertainty excluded) on the income–health gradient (fair/poor %, PIR<1 minus PIR≥2) widened from ~15 pp to ~41 pp, so
the 2021–23 gradient is not sign-identified without a missingness
assumption. Public-use P_DEMO/DEMO_L no longer release the annual income categories needed to decompose why PIR is missing.

## Headline results

Interview-weighted percent of adults 20+ with missing PIR.
SE = standard error (Taylor-linearised; see Methods). n = unweighted
number of adults 20+ in the cycle. Full table:
[`results/by_cycle.csv`](results/by_cycle.csv); tidy headline copy:
[`results/headline.csv`](results/headline.csv).

| Cycle | n (adults 20+) | PIR missing, % of adults 20+ (SE) |
|---|---:|---:|
| 1999–00 | 4,880 | 12.40 (1.40) |
| 2001–02 | 5,411 | 7.14 (0.98) |
| 2003–04 | 5,041 | 5.89 (0.70) |
| 2005–06 (trough) | 4,979 | 3.93 (0.30) |
| 2007–08 | 5,935 | 7.90 (0.84) |
| 2009–10 | 6,218 | 8.15 (0.87) |
| 2011–12 | 5,560 | 6.48 (0.70) |
| 2013–14 | 5,769 | 6.68 (0.53) |
| 2015–16 | 5,719 | 8.45 (0.67) |
| 2017–18 | 5,569 | 11.88 (0.87) |
| 2017–Mar 2020 (overlaps 2017–18) | 9,232 | 12.73 (0.75) |
| 2021–23 | 7,809 | 17.87 (0.92) |

Who is missing in 2021–23 (same estimand; source:
[`results/strata.csv`](results/strata.csv)):

| Group (2021–23) | n | PIR missing, % (SE) |
|---|---:|---:|
| Age 80+ | 525 | 28.8 (1.85) |
| Non-Hispanic Black | 995 | 23.1 (2.35) |
| Mexican American | 545 | 23.5 (3.46) |
| Non-Hispanic White | 4,555 | 15.1 (0.78) |
| Less than high school | 1,039 | 22.6 (1.99) |
| College or more | 2,625 | 14.3 (1.31) |
| Male | 3,488 | 17.8 (1.32) |
| Female | 4,321 | 17.9 (0.91) |

There is no sex gradient. The capped PIR mean ranges 2.89–3.13 (3.06 in 2021–23), so the drift is largely invisible in the headline mean; PIR = 5 (the topcode) ranges 22.0–28.6% of non-missing adults (27.4% in 2021–23). Interview denominator 17.87% vs MEC-examined denominator 13.78% missing in 2021–23 — most SES-health papers are MEC-based. 2021–23 also carries a design/mode break (post-pandemic, telephone income, no race oversample).

Decomposition (exact in pre-2017–Mar2020 public files): the 2007 step coincided with screener-only "≥$20k" answers after the income-category expansion (timing association only; all-Hispanic oversample redesign same cycle; no causal claim; screener-only is partial information, not pure loss); the 2013→2017 rise coincided with the income variable itself being missing (1.29% → 4.88%). In public-use P_DEMO (2017–Mar 2020) and DEMO_L (2021–23), INDFMIN2/INDHHIN2 are no longer released (collection documented in RDC DEMO_K_R), so annual decomposition into refused/don't-know/screener-only/section-missing is impossible from public data. Monthly income (INDFMMPC) valid brackets cover only 19.0% of annual-PIR-missing adults in 2021–23.

Bias checks: complete-case fair/poor health is understated by
0.25 pp in 2021–23 under an inverse-probability-weighted (IPW)
correction; the share below the poverty line (PIR < 1) is
understated by a growing margin (+0.49 pp correction in 2021–23);
the topcode share is overstated by 0.92 pp. Assumption-free
(Manski) bounds for PIR < 1 widened from [10.5, 14.4]% in 2005–06
to [10.9, 28.7]% in 2021–23. Gradient bounds widened from 15.1 pp
to 41.1 pp ([−2.4, 38.7] pp in 2021–23). Bounds are a worst case
under missing-not-at-random (MNAR) — they measure
assumption-dependence, not plausible bias. Sources:
[`results/ipw_bounds.json`](results/ipw_bounds.json),
[`results/bounds_composition.json`](results/bounds_composition.json).

## Supporting checks

- **Selection, not just volume:** 2021–23 missingness varies by age,
  race/ethnicity, and education (table above), with no sex
  gradient — a useful negative check against a uniform
  nonresponse story.
- **Mean masking:** capped PIR mean range 2.89–3.13 and topcode range 22.0–28.6%, so mean-based monitoring would miss the drift.
- **Decomposition before opacity:** pre-2017–Mar2020 public files identify the
  2007 screener mechanism and the 2013→2017 income-variable
  mechanism; P_DEMO/DEMO_L public-use files remove the variables needed.
- **Rescue check:** monthly income recovers only 19.0% of
  annual-PIR-missing adults in 2021–23.
- Independent fresh-download rerun 2026-12-30 matched all headlines (and corrected the 2003–04 row); claims audit and attacker review same day, fixes applied. Preliminary pending consolidated reproduction, PSU bootstrap, and external review.

## Methods

Public CDC NHANES files (DEMO, plus HUQ/DIQ/BMX/INQ where used),
1999–2023, downloaded at reproduction time. Adults aged 20+.
Interview weights; Taylor-linearised SEs over the survey design
(domain-subset approximation — see Limitations). IPW response model
on observables; IPW SEs treat the response model as fixed.
Aggregates only in [`results/`](results/README.md); code in
[`code/`](code/README.md). No raw participant data are
redistributed in this package.

The overlapping 2017–March 2020 prepandemic file is reported
separately and must never be pooled naively with 2017–18 or
2021–23.

## Limitations

- Missing-at-random (MAR) is untestable; IPW corrections assume it.
  Bounds show what is identified without it.
- SEs use a domain-subset approximation; full domain estimation /
  PSU bootstrap is owed before any Settled promotion.
- Point-estimate bias is modest ("wounded survivor"): do not quote
  this as a large-bias result. The claim is identification loss +
  decomposition + loss of public decomposition.
- PIR = 5 is censored (topcoded), not an exact value.
- Independent rerun + claims audit owed before Settled.

Guidance: report missing-PIR % by cycle and denominator (interview vs MEC); use IPW / multiple-imputation sensitivity analyses; never use a missing-indicator category as the fix; use screener/monthly brackets as auxiliaries where available; do not pool complete-case PIR gradients across 2005 vs 2021 without missingness sensitivity.

## Prior work

PIR derivation/screener/topcode/no-imputation are documented in CDC codebooks ([DEMO_I](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/DEMO_I.htm), [P_DEMO](http://wwwn.cdc.gov/NCHS/Data/Nhanes/Public/2017/DataFiles/P_DEMO.htm)); 2017–18 categories were present in DEMO_J. Missing-indicator warnings and MAR→MI/weighting, MNAR→sensitivity guidance: [PMC2289974](https://pmc.ncbi.nlm.nih.gov/articles/PMC2289974/). NHANES III had income multiple imputation including PIR, dropped in continuous NHANES ([CDC](https://stacks.cdc.gov/view/cdc/106707/cdc_106707_DS1.pdf)) — so no claim of no NHANES precedent. Monthly screener: [INQ_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/INQ_L.htm). No NCHS note or paper was found, in searches on 2026-12-30, tabulating trend + decomposition + public-release opacity + complete-case/IPW/bounds together (search-bounded, not a priority claim). Analyst-facing identification record, not a discovery claim.

## Reproduction

```bash
bash reproduce.sh
```

This regenerates Figure 1 from the committed aggregates, asserts
the headline values (2021–23 missing 17.87%, trough 3.93%), prints
`MATCH`, and ends with `REPRODUCE_STATUS=AGGREGATES_ONLY`.

Honest limit: a one-command full rerun from fresh CDC downloads is
**not yet consolidated** — `code/analyze.py`, `code/analyze2.py`,
and `code/analyze3.py` still write/read scratch (`data/all.pkl`)
inside the package tree and must be consolidated to out-of-package
scratch with a headline assert before this can claim
`REPRODUCE_STATUS=FULL`. Do not quote FULL until that rerun is
recorded in [`CHANGELOG.md`](CHANGELOG.md).

## Glossary

- **PIR:** poverty income ratio — family income divided by the
  poverty threshold; PIR < 1 is below the poverty line.
- **Complete-case:** analysing only people with non-missing PIR.
- **pp:** percentage points, the difference between two percentages.
- **SE:** standard error, the sampling uncertainty of an estimate.
- **Topcode:** a cap (here PIR = 5) above which exact values are
  not released.
- **IPW:** inverse probability weighting — up-weighting observed
  people who resemble missing people on observed variables.
- **MAR / MNAR:** missing at random / missing not at random —
  whether missingness is explained by observed variables.
- **Manski bounds:** the range compatible with the data under no
  missingness assumption (worst case).
- **Taylor-linearised SE:** design-based standard error accounting
  for NHANES strata and primary sampling units (PSUs).
- **Preliminary:** not peer-reviewed, quote only with qualifiers; not peer-reviewed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, prior-art search, analysis
code, figure, and drafting were AI-assisted; responsibility for
the work is Tanmay Patil's. Independent rerun, claims audit, and attacker review were recorded 2026-12-30 and fixes applied; Preliminary pending consolidated reproduction and external review.

## How to cite

Patil T. NHANES income-ratio (PIR) missingness: 12.4% (1999–00) → 3.9% trough (2005–06) → 17.9% (2021–23). Biology Research Records,
Preliminary record, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records — cite
the version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and
aggregate results: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public
CDC data, downloaded at reproduction time and not redistributed
here. No participant-level data in this package.
