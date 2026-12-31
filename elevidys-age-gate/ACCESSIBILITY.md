# Accessibility audit — elevidys-age-gate staging package

[Back to record README](README.md)

**Status: Preliminary** record; this audit covers the staged package
only (README, CHANGELOG, CSV data, reproduction script, licenses),
checked 2026-12-30. Verdict: **pass with two noted residuals** (wide
key-numbers table on narrow screens; source policy documents are
third-party PDFs/HTML whose accessibility is outside this package).

## Checks run

- **Heading structure:** one level-1 heading (the title) in README,
  then level-2 sections; no skipped heading levels, so screen-reader
  heading navigation follows the reading order. A contents list with
  descriptive anchor links sits near the top.
- **Plain language first:** the plain-language summary precedes methods
  detail. Headline numbers are document counts with denominators
  (for example 7/29 documents), and the document-count, not-covered-lives,
  and not-a-denial-rate qualifiers appear in the summary itself, not
  only in limitations.
- **Jargon defined:** Elevidys, FDA label, ambulatory, anti-AAVrh74
  titer, PBM, template family, and discordance are defined in "Words
  used below" and expanded at first use.
- **Link text:** links name their destination (back-to-index, license
  files, the census CSV, the related record); no "here" link text.
  Per-document source URLs live in the CSV `url` column as data.
- **Tables:** the key-numbers table has a header row with plain column
  names; no merged cells and no color-only meaning. Caveats that change
  how a row reads (upcoming/stale/access-dated documents, PBM documents,
  split lines, silence-is-not-denial) are in the notes inseparable from
  the table. The full coding ships as CSV with descriptive headers.
- **Images:** none. Every result is stated in text and tables, so no
  alternative text is needed and nothing is image-only.
- **Code and data:** reproduction is one command (`./reproduce.sh`),
  standard-library Python, no network, prints every recomputed count in
  plain text, and exits non-zero with a named failure if a count
  disagrees. CSV headers are descriptive words, not codes.
- **Status and limits up front:** Preliminary status, AI-use disclosure,
  and "what this does not prove" are stated in text, not conveyed by
  color, badges, or icons.

## Residuals

- The three-column key-numbers table's document lists are long and may
  scroll horizontally on a narrow phone screen in some Markdown
  renderers. Mitigations in place: the same coding ships as CSV, and
  every aggregate count is also stated in the summary prose.
- The payer/PBM/state policy documents and FDA pages are third-party
  documents; their internal accessibility was not audited and cannot be
  fixed from this package. Verifying the arithmetic needs only the
  shipped CSV and script; verifying the coding needs the source
  documents linked per row.
