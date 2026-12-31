# One extra letter silently shrinks GWAS results

**Status: Preliminary — not peer reviewed.**
AI-assisted record. Counts are database records
(associations and studies), never people or patients.
No patient outcome is claimed: documents ≠ lives.

## Plain-language summary

A public genetics database (the GWAS Catalog) lets
software ask for a trait plus its narrower sub-traits —
for example, "asthma" plus specific asthma subtypes.
Its written guide spells that request with a plural
word, `show_child_traits`. The database only accepts
the singular, `show_child_trait`. The plural spelling
is silently ignored: the request succeeds, no error
appears, and only the exact trait's records come back.

A downstream script in the `openai/plugins`
repository (`map_locus_to_gene.py`, pinned below)
copies the plural spelling, with sub-traits switched
on by default, so it silently receives a smaller set
of records than intended. No claim is made about how
many people ran it. For asthma, 914 of 4,150
association records (22.0%) are not returned. For
breast cancer, 2,422 of 3,141 association records
(77.1%) are not returned —
and at the script's default settings that changes
which genetic loci it reports for breast cancer.
For asthma it does **not** change the top loci.

## Results

Verified 2026-12-30 (ET). EBI data release
2026-12-08; API release 2025-08-01.

| Trait | Plural sent (ignored) | Singular (accepted) |
|---|---|---|
| Asthma associations | 3,236 | 4,150 |
| Breast cancer associations | 719 | 3,141 |
| Asthma studies | 305 | 372 |

Records not returned from the intended,
sub-trait-inclusive set: asthma 914 of 4,150
association records (22.0%); breast cancer 2,422 of
3,141 association records (77.1%); asthma 67 of 372
study records (18.0%). Records, never people. The breast
cancer set returned under the bug (719) is smaller
than the script's own default cap of 1,200 records,
so the miss is not caused by that cap. Asking by
trait name instead (`efo_trait=asthma` → 3,236;
`efo_trait=breast cancer` → 719) returns the same
narrow sets, so that route rescues nothing.

![Bar chart with two panels. Asthma associations:
3,236 records when the plural parameter is sent and
ignored, versus 4,150 with the singular parameter.
Breast cancer associations: 719 versus 3,141.
The same numbers appear in the table above.](figure-counts.png)

*Figure: association records returned for each
spelling. The table above carries the same numbers
in text, so nothing is figure-only.*

### Does it change the answer, not just the count?

The script keeps the top 25 loci ("anchors") by
statistical strength, from at most 1,200 fetched
records. Simulating those exact defaults:

| Trait | Top-25 loci changed? |
|---|---|
| Breast cancer | **Yes** — trait-query default shape: 6 of 25 anchors differ; explicit-`efo_id` shape: 8 of 25 differ; mapped genes differ too |
| Asthma | **No** — top 25 loci and genes identical in both shapes |

So: breast cancer locus flip **yes**; asthma locus
flip **no** — do not claim one. This shows the
anchor set flips; an end-to-end final-gene-answer
flip was not separately tested. One fetch per arm;
user-supplied seed variants or phenotype terms would
change the pool.

## What is new here — and what is not

The spelling trap itself is **not** new, and this
record does not claim to have discovered it. GWASLab
already documents mapping its plural option to the
singular web parameter, and ToolUniverse documents
the singular name plus the silent ignoring of unknown
parameters. That novelty is owned by prior work.

The new unit here is the **consumer receipt**
("consumer" = a downstream script consuming the API,
not end users): one named, pinned script in one
repository shipping the plural spelling to the wire
with sub-traits default-on, producing the measured
record losses above and the breast cancer
default-settings anchor flip. No prior report of
this receipt was found in web searches on
2026-12-30; that is not proof none exists. Mirrors
of the same skill under other owners are copies,
not independent consumers. Distinct from
[`gwas-ancestry-multiplicity`](../gwas-ancestry-multiplicity/),
which audits ancestry row-N shares, not this
parameter.

## Evidence, pinned

- EBI prose guide and migration guide teach the
  plural `show_child_traits`; the machine-readable
  OpenAPI spec declares only singular
  `show_child_trait`.
  - Guide: https://www.ebi.ac.uk/gwas/rest/api/v2/docs
  - Migration guide: https://www.ebi.ac.uk/gwas/docs/news/rest-api-v2-migration-guide
  - OpenAPI: https://www.ebi.ac.uk/gwas/rest/api/v2/rest-api-doc.yaml
  - Release metadata: https://www.ebi.ac.uk/gwas/rest/api/v2/metadata
- Consumer script: `openai/plugins` repository,
  `map_locus_to_gene.py`, commit
  `e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3`,
  SHA-256
  `9844fcad187346a045712ef2975691f20028308349c9f772b5c13065248cb543`
  (79,824 bytes). Line 1554 defaults
  `show_child_traits` to on; line 1563 sends it
  verbatim as the web parameter, with no singular
  mapping anywhere in the file. The EFO resolver's
  descendants list is never turned into queries in
  `build_anchors`; the additional `efo_trait=<trait>`
  query returned the direct-only universe for both
  traits tested, so it rescues nothing there.
  Renaming to the singular is accepted within the
  tested scope — the parameter name is the whole bug
  there. Tested scope: associations for asthma
  (`MONDO_0004979`) and breast cancer
  (`MONDO_0007254`), studies for asthma.
  - https://github.com/openai/plugins
- Prior art on the trap:
  - https://cloufield.github.io/gwaslab-agent/GWASCatalogAPI/
  - https://zitniklab.hms.harvard.edu/ToolUniverse/_modules/tooluniverse/gwas_tool.html

If EBI starts accepting the plural, or fixes its
guides and the script is fixed, the live claim ends
and this record becomes historical. Re-check both
before citing the counts as current.

## Reproduce it

One command, offline (checks the pinned aggregates
in `data/aggregates.csv` and their arithmetic):

```bash
python3 reproduce.py
```

Optional live check against the public EBI API
(no account or key needed; counts may drift with
new EBI releases, and the script says so):

```bash
python3 reproduce.py --live
```

Files: `data/aggregates.csv` (the results table as data),
`figure-counts.png`, `reproduce.py`, `LICENSE`.
Aggregates only — no raw or participant-level data.

## Words used here

- **GWAS** — genome-wide association study: a study
  linking genetic variants to a trait or disease.
- **Association record** — one catalogued link
  between a variant and a trait. Not a person.
- **Child trait** — a narrower sub-type of a trait
  (for example, a specific asthma subtype).
- **Parameter** — a named setting in a web request,
  such as `show_child_trait=true`.
- **Locus / anchor** — a place in the genome; here,
  one of the script's top-25 ranked variant sites.
- **Preliminary** — checked and reproducible, but
  not peer reviewed and open to correction.

## Disclosure and license

AI-assisted research record, Preliminary, not peer
reviewed. Public data only, from the EBI GWAS
Catalog. See `LICENSE.md`: record text, table, and
figure under CC BY 4.0; `reproduce.py` under MIT.
