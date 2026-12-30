# Hepatitis E IgM in NHANES is not trend-comparable: the 2021-2023 figure is a reflex-assumed floor

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed, not clinical guidance.
Prepared 2026-12-30.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.


## Plain-language summary

In NHANES Aug 2021-Aug 2023, hepatitis E IgM (usually read as recent
infection) was measured only in IgG-positive participants: IgM was missing
for 6,284/6,284 IgG-negative and present for 836/836 IgG-positive
participants age 6+. The population figure **1.616% [1.107, 2.125]** is
therefore a **reflex-assumed floor** (IgG-negative untested counted
negative, age 6+), not a measured prevalence. In 2009-2018 everyone was
tested and 68.0% of IgM-positive people (251/369) were IgG-negative, so
that assumption is contradicted by the older design. Do not quote an IgM
trend across this break, including Zhao et al. 2026 (doi
10.14218/JCTH.2026.00708), whose Table 2 denominator is all participants
and who report IgM 1.6% to 1.7%, p=0.004 across the break. This is an
assay/design audit, not an estimate of true hepatitis E incidence.

## Key numbers

Design-based Taylor-linearized CIs (normal approximation; t df=15 CI for
2021-23 IgM floor is [1.062, 2.170]). Weights: WTPH2YR (CDC-recommended;
MEC weight gives 1.674%, explaining the published 1.7%).

| Cycle | IgG % | IgM population % | IgM among IgG+ % | IgM among IgG- % |
|---|---|---|---|---|
| 2009-10 | 5.964 | 0.542 measured | 1.672 | 0.470 |
| 2011-12 | 5.824 | 1.641 measured | 10.848 | 1.072 |
| 2013-14 | 4.638 | 0.654 measured | 5.827 | 0.403 |
| 2015-16 | 8.081 | 1.244 measured | 6.166 | 0.812 |
| 2017-18 | 7.061 | 1.131 measured | 5.170 | 0.825 |
| 2017-Mar 2020 (P_HEPE) | 7.960 | 2.143 measured | 9.672 | 1.497 |
| 2021-23 | 9.925 | **1.616 reflex floor** | 16.282 | not measured |

- IgM among IgG-positive: 5.1% pooled 2009-2018 (118/2,313; cycle range
  2.0-9.4% unweighted) vs 16.282% weighted 2021-2023 (128/836) — about
  1.6x the maximum prior cycle and 1.68x the overlapping P_HEPE period,
  not an unqualified tripling.
- Incidence arithmetic (assumptions inseparable: IgM window 4-6 months,
  IgG lifelong, no cohort effects): 1.616% prevalence implies
  3.23-4.85%/year newly infected, vs an IgG age-gradient force of
  infection of roughly 0.06-0.39%/year. Even a 12-month window
  (1.616%/year) overshoots. IgM persistence/cross-reactivity in this assay
  (Transfusion 2018, PMC5912996: 2.90% IgM reactivity in RNA-negative
  donors, 22% inter-assay agreement; Pisano et al. 2022) is a candidate
  explanation; most positives may not be recent infections.
- IgG itself rose to 9.925% in 2021-23 from about 6-8% earlier; that jump
  is acknowledged and unexplained here. CDC HEPE_L documentation states
  no lab-method change; the reflex rule is attributed to the exact
  missingness pattern, and lot drift cannot be excluded.

![Bar chart of weighted hepatitis E IgM percent age 6 and older by NHANES cycle: 0.542, 1.641, 0.654, 1.244, 1.131, 2.143 in the 2017 to March 2020 pre-pandemic file with universal testing, and 1.616 in 2021-2023, which is a reflex-assumed floor because IgG-negative participants were not tested for IgM.](figures/fig1_igm_by_cycle.png)

*Figure: Bar chart of weighted hepatitis E IgM percent age 6 and older by NHANES cycle: 0.542, 1.641, 0.654, 1.244, 1.131, 2.143 in the 2017 to March 2020 pre-pandemic file with universal testing, and 1.616 in 2021-2023, which is a reflex-assumed floor because IgG-negative participants were not tested for IgM.*

## Methods in brief

Fresh CDC downloads, independent rerun reproduced every headline to the
digit. Novelty is search-bounded: this audit was not found as of
2026-12-30; no first/priority claim.

## Limits

Single assay, no RNA confirmation, indeterminate codes excluded,
conditional age-band CIs in early drafts were too narrow and are dropped.
Historical IgM-among-IgG-negative rates imply a 2021-23 total of roughly
2.28-2.36% (illustrative only).

## Reproduce (one command)

`bash reproduce.sh` (pandas, numpy; downloads public NHANES XPT files to a
temp directory, aggregates only).

## AI-use disclosure

Analysis and drafting were AI-assisted (Muse agents directed by Tanmay
Patil), with independent rerun, claims/novelty audit, accessibility audit,
and adversarial check before publication. Responsibility is Tanmay Patil's.
Preliminary, not peer reviewed.

## License

Code: MIT (LICENSE-MIT). Written notes, figures, and derived aggregate
results: CC BY 4.0 (LICENSE-CC-BY-4.0). Source data are not relicensed;
see DATA_PROVENANCE.md.

## How to cite

Patil, T. (2026). This record [Preliminary, not peer-reviewed; AI-assisted].
Biology Research Records, GitHub repository
https://github.com/TanmayPatil-1/biology-research-records (cite the commit
you read).
