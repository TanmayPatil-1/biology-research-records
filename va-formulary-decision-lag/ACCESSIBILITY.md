# Accessibility audit — va-formulary-decision-lag staging package

[Back to record README](README.md)

**Status: Preliminary** record; this audit covers the staged package
only (README, CHANGELOG, CSV data, reproduction script, licenses),
checked 2026-12-30. Verdict: **pass with two noted residuals** (wide
per-drug table on narrow screens; source PDFs are third-party documents
whose accessibility is outside this package).

## Checks run

- **Heading structure:** one level-1 heading (the headline) in README,
  then level-2 sections with level-3 subsections; no skipped heading
  levels in README or CHANGELOG, so screen-reader heading navigation
  follows the reading order. A contents list with descriptive anchor
  links sits near the top.
- **Plain language first:** the plain-language summary precedes all
  methods detail, in short headed parts that can be read or navigated a
  part at a time. Every headline number is given as a count with its
  denominator (for example 28/46) before any percentage, and
  decided-only figures carry their qualifier in the same sentence.
- **Jargon defined:** formulary, VANF, PBM, CDER, novel drug, Not Added,
  prior authorization (PA), lag, decided-only, follow-up/censoring, and
  Criteria for Use (CFU) are defined in "Words used below" and expanded
  at first use in the summary. GAO is expanded at first use.
- **Link text:** 77 links in README, none with vague text ("here",
  "click here", bare "PDF"); each names its destination, and newsletter
  links name the month and say "(PDF)" so the file type is known before
  opening. No bare URLs in prose.
- **Tables:** both tables have header rows with plain column names; no
  merged cells, no color-only meaning, no symbols carrying meaning
  without words (the em-dash for "no decision" is always paired with the
  words "none as of October 2026"). The per-drug table is duplicated as
  a CSV with the same fields for anyone who prefers a spreadsheet or
  data tool.
- **Images:** none. Every result is stated in text and tables, so no
  alternative text is needed and nothing is image-only.
- **Code and data:** reproduction is one command (`./reproduce.sh`),
  standard-library Python, no network, prints every recomputed value in
  plain text, and exits non-zero with a named failure if a value
  disagrees. CSV headers are descriptive words, not codes.
- **Status and limits up front:** Preliminary status, AI-use disclosure,
  second-coding status, and "what this does not prove" are stated in
  text, not conveyed by color, badges, or icons.

## Residuals

- The 46-row per-drug table is wide (drug with generic name, dates,
  decision, linked newsletter month, lag). On a narrow phone screen it
  will scroll horizontally in most Markdown renderers. Mitigations in
  place: the same data ship as CSV, and every aggregate result is also
  stated in the summary and key-numbers table, so no finding requires
  reading the wide table.
- The 21 source newsletter PDFs and the FDA cohort page are third-party
  federal documents; their internal accessibility (tagged headings,
  reading order) was not audited and cannot be fixed from this package.
  All numbers needed to check the record's arithmetic are in the shipped
  CSV, so verifying the arithmetic does not require reading the PDFs;
  verifying the extraction does.
