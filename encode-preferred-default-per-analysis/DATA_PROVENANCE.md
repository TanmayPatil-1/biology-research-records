# Data provenance and licenses

## Source (retrieved 2026-12-30)

- ENCODE Project portal, public metadata search API:
  https://www.encodeproject.org/search/ (type=File / type=Experiment,
  format=json). Aggregate census only: released, GRCh38,
  preferred_default=true files in 7 bed assays (TF ChIP-seq, Histone
  ChIP-seq, DNase-seq, ATAC-seq, Mint-ChIP-seq, eCLIP, GM DNase-seq)
  and 4 bigWig assays (TF, Histone, DNase, ATAC), joined in memory
  against each experiment's default_analysis. No files downloaded;
  no accession lists retained or redistributed.
  - Snapshot: retrieved 2026-12-30 (results/results.json). Portal
    counts drift as ENCODE updates, so a later reproduce run will
    show different absolute totals; the ratios, multi-file shares
    (e.g. Histone 79.7% at snapshot time) and the
    exactly-one-in-default / excess-within-default=0 properties are
    the claim.
  - Portal-wide totals in the same snapshot: 175,445 released
    preferred files, of which 45,611 hg19 (26.0%) and 109,927 GRCh38.
- Prior statement credited: heurekaskills.com/encode/ (page checked
  2026-11-15) — non-uniqueness, default_analysis fix, worked example
  ENCSR000EGM, TF archived share 1,870/5,461.
- Uptake census (2026-12-30, search-selected, no prevalence claimed):
  web search plus Europe PMC ("preferred_default" AND ENCODE = 0
  hits); 5 naive/hedged grey-literature lineages, 2 correct
  (heurekaskills; RBP-Tar, F1000Research 2023). Official ENCODE
  docs/UI were not exhaustively audited; no docs-silence claim.

## License / terms

ENCODE data are released under the ENCODE data use policy; source
metadata remain under those terms and are not relicensed here.
Attribution: ENCODE Project Consortium, www.encodeproject.org.

This package redistributes only aggregate counts computed from the
public API, plus original code and text. No row-level records or
accession lists are included. Code is MIT (LICENSE-MIT); text,
figure, and derived aggregate tables are CC BY 4.0
(LICENSE-CC-BY-4.0).

## Processing provenance

code/reproduce.py queries the file and experiment metadata above,
classifies each preferred file as in-default (its analyses include
the experiment's default_analysis) or excess, and writes aggregate
JSON to results/reproduced-results.json. results/results.json is
that output for 2026-12-30. Tables in results/ are mechanical
reshapes of those aggregates (percentages computed from counts;
Histone multi-file share 2,449/3,071 = 79.7%). Figure 1 plots the
bed files-per-dataset ratios from the same snapshot
(code/02_make_figure.py, offline).
