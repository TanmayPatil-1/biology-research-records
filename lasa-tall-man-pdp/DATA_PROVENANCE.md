# Data provenance

Source: openFDA drug/label API (api.fda.gov, no key), queried 2026-12-30;
API last_updated 2026-12-29. Universe: human prescription labels with
`is_original_packager:true` (field is true-or-absent in openFDA, so the
filter excludes every unflagged document, not only proven repackagers),
effective_time 2024-01-01 to 2026-12-30. Exact query construction is in
`code/census.py` and `code/rescan_pdp.py` (substance_name search per listed
name; see PRESTATE.md for eligibility, stub and token definitions).

FDA list: FDA Name Differentiation Project, 43 established names, voluntary
revision request, accessed 2026-12-30
(https://www.fda.gov/drugs/medication-errors-related-cder-regulated-drug-products/fda-name-differentiation-project).
ISMP contrast: ISMP List of Tall Man Letters (2023), Table 2 names not on
the FDA list; 10 prestated names primary, 15 more in sensitivity.
May 2022 FDA guidance: Safety Considerations for Container Labels and
Carton Labeling Design to Minimize Medication Errors (nonbinding).

Shipped files: aggregates in `results/summary.json`,
`results/summary_pdp.json`, `results/derived_aggregates.json`; sampled
label-text contexts in `results/validation_pdp.json` (public FDA label
identifiers and short excerpts, not participant data). Row-level files are
regenerated locally by reproduce.sh in scratch and are not shipped.
No raw label bulk, no participant data. Source data remain under FDA/openFDA
terms and are not relicensed here.
