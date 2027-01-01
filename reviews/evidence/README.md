# Who counts in a health estimate?

**Research review · 31 December 2026 · AI-assisted · Exploratory · Independent human review pending**

[Read the three-page benchmark note](Public_health_benchmarks.pdf) · [Read the ten-page review](Research_review.pdf). The report describes the 163-record snapshot examined on 31 December. Each section links to its sources and checks.

**Start with [the national benchmark comparison](brfss_benchmarks/README.md)** or [download the interactive explorer](Research_explorer.html) and open it locally. It covers national percentages, hearing, obesity trends, tract medians and medication costs. The [build and test instructions](lab/README.md) use aggregate data. The [original research records](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559) are preserved on the default branch.

## Can a state median stand in for a national population?

In the 2023 Annual Report from America’s Health Rankings, 10.1% and nearly 29.3 million adults describe avoiding care due to cost in 2022. The median across states and DC reproduces 10.1%. The sum of survey weights for adults who reported avoiding care reproduces 29.3 million in the full reporting pool. Applying 10.1% to that same pool of valid responses gives **26.62 million**. A median describes a typical jurisdiction. Multiplying it by a national population can misstate the count.

| Test | What the data show |
|---|---|
| [Count and percentage checks](brfss_pairs/README.md) | Of six pairs, three remain incompatible with a single valid-response denominator across seven geographic choices, even allowing ±0.5 million. [One earlier example and one counterexample](brfss_denominator/README.md) illustrate the limits of the check. [Later materials](brfss_counts/README.md) yielded no comparable pair in scope. |
| [Nine measures across five editions](brfss_benchmarks/README.md) | The median matched 45/45 national headlines. Pooling survey responses matched 90/90 national subgroup points and 179/180 confidence limits. Eight hypothetical subgroup comparisons switched sides under a pooled benchmark. |
| [What could explain the match?](brfss_holdout/README.md) | The pattern survived a [separate calculation](brfss_qa/README.md) and two [earlier Annual CSVs](brfss_earlier/README.md). Three pairs in the 2021 report text behaved differently. Exact territory coverage remains uncertain. |
| [Obesity benchmark check](brfss_sex/README.md) | A choice between two published overall percentages changed 25 of 294 state/DC subgroup comparisons. An all-official comparison changed the same 25. |

The [methodology review](brfss_prior/README.md) confirms earlier documentation of state medians. The new tests ask how the choice of denominator affects specific interpretations. A count and a median can both be legitimate. We found no evidence that the publishers used our hypothetical comparisons for rankings. The [source replay](brfss_benchmarks/README.md#reproduce) checks 15 pinned inputs and 21 data and summary tables. [Replay output](brfss_benchmarks/source_check.txt)

## Audiometry in adults aged 70 and older

[Mo et al. (2024)](https://doi.org/10.1186/s12889-024-18426-9) used the average at 0.5, 1, 2 and 4 kHz in the better ear. The published **19.1% reproduces** in a reconstruction with seven numeric frequencies in both ears. That number describes the particular mix of tested ages and years. Estimating prevalence for all adults in a common period requires other assumptions. The paper describes excluding incomplete tests. Matching the sample sizes supports a reconstruction but cannot identify the authors' code.

We held the outcome definition fixed, varied the required frequencies and applied the same stringent exam checks to both groups. In 2017–18, relaxing the 3, 6 and 8 kHz requirements recovered **134 people** with all outcome readings. Among them, 129 met the ≥20 dB criterion and 101 met the ≥35 dB criterion. Every additional person had at least one no-response code at an unused frequency.

| NHANES 2017–18, age 70+ | Seven required (523 people) | Four required (657 people) | Paired difference, percentage points (95% interval) |
|---|---:|---:|---:|
| Any loss by the paper's criterion, ≥20 dB | 63.66% | 69.57% | +5.91 (3.94 to 7.87) |
| Moderate or worse, ≥35 dB | 22.91% | 32.67% | +9.77 (6.28 to 13.25) |

The groups overlap. Percentages use survey weights. Counts are unweighted. Differences use unrounded estimates. With the same age distribution in both years, the apparent decline at ≥35 dB between 2005–06 and 2017–18 shrank by **6.45 points** (3.30 to 9.60). At this threshold unresolved outcomes could erase the decline even among exams coded complete. At ≥20 dB the completed-exam decline survives the same stress test. Across all examined older adults, either direction remains possible.

**The historical comparison is sensitive to measurement range.** At ≥35 dB, requiring only the four relevant frequencies reduced the crude decline by 7.30 points. Earlier 8 kHz readings reach 110 dB, versus 95 dB later. A [retrospective 90 dB screen](hearing_device/README.md) reduced the difference between trends to **1.00 point** (−3.40 to +5.40). The 2017–18 eligibility difference remained 9.74 points. The screen discards valid earlier observations. It cannot reproduce a device or establish why the estimates differ.

Of 961 examined adults in 2017–18, **179 still lacked a classifiable outcome**. These are a different group from the 134 above. In interviews, 71.28% of this unresolved group reported hearing difficulty versus 47.79% of the 782 classifiable adults (difference 23.49 points, 95% interval 12.98 to 33.99). This is a selection concern. Interviews cannot recover missing audiometry.

**What an analyst can do.** Report the denominator for the frequencies used in the endpoint, separate no response from a measurement that could not be obtained, and show how broader eligibility changes both prevalence and severity. No numeric value needs to be assigned to the no-response code in this comparison. Equipment, participation and the unknown original code limit interpretation. The analysis measures a choice about inclusion. It cannot establish a change in any individual's hearing.

**What was already known.** [Humes (2023)](https://doi.org/10.1177/23312165231162727) and [Wang, Mo and Wang (2026)](https://doi.org/10.3390/audiolres16040111) discuss high-frequency nonresponse. This review quantifies the effect on a particular published comparison and checks the estimates under alternate eligibility and missing-outcome assumptions. A [prior-work check](hearing_context/README.md) recovers a similar effect above 25 dB from published counts. The narrower question here is how the ≥35 dB comparison changes with eligibility and measurement range. Priority has not been established.

| Trace the calculation | What to check |
|---|---|
| [Why an overlapping sample was excluded](hearing_extension/README.md) | CDC guidance rules out separating the later combined release |
| [Published table reconstruction](hearing/README.md) | Case counts, weighting, age coverage and the pooled regression |
| [Examination protocol](hearing_quality/README.md) | Repeated readings, crossover retests and code 666 |
| [Severity and grade composition](hearing_severity/README.md) | ≥35 dB, ≥50 dB, the intervals and multiplicity check |
| [Independent implementation](hearing_qa/README.md) | A second file reader and a delete-one-cluster jackknife on the same public data |
| [Worst-case bounds](hearing_bounds/README.md) | Which denominators admit a reversal at ≥20 dB |
| [Interview comparison](hearing_aux/README.md) | Survey intervals and explicit assumptions about unresolved outcomes |

## Which states count in a national obesity trend?

In the 2024–25 Behavioral Risk Factor Surveillance System, California, Mississippi and Nevada are present only in 2024. Tennessee is present only in 2025. The common panel includes 46 states and Washington, DC. We reran the 25-indicator [original analysis](../../brfss-missing-state-pooled-trend-artifact/README.md) and investigated what the changing coverage means for obesity, defined by BMI ≥30 using self-reported height and weight.

| Survey-weighted change in percentage points | Reporting states and DC each year | Same jurisdictions twice | Difference, paired 95% interval |
|---|---:|---:|---:|
| Crude | +0.378 | −0.181 | +0.558 (+0.375 to +0.742) |
| Fixed age mix, six bands | +0.422 | −0.163 | +0.585 (+0.402 to +0.768) |

**The choice of states changes the estimated trend. Neither individual trend rules out zero.** The two estimates use many of the same responses. Accounting for that overlap makes the contrast more precise. Even with the same jurisdictions or the same age mix, we cannot observe the missing state-years.

* **Check the product.** The [primary CDC tables](brfss_cdc/README.md) give 33.1% to 33.5% in one national series and 34.2% to 33.6% for the median of states and DC in another. The code US in the second product includes territories in a median. The [America’s Health Rankings](brfss_ahr/README.md) obesity decline survives restricting the median to common jurisdictions. The published formulas are only partly documented.
* **Quantify what is missing.** The four states account for 15.55% of a [fixed 2024 Census reference](brfss_fixed/README.md). With three age bands per state, an average +0.752-point change in those states would offset the observed contribution. The interval from sampling uncertainty in the common states alone spans −1.80 to +3.30. The threshold does not estimate changes in those four states.
* **Test the pattern where answers are known.** In a [historical exercise](brfss_mask/README.md), imposing the same pattern of missing states raised the pooled change in all five earlier year pairs. In 2022–23 a decline of 0.486 points became an increase of 0.296. Reversing which states went missing first lowered each change. Using common jurisdictions reduced the median absolute error, although it performed worse in 2019–20. The pairs share years and cannot identify the 2025 result.
* **Reproduce the result.** The [analysis and code review](brfss/README.md) cover age adjustment, a New Jersey comparison, a source-file naming problem and four undefined sign flags in earlier years. [Prior work](brfss_context/README.md) already discusses pooling issues. The useful addition is a measured difference between two specific estimates and a way to report how much missing jurisdictions matter.

## Other results ready for review

| For a reviewer in | Reproducible result | What remains open |
|---|---|---|
| Health economics | [Croatian medication-management model](cmm/README.md) and [XML check](cmm_qa/README.md). A reconstruction matches 162 printed cost and event entries. Using the group-specific rates and stated prices changes the sign. | The original workbook and the appropriate prices and benefits. No realized savings estimate. |
| ECG benchmarking | [Brugada-HUCA](ecg/README.md). Of 90 possible ordered validation and test fold pairs, 20 have no exact signal overlap across roles. Eight have overlapping held-out sets. | Actual performance impact, patient identity and adoption of the proposed checks. |
| Waveform software | [WFDB-Python](indexes/README.md). A public header opens, but selecting its listed name for download fails. Three regression cases pass with the proposed patch. | Full transfers and maintainer review. |
| Trial reporting | [ClinicalTrials.gov](ctgov/README.md). In 962 of 5,744 records without either structured pointer, the sharing prose contained a web or email pattern. | Whether a contact works or data are available. |
| Medication access research | [FDA and VA records](va/README.md). Of 18 new drugs with no newsletter action located, 16 had active product records. | Dispensing, individual access and the timing of internal review. |

A [separate launcher audit](shell_review/README.md) distinguishes source retrieval, saved calculations, consistency checks and setup. It inspects all 149 shell paths. It does not claim every analysis ran.

These checks use public sources. This branch carries code, summaries, public document extracts and proposed software patches. It contains no participant files, ECG samples, individual trial records, private correspondence or credentials. The original numbered release and status labels remain unchanged on the default branch. Third-party licenses and data terms continue to apply. Offline checks verify the saved arithmetic and internal consistency. Source replays and internal reimplementations do not constitute peer review.

## Run the offline checks

In this directory with Python 3.11 or newer, run the following. Each review folder also documents its primary-source replay and limitations.

~~~sh
python -B verify_all.py
~~~

From a full checkout, also run the two commands below to check the original input hashes and launcher references. Full survey downloads and browser tests are optional, separate steps.

~~~sh
python -B brfss/verify.py --repo ../..
python -B shell_review/verify.py --repo ../..
~~~

Other branches cover [PLACES statistics](https://github.com/TanmayPatil-1/biology-research-records/tree/e8ed4d25692040d9b27617d06e6ca9046abd7c6b/reviews/places), [GWAS API behavior](https://github.com/TanmayPatil-1/biology-research-records/tree/2a8ad45f69c805b88c906647193f3a95d2b56900/gwas-catalog-plural-parameter-consumer-receipt) and [entry points for the original records](https://github.com/TanmayPatil-1/biology-research-records/tree/d41f45ea949c7e7ab358edbd11b1e6ed17f7b7be).
