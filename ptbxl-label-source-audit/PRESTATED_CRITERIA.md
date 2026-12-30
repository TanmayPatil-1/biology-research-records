# Pre-stated criteria — PTB-XL label-source audit

Written 2026-12-29 before distributional analysis; at that point only the
metadata file head and the published 73.7% / 26.3% validated split had
been seen.

Exposure: `validated_by_human = False` ("potentially only automatically
annotated", conservative per Wagner et al. 2020) vs `True`.

Worth reporting as a record if ANY of:

- (a) ≥1 diagnostic superclass prevalence differs ≥5 pp crude AND ≥3 pp
  within site/device/era strata pooled; OR
- (b) label-count or uncertainty (any likelihood 0 < l < 100, or mean
  likelihood among > 0) differs materially (≥0.3 labels or ≥10 pp
  uncertain); OR
- (c) age/sex/site/device composition differs materially (age ≥3 y,
  sex ≥5 pp, site/device Cramér's V ≥ 0.10) in a way that confounds
  benchmark comparisons; OR
- (d) fold structure creates train/test label-quality asymmetry that
  standard random-split papers ignore (descriptive, already known by
  design — counts only as supporting evidence, not sole novelty).

Kill if: all superclass differences <2 pp after stratification AND
composition differences trivial AND uncertainty similar.

Effect sizes + 95% CIs primary; p-values secondary. Patient clustering
noted; record-level CIs reported, with patient-cluster bootstrap as the
planned final check.

## Outcome against these criteria

The crude component of (a) was met (NORM −19.6 pp, MI +13.0 pp) and
(c) composition passed (female −19.8 pp; site V = 0.72, device
V = 0.96); (b) failed (label count and uncertainty near-identical).
Kill rule not triggered. However, (a) as written also required
≥3 pp within site/device/era strata, and that stratified component
is degenerate — the not-certainly-validated stratum is a single
site/device — so (a) was not cleanly passed as written; the record
passes on (c) composition alone under the ANY-of rule, and "passed
(a)" should not be quoted without this sentence. The defensible
headline is confounding/domain shift, not label error. See README.
