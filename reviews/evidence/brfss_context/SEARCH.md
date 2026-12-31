# Search record

**31 December 2026 UTC.** This was a targeted, post hoc screen. The existing analysis and the direction of the findings were known.

Europe PMC returned 33 rows across 16 queries, including an index-paper lookup. There were 32 unique source/identifier pairs. A preprint and a published paper can have distinct identifiers. All returned titles were screened, with selective review of abstracts and primary texts. [Varghese et al.](https://doi.org/10.1002/oby.70141) cover the same calendar window with health records and retail kiosks. [Assari et al.](https://doi.org/10.20944/preprints202611.2984.v1) analyze 2025 rural–urban differences in a preprint. Neither abstract answered the two-wave comparison.

[Initial queries](queries.csv) · [Returned records](hits.csv) · [Follow-up queries](extra_queries.csv) · [Returned records](extra_hits.csv)

The [OpenAlex citing-work query](chain.csv) for Iachan et al. returned 106 records. We screened the [31 titles](citations.csv) matching the explicit terms in [cited.py](cited.py). This is the filtered query count. The [metadata lookup](https://api.openalex.org/works/https://doi.org/10.1186/s12874-016-0255-7?select=id,title,cited_by_count) displayed 114 citations. These two counts differed, so this cannot be treated as a complete reference chain.

[Primary references](primary.csv) include source URLs and byte hashes. The [four CDC PDFs](cdc.csv) matched on two retrievals. Some Europe PMC full texts timed out. For the cholesterol study, the CDC article supplied the methods. Indexing delays, alternate terminology, non-indexed state analyses, meeting abstracts and unpublished work remain important gaps for such recent surveys. No formal systematic review or external peer review has occurred.

Run `python -B verify.py` for [offline checks](checked.txt). This verifies keys, expressions, counts and source references. It cannot independently verify a novelty claim. To repeat the queries in a fresh directory, use Python 3.10 or newer with network access.

```sh
W="$(mktemp -d)"
python -B bibliog.py --out "$W"
python -B followup.py --out "$W"
python -B cited.py --out "$W"
python -B record.py --out "$W"
```

Live responses can change. A response hash identifies a retrieval rather than a stable publication version. Review changed hits individually. The scripts retrieve one result page per query. Each screen on this date returned all entries counted by its query within that page.
