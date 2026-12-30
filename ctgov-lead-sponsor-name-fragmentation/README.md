# ClinicalTrials.gov lead-sponsor names: historical fragmentation in all-time raw-name tables — no public registry/AACT sponsor entity identifier

- **Status: Preliminary** — not peer-reviewed, not clinical guidance.
- **Snapshot frozen 2026-12-30.** The registry is live; later reruns will drift.
- **Scope lock:** this is about *all-time* raw-name grouping inheriting
  historical and subsidiary naming. Current naming is largely consolidated:
  the within-2024 control below is flat, and the headline Novartis split is
  overwhelmingly pre-2015. This is a known problem with paid and do-it-yourself
  normalization fixes; no novelty or priority claim is made. Inconsistency in
  name strings is not misconduct by any sponsor, and a corporate-group rollup
  is an analyst's choice, never the registry's claim.

## Plain-language summary

ClinicalTrials.gov records a lead sponsor as a free-text name plus a coarse
agency class. There is no public registry/AACT sponsor entity identifier to
group by (canonical identifiers exist only in proprietary downstream
products). Grouping all-time trials by the raw name string therefore splits
some corporate groups across name variants accumulated over the registry's
life. The cleanest quantified case is Novartis: "Novartis Pharmaceuticals"
2,735 lead-sponsor studies plus "Novartis" 714 gives a named-fragment
subtotal of 3,449, so the largest fragment is 79.3% of that subtotal (other
Novartis variants exist — a search for "Novartis" returns 3,646 — so the
largest fragment is at most 75.0% of that wider search universe). By era,
the non-"Pharmaceuticals" fragment was 51.8% of dated Novartis-group starts
before 2010, 2.1% in 2024, and 0% in 2025–26: the split is historical, and
all-time league tables are where it still bites. A live blog league table
does split the two Novartis names into separate ranked records (below).

## Caveats, inseparable from every number

- **Historical scope.** Fragment shares are all-time. The within-2024
  control (interventional studies starting 2024, n=30,933) found 8,562
  distinct raw lead-sponsor names versus about 8,552–8,556 under
  suffix/pharma-word normalization (rule-dependent), with the industry
  top-12 identical raw versus normalized. Current registration practice
  shows essentially no measurable fragmentation under that normalization.
- **Rollup is a choice.** "Novartis Pharmaceuticals" is a US subsidiary and
  "Novartis" the generic group name; the 3,449 subtotal is a corporate-group
  rollup, not a same-legal-entity count. Subsidiary and historical rollups
  in the sensitivity table are labelled as such and are excluded from the
  headline finding.
- **Shares are named-fragment-conditional.** Every percentage is of the
  named-fragment subtotal listed, a lower-bound cluster; other variants
  exist.
- **53,398 distinct raw names is context, not a fragmentation magnitude.**
  Across 618,020 studies (missing lead-sponsor name: 0; including 994
  "[Redacted]"), most distinct names are legitimately distinct sponsors
  worldwide. No true-entity denominator is estimated here.
- **Search counts are not exact counts.** Essie `AREA[LeadSponsorName]"X"`
  counts expand the search term into longer names, including subsidiaries;
  they are upper-bound-style universes, not exact-name fragments.
- **Known and vendor-solved.** Sponsor-name normalization is a documented,
  marketed fix (below). Serious pipelines already normalize; the cost falls
  on raw-name tables.

## Headline finding: Novartis group-name split, by era

Exact-name counts, all-time, frozen 2026-12-30, independently rerun with
zero drift on the same day:

| Exact lead-sponsor name | Studies |
|---|---:|
| Novartis Pharmaceuticals | 2,735 |
| Novartis | 714 |
| Named-fragment subtotal (lower bound) | 3,449 |
| Search universe "Novartis" (term expansion) | 3,646 |

Largest fragment: 79.3% of the named subtotal; at most 75.0% of the search
universe. No rank comparison against other sponsors is claimed: applying
rollup to one sponsor and not others would be asymmetric (for scale, a
symmetric Pfizer rollup below stays ahead of the Novartis subtotal).

Era split by start date (search-term bands; dated studies only, so band
sums are below totals). "Novartis, not Pharmaceuticals" is the exact
"Novartis" name plus other Novartis variants (911 dated-band total):

| Era | Novartis Pharmaceuticals | Novartis, not Pharmaceuticals | Fragment share |
|---|---:|---:|---:|
| Before 2010 | 658 | 708 | 51.8% |
| 2010–14 | 756 | 155 | 17.0% |
| 2015–19 | 470 | 22 | 4.5% |
| 2020–24 | 580 | 19 | 3.2% |
| 2025–26 | 216 | 0 | 0% |
| 2024 only | 94 | 2 | 2.1% |

![Bar chart of the Novartis non-Pharmaceuticals fragment share by start era: 51.8 percent before 2010, 17.0 percent in 2010 to 2014, 4.5 percent in 2015 to 2019, 3.2 percent in 2020 to 2024, and 0 percent in 2025 to 2026. The era table above gives the same values.](figures/figure1.png)

Clean controls show fragmentation is sponsor-specific, not universal:
"Bayer" exact 1,681 equals its search count 1,681; "Boehringer Ingelheim"
2,311 equals 2,311; "AstraZeneca" exact 3,519 versus search 3,522.

A current-era residual is name *collision*, not splitting: searching
"Merck" returns 2,772 studies mixing Merck Sharp & Dohme (phrase count
2,204; exact "Merck Sharp & Dohme LLC" 2,172) with the unrelated Merck
KGaA (345) and other Merck strings (223), while "EMD Serono" (179, Merck
KGaA's US arm) is missed entirely. In 2025–26 starts the mix persists:
183 = 165 + 11 + 7. A smaller residual: exact-name "GSK" is 0 studies; the
"GSK" search count 137 comes from subsidiary strings such as "Stiefel, a
GSK Company", beside "GlaxoSmithKline" exact 3,664.

## Sensitivity: subsidiary, historical, and affiliation rollups

These clusters are **not** the headline finding. Each is an explicitly
labelled analyst rollup choice; shares are of the named subtotal.

| Rollup (type) | Exact fragments | Subtotal | Largest share |
|---|---|---:|---:|
| Roche group (subsidiary: Genentech wholly owned since 2009) | Hoffmann-La Roche 2,109 + Genentech, Inc. 527 | 2,636 | 80.0% |
| Johnson & Johnson R&D (rename pair, subsidiary units) | Janssen Research & Development, LLC 937 + Johnson & Johnson Pharmaceutical Research & Development, L.L.C. 465 | 1,402 | 66.8% |
| Pfizer + Wyeth (current subsidiary string) | Pfizer 3,347 + "Wyeth is now a wholly owned subsidiary of Pfizer" 484 | 3,831 | 87.4% |
| Pfizer historical-origin (adds now-independent Viatris lineage) | 3,831 + "Pfizer's Upjohn has merged with Mylan to form Viatris Inc." 434 | 4,265 | 78.5% |
| Vanderbilt (affiliation rollup of legally separate entities since 2016) | Vanderbilt University Medical Center 845 + Vanderbilt University 523 | 1,368 | 61.8% |

Notes that must travel with this table: the Upjohn/Viatris 434 are
historical-origin only — Viatris is independent of Pfizer today, and at
least one practitioner convention says they should not count for Pfizer.
The Wyeth and Upjohn strings are extinct in recent starts (Wyeth 98.7%
pre-2010, none since 2015; Upjohn 97.4% pre-2015). Vanderbilt University
Medical Center and Vanderbilt University are legally and financially
separate since April 2016, so that row merges distinct entities by
affiliation. The Janssen search universe is 1,745, well above the
1,402 named subtotal, so that cluster is far from complete.

## Search-term expansion gaps (upper bounds, not fragments)

| Search term | Search count | Exact-name comparison |
|---|---:|---:|
| Sanofi | 2,351 | "Sanofi" 1,576 |
| Astellas | 943 | "Astellas Pharma Inc" 525 |
| AbbVie | 1,213 | exact AbbVie-name count 990 |
| Janssen | 1,745 | Janssen R&D, LLC 937 |
| GSK | 137 | exact "GSK" 0; "GlaxoSmithKline" 3,664 |

These gaps sweep in subsidiaries and subunits by design; they bound the
variant universe, they do not measure exact-name fragmentation.

## Hand coding and second coder

Sixty sponsor name pairs/clusters/controls drawn from the top-250 exact
names and search counts were hand-coded as same-entity variant (SAME),
subsidiary/subunit (SUB), historical acquisition/spin-off (HIST),
legitimately distinct (DISTINCT), or search collision (COLLISION); see
[HAND.md](HAND.md). Categories in the original pass were not mutually
exclusive and included clean controls. An independent second coder,
applying a present-day legal-identity rule, agreed on 50/60 = 83.3%
(Cohen's kappa 0.78; all disagreements at category boundaries, none
SAME-versus-DISTINCT). Corrected second-coder counts: SAME 12, SUB 14,
HIST 7, DISTINCT 23, COLLISION 4. Trial-weighted check: of 3,147
non-largest-fragment trials in the five quantified clusters, at most
957 (30.4%; Vanderbilt 523 + Upjohn/Viatris 434) are legitimately
distinct under a corporate-group rollup definition — below the
pre-stated 40% kill threshold. If "distinct" instead means separate
legal entity including subsidiaries, the share would be 47.2%; the
rollup definition is therefore stated wherever these clusters appear.
The 60 items are a convenience set, not a random sample; agreement
statistics describe this set only.

## Documented uptake and prior work (credit, not novelty)

- **ConductScience companies table** (blog league table, data 13 Nov
  2026): ranks "Novartis Pharmaceuticals" 5th (2,718 lead-sponsor
  trials) and "Novartis" 13th (714) as separate records, ranked by total
  lead-plus-collaborator trials, under a disclosed one-record-per-name
  design. This is the live raw-name consequence, described as such — a
  disclosed design choice in a blog table, not a peer-reviewed error.
  https://conductscience.org/library/companies
- **Keezhupalat et al. 2016** (PLoS ONE): 12,823 unique
  sponsor/collaborator names over 69,160 drug trials received
  2005–Jan 2014, already listing "Novartis" (2,487) and "Novartis
  Pharmaceuticals" (1,439) as separate corporates; fragment dominance
  has since flipped. https://pmc.ncbi.nlm.nih.gov/articles/PMC4757412/
- **ClinLit (8 Nov 2026)**: "Sponsors appear under many names, and no
  public table links them to a parent company", including the Merck
  collision and the Upjohn/Viatris trap.
  https://clinlit.com/blog/how-to-build-a-pharma-company-rd-profile/
- **Miron et al. 2020** on obstacles to reusing ClinicalTrials.gov
  metadata, including free-text fields.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7749162/
- **Fixes exist**: Element Data maps name variants to a single
  proprietary identifier (vendor marketing; its illustrative Pfizer
  spellings are not registry counts —
  https://elementdata.io/blog/normalized-clinical-trial-sponsor-data/);
  Drybench groups variants by its own sponsor table
  (https://www.drybench.com/methods/pipeline); trialticker resolves
  names against GLEIF/ROR/OpenAlex itself
  (https://www.trialticker.com/methodology/data-sources).
- A partially normalized industry top-15 (PharmaDossier, June 2026
  extract) still leaves its single "Novartis" row unmerged; it is not
  a raw-name table and is not used as uptake evidence here.

Delta within this record series: no other record covers sponsor
name-entity identity. `certain-agreements` analyses sponsors by agency
class, not name; `cgm-identity-fragmentation` is a different domain
(device reporting). See the [collection index](../README.md).

## Methods

- Exact-name counts, distinct-name count, and missing count from the
  ClinicalTrials.gov API v2 stats field-values endpoint for
  `LeadSponsorName`, frozen 2026-12-30; schema check confirms
  `leadSponsor` carries name and agency class only, and AACT sponsor
  tables are name-keyed with agency class and lead/collaborator role.
- Search counts from Essie `AREA[LeadSponsorName]"X"` queries; era bands
  add `AREA[StartDate]RANGE[...]` (dated studies only).
- Within-2024 control: interventional studies starting 2024 (n=30,933),
  distinct raw names versus a suffix/pharma-word normalization; the
  normalized distinct count is rule-dependent (about 8,552–8,556) and
  is reported as a range, with the industry top-12 identical either way.
- Independent rerun on 2026-12-30 reproduced every headline cell
  exactly (zero drift, same-day snapshot), including the distinct-name
  count, cluster fragments, search counts, clean controls, and the
  within-2024 cohort size and raw distinct count.
- Aggregates only; no study-level data are redistributed.

## Reproduce

From this directory, with Python 3 and network access (standard library
only; see [requirements.txt](requirements.txt)):

```bash
python3 reproduce.py
```

It prints the census aggregates as JSON and writes no files. Compare
with the frozen [aggregates.json](aggregates.json) and
[aggregates_deepen.json](aggregates_deepen.json); drift after
2026-12-30 is expected as the registry grows. The script fails loudly
if a named cluster fragment is absent from the exact-name census,
rather than silently dropping it.

## Limitations and what would change the verdict

- No registry-wide estimate of trials affected by fragmentation, and no
  true-entity denominator; quantified clusters are hand-picked large
  sponsors, so shares do not generalize.
- Hand coding is two AI coders on a convenience set; a human coder and
  a random-sample design are owed before any stronger status.
- Era bands use search-term universes and dated studies only.
- If a public registry/AACT canonical sponsor identifier appears and
  league tables adopt it, the consequence claim expires; the historical
  counts would remain as a dated snapshot.
- Settled status would additionally require a later-vintage rerun,
  human second coding, and external review. None is claimed here.

## Files

- [README.md](README.md) — this record.
- [HAND.md](HAND.md) — hand-coding passes and disagreements.
- [aggregates.json](aggregates.json) — frozen census aggregates.
- [aggregates_deepen.json](aggregates_deepen.json) — era bands, Merck
  collision, within-2024 control, second-coder summary.
- [reproduce.py](reproduce.py) — one-command reproduction.
- [figures/figure1.png](figures/figure1.png) and
  [figures/figure1_alt.txt](figures/figure1_alt.txt) — era chart with
  alt text; the era table above is its text equivalent.
- [CHANGELOG.md](CHANGELOG.md), [requirements.txt](requirements.txt),
  [LICENSE-MIT](LICENSE-MIT), [LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0).

## Disclosure and license

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including the hand coding and second coding; not
peer-reviewed and not clinical guidance. Code is MIT-licensed; written
notes, figures, and derived aggregate results are CC BY 4.0. Registry
data are from ClinicalTrials.gov (US National Library of Medicine);
cite the commit you read.
