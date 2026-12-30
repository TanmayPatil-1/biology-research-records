# IRA cost-related nonadherence: fragility audit and 2025 NHIS extension in declared reconstructions

Replication-with-fragility audit of Marinacci et al. (JAMA Intern Med 2026): the comparator sample reproduces exactly, the treated sample (n=1,454) was not recovered from the published description despite an exhaustive declared candidate search, and the supplement eMethods had not been retrieved at publication — so no estimate here is the paper's exact specification, and this record is not a refutation and does not estimate whether the IRA worked.

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. Not clinical guidance. A later "Settled" label in this
repository, if ever applied, would mean internal rerun and audit only —
Settled is not peer review.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This is an explicit
replication / update audit of Marinacci et al. (JAMA Internal Medicine
2026); the contribution is a fragility check across reconstructions plus a
2025 extension, not a new discovery and not a refutation. Status does not
transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

**The problem.** A 2026 journal article reported that, after the Inflation
Reduction Act (IRA) capped some Medicare drug costs, cost-related
medication nonadherence — skipping, delaying, or taking less medicine
because of cost — fell more for Medicare Part D enrollees than for a
privately insured comparison group in 2024. We asked two questions: can
that result be rebuilt from the public survey data, and does it still
appear in 2025, the first year of the stronger $2,000 Part D cap?

**What we counted.** Public National Health Interview Survey (NHIS) Sample
Adult files, 2021–2025. The headline reconstruction here ("B") compares
Part D enrollees aged 65–67 with privately insured adults aged 62–67, among
people who took prescription medicine in the past year, with income above
135% of the poverty threshold, and not on Medicaid or disability insurance.
Each year's percentage uses that year's survey weights; denominators (n)
are in the key-numbers table and in `results/aggregates.csv`. Three other
treated-group reconstructions (A, C, P) and alternative comparison groups
are in the same file.

**What we found.**

1. [core] The comparison group rebuilds almost exactly (n = 3,799 vs the
   article's 3,797; rates 4.59/4.26/4.67% in 2021–2023 rising to 6.85% in
   2024), but the treated group does not: no declared filter we tried
   reproduces the article's treated n = 1,454 with its rates
   (7.1/7.2/10.0% → 5.7%) and income ratio jointly. The exact treated
   definition is not recoverable from the published description alone.
2. [core] In every reconstruction, the treated rate rebounds in 2025
   (reconstruction B: 7.29% in 2024 → 9.67% in 2025, n = 404) while the
   comparison group stays elevated (6.85% → 7.12%, n = 790). 2025-only DiDs attenuated to −1.02…−2.93pp with all CIs including 0, while pooled 2024–25 DiDs remained negative and excluded 0 in some specs (A pooled −3.15 [−6.14,−0.15] = treated −0.71pp + comparator +2.43pp, comparator rise = 77% of the DiD magnitude). Attenuation with wide CIs is not proof of absence or reversal. 2025 is an extension under a different policy ($2,000 Part D cap), new NHIS sample design, smaller n, Oct–Nov 2025 fieldwork pause, 12-month recall — not a replication of the 2024 estimand, and neither validates nor refutes it.
3. [core] The headline estimate depends on choices: for reconstruction B
   the difference-in-differences is −3.10 percentage points (pp)
   [−6.84, +0.64] using 2024, −1.02 pp [−5.04, +2.99] using 2025, and
   −1.99 pp [−5.05, +1.07] pooling 2024–2025. Every 2025-only estimate's
   interval includes zero, and an age-matched 65–67 private comparator (only ~111–146/yr, 113 in 2025) gives +4.98 [+0.04,+9.92] vs 2025 and +3.40 [−0.79,+7.60] pooled — a small-cell sensitivity, not a reversal finding.
4. [core] In the four main pooled 2024–25 specs the comparator rise (+2.43…+2.46pp) exceeds the treated change in magnitude (A −0.71, B +0.46, C −1.30, P −0.68pp). The comparator-share percentage exceeds 100% / is undefined as a share when the treated arm worsens (B pooled: treated +0.46, comparator +2.46, DiD −1.99) — arms are printed there, not a percentage.

**What this does not show.** It does not show the IRA had no effect, and
it does not refute the original article: our treated group is a
reconstruction, not their exact sample, and 2025 is a different policy
year (the $2,000 cap) with a redesigned survey and wide intervals. Do not
quote any single reconstruction's estimate as "the true effect."

**Words used.** Difference-in-differences (DiD) — the treated group's
change minus the comparison group's change. Percentage points (pp) — the
arithmetic difference of two percentages. Comparator — the comparison
group. Reconstruction — our best rebuild of a group from the published
description.

## Key numbers

Yearly rates are survey-weighted unadjusted; DiDs are age+sex-adjusted linear DiD. Spec A (62–67 Part D) includes 62–64 Part D enrollees and is not the paper's treated population (paper mean age 66.1, SD 0.8). Chronic-subgroup rows in aggregates.csv use ≥2 chronic conditions (this record's definition, excluding dementia — not the paper's exact subgroup).
design-based Taylor standard errors with year-specific strata/PSU
(PSTRAT/PPSU). All rows trace to `results/aggregates.csv` (37 rows).

| Estimate [core] | Treated n | Comparator n | DiD, pp (95% CI) | Treated change, pp | Comparator change, pp | Source |
|---|---:|---:|---:|---:|---:|---|
| B (65–67), pre 2021–23 vs 2024 | 1,838 | 3,799 | −3.10 [−6.84, +0.64] | −0.78 | +2.32 | `results/aggregates.csv` |
| B, pre 2021–23 vs 2025 | 1,711 | 3,542 | −1.02 [−5.04, +2.99] | +1.60 | +2.63 | `results/aggregates.csv` |
| B, pre 2021–23 vs 2024–25 pooled | 2,242 | 4,589 | −1.99 [−5.05, +1.07] | +0.46 | +2.46 | `results/aggregates.csv` |
| B, pre 2021–22 (excl. 2023) vs 2025 | 1,253 | 2,610 | −0.05 [−4.22, +4.11] | +2.65 | +2.70 | `results/aggregates.csv` |
| B vs age-matched comparator (both 65–67), vs 2025 | 1,711 | 498 | +4.98 [+0.04, +9.92] | +1.53 | −3.45 | `results/aggregates.csv` |
| A (62–67), pre 2021–23 vs 2024–25 pooled | 2,469 | 4,589 | −3.15 [−6.14, −0.15] | −0.71 | +2.43 | `results/aggregates.csv` |

Yearly rates for reconstruction B (treated / comparator): 6.66/4.59%
(2021), 7.28/4.26% (2022), 10.04/4.67% (2023), 7.29/6.85% (2024),
9.67/7.12% (2025). The 2024 dip sits between a 2023 spike and a 2025
rebound; there is no sustained treated level shift versus 2021–2022.

## Figure

![Two-panel chart [core]. Panel A, line chart of survey-weighted cost-related nonadherence percent by NHIS year 2021 to 2025: Part D age 65 to 67 reconstruction B goes 6.66, 7.28, 10.04, 7.29, 9.67 percent; privately insured age 62 to 67 comparator goes 4.59, 4.26, 4.67, 6.85, 7.12 percent, so the treated line dips in 2024 and rebounds in 2025 while the comparator stays elevated. Panel B, forest plot of difference-in-differences in percentage points with 95 percent confidence intervals: 2024 only minus 3.10 [minus 6.84, plus 0.64]; 2025 only minus 1.02 [minus 5.04, plus 2.99]; 2024-25 pooled minus 1.99 [minus 5.05, plus 1.07]; 2025 excluding 2023 from the pre-period minus 0.05 [minus 4.22, plus 4.11]; 2025 with age-matched comparator plus 4.98 [plus 0.04, plus 9.92].](figures/fig1-ira-did-fragility.png)

*Figure 1 [core]. Panel A: yearly rates, reconstruction B vs comparator
(denominators in `results/fig1-data.csv`). Panel B: DiD estimates with
95% CIs; the sign and significance depend on post year, pre-period, and
comparator. Figure data: `results/fig1-data.csv` and
`results/aggregates.csv`.*

## Claim

Quotable claim [core]: "In declared reconstructions of Marinacci et al. (JAMA Intern Med 2026;186(5):609–617) from public NHIS 2021–2025 Sample Adult data — none the paper's exact treated specification, which was not recovered, supplement eMethods unretrieved — the comparator rebuilds exactly; the treated rate rebounded in 2025 (A 7.63→9.56%, B 7.29→9.67%) while the comparator stayed elevated (6.85→7.12%); 2025-only DiDs attenuated to −1.02…−2.93pp with all CIs including 0, while pooled 2024–25 DiDs remained negative and excluded 0 in some specs. 2025 is a different-policy extension, not a replication of the 2024 estimand. Survey-weighted rates, age/sex-adjusted DiDs, design-based Taylor SEs."

Prior-art delta: the article reported −4.9 pp [−8.8, −1.0] for 2024
(n treated 1,454 / comparator 3,797). This record adds (i) documented
exact-spec recovery failure across a declared candidate set, (ii) the
full reconstruction grid (37 DiDs), and (iii) the NHIS 2025 extension
under the $2,000 cap. An invited commentary exists (doi:10.1001/jamainternmed.2026.0021) and sibling LIS analyses find smaller/null-adjacent effects (AcademyHealth 2026 LIS-expansion DiD −7.2pp [−13.3,−1.0], NHIS 2021–24, 135–150% FPL; AJMC coverage of both studies) — cited so this fragility framing is not read as the only counterweight. No published replication or 2025 extension was found in searches on 2026-12-30 (queries: title + commentary/letter; 'NHIS 2025 IRA Part D cost-related nonadherence'; Marinacci + replication/critique) — a dated search result, not proof of absence. No priority claim.

## Methods in brief

Outcome: any of RXDG/RXDL/RXLS/RXSK 12-month items = 1 (could not afford,
delayed, took less, skipped), among RX12M = 1 with nonmissing outcome.
Base filters: income ratio > 1.35, MEDICAID ≠ 1, DIBINS ≠ 1. Treated
reconstructions: A = Part D 62–67; B = Part D 65–67; C = B + income not
imputed (forensic bound); P = B + no private prescription coverage.
Comparator: private insurance, no Medicare/Medicaid, 62–67 (variants:
age-matched 65–67, Medicare-no-Part-D, dual-eligible secondary).
Pre-stated attack gates (exact-spec recovery or documented exhaustion;
fragility = ≥1/3 of defensible specs crossing zero or a sign flip; arm
decomposition mandatory) were set before the 2025 extension was run; the
grid above passes the fragility gate. Exact-spec recovery routes tried
include the article supplement (not retrievable in this lane), public
code search (none found), and brute-force combinations of up to 4 of 17
restrictions scored on n/rates/age/sex/income/employment.

## Limits — read before citing

- Barred readings: "the IRA had no effect", "the JAMA result is refuted",
  "nonadherence rose because of the IRA", any causal claim, and any
  suggestion of author error or misconduct — an unrecoverable spec is
  equally consistent with an undisclosed restriction, a different Part D
  derivation, or a data-version difference.
- 2025 NHIS caveats: new sample design (2020 Census frame, renumbered
  strata), smaller sample (24,215 Sample Adults vs 32,629 in 2024),
  collection paused 2025-10-01 to 2025-11-16 with late interviews, and
  12-month recall blurring 2024/2025 exposure.
- Intervals are wide; 2025 alone does not prove reversal. The $2,000 cap
  plus plan cost-sharing responses could offset benefits.
- Preliminary. Open gates: supplement eMethods retrieval and exact-spec rerun (if recovered, rerun the 2025 extension in the exact spec; if exact-spec 2025 DiD excludes 0, reframe). Independent rerun from fresh NHIS downloads was exact (all 37 specs byte-identical aggregates) and claims/novelty + attacker audits were applied before publication. No author contact made (so nothing here implies authors were asked or did not respond); unrecoverable spec is equally consistent with an undisclosed restriction, a different Part D derivation, or a data version difference — no misconduct implication.

## Data provenance

Summary; full detail in `DATA_PROVENANCE.md`. Aggregates only in this
package; no participant-level data redistributed. Public NHIS Sample
Adult 2021–2025 files from CDC, pulled 2026-12-30; NHIS 2025 released
2026-09-30.

## Reproduce

```bash
bash reproduce.sh
```

Downloads public NHIS zips fresh (no account), keeps needed columns in
memory, writes `results/aggregates.csv` and Figure 1. Raw data go to
scratch outside this tree. Expected runtime: a few minutes, mostly
download. Exit 0 with `REPRODUCE_STATUS=FULL` = full regeneration.
NHIS files are versioned by year; a CDC re-release could shift numbers
slightly — the committed aggregates are from the 2026-12-30 pull.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil, 2026-12-30). Preliminary, not peer-reviewed; independent checking
welcomed and should precede citation or clinical use. Responsibility for
the work is Tanmay Patil's. Independent rerun exact and claims/attacker audits applied pre-publication; supplement gate open. Settled is not peer review.

## License

Code: MIT (`LICENSE-MIT`). Notes, figures, derived aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data remains under its providers' terms and
is not relicensed here.

## How to cite

Patil, T. (2026). IRA cost-related nonadherence: fragility audit and 2025 NHIS extension in declared reconstructions. Biology Research Records (Preliminary).
https://github.com/TanmayPatil-1/biology-research-records (cite the commit
you read). Status: Preliminary — not peer-reviewed.
