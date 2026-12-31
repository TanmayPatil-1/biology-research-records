# Methods and replay

## What was known

The [initial plan](PLAN.md) followed the earlier audiometry analysis. [Additional decisions](DESIGN.md) preceded the case-rate calculations. The within-cycle table of interview responses and the exact constraints for the untested subgroup were developed after the initial sensitivity calculations. This is exploratory work. The motivating paper is [Mo et al. (2024)](https://doi.org/10.1186/s12889-024-18426-9). The original reconstruction and [related prior analyses](../hearing_quality/PROTOCOLS.md) describe the separate issue of missing frequencies.

## Population and questions

Start with all examined adults aged 70+ in NHANES 2005–06, 2009–10 and 2017–18 (RIDSTATR = 2). Use WTMEC2YR within each cycle. Join DEMO to household interview AUQ and examination AUX by SEQN. All 2,846 people have an eligible interview response.

* [2005–06](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AUQ_D.htm#AUQ131) and [2009–10](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/AUQ_F.htm#AUQ131) ask AUQ131 about hearing “without a hearing aid.”
* [2017–18](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUQ_J.htm#AUQ054) asks AUQ054 about hearing “without a hearing aid, personal sound amplifier, or other listening devices.”
* Codes 1–2 indicate excellent or good hearing. Codes 3–6 cover a little, moderate or a lot of trouble, or deafness. The later questionnaire codes refused and unknown as 77 and 99 instead of 7 and 9. Interview wording allows proxy answers. These ratings and the four-frequency outcome measure different aspects of hearing. No rates are imported from another cycle.

The [classification protocol](../hearing_bounds/METHODS.md) uses the better ear's average at 0.5, 1, 2 and 4 kHz, with loss defined as ≥20 dB. Require numeric thresholds and repeat checks in both ears. Original 1 kHz readings must agree within less than 10 dB. Apply the same rule to paired numeric crossover repeats. Recorded retests supersede originals. Codes 666 and 888 never enter the average. This stringent analysis uses a tighter repeat threshold than the manual's rejection rule of >10 dB. Any classifiable partial exam contributes an outcome. “Unresolved” includes unmeasured thresholds and failures of the chosen rule. “Untested” denotes an audiometry component recorded as not done (AUAEXSTS = 3). It does not specify why.

## Sampling uncertainty for interview contrasts

This additional check followed the descriptive interview comparison. Each difference compares weighted interview response rates for unresolved versus classifiable outcomes. Separate ratios account for each group's estimated denominator. The groups have disjoint members but share survey clusters. We retain the covariance. If R is a group's weighted interview-positive rate, W its weight, and X a person's binary interview response, the linearized term is 100 × w × (X − R) / W for group members, zero otherwise. Terms are in percentage points.

Subtract the classifiable group's term from the unresolved group's term. Sum by masked primary sampling unit (PSU) within stratum, with every unit in the full positive-weight MEC frame retained. In a stratum of m units, multiply the sum of squared deviations of these totals from their within-stratum mean by m/(m−1). Sum over strata. The same calculation using the separate variances minus twice their covariance and a pairwise PSU difference identity gave matching results. Approximate two-sided intervals use Student t with full design degrees of freedom. No correction for simultaneous comparisons was applied.

* The first and last cycles have 15 strata and 30 PSUs (15 degrees of freedom). The middle cycle has 15 strata and 31 PSUs (16 degrees of freedom). Its three-PSU stratum retains all units.
* For the 2017–18 partial-only contrast, one PSU has neither group and seven PSUs have no unresolved members. Small domains and limited design degrees of freedom warrant caution. All intervals are exploratory.
* For a check, delete one PSU at a time and multiply weights in the other PSUs of the same stratum by m/(m−1). Recalculate both ratios. Sum each stratum's squared replicate deviations around its replicate mean times (m−1)/m. This yields a 4.94-point standard error for the 2017–18 overall gap versus 4.93 by linearization.

No change across cycles was formally tested. Survey intervals quantify uncertainty in interview differences only. The conditional analyses below use fixed observed weights and rates.

## Conditional ranges

For each cycle and stratum, let p be the fraction with hearing loss among classifiable participants. Let Y be their positive weight divided by all MEC weight in that cycle. Let M and F be the shares of the entire cycle with unresolved outcomes that are constrained and unrestricted, respectively. These quantities refer to one stratum. Sum over strata to get the cycle result. For fixed age weights, first normalize within age band then multiply by the [2000 U.S. standard](https://seer.cancer.gov/stdpopulations/stdpop.19ages.html) share for that band, conditional on age 70+.

* The lower endpoint sums Y + M × max(0, p − d).
* The upper endpoint sums Y + M × min(1, p + d) + F.
* The largest change is the late upper endpoint less the early lower. The smallest change is the late lower less the early upper. The first d at which the largest change reaches zero is the tipping threshold.

The common cap d bounds the absolute gap between a stratum's **average** unresolved and classified risks. It places no equality requirement on gaps across strata or years. A 0.10 cap means 10 percentage points. We treat rates as continuous, allowing fractional expected assignments. Attainment by discrete assignments of the actual people is not guaranteed. The threshold is a necessary allowance in this model. It differs from the [earlier minimum increase](../hearing_bounds/tipping.csv) across the entire unresolved group between years.

The primary grouping uses 70–79 and 80+, split by reported hearing. Age-only models pool both ratings before calculating p. The three-band check uses 70–74, 75–79 and 80+ with the cycle's weights, then with the fixed age distribution. Each primary age-rating cell includes at least 113 classified observations and each finer cell at least 75. No cell fails the minimum of 30. The replay stops on new or missing interview codes so they cannot silently enter a category. A future analysis must leave unsupported or missing-rating strata unrestricted. Some classified fine cells are close to 100% positive, so clipping materially affects the resulting ranges.

For the alternative analysis, assign the untested group to F. Let U be the resulting maximum change at cap d, and let a and b be the early and late untested shares. For untested group risks x and y, respectively, the largest feasible change is U − ax − b(1 − y). For a nonnegative change, x ≤ U/a and y ≥ 1 − U/b. As a exceeds b here, the smallest possible y − x is 1 − U/b whenever 0 ≤ U < b. The marginal extrema of x and y occur at different assignments. If U is negative, no assignment suffices. The [untested table](untested.csv) uses this calculation.

## Partial-exam check

Fit within-cycle fractions using only classified completed exams (AUAEXSTS = 1), with the same groups and weights. Apply them to classified partial exams (AUAEXSTS = 2). Compare the weighted prediction with the measured weighted rate in the held-out data. All holdouts have support with at least 93 classified complete exams in each age-rating training group. The final column of [holdout.csv](holdout.csv) gives the smallest d such that clipping each predicted rate to [0, 1] after adding or subtracting d covers the **pooled** observed rate. This does not estimate a maximum stratum-level error or a plausible cap for the unknown outcomes.

## Replay

Run the arithmetic checks without network access or external packages.

```sh
python verify.py
python sensitivity.py --out replay
```

For a full reconstruction, save the ten public files marked "rebuild" in [sources.csv](sources.csv) under their listed names in a separate directory, including the age reference as std19.htm. Define INPUTS as the path to that directory. Tested with Python 3.12. The three codebooks are documentation. File hashes are checked before analysis. Keep all raw survey files outside the repository.

```sh
python -m pip install -r requirements.txt
python prepare.py --inputs "$INPUTS" --out replay
python interviews.py --inputs "$INPUTS" --out replay
python sensitivity.py --input replay/aggregates.csv --out replay
python verify.py --folder replay --reference ../hearing_bounds/aggregate.csv
for f in aggregates holdout cycles change ratings primary_groups thresholds untested interview_design
do
    cmp "$f.csv" "replay/$f.csv"
done
```

The optional reference check compares all age-by-cycle counts and weighted totals against the separate audiometry extraction. The offline verifier recomputes the thresholds by linear interpolation at the clipping breakpoints, independently of the binary search. Reconstructing the holdout predictions and PSU variances requires the public inputs. Only aggregates are distributed. Weights are rounded to four decimal places. Published decimal places aid reproducibility and carry no implication of statistical precision.
