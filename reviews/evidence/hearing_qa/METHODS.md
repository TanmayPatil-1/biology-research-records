# Reproduction and method

Run from this folder using Python 3.12. The first two commands work offline with the standard library. The second reads only aggregate results from the sibling directory.

~~~sh
python -B verify.py
python -B verify.py --compare ../hearing_quality/results
~~~

## Full replay from NHANES

Download the six public files in [sources.csv](sources.csv) to a separate scratch folder, preserving the filenames. No individual records ship with this review. The following example writes only to temporary storage. It checks each source digest before analysis.

~~~sh
S=$(mktemp -d)
python - "$S" <<'PY'
import csv, hashlib, pathlib, sys, urllib.request
for r in csv.DictReader(open("sources.csv")):
    with urllib.request.urlopen(r["url"], timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != r["sha256"]:
        raise ValueError(r["file"])
    (pathlib.Path(sys.argv[1]) / r["file"]).write_bytes(data)
PY
python -B jackknife.py --inputs "$S" --out "$S/replay"
cmp sample.csv "$S/replay/sample.csv"
cmp estimates.csv "$S/replay/estimates.csv"
python -B verify.py --folder "$S/replay" --compare ../hearing_quality/results
~~~

An optional check uses pandas 2.2.3 and SciPy 1.17.0.

~~~sh
python -B check_reader.py --inputs "$S"
~~~

[extract.py](extract.py) handles only the fields and XPORT format of these six pinned inputs. It decodes eight-byte IBM hexadecimal numbers and distinguishes zero from SAS missing. A comparison with pandas found 21,642 values among 432,284 selected non-key fields where zero bytes decoded to zero here and 2⁻²⁶⁰ in pandas. All other values and keys agreed exactly. This discrepancy changed no classification across 8,533 audiometry records. In the demographics inputs it concerned zero ages or weights among participants outside the selected domain. The comparison also checks the four Student t constants against SciPy.

## Estimand and variance

Start from examined mobile center participants aged 70+ in the three NHANES cycles. Link audiometry within cycle using SEQN. Apply the same [stringent criteria](../hearing_quality/REPRODUCE.md) with a separate row-by-row implementation. Both original 1 kHz thresholds in each ear must be numeric and less than 10 dB apart. Apply the same tolerance when both crossover readings are numeric. Prefer a recorded crossover retest over the original, including codes 666 and 888. Use the first 1 kHz reading for the outcome. Both four-frequency ear sums must reach 80 dB for a case. With the additional three-frequency restriction, all 14 thresholds must be numeric. Numeric values here range from −10 to 120 dB.

Recompute the WTMEC2YR-weighted fractions within each domain, then standardize to ages 70–74, 75–79 and 80+ using [U.S. 2000 standard counts](https://seer.cancer.gov/stdpopulations/stdpop.19ages.html) of 8,725,574, 7,414,559 and 4,900,234 + 4,259,173. Both the cycle and rule must share that age distribution for the common-mix argument. Counts of people in sample.csv are unweighted. Cycle rows in estimates.csv report prevalence percentages. The 2017-2005 rows are changes in percentage points.

Identify all masked primary sampling units (PSUs) within strata using the entire examined sample. One 2009–10 stratum has three PSUs. The others have two. In each replicate, delete one PSU and multiply remaining weights in its stratum by m/(m−1), where m is its PSU count. Recompute both denominators and the paired difference in that same replicate. The four-frequency and seven-frequency groups overlap. Treating their estimates as independent would discard that covariance.

For each deletion, multiply the squared deviation from the full estimate by (m−1)/m. Sum the terms across all deletions for the mean-square-error form of the stratified jackknife. For the two-cycle change, perturb a single cycle at a time, assuming independent cycles. Use a t reference with PSUs minus strata, 30 degrees of freedom for the endpoint change. The age-band family columns use a two-sided error rate of 0.05/3 per contrast. No correction was made for the broader exploratory analysis.

For a second check, vary the weight vector along each deletion direction by ±0.0001 of that perturbation. Replace the full deletion deviation with the difference in the paired estimates at those two settings divided by 0.0002. The derivative equals −m/(m−1) times the centered PSU total of the linearized outcome. Applying the same jackknife factors therefore recovers the usual Taylor variance to numerical precision. This checks the earlier algebra without importing its estimator.

These are analyst-created replicate weights, conditional on the released survey design and the screen. They do not reconstruct original weight calibration or resolve selection into the audiometry exam.
