# A one-character API change depends on the input

**31 December 2026 · Software reproducibility review · AI-assisted · Preliminary**

The [original record](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/gwas-catalog-plural-parameter-consumer-receipt) identified a real parameter mismatch in a public GWAS Catalog client. Two details change its interpretation. Subtracting total counts understates how many records differ in the asthma comparison. The previously simulated breast-cancer result requires the intended Catalog ID or a change to the resolver.

## 1. Compare membership directly

[API release](https://www.ebi.ac.uk/gwas/rest/api/v2/metadata) 2025-08-01, data release 2026-12-08. The [guide](https://www.ebi.ac.uk/gwas/rest/api/v2/docs) and [migration guide](https://www.ebi.ac.uk/gwas/docs/news/rest-api-v2-migration-guide) contain `show_child_traits`. The [schema](https://www.ebi.ac.uk/gwas/rest/api/v2/rest-api-doc.yaml) declares `show_child_trait`. In these tests, passing the plural as true and omitting the parameter returned identical ID sets. Supplying the singular as true changed membership.

| Term and resource | Plural | Singular | Shared | Singular only | Plural only | Net difference |
|---|---:|---:|---:|---:|---:|---:|
| Asthma associations | 3,236 | 4,150 | 3,230 | 920 | 6 | +914 |
| Breast cancer associations | 719 | 3,141 | 719 | 2,422 | 0 | +2,422 |
| Asthma studies | 305 | 372 | 305 | 67 | 0 | +67 |
| Breast cancer studies | 134 | 398 | 134 | 264 | 0 | +264 |

For asthma, **920 of 4,150 (22.17%)** associations in the singular response were absent from the plural response. All six associations unique to the plural had the queried ID in their primary trait list. Their three study accessions occur in both study sets. We do not know why the two association sets are non-nested. Do not presume either result is a ground truth set.

We traversed every page, rejecting duplicate IDs, skipped totals and changing page numbers. Associations matched by ID at page sizes 200 and 300. Studies matched by accession at sizes 200 and 137. Counts also agreed for title-case and lowercase true, and both false spellings matched omission by count. A separate free-text request returned the same ordered association IDs as the plural request for these terms.

[Documentation](documentation.csv) · [Probe counts](catalog_counts.csv) · [Membership counts](membership.csv) · [Set hashes](page_repeat.csv) · [Name comparisons](set_comparison.csv)

## 2. Replay the caller

The [pinned mapper](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/locus-to-gene-mapper-skill/scripts/map_locus_to_gene.py#L1545-L1653) defaults its public `show_child_traits` option to true and sends the plural name to the service. [The resolver](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/locus-to-gene-mapper-skill/scripts/map_locus_to_gene.py#L366-L441) introduces a separate issue. Its local-only search selected “atopic asthma” and “BRCAX breast cancer” and passed colon-form identifiers. Each produced **zero ID-query rows under either spelling**. The free-text route still returned 600 rows for each term.

With the same page size, the corresponding underscore subtype IDs returned 199 and 19 records under either spelling. The exact Catalog matches were `MONDO_0004979` and `MONDO_0007254`. Simply changing punctuation would still leave different concepts. See [identifier probes](identifier_forms.csv).

| Request | Change to caller | Asthma replacements / 25 | Breast cancer replacements / 25 |
|---|---|---:|---:|
| Name alone | Singular parameter only | 0 | 0 |
| Exact Catalog ID alone | Singular parameter only | 0 | 8 |
| Name and exact Catalog ID | Singular parameter only | 0 | 6 |
| Name alone | Exact-label experiment plus singular parameter | 0 | 6 |

Each count is the number entering a 25-element set. The script splits its default 1,200-row budget across the available routes. With name and ID, the breast-cancer contrast changes from **0 to 6 to 5 to 17** as the per-route limit changes from 500 to 600 to 800 to all available rows. Asthma gives 0, 0, 0 and 5. Some scenarios tie at the selection boundary. The name-plus-ID default breast-cancer comparison has no cutoff tie. One of its six entrants was already in the prior candidate pool. These counts describe selected identifiers, with no claim about downstream gene results, research quality, user prevalence or clinical impact.

The replay runs the original entry function through selection. It supplies public HTTP response bodies, bypasses study metadata and coordinate lookups, and stops before downstream mapping. A [second implementation](../consumer_qa/README.md) independently re-sorted cached rows without importing the mapper. Its ordered output hashes agreed on all 12 paired comparisons. Both analyses used AI assistance and shared the same source snapshot.

[Caller runs](anchor_runs.csv) · [Contrasts](anchor_contrasts.csv) · [Cap effects](cap.csv) · [Ordering hashes](cap_order.csv)

## 3. Review the proposed changes separately

- [Parameter-only patch](wire.patch) changes the outgoing key, preserving the caller's plural option, explicit false and row budget. This is the narrowest implementation change consistent with the tested API.
- [Exact-label experiment](exact-label.patch) considers imported ontology terms and requires one exact Catalog label matched to an OLS short form. The experiment checks up to five Catalog pages and the first 25 OLS hits. It falls back to free text if it cannot confirm a match. It can lose useful synonyms and changes resolver behavior. More validation is needed for ambiguous names, rare terms, conflicting explicit inputs and other ontologies. Treat this as a diagnostic prototype.

[GWASLab](https://cloufield.github.io/gwaslab-agent/GWASCatalogAPI/) and [ToolUniverse](https://zitniklab.hms.harvard.edu/ToolUniverse/_modules/tooluniverse/gwas_tool.html) already discuss parameter handling. The addition here is a pinned consumer replay and a direct membership comparison. We have no maintainer confirmation. Changes to either service can make this observation historical.

[Replay instructions and scope](REPRODUCE.md)
