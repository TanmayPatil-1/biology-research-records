# ENCODE `preferred_default` is per-analysis, not one-per-experiment (Preliminary): in the released GRCh38 bed slice, Histone ChIP-seq returns 1.800 preferred files per dataset (79.7% of datasets have more than one), TF ChIP-seq 1.565×, DNase-seq 1.482×, GM DNase-seq 2.000× — while ATAC-seq and eCLIP are exactly 1.000×

**Status: Preliminary descriptive record. Not peer reviewed. Aggregates only. No ENCODE files downloaded and no file or accession lists redistributed. Snapshot retrieved 2026-12-30; portal counts drift.**

Licenses: code MIT ([LICENSE-MIT](LICENSE-MIT)); text, figure and aggregate results CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)); ENCODE source metadata remain under the ENCODE data use policy (see [DATA_PROVENANCE.md](DATA_PROVENANCE.md)).

## Plain summary

ENCODE is a public encyclopedia of functional-genomics experiments.
Each experiment (a "dataset") can be processed more than once; each
processing run is an "analysis", and the experiment page points to
one of them as its `default_analysis` (the current recommended
processing). Individual result files carry a flag,
`preferred_default=true`, meaning "this is the preferred file of its
kind". A natural reading — and the one bulk-download scripts often
assume — is that filtering to preferred files leaves one file per
experiment.

It does not, in the slice measured here. The flag is set **per
analysis**, so when an experiment was reprocessed, the preferred
file from the older analysis keeps its flag alongside the preferred
file from the current default analysis. In the released GRCh38 bed
(peak-file) slice on 2026-12-30, that left Histone ChIP-seq with
5,527 preferred files for 3,071 datasets (1.800×; 79.7% of datasets
have more than one preferred file), TF ChIP-seq at 1.565×, DNase-seq
at 1.482× and GM DNase-seq at exactly 2.000×, while ATAC-seq and
eCLIP were clean at exactly 1.000× (full table below; these ratios
describe only that released GRCh38 bed slice on that date, not the
whole portal).

This is per-analysis semantics, **not an ENCODE miscount**: joining
each file to its experiment's `default_analysis` recovers exactly
one file per dataset in every bed assay measured, and
100% of the excess sits outside the default analysis. The hazard is
only in file-level bulk filtering that treats preferred files as
one-per-experiment — counting them as experiments inflates totals,
pooling their peaks or averaging their signal double-weights the
affected datasets, and splitting train/test sets by file risks leaking the
same experiment across splits (leakage not measured). The extra files are reprocessed
versions, not identical copies (0 md5-identical multi-file datasets
in any assay measured), and knowingly using an older analysis's
peaks is legitimate. The fix is to keep only files whose `analyses`
include the experiment's `default_analysis`. Prior art is credited
below: heurekaskills.com already stated the non-uniqueness and the
same fix before this census; what is new here is the cross-assay
census with the clean-assay contrast.

## Key numbers (released GRCh38 bed slice, retrieved 2026-12-30)

Source: ENCODE portal metadata search (www.encodeproject.org),
aggregate census via [code/reproduce.py](code/reproduce.py). Full
aggregates: [results/results.json](results/results.json); tables:
[results/table1_bed_census.csv](results/table1_bed_census.csv),
[results/table2_bigwig_census.csv](results/table2_bigwig_census.csv),
[results/table3_partial_fixes.csv](results/table3_partial_fixes.csv).
Every number in this section carries the same scope qualifier:
released files, GRCh38 assembly, bed format unless stated, seven
assays, 2026-12-30.

| Assay (bed) | Preferred files | Datasets | Files per dataset | Datasets with >1 file | Excess files, all non-default-analysis | Excess from an archived analysis |
|---|---:|---:|---:|---:|---:|---:|
| GM DNase-seq | 92 | 46 | 2.000× | 46 (100.0%) | 46 | 46 (100.0% of excess) |
| Histone ChIP-seq | 5,527 | 3,071 | 1.800× | 2,449 (79.7%) | 2,456 | 2,324 (94.6% of excess) |
| TF ChIP-seq | 5,461 | 3,489 | 1.565× | 1,972 (56.5%) | 1,972 | 1,870 (94.8% of excess) |
| DNase-seq | 2,161 | 1,458 | 1.482× | 703 (48.2%) | 703 | 703 (100.0% of excess) |
| Mint-ChIP-seq | 988 | 987 | 1.001× | 1 (0.1%) | 1 | 0 |
| ATAC-seq | 464 | 464 | 1.000× | 0 (0.0%) | 0 | 0 |
| eCLIP | 252 | 252 | 1.000× | 0 (0.0%) | 0 | 0 |

- Exactly one in-default file per dataset, census-wide: in-default
  preferred bed files equal the dataset count exactly in all seven
  assays (e.g. Histone 3,071 files / 3,071 datasets, TF 3,489 /
  3,489), every multi-file dataset has exactly one in-default file,
  and excess within the default analysis is 0 everywhere. That is
  the evidence for "per-analysis by design", and it is also why the
  `default_analysis` join is the exact fix in this slice.
- The excess files are still file-status `released` with
  `preferred_default=true` even when their analysis is archived:
  94.6–100% of the excess in the four affected bed assays belongs
  to an archived analysis (Histone 94.6%, TF 94.8%, DNase and GM
  DNase 100%).
- Same-output-type duplication is real where it matters most:
  DNase/GM DNase excess files are all output_type `peaks`, the same
  as the in-default file (703/703 and 46/46 multi-file datasets),
  and 1,322 Histone multi-file datasets are single-output-type.
  TF excess is mostly threshold-definition mixing across analyses
  (archived `optimal IDR` 1,543 + `pseudoreplicated IDR` 266 vs
  in-default `IDR` 3,210 + `conservative` 272).
- Duplicates are reprocessed, not identical: 0 md5-identical
  multi-file datasets in any assay measured; median creation gap
  between a dataset's preferred files is 918–1,413 days in the
  affected bed assays. "Double-count" in this record always means
  double-weighting similar reprocessed peak sets or mixing
  threshold definitions, never counting the identical file twice.
- Signal files behave the same way (bigWig, same scope): TF
  5,311/3,489 (1.522×), Histone 5,453/3,071 (1.776×), DNase
  2,161/1,458 (1.482×), ATAC 1.000× — so averaging preferred
  signal bigWigs double-weights reprocessed analyses too. (9
  Histone and 1 TF bigWig datasets have no in-default preferred
  file; bed has none.)
- Assembly leg, portal-wide but same date: 45,611 of 175,445
  released preferred files (26.0%) are hg19, so a preferred-only
  filter without an assembly restriction also mixes genome builds.
  (109,927 are GRCh38; the rest are other assemblies.)

![Horizontal bar chart of released GRCh38 bed files with
preferred_default=true per dataset, by assay, ENCODE portal census
2026-12-30 (Preliminary): GM DNase 2.000x (100.0% of datasets have
more than one preferred file), Histone 1.800x (79.7%), TF 1.565x
(56.5%), DNase 1.482x (48.2%), Mint-ChIP 1.001x (0.1%), ATAC 1.000x
(0.0%), eCLIP 1.000x (0.0%). A vertical line marks 1.0, one file per
dataset. Scope: released GRCh38 bed slice only; the excess is
entirely from non-default analyses, so this is per-analysis flag
semantics, not an ENCODE miscount.](figures/fig1_files_per_dataset.png)

*Figure 1 (Preliminary). Preferred-default bed files per dataset by
assay, released GRCh38 slice, 2026-12-30. Alt text:
[figures/fig1_alt.txt](figures/fig1_alt.txt). Data:
[results/table1_bed_census.csv](results/table1_bed_census.csv).*

Text version of Figure 1 (same numbers, no image needed):
GM DNase-seq 2.000× (100.0% of datasets multi-file); Histone
ChIP-seq 1.800× (79.7%); TF ChIP-seq 1.565× (56.5%); DNase-seq
1.482× (48.2%); Mint-ChIP-seq 1.001× (0.1%); ATAC-seq 1.000× (0.0%);
eCLIP 1.000× (0.0%). 1.000× means exactly one preferred file per
dataset in this slice.

## Consequence, and which fixes actually work

Partition: TF ChIP-seq excess is mostly threshold-variant mixing
(same-output_type multi-file datasets 2/1,972), i.e. legitimate
alternative peak sets; Histone, DNase and GM DNase excess is
largely same-output_type reprocessing. Do not read the TF ratio as
duplication.

- Counting preferred files as datasets/experiments overstates the
  count by +100% (GM DNase), +80.0% (Histone), +56.5% (TF), +48.2%
  (DNase), +0% (ATAC/eCLIP) in this slice. Merging/pooling peaks or
  averaging signal double-weights affected datasets; summed
  file-size (a labelled peak-volume proxy, not a peak count) runs
  1.644× (TF), 1.854× (Histone), 1.714× (DNase), 2.384× (GM DNase),
  1.000× (ATAC) versus in-default only. Train/test splitting by
  file puts the same experiment at risk of leaking across splits
  for 48.2–79.7% of datasets in DNase/Histone (100% in GM DNase);
  leakage itself was not measured.
- Restricting output_type does not fix it: TF `IDR thresholded
  peaks` only gives 3,212 files / 3,210 datasets but drops 279
  datasets whose default is conservative/optimal; Histone
  `pseudoreplicated peaks` only is still 4,207/2,961 = 1.421×;
  DNase/GM DNase files are all `peaks`, so no help there.
- A file-level `analyses.status=released` search filter is
  near-exact but not exact: exact for DNase (1,458), GM DNase (46)
  and ATAC (464), with residual excess TF 3,591 vs 3,489 datasets
  (+102) and Histone 3,202 vs 3,071 (+131), from non-default but
  still-released analyses. Only the `default_analysis` join was
  exact in all bed assays measured (bigWig join drops 1 TF and 9
  Histone datasets from coverage). (Correction to an earlier internal
  draft: file records do carry an `analyses` pointer with status;
  the naive filter can partly self-correct, it just cannot finish
  the job.)

## Prior statements and uptake (what this does not claim)

- Prior art, credited up front: heurekaskills.com/encode/ (page
  checked 2026-11-15) already states the non-uniqueness, the
  `default_analysis` fix, a worked example (ENCSR000EGM), and the
  TF archived share 1,870/5,461 — exactly the TF archived-excess
  count above. The residue claimed here is only: the cross-assay
  census including GM DNase 2.000× and the clean ATAC/eCLIP and near-clean Mint-ChIP (988/987)
  contrast, the census-scale exactly-one-in-default proof, the
  bigWig leg, the partial-fix residuals, and the 26.0% hg19 share.
- Whether official ENCODE documentation warns about this
  prominently was **not** exhaustively audited (web search of
  encodeproject.org returned software pages; UI/help text not fully
  checked), so this record makes no docs-silence claim.
- Uptake, search-selected sample, no prevalence claimed: web and
  Europe PMC searches on 2026-12-30 (`"preferred_default" AND
  ENCODE` = 0 Europe PMC hits) found, among 5 flag-using
  lineages rechecked line-by-line, 2 naive/hedged, 1 mixed (naive
  search guidance but an explicit counted-twice warning in its
  batch-analysis guidance), and 2 disclosed/correct
  (heurekaskills; the RBP-Tar paper, F1000Research 2023, whose
  v1/v2 metadata URL combines `files.analyses.status=released`
  with `files.preferred_default=true`; v3 keeps analyses.status
  only). All naive/hedged instances were grey literature (2026
  AI-skill guides and one public code repo that averages preferred
  signal bigWigs with no analysis filter). No journal paper using the flag
  naively and no demonstrated wrong published number were found —
  "not found in this census", not "never". The census denominator
  is search-selected, so no misuse-prevalence figure is claimed.

## Data and methods

Aggregate metadata census of the public ENCODE portal search API on
2026-12-30 ([code/reproduce.py](code/reproduce.py)): for each assay
and format, all released GRCh38 `preferred_default=true` files
(accession, dataset, output_type, analyses, dates, sizes, md5 —
counted in memory, lists discarded), joined against each
experiment's `default_analysis`. No files were downloaded and no
accession lists are retained or redistributed. Portal counts drift
as ENCODE updates; on a later run compare the ratios, shares and
the exactly-one-in-default property, not the absolute totals. See
[DATA_PROVENANCE.md](DATA_PROVENANCE.md).

## Files

- [results/results.json](results/results.json) — all aggregates
  (2026-12-30 snapshot).
- [results/table1_bed_census.csv](results/table1_bed_census.csv) —
  bed census by assay (Figure 1 data).
- [results/table2_bigwig_census.csv](results/table2_bigwig_census.csv)
  — bigWig census by assay.
- [results/table3_partial_fixes.csv](results/table3_partial_fixes.csv)
  — measured partial fixes and residuals.
- [figures/fig1_files_per_dataset.png](figures/fig1_files_per_dataset.png)
  + [figures/fig1_alt.txt](figures/fig1_alt.txt).
- [code/reproduce.py](code/reproduce.py),
  [code/02_make_figure.py](code/02_make_figure.py),
  [reproduce.sh](reproduce.sh), [DATA_PROVENANCE.md](DATA_PROVENANCE.md),
  [CHANGELOG.md](CHANGELOG.md), licenses.

## Reproduce

```
bash reproduce.sh
```

One command (network access to www.encodeproject.org; needs
`requests` for the census and `matplotlib` for the figure — see
[requirements.txt](requirements.txt)). It re-queries the portal,
writes `results/reproduced-results.json` (never overwriting the
2026-12-30 snapshot in `results/results.json`), prints per-assay
files/datasets/excess, and regenerates Figure 1 from the snapshot.
Live totals will differ as the portal updates; check the ratios
(Histone bed ≈1.800× with 79.7% of datasets multi-file at snapshot
time), the clean ATAC/eCLIP 1.000× contrast, and excess-within-
default = 0.

## Caveats (inseparable from the headline)

- Scope: released GRCh38 bed slice, 7 assays, plus 4 bigWig assays,
  2026-12-30. RNA-seq, Hi-C, mouse and other assemblies/formats
  were not measured; do not generalize portal-wide. ATAC/eCLIP cleanliness and Mint-ChIP near-cleanliness (988/987) shows assay-history specificity, not portal-wide rot.
- Not an ENCODE error or miscount, and `preferred_default` was
  never shown to be an ENCODE promise of one-per-experiment;
  following `default_analysis` avoids the hazard by construction;
  experiment-page user behaviour was not measured.
  The hazard is bulk file-level filtering only.
- Excess files are reprocessed, non-identical versions (0
  md5-identical multi-file datasets); knowing use of an archived
  analysis's peaks (e.g. optimal-IDR) is legitimate.
- No misuse prevalence and no wrong published number are claimed;
  naive uptake found was grey-literature only, in a search-selected
  sample. No docs-silence claim is made (docs/UI not exhaustively
  audited).
- File-size sums are a labelled peak-volume proxy, not peak counts.

## AI disclosure

This record was produced with AI assistance (Muse, Meta) under human
direction: portal queries, census code, figure and text were
AI-generated and checked against the aggregate outputs in
[results/](results/). No outreach, contact, or spend was involved.
Verify headline numbers via `bash reproduce.sh` before citing.
Preliminary — not peer reviewed; do not cite as settled.
