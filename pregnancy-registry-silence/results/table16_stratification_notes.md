# Table 16 notes — stratification bound column: rounding, exact 75.0 values, and why no code/09 is shipped

[Back to record README](../README.md) · [Back to Biology Research Records — index of all records and their status labels](../../README.md)

Companion notes for `table16_stratification.csv` (phase / start-era /
intervention-type strata; aggregate stratum counts only, no trial-level rows).

## Rounding / flooring statement for `no_adverse_lb_pct`

`no_adverse_lb_pct` is the exact stratum no-adverse-outcome-accounted
lower-bound share, `100 * (events_max_period - accounted_ub_events) /
events_max_period` (maximum-period pregnan* denominator, as defined for the
pooled bound in the README), **rounded to the nearest 0.01 percentage
point. It is not floored, truncated, or capped at any minimum.** Because
round-to-nearest can print up to 0.005 points above the exact share, do not
quote a CSV value itself with a `>=` sign; the README stratification table
floors each exact share to 1 decimal place, so every printed inequality
there is strict-true and conservative.

The two phase strata printing exactly **75.0** are **exact**, not floored
or capped: Early Phase 1 / Phase 1 is 27/36 maximum-period events and
Phase 2/3 is 66/88, both exactly 75%. The claim "lower bound >=75% in
every phase stratum" therefore rests on exact fractions, not on a
rounding floor. (For the other dimensions the conservative floored minima
are >=78.9% for intervention type and >=83.6% for start era.)

Per-stratum bound counts (each dimension sums to the pooled visibility
base: 4,731 maximum-period events, accounted upper bound 726,
no-adverse lower bound 4,005; pooled >=4,005/4,731 = >=84.65%):

Each stratum below lists the same fields, in the same order.
Field names, in order:

- Dimension
- Stratum
- Maximum-period events
- Accounted upper bound
- No-adverse lower bound
- Exact share
- CSV `no_adverse_lb_pct` (round-nearest 2 dp)
- README display (floored 1 dp)

### Dimension: phase

- Dimension: phase
  - Stratum: Early Phase 1 / Phase 1
  - Maximum-period events: 36
  - Accounted upper bound: 9
  - No-adverse lower bound: 27
  - Exact share: 75.0000%
  - CSV `no_adverse_lb_pct`: 75.00
  - README display: >=75.0%
- Dimension: phase
  - Stratum: Phase 1/2
  - Maximum-period events: 47
  - Accounted upper bound: 8
  - No-adverse lower bound: 39
  - Exact share: 82.9787%
  - CSV `no_adverse_lb_pct`: 82.98
  - README display: >=82.9%
- Dimension: phase
  - Stratum: Phase 2
  - Maximum-period events: 576
  - Accounted upper bound: 98
  - No-adverse lower bound: 478
  - Exact share: 82.9861%
  - CSV `no_adverse_lb_pct`: 82.99
  - README display: >=82.9%
- Dimension: phase
  - Stratum: Phase 2/3
  - Maximum-period events: 88
  - Accounted upper bound: 22
  - No-adverse lower bound: 66
  - Exact share: 75.0000%
  - CSV `no_adverse_lb_pct`: 75.00
  - README display: >=75.0%
- Dimension: phase
  - Stratum: Phase 3
  - Maximum-period events: 2,993
  - Accounted upper bound: 539
  - No-adverse lower bound: 2,454
  - Exact share: 81.9913%
  - CSV `no_adverse_lb_pct`: 81.99
  - README display: >=81.9%
- Dimension: phase
  - Stratum: Phase 4
  - Maximum-period events: 299
  - Accounted upper bound: 37
  - No-adverse lower bound: 262
  - Exact share: 87.6254%
  - CSV `no_adverse_lb_pct`: 87.63
  - README display: >=87.6%
- Dimension: phase
  - Stratum: Not applicable (NA)
  - Maximum-period events: 420
  - Accounted upper bound: 7
  - No-adverse lower bound: 413
  - Exact share: 98.3333%
  - CSV `no_adverse_lb_pct`: 98.33
  - README display: >=98.3%
- Dimension: phase
  - Stratum: Missing/no phase listed
  - Maximum-period events: 272
  - Accounted upper bound: 6
  - No-adverse lower bound: 266
  - Exact share: 97.7941%
  - CSV `no_adverse_lb_pct`: 97.79
  - README display: >=97.7%

### Dimension: era

- Dimension: era
  - Stratum: Start <=2009
  - Maximum-period events: 1,377
  - Accounted upper bound: 184
  - No-adverse lower bound: 1,193
  - Exact share: 86.6376%
  - CSV `no_adverse_lb_pct`: 86.64
  - README display: >=86.6%
- Dimension: era
  - Stratum: Start 2010-2014
  - Maximum-period events: 1,233
  - Accounted upper bound: 198
  - No-adverse lower bound: 1,035
  - Exact share: 83.9416%
  - CSV `no_adverse_lb_pct`: 83.94
  - README display: >=83.9%
- Dimension: era
  - Stratum: Start 2015-2019
  - Maximum-period events: 1,752
  - Accounted upper bound: 286
  - No-adverse lower bound: 1,466
  - Exact share: 83.6758%
  - CSV `no_adverse_lb_pct`: 83.68
  - README display: >=83.6%
- Dimension: era
  - Stratum: Start >=2020
  - Maximum-period events: 369
  - Accounted upper bound: 58
  - No-adverse lower bound: 311
  - Exact share: 84.2818%
  - CSV `no_adverse_lb_pct`: 84.28
  - README display: >=84.2%

### Dimension: itype

- Dimension: itype
  - Stratum: Drug-containing (any DRUG)
  - Maximum-period events: 3,499
  - Accounted upper bound: 591
  - No-adverse lower bound: 2,908
  - Exact share: 83.1095%
  - CSV `no_adverse_lb_pct`: 83.11
  - README display: >=83.1%
- Dimension: itype
  - Stratum: Biological, no drug
  - Maximum-period events: 590
  - Accounted upper bound: 124
  - No-adverse lower bound: 466
  - Exact share: 78.9831%
  - CSV `no_adverse_lb_pct`: 78.98
  - README display: >=78.9%
- Dimension: itype
  - Stratum: Device, no drug/biological
  - Maximum-period events: 192
  - Accounted upper bound: 5
  - No-adverse lower bound: 187
  - Exact share: 97.3958%
  - CSV `no_adverse_lb_pct`: 97.40
  - README display: >=97.3%
- Dimension: itype
  - Stratum: Other types only (procedure/behavioural/dietary/other/etc.)
  - Maximum-period events: 352
  - Accounted upper bound: 4
  - No-adverse lower bound: 348
  - Exact share: 98.8636%
  - CSV `no_adverse_lb_pct`: 98.86
  - README display: >=98.8%
- Dimension: itype
  - Stratum: No intervention type listed
  - Maximum-period events: 98
  - Accounted upper bound: 2
  - No-adverse lower bound: 96
  - Exact share: 97.9592%
  - CSV `no_adverse_lb_pct`: 97.96
  - README display: >=97.9%

## Why no `code/09_stratification.py` is shipped, and what table16 is

No `code/09_stratification.py` is shipped in this freeze, and drug-class
(ATC) stratification remains an open gate. Open-source ATC mapping
(ChEMBL + RxNorm/RxClass) reaches only 65.1% of active
drug/biological/combination intervention instances (1,699/2,611), and
fully-mapped trials hold only 41.4% of denominator women
(270,148/652,907). The missingness is structural and patterned —
pre-approval investigational agents largely have no ATC assignment yet
and vaccine products are absent as product names from the open sources —
so drug-class rates computed on the mapped subset would be
selection-biased and not comparable across classes. Shipping a
stratification script as if drug-class stratification were done would
overstate the gate status. The intervention-type rows in table16 are a
whole-cohort proxy that partitions every trial; they are **not** drug
class and must not be relabelled as such. Phase and era rows likewise
partition the whole cohort. Headline numbers are unchanged by this table.
