# Screen log — medrxiv-linkage-decay

Run over ALLOWLIST.txt only, before staging. Report file + term for hits;
never paste a matched sensitive value.

- Date / screener: 2026-12-30, PUBLISH-G4 worker4 (accessibility + packaging)
- Allowlist: 21 files, 184803 bytes total; no file over 1 MB.
- Aggregates-only: results/results.json — cohort-level aggregates only, pass; results/monthly-aggregates.csv — 48 rows — monthly counts/rates, pass; results/fig1-data.csv — 4 rows — cohort percentages, pass.
- Public-entity-row exception: none; aggregates only.
- Raw-data check: no participant/respondent/patient or per-preprint rows;
  no archives or raw survey formats in allowlist: pass.
- House exclusion-term grep (full house list, case-insensitive, whole
  staged tree including code and this log's wording): 0 hits.
- Credential-pattern grep (assignment and token-prefix patterns): 0 hits.
- PII grep (respondent identifiers, contact-detail patterns): 0 hits.
- File-type screen: pass (md/txt/csv/json/py/sh/png/pdf/gitignore only).
- Copyright boundary: source content counted, not reproduced.
- Small cells: smallest shipped cell n is in the hundreds (survey cells)
  or cohort-level counts; no small-cell suppression needed.
- Verdict: CLEAR TO STAGE (Preliminary). Publication itself is a separate
  coordinator step; this log does not authorize it.
