# Severity methods and replay

## Scope

The [plan](PLAN.md) followed the earlier reanalyses at ≥20 dB. This sensitivity analysis uses the same adults aged 70+ in NHANES 2005–06, 2009–10 and 2017–18. The familywise interval check, second implementation and extension of unresolved-outcome bounds were additional diagnostics. No individual observations are distributed.

[Mo et al., Tables 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11000291/#Tab4) define the better ear as the ear with the lower four-frequency average. The paper combines moderately severe and all higher categories in Table 4. We use ≥50 dB for that merged group and combine it with 35 to <50 dB for moderate or worse. Unilateral loss (better ear <20 dB, worse ear ≥35 dB) is checked against Table 4 separately. It lies outside the ≥20 dB endpoint. No row compares proportions conditional on already having hearing loss.

The [archived article extraction](../hearing/data/paper.csv) includes one overall row and four grade rows in each of the three cycles. Requiring all seven measured thresholds on the original readings reproduces all 15 denominators and case counts. Thirteen weighted percentages agree to displayed precision. The ≥50 dB values in 2005–06 and 2009–10 are 11.10% and 9.30%, versus 11.0% and 9.2% in print. The source of these small differences is unresolved. The combined ≥35 dB estimate is calculated directly using unrounded quantities.

## Eligibility, design and uncertainty

[The shared analysis](../hearing_quality/quality.py) supplies the eligibility masks and survey design. For the reconstruction, use original thresholds including the first 1 kHz reading. For the stringent analysis, require a complete component and numeric original 1 kHz repeats less than 10 dB apart in each ear. Apply the same agreement threshold to numeric paired crossover repeats. Recorded retests take priority over original values. This is stricter than the [manual’s reliability threshold](../hearing_quality/PROTOCOLS.md). Keep both ears numeric at 0.5, 1, 2 and 4 kHz. The seven-frequency screen additionally requires numeric readings at 3, 6 and 8 kHz. In the control only, allow 666 at these extra frequencies. No decibel value is assigned to 666 or 888.

The three crude estimates at ≥35 dB under stringent checks change from 34.58% to 37.05%, 37.83% to 40.41%, and 22.91% to 32.67% in chronological order. The paper reconstruction in 2017–18 changes from 23.72% to 33.76%, a paired +10.05 points (7.18 to 12.92). The stringent fixed-age contrast is +8.62 points (5.50 to 11.74).

Each prevalence uses the two-year MEC weights. Fixed-age estimates standardize separately to 2000 U.S. population weights within ages 70–74, 75–79 and 80+. Linearize each weighted proportion within the full masked survey design. The paired difference uses its two variances minus twice their covariance. First-to-last comparisons add the paired variances across disjoint cycles. The nominal intervals use Student t with 15, 16 and 15 design degrees of freedom by cycle and 30 for the first-to-last change. Unadjusted changes are descriptive. No age standardization removes selection within age groups.

A conservative Bonferroni diagnostic spans four severity contrasts (≥35, ≥50, 20 to <35, 35 to <50), two measurement rules, two age weighting choices and four comparisons (three within-cycle plus the first-to-last difference in changes). The 64 paired differences use t quantiles at 1 − 0.05/(2 × 64). This family excludes the previously evaluated ≥20 dB outcome, the identical-membership control, single-rule levels and other project analyses. For 2017–18 the adjusted ≥35 dB interval is 2.91 to 16.62 points under stringent checks. The adjusted interval for ≥50 dB spans −0.20 to +7.69. These diagnostics cannot remove the exploratory selection of questions.

For [completed-component bounds](complete.csv), count only stringent four-frequency outcomes as known and keep every completed component in the denominator. Compute the lower estimate with all unresolved participants assigned no loss and the upper with all assigned loss. Standardize these endpoints within age groups. Subtract the early upper from the late lower for the smallest change, and the early lower from the late upper for the largest. No survey interval is attached. All bounds hold the eligibility screen and weights fixed.

## Checks

The [second calculation](check_raw.py) uses the [separate XPT reader and jackknife](../hearing_qa/README.md), checking bilateral sums against 140 and 200 dB respectively. It rebuilds both stringent thresholds in every cycle, age weighting and first-to-last comparison. The ≥35 dB paired change has a jackknife interval of 3.78 to 10.82 points, and the fixed-age version gives 3.29 to 9.61. Numerical derivatives also agree with the primary linearization. Both methods use the same underlying public data and definitions. There is no external validation here.

## Replay

Keep this folder beside hearing, hearing_quality, hearing_qa and hearing_bounds. The [source manifest](../hearing_quality/sources.csv) supplies the public URLs and hashes for the six DEMO and AUX files with suffixes D, F and J, plus std19.htm. Save these seven files together in a separate directory outside the repository and set INPUTS to that path. No other data are required.

```sh
python verify.py
python -m pip install -r ../hearing_quality/requirements.txt
python severity.py --inputs "$INPUTS" --out replay
python check_raw.py --inputs "$INPUTS" --out replay
python verify.py --folder replay
for f in grades changes paper complete jackknife_check
do
    cmp "$f.csv" "replay/$f.csv"
done
```

The first command needs only Python and the supplied aggregates. In grades.csv, value7 and value4 are weighted percentages. In changes.csv these fields are later minus earlier, in percentage points. Both tables use delta_pp for value4 minus value7. The low and high columns give paired nominal intervals, and low64 and high64 give the conservative familywise check. Components of published percentages and differences are shown with extra decimals for verification.
