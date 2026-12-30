# medRxiv published-field linkage completeness fell after 2022: about half to two-thirds of the apparent 2021–2023 drop is missing links

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. Not clinical guidance. A later "Settled" label in this
repository, if ever applied, would mean internal rerun and audit only —
Settled is not peer review.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This record makes
no first, discovery, or priority claim: incomplete preprint-to-journal
linkage is known in the literature; the contribution is its post-2022
magnitude and timing on full-year, all-category medRxiv cohorts. Status
does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

**The problem.** medRxiv's public database has a field that says whether a
preprint was later published in a journal. Read naively, that field says
71% of 2021 preprints were published but only 41% of 2023 preprints were. But the field only knows about publications that someone successfully linked back to the preprint. We asked how much of the apparent drop is missing links rather than unpublished work. Pull frozen 2026-12-30; the `published` field is mutable and backfills, so a later pull is expected to raise raw rates and shrink the raw gap.

**What we counted.** Every medRxiv preprint in cohort DOI-year = Y ∩ a version posted in Y, for Y = 2021, 2022, 2023, 2024 (12,620 / 10,464 / 11,028 / 12,852 preprints), checked on 2026-12-30. Cohort wording is DOI-year ∩ version-posted-in-year, not pure first-posted. Then, for random samples of preprints the database calls
"unpublished" (300 each from 2021 and 2023; 200 each from 2022 and 2024),
we searched Crossref and Europe PMC by title and author surname (preprint first-author surname matched against any Crossref author family / Europe PMC authorString substring) for a
journal version the database had missed. Samples of known-published
preprints (100–200 per year) measured how often that search succeeds when
a journal version definitely exists, so the correction can account for
search misses.

**What we found.**

1. [core] About 30.0% of 2023 preprints the database calls unpublished
   (90 of 300 sampled) are detectably in journals, versus 5.3% for 2021
   (16 of 300). The link record, not just the preprints, changed.
2. [core] Sensitivity-adjusted estimates (not observed conversion) are ≈73% [72.3, 74.8] for 2021 (5–6y follow-up) and ≈62% [58.6, 66.4] for 2023 (3–4y follow-up). Point-estimate decomposition: raw gap 30.0pp, sensitivity-adjusted gap 11.1pp, difference 18.9pp (≈63% of the raw gap; no CI computed for the share; lower-bound gap 13.8pp). An independent fresh-seed validation rerun gave linkage ≈51%, so quote about half to two-thirds (≈50–63%), not 63% as precise.
3. [core] Monthly raw field rates fall across 2022 (Jan 64.5% → Nov 34.8%, Dec 41.1%) and sit near ~41% through 2023–24 (monthly range 36.6–43.9% in 2023); journal-year patterns of detected-but-unlinked matches are consistent with linkage completeness worsening for journal publications from ~2023, but publisher/author-notification mix is an untested alternative — no mechanism is identified. Category standardisation (41.4% vs raw 41.0%) applies to the raw field only.

**What this does not show.** It does not show that "conversion collapsed
to 41%" — 41% is the registry field, not conversion. It also does not
prove the remaining 11.1-point sensitivity-adjusted gap is a real decline: the 2021
cohort had 5–6 years to be published and linked, the 2023 cohort only
3–4, so some of the residual is simply less elapsed time.

**Words used.** Conversion — a preprint later appearing in a journal.
Linkage — the database record connecting a preprint to its journal
version. Cohort — all preprints first posted in one calendar year.
Sensitivity-adjusted estimate — raw rate plus the estimated share of
"unpublished" preprints that are actually in journals.

## Key numbers

Census counts for cohort sizes and raw rates (no sampling SE); validation
samples are seeded random samples (not category-stratified); sensitivity-adjusted intervals are 95% bootstrap
intervals propagating validation-sample uncertainty. All rows trace to
`results/results.json`; monthly raw rates in
`results/monthly-aggregates.csv`.

| Cohort [core] | n (census) | Raw `published` field | "Unpublished" sample found in journal | Sensitivity-adjusted estimate (95% CI) | Source |
|---|---:|---:|---:|---:|---|
| 2021 | 12,620 | 70.9% | 16/300 = 5.3% [3.3, 8.5] | 73.4% [72.3, 74.8] | `results/results.json` |
| 2022 | 10,464 | 51.3% | 42/200 = 21.0% | 64.4% [60.8, 68.5] | `results/results.json` |
| 2023 | 11,028 | 41.0% | 90/300 = 30.0% [25.1, 35.4] | 62.3% [58.6, 66.4] | `results/results.json` |
| 2024 | 12,852 | 41.1% | 43/200 = 21.5% | 56.7% [52.6, 61.4] | `results/results.json` |

Decomposition, 2021 vs 2023 (point estimates, no CI for the share): raw gap 30.0pp, sensitivity-adjusted gap 11.1pp (lower-bound gap 13.8pp), difference 18.9pp ≈63% of raw gap; independent fresh-seed rerun ≈51% — quote about half to two-thirds. Fisher test for 16/300 vs 90/300: p ≈ 4×10⁻¹⁶. Europe PMC channel ran only for 2021/2023 (44–68 failed calls/sample treated as no-match); 2022/2024 sensitivity-adjusted estimates use Crossref-only validation channels, not like-for-like with 2021/2023, and were arithmetic-verified only in rerun. 2024: 56.7% [52.6, 61.4] at only 2–3y follow-up — immature cohort, secondary only; not comparable as a trend point.

## Figure

![Grouped bar chart [core] of percent of medRxiv preprints later found in a journal, by first-posted cohort, follow-up to 2026-12-30. Orange bars are the raw API published field and blue bars are the sensitivity-adjusted estimate (not observed conversion) with 95 percent bootstrap interval whiskers; pull frozen 2026-12-30, unequal follow-up. 2021, n equals 12,620: raw 70.9 percent, sensitivity-adjusted 73.4 percent. 2022, n equals 10,464: raw 51.3 percent, sensitivity-adjusted 64.4 percent. 2023, n equals 11,028: raw 41.0 percent, sensitivity-adjusted 62.3 percent. 2024, n equals 12,852: raw 41.1 percent, sensitivity-adjusted 56.7 percent, with only 2 to 3 years of follow-up, immature and secondary. The raw bars fall steeply after 2021 while the sensitivity-adjusted bars fall much less.](figures/fig1-medrxiv-linkage-decay.png)

*Figure 1 [core]. `published`-field rate / sensitivity-adjusted estimate (%) by cohort (DOI-year ∩ version posted in year; denominators on axis; pull frozen 2026-12-30, field mutable/backfills; unequal follow-up 2021: 5–6y, 2023: 3–4y, 2024: 2–3y; sensitivity-adjusted estimates are not observed conversion). Figure data: `results/fig1-data.csv`.*

## Claim

Quotable claim [core]: "As of the 2026-12-30 pull, the medRxiv API `published` field flags 70.9% of the 2021 cohort and 41.0% of the 2023 cohort as published — a 30.0pp gap in the registry field, not in conversion. In validation samples, 30.0% [25.1, 35.4] (90/300) of 2023 preprints the API calls unpublished were detectably in journals by title/author matching, vs 5.3% [3.3, 8.5] (16/300) for 2021; hand adjudication of 30 seeded detected pairs resolved 22 (21 definite same-work journal articles, 1 questionable, 0 clear false positives, 8 indeterminate). Sensitivity-adjusted estimates are ≈62% [58.6, 66.4] (2023, 3–4y follow-up) vs ≈73% [72.3, 74.8] (2021, 5–6y follow-up); linkage accounts for about half to two-thirds of the raw gap (point-estimate ≈63%, fresh-seed rerun ≈51%, no CI for the share); the residual gap is not proven real decline because follow-up is unequal."

Novelty: linkage incompleteness is documented since 2021 (Kramer Crossref coverage/lower-bound warning; Scientometrics 2021 servers identified only 39.7% of links in a COVID reference set; PreprintToPaper 'gray zone' bioRxiv ≤2022, Sci Data 2026 — different server/era, differentiated here; Sept-2020 medRxiv cohort 77.0% at 2 years; openRxiv ~80% bio+medRxiv combined, method undisclosed — neither benchmark nor contradiction). What was not found in searches on 2026-12-30 is a full-year, all-category medRxiv cohort series quantifying a post-2022 drop in `published`-field completeness with validation samples. Unpublished ≠ rejected; no submission/peer-review outcome data — no quality-decline claim. No priority claim.

## Methods in brief

Census: bioRxiv/medRxiv API `details/medrxiv`, all months 2021–2024;
cohort = DOI-year = Y ∩ a version posted in Y (DOI date segment), deduplicated DOI,
maximum version; outcome = `published` field ≠ NA. Validation channels:
(A) Crossref `relation.is-preprint-of`; (B) Crossref title search,
journal-article, title ratio ≥ 0.90 and preprint first-author surname among any Crossref author families;
(C) Europe PMC title search, surname substring in authorString (2021/2023 only; 44–68 failed calls/sample, treated as no-match). Crossref `relation.is-preprint-of` excluded from sensitivity by design (near-tautological); 2/300 sampled 2023 'unpublished' records nonetheless carried a relation link. Correction: lower bound =
raw + (1 − raw)·p_detected among "unpublished"; sensitivity-adjusted
estimate divides title/Europe detection by title/Europe sensitivity in
known-published controls (62.0% in 2021, 78.0%, 82.5%, 81.0% in 2024).
Crossref relation is excluded from sensitivity because it is the
server's own link (199–200/200 controls vs 0–2/300 unpublished) —
counting it would be near-tautological. Pre-stated gates all passed:
raw gap ≥ 10 pp (30.0), detection difference ≥ 8 pp with p < 0.05
(24.7 pp, p ≈ 4×10⁻¹⁶), linkage ≥ 40% of raw gap (point-estimate 63%, fresh-seed rerun 51%). A looser title
threshold (≥ 0.85) gives the same story (8.0% vs 35.3% detection).

## Limits — read before citing

- Barred readings: "medRxiv conversion collapsed to 41%", "preprints are
  failing peer review / quality decline" (unpublished ≠ rejected; no
  submission data), and "medRxiv is broken or hiding publications"
  (linkage incompleteness is known and partly publisher-side).
- Pre-stated attacker gates not yet met: equalised-follow-up comparison (K2); blinded hand-adjudication / match PPV ≥90% / negative controls (K3) as a formal design — though 30 seeded detected pairs were hand-adjudicated (21 definite, 1 questionable, 0 clear false positives, 8 indeterminate), false positives are bounded, not formally measured. A small pre-cohort match-year false-positive tail (~2%) exists; a match-year ≥ cohort-year filter is owed. Europe PMC failures (44–68/sample, 2021/2023 only) depress detection slightly.
- The sensitivity adjustment assumes unlinked papers' titles match as easily as linked controls'; if unlinked titles changed more, the estimated published share under the stated matching assumptions is higher and the residual gap smaller.
- Owed before any status beyond Preliminary: maturity-equalized ≤36-month comparison and a bioRxiv parallel cohort (hand adjudication of 30 done, above). Independent census rerun was exact; validation fresh-seed rerun linkage ≈51%. The `published` field is mutable — links
  backfill over time, so a later pull will drift toward a smaller raw
  gap; committed results are from the 2026-12-30 pull.

## Data provenance

Summary; full detail in `DATA_PROVENANCE.md`. Aggregates only in this
package; no per-preprint rows redistributed. Public bioRxiv/medRxiv,
Crossref, and Europe PMC APIs, pulled 2026-12-30, no account required.

## Reproduce

```bash
bash reproduce.sh
```

Re-pulls the public APIs (no account), regenerates `results/` aggregates
and Figure 1; records are kept in memory, aggregates only are written.
Expected runtime: ~30 minutes (Crossref/Europe PMC rate limits). Exit 0
with `REPRODUCE_STATUS=FULL` = full regeneration. Because the source
field is mutable, rerun numbers will drift as links backfill; a headline
move that would change the claim is the 2023 detection share falling
toward the 2021 share.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil, 2026-12-30). Preliminary, not peer-reviewed; independent checking
welcomed and should precede citation. Responsibility for the work is
Tanmay Patil's. Independent rerun (census exact, validation fresh-seed) and claims/attacker audits applied pre-publication. Settled is not peer review. Inconsistency in a
registry field is not evidence of misconduct by anyone.

## License

Code: MIT (`LICENSE-MIT`). Notes, figures, derived aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data remains under its providers' terms and
is not relicensed here.

## How to cite

Patil, T. (2026). medRxiv published-field linkage completeness fell after 2022: about half to two-thirds of the apparent 2021–2023 drop is missing links. Biology Research Records (Preliminary).
https://github.com/TanmayPatil-1/biology-research-records (cite the commit
you read). Status: Preliminary — not peer-reviewed.
