# Accessibility notes — topiramate hypersensitivity label record

This record is written so that no information is available only as an
image, only as colour, or only in jargon.

## Reading order

The README opens with a plain-language summary before any table or
technical claim. Technical terms (DRESS, anaphylaxis, angioedema,
original packager, repackager, application, effective date, marker
phrase, snapshot) are defined in plain words at first use and again in
a "Words used below" list.

## Figure 1 text alternative

The figure (`figures/fig1_partitions.svg`) carries an SVG `<title>`
and `<desc>`, the README image markdown carries full alt text, the
paragraph after the figure ("Figure in words and numbers") restates
every value, and the same text is kept in
`results/figure_alt_text.txt`:

> Bar chart with five separate rows, one per label group, showing the
> share of labels carrying the new topiramate hypersensitivity warning
> wording in the 31 December 2026 snapshot. Single-ingredient
> original-packager documents: 35 of 40, 87.5 percent. Latest label per
> application: 29 of 33, 87.9 percent. Repackager documents, context
> only: 38 of 68, 55.9 percent. Phentermine/topiramate combination
> documents: 4 of 4, 100 percent. Documents effective on or after
> 6 March 2026: 34 of 37, 91.9 percent. Rows are separate groups and
> must not be added together. All counts are independently re-pulled cells (2026-12-31)
> pending an independent re-pull. Full numbers are in the Key numbers
> table and in results/table_partitions.csv.

Bars are labelled with fractions and percentages in text, not by colour
alone; the repackager context row is distinguished by its text label
("context only"), not only by shading.

## Tables

Every number in the figure also appears in the README "Key numbers"
table and in `results/table_partitions.csv`. Percentages are always
paired with their fraction (for example "35 of 40 (87.5%)") so the
denominator is never hidden. Wide tables carry a note that they may
scroll sideways on a phone and that each row should be read in full,
with its qualifiers, before quoting.

## Qualifiers travel with the numbers

The documents-only scope, the "absence is not noncompliance" limit, and
the verification status appear in the plain-language summary, the
figure alt text, the figure caption, the claim block, and the CSV/JSON
result files — not only in a limitations section at the end.

## Known gaps

- No audio or large-print version is provided; the markdown source is
  the accessible master and renders with user-controlled font sizes.
- If the figure is regenerated after verification, the SVG title/desc,
  README alt text, "figure in words" paragraph, and
  `results/figure_alt_text.txt` must all be updated in the same change.
