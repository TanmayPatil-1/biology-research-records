# What changes when a hearing test requires extra frequencies?

**Research review · 31 December 2026 · AI-assisted · Exploratory · Independent human review pending**

An older adult can have a measurable threshold at all four pitches used to define hearing loss and give no response at another pitch. The decision to require that extra reading changes who enters the analysis. This is the most consequential result of this review of [the original records](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559).

## Audiometry in adults aged 70 and older

[Mo et al. (2024)](https://doi.org/10.1186/s12889-024-18426-9) used the average at 0.5, 1, 2 and 4 kHz in the better ear. The published **19.1% reproduces** in a reconstruction with seven numeric frequencies in both ears. That number describes the particular mix of tested ages and years. Estimating prevalence for all adults in a common period requires other assumptions. The paper describes excluding incomplete tests. Matching the sample sizes supports a reconstruction but cannot identify the authors' code.

We held the outcome definition fixed, varied the required frequencies and applied the same stringent exam checks to both groups. In 2017–18, relaxing the 3, 6 and 8 kHz requirements recovered **134 people** with all outcome readings. Among them, 129 met the ≥20 dB criterion and 101 met the ≥35 dB criterion. Every additional person had at least one no-response code at an unused frequency.

| NHANES 2017–18, age 70+ | Seven required (523 people) | Four required (657 people) | Paired difference, percentage points (95% interval) |
|---|---:|---:|---:|
| Any loss by the paper's criterion, ≥20 dB | 63.66% | 69.57% | +5.91 (3.94 to 7.87) |
| Moderate or worse, ≥35 dB | 22.91% | 32.67% | +9.77 (6.28 to 13.25) |

The groups overlap. Percentages use survey weights. Counts are unweighted. Differences use unrounded estimates. With the same age distribution in both years, the apparent decline at ≥35 dB between 2005–06 and 2017–18 shrank by **6.45 points** (3.30 to 9.60). At this threshold unresolved outcomes could erase the decline even among exams coded complete. At ≥20 dB the completed-exam decline survives the same stress test. Across all examined older adults, either direction remains possible.

Of 961 examined adults in 2017–18, **179 still lacked a classifiable outcome**. These are a different group from the 134 above. In interviews, 71.28% of this unresolved group reported hearing difficulty versus 47.79% of the 782 classifiable adults (difference 23.49 points, 95% interval 12.98 to 33.99). This is a selection concern. Interviews cannot recover missing audiometry.

**What an analyst can do.** Report the denominator for the frequencies used in the endpoint, separate no response from a measurement that could not be obtained, and show how broader eligibility changes both prevalence and severity. No numeric value needs to be assigned to the no-response code in this comparison. Equipment, participation and the unknown original code limit interpretation. The analysis measures a choice about inclusion. It cannot establish a change in any individual's hearing.

**What was already known.** [Humes (2023)](https://doi.org/10.1177/23312165231162727) and [Wang, Mo and Wang (2026)](https://doi.org/10.3390/audiolres16040111) discuss high-frequency nonresponse. This review quantifies the effect on a particular published comparison and checks the estimates under alternate eligibility and missing-outcome assumptions. Priority has not been established.

| Trace the calculation | What to check |
|---|---|
| [Published table reconstruction](hearing/README.md) | Case counts, weighting, age coverage and the pooled regression |
| [Examination protocol](hearing_quality/README.md) | Repeated readings, crossover retests and code 666 |
| [Severity and grade composition](hearing_severity/README.md) | ≥35 dB, ≥50 dB, the intervals and multiplicity check |
| [Independent implementation](hearing_qa/README.md) | A second file reader and a delete-one-cluster jackknife on the same public data |
| [Worst-case bounds](hearing_bounds/README.md) | Which denominators admit a reversal at ≥20 dB |
| [Interview comparison](hearing_aux/README.md) | Survey intervals and explicit assumptions about unresolved outcomes |

## Other results ready for review

| For a reviewer in | Reproducible result | What remains open |
|---|---|---|
| Health economics | [Croatian medication-management model](cmm/README.md) and [XML check](cmm_qa/README.md). A reconstruction matches 162 printed cost and event entries. Using the group-specific rates and stated prices changes the sign. | The original workbook and the appropriate prices and benefits. No realized savings estimate. |
| ECG benchmarking | [Brugada-HUCA](ecg/README.md). Of 90 possible ordered validation and test fold pairs, 20 have no exact signal overlap across roles. Eight have overlapping held-out sets. | Actual performance impact, patient identity and adoption of the proposed checks. |
| Waveform software | [WFDB-Python](indexes/README.md). A public header opens, but selecting its listed name for download fails. Three regression cases pass with the proposed patch. | Full transfers and maintainer review. |
| Trial reporting | [ClinicalTrials.gov](ctgov/README.md). In 962 of 5,744 records without either structured pointer, the sharing prose contained a web or email pattern. | Whether a contact works or data are available. |
| Medication access research | [FDA and VA records](va/README.md). Of 18 new drugs with no newsletter action located, 16 had active product records. | Dispensing, individual access and the timing of internal review. |

These checks use public sources. This branch carries code, summaries, public document extracts and proposed software patches. It contains no participant files, ECG samples, individual trial records, private correspondence or credentials. The original numbered release and status labels remain unchanged on the default branch. Third-party licenses and data terms continue to apply. Offline checks verify the saved arithmetic and internal consistency. Source replays and internal reimplementations do not constitute peer review.

## Run the offline checks

In this directory with Python 3.11 or newer, run the following. Each review folder also documents its primary-source replay and limitations.

~~~sh
python -B verify_all.py
~~~

Other branches cover [PLACES statistics](https://github.com/TanmayPatil-1/biology-research-records/tree/e8ed4d25692040d9b27617d06e6ca9046abd7c6b/reviews/places), [GWAS API behavior](https://github.com/TanmayPatil-1/biology-research-records/tree/2a8ad45f69c805b88c906647193f3a95d2b56900/gwas-catalog-plural-parameter-consumer-receipt) and [entry points for the original records](https://github.com/TanmayPatil-1/biology-research-records/tree/d41f45ea949c7e7ab358edbd11b1e6ed17f7b7be).
