# Constructing a fixed state and age reference

## Data and population

The [U.S. Census Bureau vintage 2024 state file](https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/state/asrh/sc-est2024-alldata6.csv) and [layout](https://www2.census.gov/programs-surveys/popest/technical-documentation/file-layouts/2020-2024/SC-EST2024-ALLDATA6.pdf) give July resident counts. Use summary level 040, total sex and origin (0), six mutually exclusive race groups, ages 18 to the 85+ top code, the 50 states and DC, column POPESTIMATE2024. SHA-256 digests are 0e82431e3869554aff9541fcf00c22a8defc2af3c66fb0ec6bae094f23749230 and 5350da48263a2b6ed0768400f3e8949ced0d84c371d4b1806d97ebd272f7025b respectively. The census file is used solely for weights. The BRFSS telephone survey and the resident population have different coverage.

The [BRFSS archives](../brfss/sources.csv) and [earlier years](../brfss/extension_sources.csv) use self-reported height and weight. The question is a BMI of at least 30 among adults with valid categories. Use _BMI5CAT = 4 among values 1 through 4, _LLCPWT and the imputed _AGE_G. The six groups are 18–24, 25–34, 35–44, 45–54, 55–64 and 65+. The three-group setting merges the first three groups, then the next two, retaining the last. Within a state, pool respondent weights before computing a rate for a broader age group. A state-level rate uses all valid ages pooled. In the 2024 and 2025 analyses the smallest valid three-band denominator was 596, and the smallest six-band denominator was 95. The interval calculations retain nonrespondents in the design with zero contributions.

## Equation and uncertainty

For each state and age cell, multiply the survey-weighted rate in percent by the cell's fraction of the full 2024 reference. Sum over common cells and difference across years to obtain C, the contribution. Let m be the excluded four-state share. Then C/(1−m) is the common-only fixed-index contrast. If d is the mean change among the excluded cells, using the same reference weights normalized within those cells, the full contrast is C + md. The value that makes this zero is −C/m. For a bound with unrestricted missing rates, first add the observed Tennessee contribution in 2025 and subtract the three exiting states' contributions in 2024. Subtract Tennessee's share times 100 for the lower endpoint. Add the other three states' share times 100 for the upper endpoint.

The respondent linearization within a state-age cell is 100 times its reference fraction times the survey weight times the binary residual divided by the cell’s valid response weight. Collapse contributions by _STSTR and _PSU and sum the usual within-stratum variance of cluster totals multiplied by cluster count. Sum variances for separate years. Intervals use 1.96 standard errors. Single-PSU strata contribute zero in the main calculation. The separate increment in [annual.csv](results/annual.csv) adds their squared totals around zero. Weighting, the chosen frame and 2024 reference are treated as fixed. Error in survey responses, self-report, selection into the sample and noncoverage are outside the intervals. The two adjacent changes in a sequence share a year.

For 2018 through 2023 the annual entries are the averages in just the four switching states, normalized by their combined reference count. From 2024 onward they are the common-state contributions to the full index. The historical comparison therefore concerns possible scales of d. No model is fit to it.

## Replay

Run the following with Python 3.11 or newer. The offline verifier uses the standard library, the [published age data query](agency/source.csv) and the saved results. For full reproduction use the [pinned environment](../brfss/requirements.txt) and an external temporary folder.

~~~sh
python verify.py
D="$(mktemp -d)"
python fixed.py "$D/archives" "$D/new" --refresh
python agency.py --cache "$D/archives" --out "$D/ages"
diff -r results "$D/new"
diff -r agency "$D/ages"
~~~

Files are digest-locked. The eight ZIPs total about 645 MB and the Census file about 13 MB. The participant data stay in scratch storage. The agency check downloads only public state and age summaries. The date in the agency source receipt identifies the frozen data. The comparison is for Q036 and includes state and DC rows only. The two rounding rules are direct one-decimal and two-decimal followed by one-decimal, using half-up decisions. The latter was tried after seeing the discrepancies. No age cell or year is selected based on agreement.
