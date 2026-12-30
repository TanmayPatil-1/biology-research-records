# Retracted-in-2023 RCTs in later systematic reviews: pooled, excluded, or merely cited?

[← Biology Research Records index](../README.md)

**Status: Preliminary — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance. No first/discovery/priority claim.
No claim of fraud or intent against any author; inclusion in a review is not
proof the review's conclusions would change if the trial were removed, and no
re-analysis of any review's pooled estimate was done here.**

## Plain-language summary

In 2023 an unusually large number of randomized trials were retracted. Of
those, 66 retracted trials were cited 114 times by systematic reviews,
meta-analyses, or guidelines in 2024–2026. This record read the open full
text of the citing papers: 66 of the 114 citing pairs (57.9%) were codable.

After independent second-coding of every pair first coded as pooled,
**29 of 66 codable pairs (43.9%) included the retracted trial in the review's
included-studies set/synthesis**. In **13 of 66 (19.7%)** the review's
literature search was dated *after* the retraction notice and the retraction
was not acknowledged in the article text (12 with no mention at all; 1 where
"retracted" appeared only in the cited reference's title) — the trial was
included as if nothing had happened. In 14 pooled cases the search predated
the retraction, so the authors could not have known when they searched
(although a recheck before submission would have caught it), and for 2 pooled
cases the search date could not be determined. Where reviews excluded
retracted trials (15/66), they usually said so explicitly. All guideline
citations lacked open full text and could not be coded, so nothing here is a
claim about guidelines.

![Bar chart of roles among 66 codable pairs: pooled/included 29 (43.9%), excluded 15 (22.7%), cited only 15 (22.7%), unclear 7 (10.6%).](figures/roles.png)

## Exact claim

Among 66 codable citing pairs (open full text) linking 2023-retracted RCTs to
2024–2026 systematic reviews/meta-analyses, 29 (43.9%, Wilson 95% 32.6–55.9)
included the retracted trial; 13 (19.7%, 11.9–30.8) included it with a
literature search dated after the retraction notice and no acknowledgement of
the retraction in the article text. Over all 114 pairs the flagged share is
bounded at 11.4%–53.5% (13/114 to 61/114) because 48 pairs were uncodable.

## Results table

| Measure | k/n | % (Wilson 95%) |
|---|---:|---:|
| Codable full text | 66/114 | 57.9 |
| Pooled/included of codable | 29/66 | 43.9 (32.6–55.9) |
| Excluded of codable | 15/66 | 22.7 (14.3–34.2) |
| Cited only of codable | 15/66 | 22.7 (14.3–34.2) |
| Unclear of codable | 7/66 | 10.6 |
| **Pooled + no text acknowledgement + search after retraction** | **13/66** | **19.7 (11.9–30.8)** |
| Pooled, search before retraction | 14/29 | 48.3 |
| Pooled, search date unknown | 2/29 | 6.9 |
| Pooled, no text acknowledgement | 29/29 | 100 (1 ref-title-only) |

Strict quantitative-pooling sensitivity (dropping 2 included-set/narrative
pairs from the flagged 13): 11/66 = 16.7%.

## What this does not claim

- That any review's conclusions, effect estimate, or significance would change
  on removal — no corrected estimates were computed.
- Intent, negligence, or fraud by any citing author. Search dates are as
  reported; some reviews may have rechecked without reporting it.
- Anything about guidelines (uncodable), or about the 48 uncodable pairs
  beyond the bounds above.

## Qualifiers that travel with the headline

1. Codable subset is open-access-selected (66/114); readable reviews may be
   cleaner than the rest. Bounds over all 114: 11.4%–53.5%.
2. Knowability is inseparable: 14/29 pooled searches predated retraction;
   2/29 unknown. Only the 13 search-after pairs support an avoidability reading.
3. Second-coding covered all 34 originally pooled pairs and changed pooled
   34→29 and flagged 14→13 (role-error rate 5/34, all over-counting pooling).
   The remaining 32 codable pairs (excluded/cited-only/unclear) were not
   second-coded; counts for those roles carry that uncertainty.
4. "Pooled/included" = in the included-studies set/synthesis; 2 flagged pairs
   are included-set/narrative rather than demonstrably quantitatively pooled
   (strict sensitivity 11/66 above).
5. Frame is PubMed/Europe PMC-centric with a publication-type filter; counts
   are lower bounds versus Scopus/Scholar. Network meta-analyses are included
   among citing papers. Retraction dates are notice first-public dates;
   "up to <month>" searches treated as month-end (no flagged pair is within
   2 months of its retraction date).

## Prior work

The phenomenon is established and owned by prior work; no claim is made on it.
Kataoka et al., J Clin Epidemiol 2022 (https://pubmed.ncbi.nlm.nih.gov/35779825/)
named SRs/guidelines citing retracted RCTs. Graña Possamai et al., JAMA Intern
Med 2025 (https://pubmed.ncbi.nlm.nih.gov/40163084/) recalculated reviews in
top journals; most retractions postdated the reviews. Tang & Cai, JAMA Network
Open 2025 (https://doi.org/10.1001/jamanetworkopen.2025.15160) quantified
paper-mill citation contamination at scale. Xu et al. (VITALITY), BMJ 2025
(https://www.bmj.com/content/389/bmj-2024-082068) owns inclusion at scale
(847 SRs), materiality on exclusion, and a coarse timing split. The residue
here is search-date (not publication-date) knowability for the 2023-retraction
cohort followed into 2024–2026, with excluded/acknowledged coding and an open
pair-level dataset. Search-bounded wording only (searches dated 2026-12-30).

## Methods in brief

Cohort and citing pairs enumerated via Europe PMC/PubMed (see
`PRESTATED_PLAN.md`, kill criteria fixed before coding; none triggered).
Full texts from PMC; trial identity traced via reference-list entry to in-text
xrefs/tables/included lists, never surname alone; acknowledgement by full-text
`retract*` scan (PMC-added retraction-forward metadata does not count).
Independent second-coding of all 34 originally pooled pairs at publish audit
corrected the counts above; per-pair data in `results/coded_pairs.csv`.

## Reproduce

`bash reproduce.sh` recomputes headline counts from the shipped pair-level
dataset and asserts 114/66/29/13. REPRODUCE_STATUS: AGGREGATES_ONLY — the
underlying full-text coding is not re-run by the script.

## Files

- `results/summary.csv` — headline counts with Wilson 95% CIs
- `results/coded_pairs.csv` — pair-level coding, all 114 pairs
- `PRESTATED_PLAN.md`, `DATA_PROVENANCE.md`, `figures/roles.png`

## Status gates

- [x] Independent second-coding of pooled pairs; claims/novelty/accessibility/attacker audits
- [ ] Second-coding of remaining 32 codable pairs
- [ ] Independent human coder; external review — required before Settled

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including AI-assisted coding and second-coding. Responsibility for
errors rests with the named author; status does not transfer through citation.
Corrections welcome via repository issues.

## How to cite

Patil, T. (2026). Retracted-in-2023 RCTs in later systematic reviews: pooled,
excluded, or merely cited? [Preliminary, not peer-reviewed; AI-assisted]
(`retracted-rct-citation-coding/`). Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read).

## Licensing

Code MIT (`LICENSE-MIT`); text/figures/data CC BY 4.0 (`LICENSE-CC-BY-4.0`).
