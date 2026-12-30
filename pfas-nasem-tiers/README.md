# The high-PFAS tier shrank about 3.5-fold in one NHANES cycle: NASEM summed-PFAS tiers in US adults, 2017–2018 vs 2021–2023

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed.
Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.

## In plain language

PFAS ("forever chemicals") build up in blood. In 2022 the National Academies
(NASEM) set three tiers based on the summed blood level of seven PFAS:
below 2 ng/mL ("adverse effects not expected," usual care), 2 to under
20 ng/mL (potential for adverse effects, especially in sensitive groups;
reduce exposure and prioritize some screening), and 20 ng/mL or more
(increased risk; additional screening).

Using the nationally representative US survey NHANES, this record asks how
many adults sit in each tier, and how that changed between 2017–2018 and
August 2021–August 2023. The answer: the top tier collapsed and the bottom
tier grew, while the middle barely moved.

| Adults ≥20 | 2017–2018 (n=1,616) | 2021–2023 (n=2,194) |
|---|---|---|
| Median summed PFAS | 8.67 ng/mL | 5.57 ng/mL |
| ≥20 ng/mL (high tier) | 9.3% (≈21.1M adults) | 2.6% (≈6.4M adults) |
| 2–<20 ng/mL (middle tier) | 88.6% | 88.2% |
| <2 ng/mL (low tier) | 2.1% (≈4.7M adults) | 9.2% (≈22.4M adults) |

*Percentages and counts are survey-weighted (adjusted so the sample
represents the US adult population); n is the actual number of people.
Counts use each cycle's own represented population (≈226M adults in
2017–2018, ≈245M in 2021–2023), so count changes mix tier movement with
population-base change; the percentages are the cleaner comparison.*

![Two panels. Left: stacked bars of NASEM tier shares in adults for 2017–2018 and 2021–2023; the middle 2–<20 ng/mL tier is 88.6% then 88.2%, the ≥20 tier falls from 9.3% to 2.6%, and the <2 tier rises from 2.1% to 9.2%. Right: median summed PFAS falls from 8.67 to 5.57 ng/mL and the 90th percentile from 19.47 to 13.14 ng/mL, against dashed lines at 2 and 20 ng/mL.](figures/fig1_tiers_median.png)

In short: about 9 in 10 adults still sit in the middle tier where NASEM
guidance is exposure reduction plus routine screening — but the group
flagged for the most intensive follow-up is roughly a third of its size
one cycle earlier, and the "not expected" group roughly quadrupled.
This record describes population levels only; it makes no claim about
any individual's health risk or about what caused the decline.

## Headline results

Survey-weighted, adults ≥20 with complete 9-analyte sums; Taylor-linearized
95% CIs using masked strata/PSU (SDMVSTRA/SDMVPSU). Full numbers in
[`results/results.json`](results/results.json) and
[`results/headline.csv`](results/headline.csv).

- **Median summed PFAS:** 8.67 [8.07, 9.65] → 5.57 [5.13, 5.98] ng/mL
  (Woodruff CIs). 90th percentile 19.47 → 13.14; 95th 23.87 → 16.67.
- **≥20 tier:** 9.3% [6.7, 12.0] → 2.6% [1.7, 3.6] (−6.7 percentage points;
  age/sex-adjusted linear-probability contrast −6.9 pp [−9.6, −4.2]).
  Represented adults ≈21.1M [15.5, 26.6] → ≈6.4M [3.5, 9.4].
- **<2 tier:** 2.1% [1.4, 2.8] → 9.2% [7.7, 10.6] (+7.1 pp; adjusted
  +7.2 pp [5.7, 8.8]). Represented adults ≈4.7M [3.1, 6.3] → ≈22.4M [17.7, 27.2].
- **Middle tier essentially unchanged:** 88.6% → 88.2%. The action is in
  both tails, not the middle.
- **Log-sum cycle contrast** (age/sex-adjusted): β = −0.489 [−0.571, −0.406],
  i.e. ≈39% lower geometric-mean summed PFAS in 2021–2023.
- **Who remains ≥20 in 2021–2023:** age ≥60: 4.9% (n=1,002; median sum
  8.04 ng/mL); men 3.7% vs women 1.6%; age 20–39: 2.0%, 40–59: 1.2%.
  Non-Hispanic Asian adults 4.9% but n=140 — treat as imprecise
  (95% CI roughly 1.2–8.5%). Subgroup medians: 4.01 (20–39), 5.61 (40–59),
  8.04 (≥60) ng/mL.
- **Teens 12–19 (context):** median 5.81 → 3.08 ng/mL; ≥2 ng/mL share
  99.4% → 82.8%; ≥20 share 2.7% → 0.3% (n=313 / 357).
- **Analyte geometric means fell for 8 of 9 analytes** (e.g. linear PFOS
  3.11 → 1.80, linear PFOA 1.36 → 0.91, PFHxS 1.11 → 0.77 ng/mL);
  branched PFOA was flat near the detection limit (0.076 → 0.079).
- **Cholesterol by tier, 2021–2023 (unadjusted, age-confounded context
  only):** total cholesterol ≥200 mg/dL in 27.0% (<2), 38.1% (2–<20),
  42.8% (≥20, n=58); mean TC 177.9 / 189.4 / 189.2 mg/dL. Not a causal
  or screening-yield estimate.

## Methods

- **Data:** NHANES 2017–2018 (PFAS_J + DEMO_J) and NHANES August
  2021–August 2023 (PFAS_L + DEMO_L; TCHOL_L for the cholesterol context).
  Public files from CDC/NCHS; `reproduce.sh` downloads them fresh to a
  scratch directory outside this package. No participant-level data are
  stored in this package.
- **Summed PFAS (NASEM definition):** the 7 NASEM PFAS — MeFOSAA,
  PFHxS, PFOA, PFDA, PFUnDA, PFOS, PFNA — measured in NHANES as 9
  analytes because PFOA and PFOS are split into linear and branched
  isomers (n-PFOA + Sb-PFOA; n-PFOS + Sm-PFOS), then summed. NHANES
  variable names: LBXMPAH, LBXPFHS, LBXNFOA, LBXBFOA, LBXPFDE, LBXPFUA,
  LBXNFOS, LBXMFOS, LBXPFNA. Adults ≥20 with all 9 non-missing.
- **Tiers:** <2, 2–<20, ≥20 ng/mL per NASEM (2022), *Guidance on PFAS
  Exposure, Testing, and Clinical Follow-Up* (doi:10.17226/26156):
  <2 adverse effects not expected / usual care; 2–<20 potential for
  adverse effects especially in sensitive populations / exposure
  reduction + prioritized screening (dyslipidemia, hypertensive
  disorders of pregnancy, breast cancer); ≥20 increased risk / the
  above plus added screening (thyroid function; kidney, testicular
  cancer and ulcerative colitis at specified ages).
- **Weights and variance:** cycle-specific PFAS subsample weights —
  WTSB2YR (2017–2018, one-third subsample of ages ≥12) and WTSPF2YR
  (2021–2023, one-half subsample) — with Taylor linearization over
  SDMVSTRA/SDMVPSU, domain estimation retaining the full design.
  Median CIs by Woodruff inversion. Pooled cycle contrasts make strata
  cycle-unique and adjust for age and sex only.
- **Completeness:** 2017–2018: 1,616 of 1,742 positively-weighted adults
  in PFAS_J have complete 9-analyte sums (126 weighted adults have no
  PFAS result; ≈5% weighted item nonresponse, not re-weighted here).
  2021–2023: all 2,194 positively-weighted adults are complete
  (non-analyzed rows carry zero weight in PFAS_L).

## Laboratory comparability and detection-limit caveats

- **Same method both cycles:** CDC/NCHS documentation for PFAS_J and
  PFAS_L describes the identical assay — online solid-phase extraction
  HPLC–turboionspray ionization tandem mass spectrometry
  (online SPE-HPLC-TIS-MS/MS), 50 µL serum, same 9 released analytes,
  same Division of Laboratory Sciences QA/QC. PFAS_J notes no change in
  lab method, equipment, or site within 2017–2018. Cross-cycle drift
  cannot be excluded from documentation alone, but there is no
  documented method break between these cycles.
- **Same detection limits:** lower limit of detection (LLOD) is
  0.10 ng/mL for every one of the 9 analytes in both cycles.
- **Imputed below-LLOD values:** results below the LLOD carry the NCHS
  fill value LLOD/√2 ≈ 0.071 ng/mL, and those fills are included in the
  sum (the usual convention for NASEM sums). This matters more in
  2021–2023 because levels fell: adult detection rates dropped for
  MeFOSAA (60% → 20%), PFDeA (90% → 47%), and PFUA (69% → 27%), while
  PFOS/PFOA/PFHxS remained ≥97% detected.
- **Fill sensitivity (extreme bounds):** re-filling every below-LLOD
  analyte with 0 vs with the full LLOD moves the <2 tier to
  3.1% / 1.6% (2017–2018) and 11.9% / 7.4% (2021–2023) — the <2 rise
  survives even opposite extreme fills in the two cycles. The ≥20 tier
  barely moves (9.3–9.7% vs 2.6–2.7%), and medians move ≤0.2 ng/mL.
  The exact <2 percentages should be read as fill-dependent; the
  direction and rough size are not.

## Limitations

- Cross-sectional cycles: no individual-level change, no causal claim
  about why levels fell (phase-outs, regulation, and cohort turnover
  are not separated here).
- Population counts inherit each cycle's represented base and weight
  calibration; compare percentages across cycles, counts within cycle.
- 2017–2018 complete-case analysis does not re-weight the ≈5% weighted
  item nonresponse; if nonrespondents differ in PFAS levels, that
  cycle's estimates shift slightly.
- Subgroup estimates with small n (e.g. non-Hispanic Asian adults,
  n=140 in 2021–2023; ≥20-tier cholesterol, n=58) are imprecise.
- The cholesterol-by-tier gradient is unadjusted and confounded by age;
  it is screening context, not evidence about PFAS effects.
- NASEM tiers are clinical follow-up guidance for people with a reason
  to test; applying them to a general-population survey describes where
  the population sits relative to those cutoffs, not who should be tested.

## Prior work

NASEM (2022) set the tiers using earlier NHANES data, reporting
2017–2018 as about 98% at ≥2 ng/mL and 9% at ≥20 ng/mL. A December 2026 analysis
of NHANES 2017–2018 vs 2021–2023 PFAS (geometric means and obesity
associations; doi:10.3390/jfth0004606024) reports the same analyte-level
declines but not NASEM tier shares. This record's contribution is the
tier accounting itself; it claims no priority.

## Reproduction

```sh
pip install -r requirements.txt   # numpy, pandas, matplotlib (pinned)
./reproduce.sh                    # downloads 5 public NHANES XPTs to
                                  # ~/.cache/pfas-nasem-tiers-data
                                  # (override: PFAS_DATA_DIR=...), reruns
                                  # the analysis, asserts every headline
                                  # number, rewrites results/ + figures/
```

`code/analysis.py` asserts the headline medians, tier shares, and
population counts against the values above and fails loudly on mismatch.
Only aggregate results are written; raw downloads stay outside the package.

## AI-use disclosure

This record was produced with substantial AI assistance (Muse agents
directed by Tanmay Patil), including data download, analysis code, and
drafting. Headline numbers were independently rerun from fresh public
downloads before packaging. Responsibility for the work is Tanmay Patil's.

## Repository layout

- `README.md` — this record
- `code/analysis.py` — full analysis + headline assertions + figure
- `code/download_data.py` — public NHANES file downloads
- `results/results.json`, `results/headline.csv` — aggregates only
- `figures/fig1_tiers_median.png` — tier shares; median/90th percentile
- `reproduce.sh`, `requirements.txt`, `CHANGELOG.md`
- `LICENSE-MIT` (code), `LICENSE-CC-BY-4.0` (text, figures, aggregates)

## Appendix: Do published NHANES papers sum PFOS/PFOA isomers? A bounded uptake check

**Status: Preliminary** — appendix to this record, December 30, 2026. Not peer-reviewed. Not clinical guidance. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's.

> **Qualifier (inseparable from every number below): misuse is the minority and most papers handle this correctly. Absence of a statement about isomer handling is not misuse. An internal inconsistency in a paper is not fraud.**

The tier estimates in this record sum linear + branched isomers for PFOS and PFOA. Since 2013 NHANES measures the isomers separately and no longer releases totals. CDC's wording defines the total rather than mandating a method: the 2013–14 surplus-serum file says "To estimate the total (sum of the isomers measured) concentrations of PFOS and PFOA for each participant, sum the concentrations of n-PFOA and Sb-PFOA for PFOA, and those of n-PFOS and Sm-PFOS for PFOS" ([SSPFAS_H](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/SSPFAS_H.htm)); the 2015–16 codebook says descriptively that "the calculated sum of isomers … is comparable to the total levels reported in previous cycles" ([PFAS_I](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/PFAS_I.htm)); CDC's Environmental Exposure Report says "PFOS and PFOA are calculated by summing the linear and branched isomers for each participant" ([What's New, Mar 2021](https://www.cdc.gov/environmental-exposure-report/whats-new/whats_new_032021.html)). So the defensible concern below is **mislabelling** — calling a linear-only value unqualified "PFOS" — not disobedience or noncompliance.

A bounded, search-based census of 38 codable peer-reviewed papers using NHANES cycles from 2013–14 onward, second-coded on 2026-12-30 (all 3 originally-flagged linear-only papers, all 4 inferred-total papers, and samples of the other categories checked against primary sources; the 4 unstated papers and the 1 originally-inferred linear-only paper full-text checked), found:

| Category | n |
|---|---|
| Summed correctly (20 explicit + 2 values-match-total) | 22 |
| Isomer-separate / correctly labelled linear (never claimed a total) | 9 |
| Mixed/ambiguous labelling (isomer-only analysis; qualifier dropped in one table, variable codes contradictory) | 1 |
| Linear-only mislabelled as unqualified "PFOS/PFOA" | 2 |
| Unstated-indeterminable (absence of statement ≠ misuse) | 4 |

Among the 28 papers claiming a total, 22/28 (78.6%) summed correctly, 2/28 (7.1%; 2/38 = 5.3% of all codable) labelled linear-only values as "PFOS/PFOA", and 4/28 (14.3%) did not state isomer handling checkably. Clean correct handling overall was 31/38 (81.6%), plus the 1 ambiguous case. No paper in the codable set silently dropped the 2013–14 cycle; the one exclusion was explicit and reasoned. The commoner gap is non-reporting: 6/28 total-claiming papers (21.4%) never state isomer handling (4 unstated + 2 whose values match totals), including one reporting summed-PFAS ≥20 ng/mL threshold prevalence — readers cannot tell from its text which quantity enters the sum, though it may well be correct.

The two linear-only cases: one pooled 2003–2018 and disclosed in methods that only linear isomers were included for 2013+ cycles while labelling exposures unqualified "PFOA/PFOS" in abstract/results (pre-2013 cycles contribute totals, so the pooled exposure mixes two quantities); the other entered "PFOA, PFOA isomer, PFOS, and Sm-PFOS" in a mixture model, with the linear components labelled unqualified (branched isomers were modelled separately, not omitted). Neither is a threshold-prevalence paper, and no in-situ reanalysis of their conclusions was done.

**Why this is an appendix, not a standalone record.** The census was pre-stated with a "substantial misuse" bar of linear-only mislabelling in ≥10% of codable papers or ≥3 papers with a threshold/prevalence/trend claim affected. After second coding that bar is not met (5.3% of codable; 0 threshold papers among the linear-only cases), and the search recipe itself biases shares in both directions (variable-name searches enrich linear-only papers; isomer-term searches enrich summed papers), so the percentages describe this bounded census, not literature prevalence. If all 4 unstated papers in fact summed, summed rises to 26/28 (92.9%). Excluding 2 eligibility-flagged summed papers (a review-model and a non-NHANES-primary comparator paper, both values-confirmed totals) gives 20/26 (76.9%) summed. The residue that survives is the non-reporting rate, the two documented examples, and the magnitude below — appendix-grade, stated as such.

The distinction matters numerically for PFOS and barely at all for PFOA. Independent fresh-download rerun (NHANES 2015–16 and 2017–18, age ≥12, subsample weight WTSB2YR): PFOS geometric mean linear-only vs summed 3.198 vs 4.721 ng/mL (2015–16) and 2.944 vs 4.246 ng/mL (2017–18); PFOS ≥10 ng/mL 8.07% linear-only vs 18.88% summed (2015–16) and 5.59% vs 13.41% (2017–18). PFOA total/linear geometric-mean ratio was 1.067–1.073 (clean control). That is why this record's summed definition follows CDC's total definition, and why cross-paper comparisons of "PFOS" levels should check isomer handling before interpreting differences — especially across the pre-2013 (totals released) to 2013+ (isomers only) file-structure break, where a linear-only series manufactures part of an apparent decline.

Limitations: search-bounded census, not a systematic review or PRISMA flow; duplicates across searches were not individually tallied; second coding covered 22/38 papers from primary sources plus full-text checks of the 5 pivotal papers (one unstated paper's full text was inaccessible and rests on its abstract; one supplement could not be opened). Per-paper coding (38 rows: paper, DOI, cycles, category, short evidence quote) is in [`data/coded_papers.csv`](data/coded_papers.csv) and consequence inputs in [`data/consequence_numbers.csv`](data/consequence_numbers.csv), attached with this appendix. No prior published NHANES isomer-handling uptake census was found in a bounded novelty search; no priority claim is made.

## How to cite

Patil, T. (2026). *The high-PFAS tier shrank about 3.5-fold in one NHANES
cycle: NASEM summed-PFAS tiers in US adults, 2017–2018 vs 2021–2023.*
Biology Research Records. Status: Preliminary, not peer-reviewed.

## License

Code: MIT (`LICENSE-MIT`). Written notes, figures, and derived aggregate
results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). NHANES source data are public
CDC/NCHS data under their own terms and are not relicensed here.
