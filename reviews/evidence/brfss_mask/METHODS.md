# Replaying historical state omissions

## Inputs and eligibility

The [plan](PLAN.md) defines five adjacent survey pairs. [CDC annual files](sources.csv) supply survey observations for 2018–23. The states and DC in both years of each pair form that pair's reference. We omit territories. All five pairs included the four focal states and at least 40 jurisdictions. Geographic composition varies across pairs. Annual samples can contain different adults. The unmasked target is the survey contrast identifiable before imposing the artificial omissions.

Use adult obesity based on self-reported height and weight, `_BMI5CAT=4` among codes 1–4, `_LLCPWT` and imputed `_AGE_G`. The [earlier BRFSS checks](../brfss/README.md) and [fixed reference methods](../brfss_fixed/METHODS.md) provide related comparisons. The latter explains derivation of [July 2024 population weights](../brfss_fixed/results/reference.csv). No 2024 or 2025 BRFSS outcomes enter. The 2024 resident counts are a fixed index and cover a different population than BRFSS.

## Aggregate calculation

Each row in [moments.csv](moments.csv) represents one pair, one wave and one group. The groups are Tennessee (`tn`), California, Mississippi and Nevada together (`three`), and all other jurisdictions reporting twice (`other`). The smallest valid state and age cell has 729 respondents. A shared year can appear in two pairs.

* For valid observations, form weighted totals P of adults with obesity and D of all adults. A pooled percentage on any subset is 100 ΣP / ΣD.
* Within each jurisdiction and age band (18–44, 45–64, 65+) let r be the corresponding P / D. Let q be the reference population there. Aggregate F = Σqr and W = Σq. The fixed percentage is 100 ΣF / ΣW over selected jurisdictions.
* Difference estimates as end minus start. For each method the reference uses all three groups twice, while the common comparison uses only `other` twice. The forward estimate omits `tn` at the start and `three` at the end. Reverse exchanges the omissions. Estimates use only included groups. Reveal omitted cells to score errors against the reference.
* In the [post hoc check](EXTENSION.md), if a group has fraction s of the total denominator and rate H in percent, with rate A among retained areas, the masked minus unmasked percentage is exactly s(A − H). Subtract the starting offset from the ending offset. The visible-only estimate substitutes the omitted group's numerator and denominator from its other year. This assumes no change in those totals and can use later data for a baseline. In the fixed index this amounts to setting the four states' contribution to change to zero. Residual equals actual error less estimated error.

## Uncertainty

Use the survey design variables `_STSTR` and `_PSU`. Invalid responses remain with zero contributions. For a valid respondent with weight w and indicator y, form Q = qw(y − r)/D within their age and state cell. Sum P, D, Q by primary sampling unit (PSU). Within a stratum with m > 1 PSUs, center each PSU total and sum the cross-products multiplied by m/(m − 1). Aggregate PP, PD, DD and QQ by group. Strata nest in states.

For included groups the gradients on P and D are 100/D and −100P/D² using the included totals. For the fixed index use 100/W on Q. Gradients are zero elsewhere. Subtract gradients within each year before applying the covariance matrix to retain shared-sample dependence. Add annual variances assuming separate surveys. The main calculation assigns zero variance to singleton strata. The `_se_extra` sensitivity adds their uncentered cross-products (`one_` columns). The largest absolute change in an error SE is below 0.000022 points. These SEs address sampling only. No inference across the five dependent pairs is attempted.

## Verification

Run from this folder with Python 3.11 or later. The included results need only the standard library. Output folders for rebuilding should be empty.

```sh
sha256sum -c SHA256SUMS
python verify.py
python mask.py --out replay
for f in results summary mechanism; do cmp "$f.csv" "replay/$f.csv"; done
```

The decimal verifier recomputes paired variances as the sum of marginal variances less twice the covariance. With sibling folders present, `python verify.py --linked` also checks five four-state index changes and two pooled comparisons with their SEs against [history](../brfss_fixed/results/history.csv) and [survey comparisons](../brfss/age_results/comparisons.csv). These are computational checks using shared survey inputs.

For a fresh rebuild, put the six ZIPs linked under `url` in [sources.csv](sources.csv) in a local scratch folder as `2018.zip` through `2023.zip`. Keep the sibling Census reference file. In an isolated environment run the commands below, replacing `inputs` with that folder's path. Tested with Python 3.12.14. Archive and reference digests are checked before analysis. The supplied XPT digests are additional provenance. No individual records are written by these scripts.

```sh
python -m pip install -r requirements.txt
python prepare.py --raw inputs --out rebuilt
python mask.py --moments rebuilt/moments.csv --out rebuilt
python verify.py --folder rebuilt --linked
```
