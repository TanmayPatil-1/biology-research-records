# Accessibility audit — eucast-fda-breakpoint-band staging package

[Back to record README](README.md)

**Status: Preliminary** record; this audit covers the staged package
only (README, CHANGELOG, CSV data, reproduction script, licenses),
checked 2026-12-30. Verdict: **pass with two noted residuals** (wide
key-numbers table on narrow screens; source pages are third-party
documents whose accessibility is outside this package).

## Checks run

- **Heading structure:** one level-1 heading (the title) in README, then
  level-2 sections; no skipped heading levels in README or CHANGELOG, so
  screen-reader heading navigation follows the reading order. A contents
  list with descriptive anchor links sits near the top.
- **Plain language first:** the plain-language summary precedes all
  methods detail. Headline numbers are given as counts with denominators
  (for example 26/2,679) before percentages, and the collated-histogram,
  not-US-clinical, deliberate-difference, and flip-is-not-treatment
  qualifiers appear in the summary itself, not only in limitations.
- **Jargon defined:** MIC, breakpoint, S/I/R (including FDA intermediate
  versus EUCAST "susceptible, increased exposure"), EUCAST, FDA-recognized
  and FDA-identified criteria, STIC, CLSI, SDD, ATU, ECOFF,
  Enterobacterales, and observation are defined in "Words used below" and
  expanded at first use. Species names are italicised.
- **Link text:** every link names its destination (species distribution
  pages, breakpoint tables, FDA rationale and STIC pages, prior-work
  articles); no "here" or bare-URL link text in prose. Retrieval dates
  accompany the source links.
- **Tables:** the key-numbers table has a header row with plain column
  names; no merged cells and no color-only meaning. Caveats that change
  how a row reads (ATU 16, bracketed aminoglycoside breakpoints, small
  cefiderocol numerator) are stated in the table or its inseparable
  notes, not only later in the text. The same five cells ship as a CSV
  with descriptive headers for spreadsheet or data-tool use. No pooled
  row is included anywhere.
- **Images:** none. Every result is stated in text and tables, so no
  alternative text is needed and nothing is image-only.
- **Code and data:** reproduction is one command (`./reproduce.sh`),
  standard-library Python, no network, prints every recomputed value in
  plain text, and exits non-zero with a named failure if a value
  disagrees. CSV headers are descriptive words, not codes.
- **Status and limits up front:** Preliminary status, AI-use disclosure,
  and "what this does not prove" are stated in text, not conveyed by
  color, badges, or icons.

## Residuals

- The six-column key-numbers table is wide and will scroll horizontally
  on a narrow phone screen in most Markdown renderers. Mitigations in
  place: the same data ship as CSV, and every aggregate result is also
  stated in the summary prose, so no finding requires reading the wide
  table.
- The EUCAST and FDA source pages are third-party documents; their
  internal accessibility (tagged headings, reading order) was not audited
  and cannot be fixed from this package. All numbers needed to check the
  record's arithmetic are in the shipped script and CSV, so verifying the
  arithmetic does not require reading the source pages; verifying the
  transcription does.
