# What does a missing VA formulary newsletter entry mean?

Public sources retrieved December 31, 2026.

**16 of the 18 FDA novel approvals without a matching newsletter action had an active entry in VA’s October 2026 Product Name List.** All 16 had a national formulary indicator of N. None matched the October National Formulary roster. Researchers tracking new drugs should record a newsletter action, a product record and a formulary listing as three separate fields.

This preliminary, AI-assisted audit uses public administrative documents. The records cannot establish when an internal review occurred, what was dispensed or whether a patient could obtain a medicine. No patient data were used.

## What we verified

We re-extracted [FDA’s 46 novel approvals for 2025](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025) and 21 [VA newsletters](https://www.pbm.va.gov/NationalFormulary.asp) labeled January 2025 through October 2026. All 46 approval dates, disposition categories, issue months and month differences agreed with the [original research record](https://github.com/TanmayPatil-1/biology-research-records/tree/313e89385238955d1eba95871975d2ff865af786/va-formulary-decision-lag). Its results were visible during this audit.

The 28 listed actions had a median interval of 8.5 calendar months from FDA approval month to first issue month. Journavx was “Not Added” in May 2025. The June 2026 revision of its criteria for use (CFU) did not constitute another action.

## What the additional files show

Each cell counts distinct FDA cohort entries. A product may have multiple strengths or package codes.

| First listed action | FDA cohort | October active product | October indicator Y | October formulary listing | November NDC match |
|---|---:|---:|---:|---:|---:|
| Added with prior authorization | 4 | 4 | 4 | 4 | 4 |
| Not Added | 24 | 24 | 0 | 0 | 24 |
| No listed action | 18 | 16 | 0 | 0 | 17 |
| **Total** | **46** | **44** | **4** | **4** | **45** |

The two October product nonmatches have no indicator to interpret. The four formulary listings all specify facility-level prior authorization (PA-F).

* **Timing.** The earliest Pharmacy Product System (PPS) Add date among October-active rows preceded the newsletter month for 27 of 28 listed products. Vizz illustrates why surviving rows can mislead. Its active row dates to August 2026, after its October 2025 newsletter entry. A retained inactive row dates to August 2025.
* **Combination products.** Matching Keytruda Qlex on pembrolizumab alone would pull in a 2015 record. Requiring both ingredients gives an October 2025 product record and a May 2026 newsletter entry.
* **Later cross-check.** The November National Drug Code (NDC) file contained matches to all 59 October-active product rows and two additional Zegfrovy tablet records. Both had indicator N. Only penpulimab-kcqx remained unmatched. The files differ in month and scope, so this comparison cannot date Zegfrovy’s addition. VA files may share underlying records.

## What “within 12 months” can support

Of 34 approvals through October 2025, **16 had a first listed issue at most 12 calendar months later**. Seven had later entries and 11 had none. Even assuming an event within the labeled month, only 14–16 fall by the exact first anniversary. Lynozyfic and Dawnzera lack event days.

The original 16–26 range assumes an unlisted September 2025 issue could add only previously unseen products and excludes same-month actions. Allowing Forzinity, approved September 19, increases the upper count to 27. Allowing earlier actions for the seven later entries as well raises it to 34. No hidden issue was established. The August and October issues are consecutively numbered.

Use “through October-labeled issues.” Nineteen of 21 PDFs carry creation metadata after their label month. The October 2026 PDF has a November 30 timestamp. Files can be regenerated, so metadata cannot date first publication.

[Methods and replay](METHODS.md) · [Cohort](cohort.csv) · [Source URLs and hashes](sources.csv) · [Sensitivity scenarios](scenarios.csv)
