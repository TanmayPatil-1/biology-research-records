# ADA diabetes state fact sheets: national total preserved, state indirect costs inconsistent with any allocation of it — Preliminary

**Status: Preliminary. AI-assisted, not peer reviewed, not clinical guidance.** It has not been sent to the American Diabetes Association (ADA). Inconsistency does not establish intent or fraud.

## Plain-language summary

Every year the American Diabetes Association publishes a one-page fact sheet for each state saying what diabetes costs that state. Each sheet splits the cost into two parts:

- **Direct costs** — money spent on medical care.
- **Indirect costs** — money lost because people with diabetes miss work, work less, or die early. This is also called lost-productivity cost.

We added up all 51 sheets (50 states plus Washington, DC) from the 2026 set. The state numbers add up to the national total printed on the sheets themselves — about $413 billion — so the state figures sum to the national pool within rounding. ADA's citations page lists only the national Parker et al. model for 2022 costs and discloses no state-level method; whether the state split is an allocation, a calibrated state model, or unpublished model runs is undocumented.

But the slices are cut very strangely. Nationally, about 26 cents of every diabetes dollar is an indirect cost, roughly **$3,200 per diagnosed adult**. In New York, the sheet says indirect costs are only **$163 per diagnosed adult** (1.6% of the state total). In Vermont, the sheet says **$68,750 per diagnosed adult** (86.8% of the state total) — about 422 times New York's figure. Virginia ($202), Alabama ($245), and North Carolina ($494) are also far below the national figure, while Alaska ($54,717), Idaho ($27,586), and New Mexico ($25,366) are far above it. Five jurisdictions print an indirect share under 10%; nine print over 40%.

One simple explanation fits this pattern: the indirect-cost column may have been joined to the wrong state rows when the sheets were produced — the column still adds up to the right national total, but individual states got each other's numbers. We cannot prove that is what happened, and we do not know which numbers belong to which states. Older ADA sheets look normal by comparison: Alaska's 2023 sheet put its total cost at $575 million (27% indirect), while the 2026 sheet says $3.5 billion (83% indirect), ; scaling the 2017 Alaska total by national cost growth ($327.2B→$412.9B) and diagnosed-count growth (41,901→53,000) predicts ≈$0.92B, still 3.8× below the printed $3.5B.

Sorting the printed indirect column against sorted national-rate expectations, all 51 values fall within 0.80–1.51× of the value expected for some state — the column contains approximately the right set of state values, attached to the wrong states for a subset of rows. 18 of 51 states sit outside 0.5–2× the national indirect cost per diagnosed adult. We do not claim to know the exact permutation or mechanism, and inconsistency alone does not establish intent. Direct cost per diagnosed adult is by contrast tight (44 of 51 states $8,000–$11,000; median $9,422), except New Jersey ($5,177; total $6,061 per diagnosed adult, about half the national rate), which the indirect-cost pattern alone does not explain, and Hawaii ($13,740).

**Bottom line:** the national total on these sheets is internally consistent, but the state-level indirect-cost figures — and any state total that includes them — should not be quoted state by state until the ADA explains or corrects them.

## Figure

![Horizontal bar chart, one bar per state and DC, sorted from lowest to highest indirect cost per diagnosed adult on a logarithmic dollar scale. New York is lowest at $163, followed by Virginia at $202 and Alabama at $245. Most states cluster between about $1,500 and $5,500, near the dashed red national-average line at about $3,200. Nine jurisdictions sit far to the right above $11,000, ending with Idaho at $27,586, Alaska at $54,717, and Vermont highest at $68,750. The full values are in the results table below, so the chart is not needed to read any number.](figures/fig1-indirect-per-diagnosed.png)

*Figure 1. Indirect (lost-productivity) cost per diagnosed adult as printed on each ADA 2026 state fact sheet. Log scale. Dashed line: national average implied by the sheets themselves (about $3,200). Alt text above describes the chart in full; the table below carries every value in text form.*

## Results table

All 51 jurisdictions, sorted by indirect share of the state total, lowest first. Dollar figures are as printed on the sheets (rounded there to $0.1B or $10M); per-person figures divide by the diagnosed-adult count printed on the same sheet. The same data are in `data.csv`.

| State | Diagnosed adults (000s) | Total ($B) | Direct ($B) | Indirect ($B) | Indirect share | Direct / diagnosed adult | Indirect / diagnosed adult |
|---|---:|---:|---:|---:|---:|---:|---:|
| NY | 1,906.0 | 19.6 | 19.2 | 0.31 | 1.6% | $10,073 | $163 |
| VA | 892.0 | 8.3 | 8.2 | 0.18 | 2.2% | $9,193 | $202 |
| AL | 612.0 | 5.5 | 5.4 | 0.15 | 2.7% | $8,824 | $245 |
| NC | 1,154.0 | 11.8 | 11.2 | 0.57 | 4.8% | $9,705 | $494 |
| MA | 546.0 | 7.3 | 6.6 | 0.7 | 9.6% | $12,088 | $1,282 |
| IN | 764.0 | 7.5 | 6.6 | 0.9 | 12.0% | $8,639 | $1,178 |
| DE | 112.0 | 1.3 | 1.1 | 0.18 | 13.8% | $9,821 | $1,607 |
| IA | 286.0 | 3.1 | 2.6 | 0.43 | 13.9% | $9,091 | $1,503 |
| NJ | 792.0 | 4.8 | 4.1 | 0.71 | 14.8% | $5,177 | $896 |
| WI | 563.0 | 5.9 | 5.0 | 0.88 | 14.9% | $8,881 | $1,563 |
| IL | 1,263.0 | 14.3 | 11.9 | 2.4 | 16.8% | $9,422 | $1,900 |
| AZ | 689.0 | 8.0 | 6.6 | 1.4 | 17.5% | $9,579 | $2,032 |
| MO | 549.0 | 6.7 | 5.5 | 1.2 | 17.9% | $10,018 | $2,186 |
| NE | 160.0 | 1.9 | 1.5 | 0.38 | 20.0% | $9,375 | $2,375 |
| FL | 2,246.0 | 30.5 | 24.0 | 6.5 | 21.3% | $10,686 | $2,894 |
| MN | 453.0 | 6.0 | 4.6 | 1.4 | 23.3% | $10,155 | $3,091 |
| CT | 341.0 | 4.7 | 3.5 | 1.1 | 23.4% | $10,264 | $3,226 |
| WY | 46.5 | 0.51 | 0.4 | 0.12 | 23.5% | $8,602 | $2,581 |
| RI | 104.0 | 1.5 | 1.1 | 0.36 | 24.0% | $10,577 | $3,462 |
| SD | 85.0 | 0.94 | 0.71 | 0.23 | 24.5% | $8,353 | $2,706 |
| LA | 542.0 | 6.9 | 5.2 | 1.7 | 24.6% | $9,594 | $3,137 |
| KS | 285.0 | 3.3 | 2.5 | 0.82 | 24.8% | $8,772 | $2,877 |
| OH | 1,219.0 | 15.7 | 11.8 | 3.9 | 24.8% | $9,680 | $3,199 |
| OK | 417.0 | 5.2 | 3.9 | 1.3 | 25.0% | $9,353 | $3,118 |
| PA | 1,385.0 | 16.4 | 12.3 | 4.1 | 25.0% | $8,881 | $2,960 |
| CO | 397.0 | 4.7 | 3.5 | 1.2 | 25.5% | $8,816 | $3,023 |
| MT | 80.0 | 1.1 | 0.82 | 0.28 | 25.5% | $10,250 | $3,500 |
| GA | 1,119.0 | 13.3 | 9.9 | 3.4 | 25.6% | $8,847 | $3,038 |
| MI | 1,086.0 | 13.3 | 9.9 | 3.4 | 25.6% | $9,116 | $3,131 |
| TX | 3,208.0 | 34.3 | 25.4 | 9.0 | 26.2% | $7,918 | $2,805 |
| OR | 411.0 | 5.3 | 3.9 | 1.4 | 26.4% | $9,489 | $3,406 |
| SC | 608.0 | 8.2 | 6.1 | 2.2 | 26.8% | $10,033 | $3,618 |
| WA | 621.0 | 9.2 | 6.7 | 2.5 | 27.2% | $10,789 | $4,026 |
| TN | 817.0 | 10.2 | 7.4 | 2.8 | 27.5% | $9,058 | $3,427 |
| KY | 576.0 | 6.4 | 4.6 | 1.8 | 28.1% | $7,986 | $3,125 |
| CA | 3,839.0 | 47.5 | 34.1 | 13.4 | 28.2% | $8,883 | $3,490 |
| MD | 607.0 | 8.0 | 5.6 | 2.4 | 30.0% | $9,226 | $3,954 |
| UT | 223.0 | 2.5 | 1.8 | 0.77 | 30.8% | $8,072 | $3,453 |
| HI | 131.0 | 2.6 | 1.8 | 0.83 | 31.9% | $13,740 | $6,336 |
| MS | 348.0 | 5.1 | 3.4 | 1.7 | 33.3% | $9,770 | $4,885 |
| WV | 261.0 | 3.7 | 2.4 | 1.4 | 37.8% | $9,195 | $5,364 |
| AR | 369.0 | 4.9 | 3.0 | 1.9 | 38.8% | $8,130 | $5,149 |
| DC | 47.5 | 1.1 | 0.54 | 0.57 | 51.8% | $11,368 | $12,000 |
| NH | 118.0 | 2.4 | 1.2 | 1.3 | 54.2% | $10,169 | $11,017 |
| NV | 346.0 | 7.0 | 3.0 | 4.0 | 57.1% | $8,671 | $11,561 |
| ME | 133.0 | 3.4 | 1.4 | 2.0 | 58.8% | $10,526 | $15,038 |
| ND | 64.5 | 1.5 | 0.62 | 0.9 | 60.0% | $9,612 | $13,953 |
| NM | 205.0 | 7.3 | 2.0 | 5.2 | 71.2% | $9,756 | $25,366 |
| ID | 145.0 | 5.3 | 1.3 | 4.0 | 75.5% | $8,966 | $27,586 |
| AK | 53.0 | 3.5 | 0.61 | 2.9 | 82.9% | $11,509 | $54,717 |
| VT | 48.0 | 3.8 | 0.48 | 3.3 | 86.8% | $10,000 | $68,750 |

### How the headline numbers are computed

- State sums: total $413.25B, direct $306.98B, indirect $106.47B, against the national figures printed on the sheets ($412.9B = $306.6B + $106.3B, for 2022). The small gaps (at most $0.38B, about 0.1%) are consistent with the rounding on the sheets.
- Diagnosed adults summed across sheets: 33.27 million.
- National indirect share: about 25.7–25.8%; national indirect cost per diagnosed adult: about $3,200.
- At that national per-person rate, Vermont's indirect cost would be about $0.15B, not the printed $3.3B (about 22 times higher); Alaska's would be about $0.17B, not $2.9B (about 17 times); New York's would be about $6.1B, not $0.31B (about one-twentieth). These are plausibility yardsticks only — see "What this does not prove."

## Cross-checks against other sources

- ADA's own earlier Alaska sheet (March 2023, using 2017 costs) printed total $575M = $419M direct + $156M indirect (27% indirect) for 41,901 diagnosed adults. The 2026 sheet prints $3.5B total / $2.9B indirect for about 53,000 diagnosed adults — a 6.1× total jump; scaling the 2017 Alaska total by national cost growth ($327.2B→$412.9B) and diagnosed-count growth (41,901→53,000) predicts ≈$0.92B, still 3.8× below the printed $3.5B.
- Dall et al.'s 2017 state table (the predecessor study) likewise gives Alaska indirect cost $156M, Alabama $1,715M (versus $150M on the 2026 sheet), and Vermont $158M (versus $3.3B now).
- A separate CDC state model uses a broader indirect-cost definition (human-capital mortality and household production; national indirect $305B vs Parker $106.3B) and still puts total per-person costs at $17,452–$37,090 across states, with legitimate indirect-per-person variation of about 2.5× ($7,133–$17,962 in the 2013-vintage CDC model) — nowhere near Vermont's printed $68,750 indirect per diagnosed adult or New York's $163. Dall et al. figures above are diagnosed-diabetes indirect costs only (their state totals also include undiagnosed/prediabetes/gestational columns). New York's 2017 indirect cost was $6.1B (ADA March 2023 sheet) versus $0.31B now.
- The same state values appear in the February 2025, August 2025, February 2026 and June 2026 vintages — at least three refreshes over ~16 months (searches for a correction or critique, including exact figures for Vermont/Alaska/New York/Alabama and ADA state-sheet methodology, 2026-12-30, returned only the sheets and downstream citations of them).
- Traced use: ADA's 2025-03-10 North Dakota legislative testimony on HB 1114 cites the state sheet's figures verbatim ($620M direct, $900M indirect, "$2 billion each year"); North Dakota's printed indirect cost is about 4.4× the national-rate expectation. No fiscal calculation using a state total as an arithmetic input was found; the sheets' dollar figures themselves are the claim under audit, not a receipt. This is traced advocacy carriage, not proof that any decision turned on the figures.

## Reproduce it yourself (one command)

From this folder:

```
python3 reproduce.py
```

This reads `data.csv`, prints the state sums, national share and per-person figures, the five lowest and five highest states, the counts below 10% and above 40%, and the Vermont/Alaska/New York yardstick comparisons, and checks the headline values with assertions. It uses only the Python standard library for the numbers; if `matplotlib` is installed it also regenerates the figure PNG. No internet access or participant-level data is involved — the inputs are the published aggregate figures in `data.csv`.

## What this does NOT prove

- It does **not** prove the national $412.9B estimate is wrong. The state figures sum to it within rounding; this record questions only how the total is split among states, mainly the indirect-cost column.
- It does **not** identify the correct state indirect costs. The national per-person rate is a plausibility yardstick, not a corrected allocation — real state indirect costs vary with age, wages, employment, and mortality.
- It does **not** prove the exact cause. A mis-joined or permuted indirect-cost column is consistent with the pattern, but other production or modelling errors could produce it. We do not claim to know any permutation.
- It does **not** prove intent. Traced legislative carriage is documented above (North Dakota testimony citing the sheet verbatim), but no fiscal calculation using a state total as an arithmetic input, and no decision shown to have turned on the figures, was found.
- Per-person figures inherit the rounding of the sheets' diagnosed-adult counts. That rounding is far too small to explain discrepancies of 10–400 times.
- The direct-cost column is much tighter, but not perfect (for example New Jersey at $5,177 per diagnosed adult), so a join problem, if that is the cause, may not be limited to the indirect column.

## Limits of this record

- **Extraction independently verified for the June 2026 set:** all 51 jurisdictions were re-extracted from the ADA all-states PDF and matched `data.csv` cell-for-cell, and a second coding of the extremes plus a random sample matched 64/64 fields. Earlier-vintage and comparator figures (Dall, CDC, Parker) were not all re-verified to the same standard.
- Per-person values divide 2022 costs by the sheets' diagnosed-adult counts (2024 prevalence vintage in the June 2026 sheets; counts differ by vintage, e.g. Vermont 44,600 in February 2025 vs ~48,000 here). Indirect cost per diagnosed adult is a plausibility yardstick, not an ADA-published metric. Summed state total ($413.25B) differs from summed direct+indirect ($413.45B) by rounding as printed.
- Values are rounded as printed, so sums differ from the national figures by up to $0.38B (0.1%).
- Documents, not lives: no health outcome, fiscal input, or decision consequence is shown. The New Jersey direct-cost anomaly is unexplained by the indirect-cost pattern alone.

## Sources

- ADA all-states fact sheets PDF (June 2026): https://diabetes.org/sites/default/files/2026-07/the_burden_of_diabetes_in_all_states-06-29-26.pdf
- ADA Vermont sheet (February 2026): https://diabetes.org/sites/default/files/2026-02/vermont-diabetes-02-15-26.pdf
- ADA Alabama sheet (February 2025; $150M indirect already present): https://diabetes.org/sites/default/files/2025-02/adv_2024_state_fact_sheets_2_20_25_final_al.pdf
- ADA Alaska sheet (March 2023; 2017 costs $419M + $156M = $575M): https://diabetes.org/sites/default/files/2023-09/ADV_2023_State_Fact_sheets_all_rev_Alaska.pdf
- Parker et al., "Economic Costs of Diabetes in the U.S. in 2022," *Diabetes Care* 2024 (national $412.9B = $306.6B + $106.3B): https://www.ovid.com/journals/dcar/fulltext/10.2337/dci23-0085~economic-costs-of-diabetes-in-the-us-in-2022
- Dall et al., 2017 state table: https://pmc.ncbi.nlm.nih.gov/articles/PMC6702607/
- ADA North Dakota legislative testimony on HB 1114 (2025-03-10), citing the state sheet verbatim (North Dakota legislature testimony PDF, fetched 2026-12-30)
- ADA burden-of-diabetes fact-sheet citations page (lists only Parker et al. for 2022 costs; no state method disclosed): https://diabetes.org/tools-resources/burden-diabetes-fact-sheet-citations
- CDC state toolkit paper (different model, $640B national): https://diabetesjournals.org/care/article/48/7/1164/157064/Economic-Costs-Attributed-to-Diagnosed-Diabetes-in

Aggregates only; no participant data. No outreach has been performed.

## AI disclosure and review status

This record was prepared with AI assistance (screening, extraction, analysis, figure, and drafting) under human direction, as part of an automated research-screening workflow. It is **Preliminary and not peer reviewed**. The June 2026 figures were independently re-extracted (51/51 match); ADA has not been contacted for this record, and its state-level method remains undocumented in the sources checked.
