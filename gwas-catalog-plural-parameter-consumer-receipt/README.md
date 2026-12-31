# One extra letter silently shrinks GWAS results

**Preliminary review · 31 December 2026 · AI-assisted · No outside review**

The original [30 December record](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/gwas-catalog-plural-parameter-consumer-receipt) reported the correct total counts. Comparing every returned identifier and running the pinned software changes two conclusions.

- **Membership.** For asthma associations the net increase of 914 consists of 920 records added and six removed. That leaves 920 of 4,150 (22.17%) from the singular response absent from the plural response.
- **Default behavior.** With only “breast cancer” as input, the spelling change alone replaces zero selections. The six-of-25 result requires the intended Catalog identifier as well. A second problem in name matching had been masked by the simulation.

[Read the full test, all tables, source receipts and two isolated local patches](review/gwas/README.md).

## What differs

The [GWAS Catalog guide](https://www.ebi.ac.uk/gwas/rest/api/v2/docs) shows `show_child_traits`. Its [OpenAPI document](https://www.ebi.ac.uk/gwas/rest/api/v2/rest-api-doc.yaml) declares `show_child_trait`. The former returned the same identifiers as omission for the four comparisons below. The latter requests expansion to child traits. There is no implication that larger results are always preferable.

| Record set | Plural | Singular | In singular only | In plural only |
|---|---:|---:|---:|---:|
| Asthma associations | 3,236 | 4,150 | 920 | 6 |
| Breast cancer associations | 719 | 3,141 | 2,422 | 0 |
| Asthma studies | 305 | 372 | 67 | 0 |
| Breast cancer studies | 134 | 398 | 264 | 0 |

![Original totals for the two association comparisons. Asthma 3,236 and 4,150. Breast cancer 719 and 3,141.](figure-counts.png)

The original figure compares totals. Use [the set comparison](review/gwas/membership.csv) to measure turnover. All numbers are database records. These tests say nothing about individual people, how often the script was used or clinical impact.

## What changes for a user of this software?

The pinned mapper has separate routes for free text and an identifier. At its default 1,200-row cap it uses up to 600 rows per route when both are present. For the two unmodified name-only calls, the identifier route returned no rows. The user still gets candidates from the free-text route.

With the intended breast-cancer identifier, the singular parameter replaced six of 25 initial selections when text was also supplied and eight with the identifier alone. Neither comparison changed a selection for asthma at the default caps. Both changed at larger caps. The replay stopped before downstream mapping. See [sensitivity to row limits](review/consumer_qa/README.md).

## How to check this record

With Python 3.11 or later, run `python reproduce.py` for an offline check of the published aggregates. Use `python reproduce.py --live` to recheck the total counts at EBI. Live totals alone cannot verify membership. [Full reproduction](review/gwas/REPRODUCE.md) includes the pagination checks and caller replay. Data release 2026-12-08, API release 2025-08-01. The code, guides and services can change.

GWASLab and ToolUniverse previously described the parameter issue. This review adds tests of one caller on two terms. No priority or clinical claim is made. Original [license](LICENSE.md) and repository terms apply. Third-party materials retain their own terms.
