# Reproducing the VA document audit

## Run it

From this directory, run the offline comparison and ten tests with Python 3.10 or later. These checks use the standard library.

```sh
python audit.py
python -m unittest -v test_audit
```

For a fresh source replay, install the two Python dependencies in [requirements.txt](requirements.txt) in a separate environment. Install Poppler's `pdftotext` and `pdfinfo` on the system path. The tested versions were Python 3.12.14 and Poppler 25.03.0.

```sh
python rebuild.py --fetch --out replay
```

The script reads 34 public files, approximately 56 MB in total, into temporary storage. It checks the bytes against [sources.csv](sources.csv), regenerates seven source tables, then compares the extracted cohort to the bundled reference and verifies five output tables. Use a new output directory. To use an existing copy of the original files, run `python rebuild.py --cache /path/to/originals --out replay_local` with filenames matching the manifest.

URLs can roll forward, particularly Drugs@FDA and the monthly National Drug Code extract. The exact source replay stops on drift. On December 31, 2026, a fresh download verified the 34 digests and reproduced all seven source extracts and five result tables byte for byte. Retain the original files if available. The offline replay checks arithmetic and matching in the frozen extracts. It cannot recover omitted rows or prove completeness of live websites.

## How the records were linked

1. **Cohort.** Each entry in FDA’s 2025 list counts once. Join [Drugs@FDA](https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files) Products to Submissions by application number, retaining original approvals. Match exact brand after punctuation and case normalization and removal of the parentheticals “Copackaged” and “Autoinjector.” Compare dates and all ingredients after stripping recorded salt names. Keep application forms tied to the first approval date. This includes two applications for Gomekli and excludes later applications for Datroway and Jascayd from form selection. The product file is a later snapshot. No inference is made about launch-day strengths.

2. **Newsletters.** Rebuild the archive list from the VA page and check the issue month and volume inside each PDF. Scan every page for normalized brands and generic base names. Multiple ingredients require the full brand or all components on the same line. Count entries under disposition headings. Preserve other hits for review. The evidence contains 28 actions, one later Journavx CFU revision and one single-agent Keytruda CFU entry. These methods could miss spelling variants or wrapped names. Brinsupri, Imaavy and Rhapsido specify indications. Excluding those three yields 25 actions with a median of 10 months. Excluding only Keytruda Qlex yields 27 with a median of 9.

3. **October 2026 VA files.** The [VA FAQ](https://www.pbm.va.gov/PBM/nationalformulary/VANationalFormularyFrequentlyAskedQuestions.pdf), questions 4–5, supports matching generic names and dosage forms. Screen by up to seven leading characters of brand or component, then require the full generic combination and a compatible dosage form. Match at least one form per cohort entry. Injection categories group devices and routes where VA gives less detail. Strength, dose equivalence and individual indications are outside this comparison. The FDA labels support Emrelis injection, Kygevvi powder for oral solution, Nuzolvence granules for oral suspension and Sephience oral powder.

   * In the Product Name List, use sheet `VA PRODUCT NAMES`, headers on row 6. Count `ITEM_STATUS=ACTIVE` and retain the indicator, row numbers and dates. An unmatched product has no indicator. PPS Add dates are database fields. They do not establish first use or formulary entry. For 16 matched products without listed actions, the median time from approval to earliest retained active-row add date was 18 days, range 10–281.
   * Use columns C and D, Generic and Dosage Form, on the National Formulary and Changes sheets, headers on row 16. The October Changes file has no cohort matches. The full roster gives the snapshot. The product workbook has October 1 modification metadata and the formulary workbook November 6.
   * Require the Avmapki Fakzynja kit, row 2755, and exclude the two single-agent rows 2754 and 10730. Accept the truncated first ingredient of Keytruda Qlex only when the product name spells out both ingredients. Use product row 24472 and formulary row 1463. Exclude the original pembrolizumab injection.

4. **November 2026 VA NDC extract.** Check its internal issue label. Match full generic, dosage form and trade name, normalizing punctuation, “Co-Pack,” “Pen” and “Autoinjector.” Require both product and NDC inactivation fields blank. Of 102 candidate records, five are single components and two Ekterly codes have inactivation dates. The remaining 95 link to 45 cohort products. Exact VA product names link 93 of those codes to the 59 October-active rows. The two additional Zegfrovy codes are `84694-0101-01` and `84694-0102-01`. Related VA files cannot serve as independent institutional verification.

## Timing scenarios

Use the difference between the year-month indices on the approval and first issue. October 2026 is 12 index months after October 2025. If events fall within the labeled month, compare that month’s first and last calendar day with the approval anniversary. The two ambiguous approvals are July 2 and August 21, 2025. Neither the exact event day nor the first web posting is known.

[scenarios.csv](scenarios.csv) assumes no unlisted months other than a hypothetical September 2025 gap and no cap on entries within it. Each otherwise eligible product can independently be included or omitted. The extremes therefore follow by adding none or all allowed rows. They are conditional possibilities. The final stress test additionally requires a retained PPS Add date no later than September 2025. It admits seven unseen and six late products for an upper count of 29. No documented rule requires that prerequisite, and incomplete histories could violate it.

## Evidence and attribution

[cohort.csv](cohort.csv) gives one row per approval. [summary.csv](summary.csv), [va_matches.csv](va_matches.csv) and [ndc_matches.csv](ndc_matches.csv) trace the counts, negative controls and dates. [evidence](evidence/) includes the working source extracts. PDF line numbers refer to Poppler layout text within each page. The Nuzolvence label emits a Poppler optional-content warning. The extracted dosage phrase was checked.

The five-column comparison table omits the original URL field from [Tanmay Patil’s AI-assisted research record](https://github.com/TanmayPatil-1/biology-research-records/blob/313e89385238955d1eba95871975d2ff865af786/va-formulary-decision-lag/data/va_formulary_decisions_2025_cohort.csv) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original CSV SHA-256 is `f5c1ea1cf6d9ebedaca473d93692d6d1c087d1858c7da6fe9e6d1be6b65ad882`. The official-source extraction code is separate. This check is neither blinded nor external peer review.
