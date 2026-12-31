# When a large state is missing, pooled BRFSS "national" trends shift

> **Status: Preliminary.** Not peer-reviewed, not clinical guidance.
> Numbers may change as checking continues. This record was made with
> substantial AI assistance directed by Tanmay Patil (see
> [AI-use disclosure](#ai-use-disclosure)). No claim of being first, a
> discovery, or priority is made. "Settled" in this repository is an
> internal checking label; Settled is not peer review, and this record
> is not Settled.

**31 December 2026 review.** The [replay](../reviews/evidence/brfss/README.md) confirms the 2024–25 headline calculations. The [primary CDC rows](../reviews/evidence/brfss_cdc/README.md) and [fixed reference](../reviews/evidence/brfss_fixed/README.md) clarify what can be concluded. This branch keeps the original code and aggregate results intact and supplies separate patches for a file precheck and four older missing-value flags.

## Plain-language summary

The Behavioral Risk Factor Surveillance System (BRFSS) is a large U.S.
health survey run state by state. In 2025, California did not collect
data, Mississippi and Nevada had insufficient data and Tennessee
returned after an absence in 2024. Pooling whichever states reported
in a given year can change a trend even if no state's health changes.
Across 25 indicators the median absolute difference from keeping the
same states was 0.21 percentage point and the maximum was 2.89.
Four estimates changed sign with both changes larger than 0.05 point
in magnitude. Eight changed sign without that threshold.

The pooled obesity estimates moved in opposite directions depending
on the states included. Each trend's interval includes zero. Comparing
the two estimates directly gives a difference of 0.56 point (95%
interval 0.37 to 0.74). A median of state estimates is a separate
statistic. The CDC publishes both national series and state medians.

## Key numbers

| Measure | Value |
|---|---|
| Indicators checked, 2024→2025 | 25 |
| Typical (median) artifact | 0.21 pp |
| Largest artifact | 2.89 pp |
| Trends whose sign flipped (>0.05 pp both) | 4 of 25 (8 on sign alone) |
| Missing states, 2025 | CA, MS, NV |
| Their share of 2024 adults | 13.62% |
| CDC state-median artifact | 0.06 pp median |

"pp" means percentage points (the arithmetic difference of two
percentages). Full values are in `results/`.

## Exact claim

Pooling the states present in each year (50 states + District of Columbia
frame; survey-weighted with `_LLCPWT`) versus a balanced panel (only the
46 states + DC present in both years), the 2024→2025 trend difference —
the artifact — across 25 core indicators had median absolute size
0.209 pp, maximum 2.890 pp (Hispanic share of adults: naive trend
−2.74 pp vs balanced +0.15 pp), with 8 of 25 artifacts ≥0.3 pp, 4 of 25
≥0.5 pp, and 4 sign flips (Hispanic share, obesity +0.38 vs −0.18 pp,
chronic obstructive pulmonary disease (COPD) +0.06 vs −0.31 pp, and
fair/poor health −0.13 vs +0.12 pp; sign flips are 8/4/3/0 at >0/>0.05/>0.1/>0.2 pp thresholds, and the obesity and fair/poor flips are small trends neither of which is clearly different from zero). All prevalences are crude (not age-adjusted), with per-indicator valid-response denominators; the 25 include two demographic shares (Hispanic, age 65+). Records: 457,670 in 2024 (Tennessee
missing) and 356,158 in 2025 (California, Mississippi, Nevada missing;
Tennessee back). Design-based standard errors (SEs; Taylor linearization
using `_STSTR`/`_PSU`/`_LLCPWT`) for the artifact had median 0.068 pp;
median artifact was 2.8 times its SE and 14 of 25 artifacts were at least twice their SE (singleton strata contribute zero variance, so SEs are if anything understated; against the trend's own SE the median artifact ratio is 1.11). Excluding the two demographic shares
(Hispanic, age 65+), the median artifact was still 0.165 pp.

## What this does not claim

- The median over states and DC was less sensitive to coverage
  changes (median absolute difference 0.062 pp, max 0.244 pp).
  A CDC prevalence table labels this geography UW. Its US row
  includes reporting territories. Neither row estimates a pooled
  distribution across respondents.

- It does not claim any state's health actually changed by these amounts;
  the artifact is the difference between two ways of computing a trend.
- It does not claim CDC guidance endorses naive pooling. CDC's 2025
  comparability document warns qualitatively about comparing years; it
  prescribes no balanced-panel adjustment. Some CDC program series do
  pool microdata for national estimates (see qualifiers) — that is
  documented practice, not an endorsement claim.
- It is not an every-year effect of this size: the artifact scales with
  the missing states' population share (see Results).

## Qualifiers that must travel with any quoted number

1. **Pooled only.** Quote "pooled, population-weighted" with every number.
   The state-median US value is largely insulated (median artifact
   0.06 pp vs 0.21 pp pooled).
2. **Episodic.** 2024→2025 is the largest recent episode because
   California (11.76% of 2024 weighted adults) was missing. Smaller
   rotations gave median artifacts of 0.03–0.08 pp (max about 0.6 pp).
3. **California-driven, quantified.** Drop-California counterfactual median artifact 0.177 pp (85% of the headline median); CA/MS/NV-exit median deviation 0.156 pp vs Tennessee-return 0.031 pp. The state-median sensitivity uses states and DC. A separate comparison with CDC's primary table covers obesity only.
4. **Balanced is not truth.** The balanced trend still reflects any 2025
   collection anomalies; the estimand (quantity estimated) is the
   difference between the two trend definitions.
5. **Primary-source comparison.** The [CDC nutrition series](../reviews/evidence/brfss_cdc/README.md)
   shows 33.1% and 33.5% for obesity. Both sample sizes match the pooled
   state and DC counts. Crude pooling reproduces the display values and
   all ten national interval endpoints over five years. Other age weights
   also reproduce both 2024–25 values. The evidence favors crude pooling.
   Only the program's precise rules could confirm construction.

6. **Novelty ceiling.** That aggregating BRFSS state samples needs care
   is known (Iachan et al., BMC Medical Research Methodology 2016,
   https://pmc.ncbi.nlm.nih.gov/articles/PMC5109644/). This record adds
   only the missing-state rotation quantification, episode series,
   sign-flip census, and SE comparison, within a dated, search-bounded
   novelty check (2026-12-30). No priority claim.

## Methods in brief

Public CDC BRFSS combined landline/cellphone files (SAS transport/XPT),
2021–2025, from each year's page, e.g.
https://www.cdc.gov/brfss/annual_data/annual_2025.html (2025: 47 states +
DC + Guam + Puerto Rico, 356,158 records). The [CDC comparability report](https://www.cdc.gov/brfss/annual_data/2025/pdf/Compare_2025-508.pdf#page=2)
distinguishes no collection in California and the U.S. Virgin Islands
from insufficient data in Mississippi and Nevada. Frame: 50 states + DC
(territories excluded in the primary analysis; including them barely
changes the result, median 0.210 pp). Indicators: 25 core measures with
yes/no coding in `code/01_brfss_episodes.py`; variable names per year are
in `results/meta.json`. Weights: `_LLCPWT`. SEs: Taylor linearization
with `_STSTR` (stratum) and `_PSU` (primary sampling unit), years treated
as independent; singleton strata (109 in 2024, 93 in 2025) contribute
zero, as is standard. Pre-stated kill criteria were written before the
rerun and none triggered. Sensitivities: territories included,
state-population-share-fixed reweighting (median 0.185 pp), drop-California
counterfactual (0.177 pp — California drives the episode), and the
state-median estimand (0.062 pp), all in
`results/sensitivity_2024_2025.csv`. Among Hispanic adults specifically,
artifacts reached +2.63 pp (no health coverage), −2.02 pp (flu shot, age 65+ only — `_FLSHOT7` is valid only at 65+; the median artifact across indicators is the flu-shot row, and excluding it the median is 0.189 pp),
and +1.54 pp (cost barrier); see `results/hispanic_2024_2025.csv`.

## Results

![Bar chart of the 10 largest 2024-to-2025 trend artifacts, in percentage
points, naive pooled trend minus balanced-panel trend. Hispanic share is
by far the largest at −2.89. The next largest are arthritis +0.77,
obesity +0.56, current smoking +0.51, depression ever +0.45, checkup in
past year +0.37, COPD +0.37, current asthma +0.33, age-65 share +0.27,
and fair/poor health −0.25. Positive means pooling made the trend look
more upward than the balanced panel; negative means more
downward.](figures/trend-artifacts-2024-2025.png)

Earlier episodes (median artifact / max / sign flips):

| Episode | Missing change | Median | Max |
|---|---|---|---|
| 2021→2022 | FL returns | 0.077 pp | 0.62 pp |
| 2022→2023 | KY, PA out | 0.058 pp | 0.59 pp |
| 2023→2024 | KY, PA back; TN out | 0.030 pp | 0.36 pp |
| 2024→2025 | CA, MS, NV out; TN back | 0.209 pp | 2.89 pp |

Sign flips (>0.05 pp both trends) in those episodes: 0, 0, 1, and 4 respectively. Indicator counts differ by episode (23–25) partly because of variable-name changes across years (e.g. 2021 `HAVARTH5`/`CHCOCNCR`, 2023 `_HLTHPL1` were missed by the name list), not only absent questions; episode medians are therefore computed on slightly different indicator sets. Per-indicator values: `results/episodes_2021_2025.csv` and
`results/design_ses_2024_2025.csv`.

## Limitations

- The 25-indicator results are crude. The [extension](../reviews/evidence/brfss/README.md)
  adds three- and six-band age checks for selected outcomes.
- The [primary CDC comparison](../reviews/evidence/brfss_cdc/README.md)
  and [America’s Health Rankings review](../reviews/evidence/brfss_ahr/README.md)
  cannot establish the publishers' exact aggregation rules.

- Novelty is search-bounded (2026-12-30), not proof nobody published this.
- 2025 collection timing anomalies could affect both trend definitions;
  only their difference is estimated here.

## Reproduce

Use the [tested replay instructions](../reviews/evidence/brfss/METHODS.md#full-source-replay).
The review wrapper checks archive hashes, normalizes transport member
names and runs the original calculation on a fresh disposable copy.
The raw files are large and stay outside the repository.

The original reproduce.sh remains a partial route. It requires
pre-staged files and can miss a file with trailing whitespace. Four
undefined comparisons in earlier years can produce spurious sign flags.
The separate patches make these checks explicit. The numerical results
agree to the documented tolerance after patching. The regenerated
figure differs at pixel level.

## Files in this package

- `README.md` — this file. `CHANGELOG.md` — dated changes.
- `code/` — analysis scripts in run order, plus the figure generator.
- `results/` — aggregate tables (CSV/JSON) every number above traces to.
- `figures/` — figure with alt text above.
- `reproduce.sh`, `requirements.txt` — rebuild route.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — see Licensing.
- `ALLOWLIST.txt` — every staged file; assembled from an explicit
  allowlist. Raw XPT microdata, scratch, and logs are excluded.

## Status gates (Preliminary → Settled)

Settled requires all of: (1) independent re-run from source data,
(2) claims audit of this README against `results/`, (3) the
record-specific gates below, (4) promotion logged in `CHANGELOG.md`.
Passing (1)+(2) alone does not make this record Settled, and Settled is
not peer review.

- [x] Independent re-run from fresh CDC downloads (2026-12-30): exact match, headlines unchanged.
- [x] Claims/attacker audit (2026-12-30): fixes applied pre-publish (sign-flip threshold, flu-shot 65+ label, DNPAO demotion).
- [x] Verify the primary CDC values, counts and comparison of intervals.
- [ ] Confirm the exact CDC program construction.
- [ ] Verify America's Health Rankings 2026 US-value construction.
- [x] Run selected age-adjusted comparisons and the 2019 New Jersey extension.
- [x] Test source downloads in the separate review wrapper.
- [ ] Integrate reviewed fixes in the original launcher and resolve the figure difference.

## Glossary

- **Artifact** means the observed difference between two trend calculations. It does not separate real health changes from differences in coverage.
- **Balanced panel**: same set of states in both years being compared.
- **Naive pooled trend**: combine whichever states are present each year.
- **pp**: percentage points. **SE**: standard error (sampling uncertainty).
- **XPT**: SAS transport file format CDC publishes BRFSS microdata in.

## AI-use disclosure

This record was produced with substantial AI assistance (analysis, code,
and drafting) directed and reviewed by Tanmay Patil. Checking recorded:
an independent rerun from fresh public CDC files (exact match), pre-stated kill criteria, design-based SEs, sensitivity analyses, and a claims/attacker audit whose fixes were applied before publishing. Not yet done: the remaining Settled gates listed above. Status labels
(Preliminary/Settled) follow the repository definitions; status does not
transfer through citation or linking.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for any
specific number: Tanmay Patil, "When a large state is missing, pooled
BRFSS 'national' trends shift," Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records — cite the
version and commit you read. No DOI is assigned.

## Licensing

Code: MIT (`LICENSE-MIT`). Writing and figures: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data (CDC BRFSS public files) remain under
their original terms; no source-data rights are granted by this package,
and no respondent-level microdata are redistributed here.

## Contact

Repository issue tracker:
https://github.com/TanmayPatil-1/biology-research-records/issues
Corrections welcome; please cite the commit and the exact number or
table cell.
