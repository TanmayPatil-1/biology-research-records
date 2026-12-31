# Accessibility notes — acetylcysteine IV overdosage label residue record

This record is written so that no information is available only as an
image, only as colour, or only in jargon.

## Reading order

The README opens with a plain-language summary before any table or
technical claim. Technical terms (IV, anaphylaxis, cerebral edema,
hemolytic-uremic syndrome/HUS, application, NDA/ANDA, effective date,
marker, snapshot/freeze, original packager, Recent Major Changes,
rescue check, selective propagation) are defined in plain words at
first use and again in a "Words used below" list. Qualifiers
(lag not noncompliance, listed not shipped, documents not lives,
stale-label exclusion, small denominator, freeze date) sit directly
with the headline numbers in the plain summary, the Key numbers
section, the figure alt text and caption, the claim block, and the
CSV/JSON files — not only in a limitations section at the end.

## Figure 1 text alternative

The figure (`figures/fig1_partitions.svg`) carries an SVG `<title>`
and `<desc>`, the README image markdown carries full alt text, the
paragraph after the figure ("Figure in words and numbers") restates
every value, and the same text is kept in
`results/figure_alt_text.txt`. Bars are labelled with fractions and
percentages in text, not by colour alone; the stale-label exclusion
and the 2-application headline residue are stated in the row labels
themselves, not only in shading or a footnote.

## Tables

Every number in the figure also appears in the README "Key numbers"
table and in `results/table_partitions.csv`. Percentages are always
paired with their fraction (for example "3 of 13 (23.1%)") so the
denominator is never hidden. The wide table carries a note that it
may scroll sideways on a phone and that each row should be read in
full, with its qualifiers, before quoting. The 13-document census
(`results/table_census_13.csv`) is a plain CSV readable by screen
readers and spreadsheet software; all 13 documents are identified
by application, labeler, effective date, and set ID.

## Mobile readability

Short paragraphs, descriptive headings with a linked contents list,
no information carried only by layout, and tables kept to three
columns in the README. The markdown source is the accessible master
and renders with user-controlled font sizes.

## Known gaps

- No audio or large-print version is provided.
- If the figure is regenerated after verification, the SVG
  title/desc, README alt text, "figure in words" paragraph, and
  `results/figure_alt_text.txt` must all be updated in the same
  change.
