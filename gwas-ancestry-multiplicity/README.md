# GWAS ancestry multiplicity: a dated update audit of the 91% headline (release 2026-12-08)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed, not clinical guidance.
Prepared 2026-12-30.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.


## Plain-language summary

Update audit only, not a discovery: Corpas et al. (Cell Genomics 2025),
Cerezo et al. (Nucleic Acids Research 2025), and the GWAS Diversity
Monitor already state the double-counting and UK Biobank decomposition.
This record updates magnitudes on the 2026-12-08 Catalog release (same
release as an earlier internal pull; independently re-pulled and rerun
exact) with a denominator ladder and sole-vs-shared cohort attribution.

**91.37%** is the European exact-label share of **summed initial-stage
row-N = 21,263,151,266 — not people** — with UK Biobank studies at
**71.7-79.0% of that sum** depending on attribution (sole cohort 71.65%,
fractional 74.08%, whole-study token 79.03%), in the same sentence,
always. European over-representation is real on every denominator;
91.37% is the most extreme denominator available.

## Key numbers

| Denominator | European share |
|---|---|
| Summed row-N exact "European" (21.263B, not people) | 91.37% |
| Summed fractional / any-European | 91.70% / 92.46% |
| Excluding UK-any recruitment rows | 62.69% |
| Excluding UKB-token studies | 67.55% |
| Studies European-only (164,187/247,771) | 66.27% |
| Publications European-only | 51.49% |

Excluding UK-any rows (62.69%) removes more than excluding UKB-token
studies (67.55%) because UK recruitment includes non-UKB cohorts and
multi-country rows. Top-1 publication is a single 2026 deposit of 15,308
UKB studies = 31.87% of summed row-N; removing it still leaves about
87.8% summed European. Study-level European-only share was flat
2020-22 to 2023-26 (+0.17pp) while absolute non-European studies grew;
no trend claim beyond that, with batch-deposit caveat. UKB token set is
slightly conservative (UKB-PPP etc. excluded, at most 0.66pp).

![Bar chart of European share by denominator in GWAS Catalog release 2026-12-08: 91.37 percent of summed initial-stage row-N of 21.263 billion (not people), 62.69 percent excluding UK-recruited rows, 66.27 percent of studies European-only, and 51.49 percent of publications European-only. UK Biobank studies are 71.7 to 79.0 percent of summed row-N depending on attribution.](figures/fig1_denominator_ladder.png)

*Figure: Bar chart of European share by denominator in GWAS Catalog release 2026-12-08: 91.37 percent of summed initial-stage row-N of 21.263 billion (not people), 62.69 percent excluding UK-recruited rows, 66.27 percent of studies European-only, and 51.49 percent of publications European-only. UK Biobank studies are 71.7 to 79.0 percent of summed row-N depending on attribution.*

## Methods in brief

Fresh Catalog pull, md5-matched snapshot, independent from-scratch rerun
exact to the digit. Delta vs prior art: current-release magnitudes,
denominator ladder, sole/shared/fractional UKB attribution.

## Limits

Catalog is not all GWAS (curation prioritisation); ancestry labels are
broad descriptors; pre-2020 cohort annotation is sparse; publication
date is not data generation. Never quote 91.37% without the summed
denominator and UKB share; never quote 66.27% as "only" — the range
across denominators is 51-92%.

## Reproduce (one command)

`bash reproduce.sh` (downloads public Catalog files to a temp dir;
`latest` drifts — audited release 2026-12-08, md5s in DATA_PROVENANCE.md).

## AI-use disclosure

Analysis and drafting were AI-assisted (Muse agents directed by Tanmay
Patil), with independent rerun, claims/novelty audit, accessibility audit,
and adversarial check before publication. Responsibility is Tanmay Patil's.
Preliminary, not peer reviewed.

## License

Code: MIT (LICENSE-MIT). Written notes, figures, and derived aggregate
results: CC BY 4.0 (LICENSE-CC-BY-4.0). Source data are not relicensed;
see DATA_PROVENANCE.md.

## How to cite

Patil, T. (2026). This record [Preliminary, not peer-reviewed; AI-assisted].
Biology Research Records, GitHub repository
https://github.com/TanmayPatil-1/biology-research-records (cite the commit
you read).
