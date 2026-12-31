# Reproduction and interpretation

Checked 31 December 2026 UTC with Python 3.12.14. Run from this folder. The standard-library command `python verify.py` checks the existing aggregate tables offline, including all cross-cycle contrasts and all 12 exported age covariance matrices.

For a full replay, install the [recorded versions](requirements.txt) and run the following.

```bash
python -m pip install -r requirements.txt
python quality.py --refresh --out replay
python crosscheck.py --refresh
```

Use `--inputs DIRECTORY` instead of `--refresh` to point to an existing folder of the exact filenames in [sources.csv](sources.csv) labeled replay. The main replay reads only the 12 public XPT files and the SEER age reference, checks raw digests and writes seven aggregate CSVs. The cross-check separately calculates the stringent comparison using labeled ear columns and a direct PSU sum, checking against [rules.csv](results/rules.csv). It shares the download reader. No participant, PSU or stratum records are stored in the package. The two computations are AI-assisted and do not provide independent human review.

## Data fields and rules

In [rules](results/rules.csv), n7 and n4 give sample sizes. The case definition always compares the sum of 0.5, 1, 2 and 4 kHz thresholds with 80 dB in each ear, equivalent to a better-ear average of at least 20 dB. The seven-frequency rule also requires 3, 6 and 8 kHz in both ears. Numeric readings run from −10 to 120 dB, consistent with the earlier releases. This range covers the later release's published numeric readings. Counts are unweighted. Adjusted and unadjusted rows reuse the same people.

| Rule | Selection or threshold change |
|---|---|
| reconstruct | First AUXU readings. All seven versus four numeric bilateral frequencies. |
| exam_complete | Also require AUAEXSTS=1. |
| protocol10 | Complete exam and original 1 kHz readings ≤10 dB apart bilaterally. |
| strict_repeat | Complete exam with original 1 kHz readings <10 dB apart. |
| strict_1k_mean | As strict_repeat, using the average of original 1 kHz readings. |
| prefer_numeric_retest | As protocol10, substituting numeric AUXR where present. |
| strict | As strict_repeat, also check any paired numeric 1 kHz AUXR readings differ by <10 dB. Use a reported AUXR instead of AUXU, including its 666 or 888 code. Keep AUXU where AUXR is blank. |
| strict_no_contra | As strict, excluding flagged excessive or impacted cerumen or other otoscopy abnormality in either ear. |
| strict_no_collapse | As strict, excluding flagged canal collapse in either ear. |
| strict_normal_ears | As strict with explicitly normal otoscopy bilaterally. |
| strict_normal_confirmed | Also exclude reconstructed crossover triggers without a numeric poorer-ear retest at an outcome frequency. |
| strict_normal_no_trigger | As strict_normal_ears, excluding any such trigger regardless of retest. |
| outside_666_ok | As reconstruct, accepting 666 at 3, 6 and 8 kHz only. |
| strict_outside_666_ok | As strict, accepting 666 at 3, 6 and 8 kHz only. |
| reported_666_as126 | Separate imputation illustration on original readings only, recoding all 666 to 126 dB, including at outcome frequencies. |

The combined stringent restriction is an adversarial sensitivity, not an official NHANES protocol. Matching the paper’s estimates is evidence for a reconstruction, without establishing exact source code. Frequency names use AUXU500 and AUXR5C for 500 Hz. The numerator uses the first 1 kHz reading unless otherwise stated. Original and retest pairs are evaluated separately. [Quality counts](results/quality_counts.csv) describe the recorded complete subset with all four original outcome frequencies.

## Age and uncertainty

Each main cycle uses WTMEC2YR among examined adults aged ≥70. Fixed-age estimates directly standardize the three observed age-specific percentages to the [SEER 2000 U.S. Standard Population, Census P25-1130](https://seer.cancer.gov/stdpopulations/stdpop.19ages.html). Counts of 8,725,574, 7,414,559 and 9,159,407 give respective shares of 34.489%, 29.307% and 36.204%. The 80+ band accommodates different upper-age reporting limits across cycles. These are conditional 70+ shares. The same reference is applied within each sex. The sex contrast is male minus female.

For each domain, take the survey-weighted mean p and the contribution w × (event − p) / sum(w), with weights zero outside the domain. For standardized analyses combine the three sets of contributions using the fixed shares. Within each cycle subtract the seven-frequency contribution from the four-frequency contribution **before** estimating variance. Aggregate by masked primary sampling unit within stratum and sum m/(m−1) times centered squared PSU totals across strata. Retain PSUs with zero domain contributions. [Age cells](results/age_cells.csv) record rates as percentages, with joint delta covariance in proportion-squared units. They permit an offline calculation of standardized estimates and paired uncertainty.

[Contrasts](results/contrasts.csv) report later minus earlier rates. Positive delta indicates a smaller decrease under the four-frequency rule. Add variances across disjoint cycles. Intervals use a t reference with participating PSUs minus strata. If both rules select exactly the same people, zero difference and zero SE reflect sample identity. These are exploratory design-based intervals, conditional on the inclusion rules, without multiplicity adjustment. A formal external review should consider response mechanisms, clinical interpretation of measurements and residual composition effects.
