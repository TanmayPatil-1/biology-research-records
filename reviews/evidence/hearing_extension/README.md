# Can the combined NHANES release provide a separate hearing check?

**Decision on 31 December 2026 — stop before counting.** The proposed check asked whether requiring seven bilateral frequencies instead of four changes the fraction of adults aged 70+ with a better-ear four-frequency average ≥35 dB in the additional 2019–March 2020 observations. We stopped after step 1 of the [plan](PLAN.md). We used documentation only. No participant files, linkage, subtraction, weights, no-response counts or estimates were produced in this extension.

## Why the check fails

- [NCHS guidance](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2017-2020), recommendations 1–2, says comparisons between 2017–18 and 2019–March 2020 “are not possible and should not be conducted.” Only 18 of 30 locations were completed. NCHS changed identifiers and masked sampling variables to prevent separation. The combined weights cannot support separate period estimates. See also [Series 2, No. 190, p. 14, Trend Analysis](https://www.cdc.gov/nchs/data/series/sr_02/sr02-190.pdf#page=21).
- The [combined audiometry codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_AUX.htm) documents overlap with [2017–18](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUX_J.htm). Both cover adults aged 70+ and label bilateral 0.5, 1, 2, 3, 4, 6 and 8 kHz readings, 666 for no response and 888 for could not obtain. Both demographic files use screening age with 80+ coded 80. The four codebooks list no revision date. We found no guarantee that every earlier reading and missingness code was carried forward unchanged. A difference in unweighted totals could include revisions. We therefore withheld even a descriptive subtraction.
- The combined codebook’s Analytic Notes also identify a measurement change. Automated testing required a third signal in 2017–18 even after two consistent responses. The later algorithm could omit that signal. Manual testing was unchanged. This complicates comparison even if nesting were exact. The magnitude and direction of any effect are unknown.

## Later public releases

The [examination inventory](https://wwwn.cdc.gov/nchs/nhanes/search/datapage.aspx?Component=Examination) lists four files for August 2021–August 2023. The [92 variable entries](https://wwwn.cdc.gov/nchs/nhanes/search/variablelist.aspx?Component=Examination&Cycle=2021-2023) cover balance, blood pressure, body measures and liver ultrasound. [2025–27 examinations](https://wwwn.cdc.gov/nchs/nhanes/search/datapage.aspx?Component=Examination&Cycle=2025-2027) were unreleased. We found no later public NHANES cycle supporting this test. Future collection or release remains possible.

## Replay

Run `python3 verify.py` offline to check package hashes, receipts and metadata counts. Run `python3 verify.py --refresh` to fetch the [listed documentation](sources.csv), check the PDF hash and retest HTML text and selected fields. Dynamic pages can change bytes. Text hashes exclude markup, scripts and styles and normalize spaces. Both checks passed, including stable text on six pages whose raw bytes changed. The CSVs contain release metadata only.
