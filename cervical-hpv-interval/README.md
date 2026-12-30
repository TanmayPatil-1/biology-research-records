# Cervical screening: self-collected HPV test, repeat in 3 years or 5? (US interval pool)

**Status: Preliminary.** Not peer-reviewed.
Not clinical guidance. Settled, if later logged,
means independent rerun + claims audit +
record-specific gates + promotion.
**Settled is not peer review either.**

Produced with substantial AI assistance
(Muse Spark agent team, OpenBiology hunt
2026-12-30, directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's.
Aggregates only — no raw participant data.
No first, discovery, or priority claim.

## In plain language

Cervical screening looks for early changes that
could become cervical cancer. A newer option is
an HPV test where the person collects their own
sample ("self-collected"), instead of a clinician
collecting it. HPV is the virus that causes most
cervical cancers; "hrHPV" means the high-risk
types the test looks for.

US guidance currently sanctions **two different
repeat intervals** after a negative self-collected
test — that is, how long to wait before testing
again:

- **Every 5 years:** the USPSTF draft of
  December 2024 (a draft, not final — the 2018
  statement still governs) and, by framework
  placement, the HRSA/WPSI guideline announced
  5 Jan 2026 (effective plan years 2027), ages
  30–65. HRSA does not textually assign
  patient-collected testing a q5y interval, and
  its floor permits testing not more than once
  every 3 years — so q3y is within covered
  frequency; no year-3 denial claim is made.
- **Every 3 years:** the American Cancer Society
  update (4 Dec 2025, ages 25–65), the Enduring
  Consensus committee (2025), and ACOG's qualified
  endorsement (2026, ages 30–65, conditional on
  systems for notification and follow-up). In these, a
  clinician-collected test still repeats every
  5 years. The 3-year position is described by
  its authors as a conservative safety margin
  while long-term data build up.

This record does **not** say which interval is
safer or better. It only sizes how many tests
per year each interval implies, if screening
settles into a steady rhythm. Repeating every
3 years instead of 5 means about **67% more
tests per year** for the same group of people
(5/3 = 1.67×). How big that is in absolute
terms depends on how many people screen and
how many choose self-collection — so the
headline below always pairs the ceiling with
realistic-share scenarios.

## Caveats — read first

> **Headline and qualifiers are inseparable.**
> Eligible pool = women 30–65 without a
> hysterectomy (removal of the uterus), from
> NHANES Aug 2021–Aug 2023: 63.8M (SE 4.3M).
> The 100%-uptake figures are a ceiling, not a
> forecast. Steady state assumes everyone tests
> on schedule, all results negative, no follow-up
> or triage tests, nobody ageing in or out.
> This is an interval-volume pool, not a
> screening recommendation and not a safety claim.

## Key numbers

Ceiling (100% uptake, 100% self-collection),
women 30–65 without hysterectomy:

| Repeat interval | Tests per year |
|---|---:|
| Every 5 years (q5y) | 12.8M/yr |
| Every 3 years (q3y) | 21.3M/yr |
| **Difference** | **+8.5M/yr (+67%, SE 0.6M)** |

Realistic-share scenarios (75.4% up to date,
NHIS 2023 ages 21–65 — denominator differs from
30–65 pool; 37.4% is share of tests in one
programme, not people — scenarios illustrative):

| Self-collection share | Extra tests/yr (q3y vs q5y) |
|---|---:|
| 10% | +0.6M/yr |
| 25% | +1.6M/yr |
| 37.4% (one Kaiser programme) | +2.4M/yr |

ACS age band 25–65, crossed ceiling only
(no q5y sanction at 25–29): eligible pool
74.6M; 14.9M/yr at q5y vs 24.9M/yr at q3y. Full tables:
`results/aggregates.csv`,
`results/uptake_scenarios.csv`.

![Grouped bar chart of steady-state annual tests in millions at the 100 percent pool ceiling, hysterectomy-excluded, by age band. Ages 30-39: every 5 years 4.3M, every 3 years 7.2M. Ages 40-49: 3.5M and 5.8M. Ages 50-65: 5.1M and 8.4M. In every band the 3-year bar, hatched, is 1.67 times the 5-year bar.](figures/fig1_interval_pool.png)

*Figure 1. Annual test volume by age band and
interval, 100% ceiling. Same numbers in the
tables above and `results/aggregates.csv`.
Alt text: `ACCESSIBILITY.md`.*

## Correction to an earlier internal estimate

Earlier internal figures (77.3M pool; 15.5 vs
25.7M/yr) did not exclude hysterectomy.
Excluding it (17.5% of women 30–65 with known
status) gives the numbers above. Do not quote
the old figures.

## Who has operationalised which interval

Documents, not covered lives — payer policies
show the split is real on paper:

- Aetna CPB 0443 (reviewed 22 Jul 2026): covers
  clinician- OR self-collected hrHPV every
  5 years, including an at-home device.
- Oscar Health policy (2026): quotes q3y
  guidance in background; its coverage criteria
  are hrHPV once every 5 years. Payer criteria
  found are uniformly q5y or silent, not split;
  the split is clinical q3y vs payer-criteria q5y.
- Cigna preventive policy (effective 1 Oct 2026):
  HPV DNA every 5 years, with no self-collection
  interval distinction in the excerpt found.
- HRSA no-cost-sharing coverage for
  self-collection begins plan years 2027.
- FDA: May 2024 BD Onclarity / Roche cobas
  self-collection in health-care settings;
  9 May 2025 Teal Wand at-home (Roche cobas);
  Abbott 2025 and BD at-home Apr 2026 approvals
  also reported — device list not exhaustive.

Uptake receipt: no national share-of-screens
figure found. Implemented-system receipt exists:
Kaiser Permanente Washington, 37.4% of samples
self-collected after launch; Kaiser Northern
California home offer, 18.6% requested kits and
54.0% of those returned them. Lab capacity: no
open national capacity census found — assay
throughput specifications only (documents are
not capacity).

## Words used here

- **hrHPV:** high-risk human papillomavirus,
  the virus types linked to cervical cancer.
- **Self-collected / patient-collected:** the
  person collects their own sample.
- **q3y / q5y:** repeat every 3 years / 5 years.
- **USPSTF:** US Preventive Services Task Force.
- **HRSA/WPSI:** Health Resources & Services
  Administration / Women's Preventive Services
  Initiative. **ACS:** American Cancer Society.
  **ACOG:** obstetricians' professional body.
- **Hysterectomy:** surgical removal of the
  uterus; screening is generally not needed after.
- **NHANES / NHIS:** national health surveys
  (examination-based / interview-based).
- **SE:** standard error — uncertainty of the
  estimate from survey sampling.
- **Steady state:** the settled rhythm once
  everyone is on a regular repeat cycle.
- **Triage test:** a follow-up test after a
  positive result.

## Claim, and what is not claimed

**Claim.** Two sanctioned intervals (q3y vs q5y)
imply a 1.67× difference in steady-state annual
test volume for self-collected hrHPV screening;
sized above for the hysterectomy-excluded US
pool; payer criteria found are q5y or silent.

**Not claimed:** that either interval is safer,
better, or recommended here; that the ceiling
will happen; anything about lab capacity.
The interval discordance itself is widely
commented on; the residue here is the
hysterectomy-excluded, age-banded,
uptake-sensitised volume-pool census crossed
with payer operationalisation. No exact scoop
of that census was found (search-bounded;
see `DATA_PROVENANCE.md`).

## Methods in brief

NHANES Aug 2021–Aug 2023 (DEMO_L + RHQ_L files),
survey weights (WTMEC2YR), Taylor-linearised
standard errors (strata SDMVSTRA, PSU SDMVPSU).
Hysterectomy status (RHD280) known for 1,704 of
2,513 women 30–65; eligible pool = population ×
weighted share with no hysterectomy among known
status; delta-method SE; independent joint-
linearisation check gives SE 4.3M for the
30–65 pool (Δ SE 0.6M).
Ages 25–29 had zero hysterectomy events among
known status (n=165), so that band is unadjusted
and flagged. Clinician-collected comparator is
q5y in all sources; cytology-alone (Pap) is q3y,
the same volume as self-collected q3y.

## Reproduce

One command, from this folder:

    bash reproduce.sh

It downloads the public NHANES files to scratch
outside the package (`/tmp/hpv/`), recomputes
the aggregates, checks them against
`results/aggregates.csv`, regenerates Figure 1,
and prints `MATCH` (exits non-zero on mismatch).
Needs Python 3, pandas, numpy, matplotlib
(`requirements.txt`). Raw participant-level
data are downloaded from source, never
redistributed in this package.

## Gates and kill criteria

USPSTF-final watch (kill/revise if final adopts
q3y and harmonises), larger payer census,
national uptake receipt. Full list: `GATES.md`.
Attacker rescore 20/30 at publish; independent
fresh-download rerun MATCH exact.

## Sources

Full list with URLs: `DATA_PROVENANCE.md`.

## License

Code: MIT (`LICENSE-MIT`).
Text, figure, derived aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). NHANES/NHIS data are US
government public domain; guideline texts are
cited, not reproduced. See `LICENSES.md`.

## How to cite

Tanmay Patil, *Cervical screening:
self-collected HPV test, repeat in 3 years or
5? (US interval pool)*, Preliminary, 2026-12-30.
Quote numbers only with their qualifiers
(hysterectomy-excluded pool; ceiling vs
scenario share; not a safety claim).
