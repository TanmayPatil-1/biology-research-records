# Methods, controls and source record

## Reproduce

From this directory, run the following with Python 3.10 or later. The analysis and eleven tests use the standard library and work offline.

```sh
python audit.py
python -m unittest -v test_audit
python audit.py --out regenerated
```

For the optional public-source check, install the versions in [requirements.txt](requirements.txt) in a separate environment and put Poppler’s `pdftotext` on the path. We used Python 3.12.14 and Poppler 25.03.0.

```sh
python source_check.py --fetch --out fresh_inputs
```

This reads 21 public sources into temporary storage. It compares the publisher’s Tables 2–13 against the archived PMC XML by table ID, checks key PDF phrases and figures, reconstructs five small input tables, and checks publication metadata and official tariff references. Use an unused destination. Dynamic pages and bibliographic API responses may change bytes between calls. The script reports drift and fails on changed extracted numbers or specified metadata alerts. Use `--strict` to fail on any changed byte. To verify saved originals, use `--cache DIRECTORY` in place of `--fetch`, with the filenames in [sources.csv](sources.csv). Full documents and spreadsheets are excluded from this package. On December 31, 2026 a fresh replay found changed bytes in 11 dynamic sources. All five numeric extracts were byte-identical. The cached originals passed strict verification.

## Direct reconstruction

The audit re-extracts the [publisher’s tables](https://www.mdpi.com/2227-9032/10/4/722) and [PMC record](https://pmc.ncbi.nlm.nih.gov/articles/PMC9027851/). The [earlier research record](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/croatia-cmm-budget-impact) identified the two patterns. Its results were visible during this analysis.

* D means diabetes plus cardiovascular disease. C means cardiovascular disease alone under the study's overlap convention. Sum each year’s enrolled patients from Table 2. The resulting 43,424 D and 94,884 C are modeled patient-years. The number of distinct people and their continuity are unknown.
* For each group and event use annual incidence per 1,000 divided by 1,000, multiplied by Table 5’s original relative reduction and then by 0.90, following §2.5. For stroke the product is 35% × 0.90 = 31.5%. All 60 Table 8 entries round as predicted. Use positive absolute risk reductions (before minus after), as printed in Tables 5 and 8, despite Table 5’s “6–2” heading. Net cost is direct cost less service savings and avoided-event savings.
* Multiply by patient-years and the Table 6 total. This gives 2,376.82 expected avoided events and €7,489,327.16 in event savings. Table 9 costs minus Table 10 services minus this result give €7,849,962 − €1,147,267 − €7,489,327.16 = −€786,632.16. Using the 12 printed event-by-group totals from Table 12 (2,741, versus the separately rounded grand total of 2,742) and multiplying by Table 6 gives −€1,567,623.54. This retains differing event counts, so the two values answer different questions.

### Two details that affect costing

The text refers to rehabilitation across events, including “all events” in the Discussion. Table 6’s fatal-infarction total excludes that component. The main reconstruction follows Table 6. Adding the €1,176 proxy to fatal-infarction events as well gives **−€1,126,827.91** on the same stated-risk basis.

Table 3 prints €9.60 per visit. €28,000 divided by 2,904 visits is €9.64187, or €9.64 to cents. The same hypothetical 7.5 conversion grid can reproduce €9.60 exactly. Rounding €28,000 × 7.5 / 2,904 to 72 whole currency units and dividing by 7.5 gives €9.60. This makes the per-visit amount compatible with a plausible rounding choice. Applying €9.60 to two visits per year for 138,308 patient-years gives €2,655,513.60. This is €11,584.40 below the €2,667,098 grand total for labour and training. Those amounts have different possible training components. This sensitivity preserves the negative sign, and the witness does not purport to reproduce every printed Table 3 input.

## Rounding and alternative explanations

For printed whole euros Y and positive avoided count E, the interval from (Y − 0.5)/(E + 0.5) to (Y + 0.5)/(E − 0.5) bounds a common per-event price. Intersect the three annual intervals and the total interval. Repeat with E divided by enrollment for avoided risk. Each annual enrollment can vary by 0.5 and the summed enrollment by 1.5. No independence assumption is needed. [Diagnostics](results/diagnostics.csv) compare these intervals to the displayed inputs.

For an intentionally wide rounding check, move all annual counts, absolute risk reductions, prices and overall cost and service totals in the least and most favorable directions. Use ±0.000005 for displayed absolute risks, ±€0.005 for prices and ±€0.50 for printed totals. The three-year net remains between −€798,304 and −€775,283. These are deterministic bounds under the stated formula. They do not quantify uncertainty about efficacy or case mix.

A single currency or time conversion cannot both preserve the heart-failure and stroke prices and reduce the three other prices to their much smaller implied amounts. Event-specific discounts, different definitions, a different numerator or denominator, or input tables that do not match the intended model remain possible. A spreadsheet locking mechanism cannot be inferred from the published results.

## A reconstruction at unprinted precision

[witness.py](witness.py) uses exact fractions. All model choices were informed by the published tables. The following checks are retrospective.

1. Use the D rates for both groups for stroke and fatal infarction. Use the fatal infarction price for nonfatal infarction, angina and revascularization. Retain the other rates and prices. Use the tariff relation below before rounding.
2. Apply 1% annual population growth and 5%, 7%, 9% uptake to expected 2022 eligible counts. Treat labor as two visits per patient-year times €28,000 per 2,904 annual visits. The implied visits from reported labor are 1.999982, 1.999997 and 2.000013. Two is inferred. A possible medication rate is 0.77 × 365 / 7.5, compatible with both €0.10 daily and €37.47 annually.
3. Bound the two latent cohort sizes and their sum from the 2022 and 2023 annual enrollment, eligible population, Table 9 costs and Table 11 group cells. For positive multiplier k and printed whole value y, the allowable quantity lies between (y − 0.5)/k and (y + 0.5)/k. Intersect the bounds. Pick the smallest feasible D value to two decimals and then the largest compatible C value to two decimals. These tie-breakers yield 204,339.56 and 446,494.35. The upstream prevalence and medication counts have not been fully reconstructed. For example, applying 85% exactly to 240,398 medicated diabetes patients gives 204,338.3, versus 204,340 eligible in 2022. The 85% figure may itself be rounded or apply to the combined group.
4. In Table 4 divide the avoided-service counts by 33,706 encounters. Select cent-compatible service prices on a hypothetical grid of 0.01/7.5 euros by intersecting 2022 and 2023 annual Table 10 row constraints. When several values fit, take the lower middle. [Parameters](results/calibration.csv) report the intervals.
5. In Table 3, training at €200 per incremental full-time equivalent and labor **plus** training reproduce the two money rows when rounded to a whole unit on the assumed 7.5 grid and converted back. Table 9’s labor-and-training row instead matches salary alone. Adding the listed training once increases net cost by €8,230.40. Even adding both Table 3 rows literally preserves the conditional sign.
6. Carry unrounded quantities through aggregation. [The comparison](results/witness.csv) checks 189 cells. Across the full admissible cohort intervals, 44 of 48 group-level 2024 and total cells in Tables 11–12 are [forced to round as printed](results/late_cells.csv). The remaining four also match at the selected values. Neither this check nor the table margins constitute independent data.
7. [Rounding control](results/rounding_control.csv) adds 0.002 to the expected D count. The unrounded headline moves from €92,868.507456 to €92,868.499570 while 188 other displayed entries remain unchanged. The Results sentence’s separate savings discrepancy survives. Table 7's +5% service column also fails a direct rate check. Its first seven entries match the next seven expected entries in sequence, and the last repeats the second expected value. Table 13 money values agree with uniform scaling.

### Worked check

The selected 2022 diabetes-group exposure is 204,339.56 × 5% = 10,216.978. Nonfatal myocardial infarction risk reduction is 27.8 / 1,000 × 20% × 0.9 = 0.005004. The product is 51.125758 expected avoided events, rounding to 51 in Table 12. With the fatal-infarction price implied by 0.79 × 8,210 / 7.5, the result is €44,212.87, rounding to the €44,213 in Table 11. The displayed nonfatal price of €2,982.20 applied to the same exposure yields €152,467.24.

## Tariff basis

[Article 103(2)](https://narodne-novine.nn.hr/clanci/sluzbeni/2017_06_56_1235.html) defines an inpatient payment base multiplied by coefficients in Table 3.1. Candidate weights come from [the official March 2019 table](https://narodne-novine.nn.hr/clanci/sluzbeni/2019_03_32_680.html) and were checked against the [November 2022 HZZO workbook](https://hzzo.hr/sites/default/files/inline-files/DTS_skupine_web_NN%20br.133_2022_primjena_od_12.11.2022..xlsx).

| Table 6 component | Candidate code | Weight |
|---|---|---:|
| Heart failure | F62A | 1.08 |
| Stroke | B70A | 1.79 |
| Fatal myocardial infarction | F60C | 0.79 |
| Nonfatal myocardial infarction | F41A | 1.65 |
| Angina | F72A | 1.03 |
| Revascularization | F66A | 0.97 |
| Device | F12Z | 2.26 |

These are numerical matches selected after viewing the prices. The paper does not assign these codes. In particular, F66A describes coronary atherosclerosis with complications. Procedure groups such as F15Z and F16Z have different weights. Severity and case mix matter.

All seven printed prices permit a common multiplier between €1,094.665929 and €1,094.667598. One compatible ratio is 8,210 / 7.5. A different ratio, 8,456.30 / 7.725, yields exactly the same number. Prices alone cannot identify a year or exchange rate.

The official base moved to 8,210 kuna in [2020, Article 19](https://narodne-novine.nn.hr/clanci/sluzbeni/2020_02_22_558.html), then 8,456.30 in [February 2021, Article 14](https://narodne-novine.nn.hr/clanci/sluzbeni/2021_02_12_223.html), 8,800 in [June 2022, Article 23](https://narodne-novine.nn.hr/clanci/sluzbeni/2022_06_63_919.html), and 9,504 in [November 2022, Article 15](https://narodne-novine.nn.hr/clanci/sluzbeni/2022_11_133_2016.html). The paper gives access dates of 4 February 2022 under Table 4 and 14 February 2022 under Table 6. Neither determines the tariff year or the exchange convention.

The [tariff stress test](results/tariff_stress.csv) holds conversion, service savings, costs and the €1,176 rehabilitation proxy fixed. Raising only tariff-weighted parts by 3% changes the reproduced headline from +€92,869 to −€58,137. This isolates sensitivity, without attempting a historical revaluation.

## Robustness and interpretation

[Scenarios](results/scenarios.csv) and [break-even values](results/thresholds.csv) separate changed assumptions from arithmetic. Discounting every annual flow at 5%, excluding employee workdays, rounding staff up and varying medication precision all leave the stated-input net negative. Scaling all flows proportionally preserves its sign. With labor fixed and both medication spending and benefits proportional to participation, break-even requires 77.22% retention. This is a hypothetical exposure model. The publication lacks individual entry and exit histories.

With costs and service savings fixed, the annual event effect must retain 89.50% of its modeled value to break even. Holding other terms fixed, the corresponding fractions are 54.86% for the heart-failure device component and 67.96% for the rehabilitation component. These fractions describe spending assumptions, not clinical implantation probabilities. The primary calculation uses Table 6’s fatal-infarction total, which excludes the displayed rehabilitation amount. Adding it makes the net more negative.

## Corrections, supplements and scope

On December 31, 2026, [publisher version notes](https://www.mdpi.com/2227-9032/10/4/722/notes) recorded HTML updates through August 22, 2026. The PDF version of record dates to April 13, 2022. Publisher and archived PMC tables agreed. No correction, linked supplement or public workbook surfaced in the version notes, PMC XML, Crossref relationship checks or Europe PMC metadata and searches. The data statement offers sharing upon request.

The Europe PMC citation query returned three items. OpenAlex returned five. We checked the relevant citation passages in [PMC10433912](https://pmc.ncbi.nlm.nih.gov/articles/PMC10433912/) and [PMC10509682](https://pmc.ncbi.nlm.nih.gov/articles/PMC10509682/), and searched the related endocrine-adherence preprint for the printed headline values. No reconciliation surfaced. These searches are limited by indexing and availability. We did not contact authors or adjudicate coding, reimbursement policy or observed outcomes.
