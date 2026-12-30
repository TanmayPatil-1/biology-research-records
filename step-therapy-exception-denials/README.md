# Step-therapy exception requests: what regulators counted in Virginia and Massachusetts (Preliminary)

**Status: Preliminary (conditional, internal attacker rescore 20/30)** — research record / working analysis, 2026-12-30. Audit/synthesis of regulator-published aggregates, not a discovery: Virginia and Massachusetts regulators own the counts, Aimed Alliance (June 2025) owns the wider state-map/reporting-gap narrative, and prior-authorization literature owns the appeal-funnel pattern.
Not peer-reviewed. **Not clinical guidance and not legal advice.**
Preliminary means the checks and gates for this repository's
"Settled" label are not all met and logged for this record;
Settled, where other records carry it, is a repository checking
label and is **not peer review** either. Numbers here may change.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping,
or linking.

> **Read this first — qualifiers are inseparable from every number.**
> Massachusetts figures come from a **draft** report that warns its
> carriers used **no uniform definition** of "exception request."
> Virginia figures come from an **executive summary only**, with the
> **exact denominator not stated**. The two states must **not be
> pooled** into one rate. Counts are **requests, not patients**.
> Coverage is **state-regulated fully-insured only**. These
> aggregates **cannot prove statutory non-compliance**, because
> denial reasons were not coded against the statutory grounds.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) ·
[Claim](#claim) · [What this does not show](#what-this-does-not-show) ·
[21-state census](#21-state-census) ·
[Covered lives](#covered-lives-documents--lives) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[Sources](#sources) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

"Step therapy" means an insurer requires a patient to try one
drug first before it will pay for the drug the clinician asked
for. An "exception request" asks the insurer to skip that first
step. In Virginia and Massachusetts, state law says the exception
*shall be granted* (must be granted) when the clinician's
justification is determined to support a listed ground. The two
statutes differ in detail: Virginia's four grounds cover
contraindication, expected ineffectiveness, prior trial of the
required drug, and positive outcome on the requested drug;
Massachusetts' four add harm/ineffectiveness prongs and require
stability plus switching-harm for the stable-patient ground.
Response clocks also differ (Virginia: respond within 72/24
hours, a supplementation request counts as a response, and no
deemed-granted clause was identified; Massachusetts: decide
within 3 business days after complete information / 24 hours
exigent, with deemed-granted on silence).

Only two state regulators were found, in a search dated
2026-12-30, to have published counts with a denominator (a
total to divide by): Virginia (a one-off 2025-legislation data
call, not annual mandated reporting) and Massachusetts
(annual carrier reporting under its statute; the October 2026
report was accepted as final on Oct 9 but is still labeled
DRAFT). Kentucky mandates annual by-ground reporting, but no
published aggregate was found — it is requestable/unpublished. In both, roughly **one in three exception
requests was denied or not authorized** — about 31% in Virginia
(executive summary only, exact total not stated) and 34.2% in
2024 rising to 35.6% in 2025 in Massachusetts (draft report,
no uniform definition, so the year-to-year change may not be
real). **Few denials were appealed** (about 1 in 23 in Virginia;
about 1 in 18, then 1 in 9, in Massachusetts), and **roughly
half of appealed Virginia denials were reversed (50.9%); in
Massachusetts 42.8% of medical/surgical appeals were
authorized on appeal (draft, as reported)**.

That pattern does **not** prove insurers broke the law. A denial
could mean the paperwork did not document a statutory ground —
the published counts do not record *why* each request was
denied. Requests are also not patients: one patient can generate
several requests, and requests never filed are invisible.

A census coding a verified subset of 21 states' laws
(`census.csv`; California's grounds are a may-include list,
Connecticut is a boundary duration-cap case, and some codings
— e.g. New York grounds 4-5, Colorado's clock — are
unresolved/unverified in the CSV qualifiers) shows this
"shall-grant" wording is widespread model language, not a
Virginia/Massachusetts oddity — but only 2 of the 21 coded
states (Kentucky and Massachusetts) were coded as requiring
annual reporting of exception requests ("none found" coding
for the rest, not proof of absence), and no third state with a
published, denominated count was found in the 2026-12-30 search.

## Key numbers

Machine-readable copy: `results/key_numbers.csv`. The qualifier
in each row is part of the number in that row — quote them
together or not at all.

| Measure (qualifier inseparable) | Value |
|---|---|
| Virginia denied share — HD10 2026 **executive summary only**; 2023–2025 pooled; comprehensive carriers; fully-insured only; **exact denominator not stated**; requests, not patients | ~31% (33,722 denied; >100,000 requests) |
| Virginia appealed share of denied — same executive-summary universe | 4.37% (1,473 / 33,722; about 1 in 23) |
| Virginia reversed share of appeals — same universe; appealed denials are a selected subset, do not extrapolate to unappealed denials | 50.9% (750 / 1,473) |
| Massachusetts 2024 not-authorized share — **DRAFT** Oct 2026 report; 14 carriers; **non-uniform definition**; fully-insured only; requests, not patients | 34.2% (22,240 / 64,972) |
| Massachusetts 2024 internal appeals — same draft universe; share of not-authorized | 5.7% (about 1 in 18) |
| Massachusetts 2025 not-authorized share — same draft warnings; the +71% request growth "should not be characterized as an actual increase" (draft's own words) | 35.6% (39,586 / 111,148) |
| Massachusetts 2025 internal appeals — same draft universe; share of not-authorized | 11.0% (about 1 in 9) |
| Massachusetts authorized on appeal — draft report, medical/surgical subset, as reported (not recomputed in `reproduce.py`); do not merge with Virginia "reversed" | 42.8% |
| Combined count — **count only; no pooled rate** (Massachusetts definition non-uniform, Virginia denominator unstated); period decomposition inseparable: Virginia 2023–2025 pooled 33,722 + Massachusetts 2024 22,240 + Massachusetts 2025 39,586; not annual; requests, not patients | 95,548 denied / not-authorized; >276,120 requests |
| Census — verified subset, not the universe (Aimed Alliance counts 35 reform / 33 shall-grant states); California may-include, Connecticut boundary, some codings unresolved (see CSV qualifiers); 21 documents are model-language variants, not 21 independent experiments | 21 states coded; 11 template families |
| Annual exception reporting — coded yes in 2 of the 21 coded states only ("none found" for the rest); Virginia was a one-off data call | 2 (Kentucky, Massachusetts) |

## Figure

![Bar chart, vertical axis 0 to 100 percent. Share of step-therapy exception requests denied or not authorized, requests not patients, state-regulated fully-insured coverage only; Virginia and Massachusetts must not be pooled. Virginia, 2023–2025 pooled, executive summary only with exact denominator not stated: about 31 percent denied, 33,722 denied out of more than 100,000 requests. Massachusetts 2024, from a draft report with a non-uniform definition of exception request: 34.2 percent not authorized, 22,240 of 64,972 requests. Massachusetts 2025, same draft and definition warning: 35.6 percent not authorized, 39,586 of 111,148 requests. These aggregates do not prove statutory non-compliance, because denial reasons were not coded against the statutory grounds.](figures/fig1-denied-share.png)

Figure 1. Data: `results/figure-data.csv`. Alt text also in
`figures/fig1-alt.txt`. The qualifiers printed in the figure are
part of the figure; do not crop them out. Bar scale: full
height = 100%.

## Claim

> In the two states found to have published denominated counts
> of step-therapy exception requests under "shall-grant"
> statutes — Virginia (HD10 2026 executive summary, 2023–2025
> pooled, exact denominator not stated) and Massachusetts
> (draft October 2026 report, non-uniform definition) —
> regulators' own aggregates show roughly one in three requests
> denied / not authorized (~31% Virginia; 34.2% in 2024 and
> 35.6% in 2025 Massachusetts), few denials appealed (Virginia
> 4.37% of denied; Massachusetts 5.7% then 11.0% of
> not-authorized), and appeal outcomes of Virginia 50.9% reversed and
> Massachusetts 42.8% medical/surgical authorized on appeal
> (draft, as reported; the two terms are not merged). State-regulated fully-insured coverage
> only; requests, not patients; the states are not pooled and
> replication is directional only. This does not prove statutory
> non-compliance.

### The receipts in detail

**Virginia** (State Corporation Commission, Bureau of Insurance,
HD10 2026, **executive summary**; data call of comprehensive
carriers, 2023–2025 pooled; "fully-insured only" is a scope
inference from state carrier regulation — the summary itself
says only "comprehensive carriers"; self-funded, Medicare,
and Medicaid are outside the state-regulated universe): more than
100,000 exception requests (exact denominator **not stated**),
33,722 denied ("approximately 31 percent across all surveyed
specialties"), 1,473 appealed (4.37% of denied), 750 reversed
(50.9% of appeals). The full-report PDF link on the official
landing page resolves to a different document (House Document
11, on license-plate readers), so full tables are **not in
hand**. "Close to 70% approved" plus ~31% denied sums above
100%, implying rounding, a specialty-subset denominator, other
dispositions, or some mix.

**Massachusetts** (Division of Insurance, Commission on Step
Therapy Protocols, **DRAFT** October 2026 report — accepted
as final Oct 9, 2026 but still labeled DRAFT/non-final —
14 carriers;
fully-insured only): 2024 — 22,240 of 64,972 requests not
authorized (34.2%), internal appeals 5.7% of not-authorized;
2025 — 39,586 of 111,148 not authorized (35.6%), appeals 11.0%,
42.8% (medical/surgical) authorized on appeal. The draft
**warns against comparability itself**: no uniform definition of
"exception request," some carriers counted broader
prior-authorization requests, non-step denials may be included,
several large carriers reported near-zero, 2024 was
underreported, and the +71% request growth "should not be
characterized as an actual increase." It also contains
arithmetic slips (2024 rows off by +7/−6; 111 appeal outcomes
unaccounted). Replication with Virginia is **directional, not
pooled** — no pooled rate is computed anywhere in this record.

## What this does not show

- **Requests are not patients.** Repeat requests are not
  de-duplicated. Exceptions never filed, cash payment, switching
  drugs, and abandonment are invisible.
- **Non-compliance is unprovable from these aggregates.**
  Neither receipt codes denial reason against the statutory
  criterion, or response timeliness. A ~1/3 denial rate is
  equally compatible with undocumented requests.
- **Appeal reversals do not generalize.** People who appeal are
  a selected subset; the reversal rate cannot be extrapolated
  to unappealed denials.
- **External review counts are tiny and unreliable.** Carrier-
  reported external-review counts are near-zero; treat them as
  a reporting artifact, not a measure of external-review use.
- **No national rate.** Two states, one draft, one executive
  summary. Nothing here estimates a U.S. denial rate.

## 21-state census

`census.csv` codes, for each of 21 states: the shall-grant
grounds (1 contraindicated/harm, 2 expected ineffective,
3 previously tried, 4 best-interest, 5 stable/positive
outcome), standard and exigent (urgent) response clocks,
whether silence counts as granted ("deemed granted"), and
annual reporting — with a source URL and qualifier per state.

| Census finding (qualifier inseparable) | Value |
|---|---|
| Template families — most states copy shared model language; 21 documents ≠ 21 independent experiments; California may-include and Connecticut boundary cases included as coded, New York grounds 4–5 and Colorado clock unresolved | 11 families (see `reproduce.py` partition); classic five-ground 72h/24h family largest as coded |
| Virginia/Massachusetts family | Four grounds, no best-interest ground (shared by VA and MA) |
| Narrow outlier | Ohio: 3 grounds, 10-day clock |
| Deemed granted on silence | 14 yes, 1 no (Virginia), 6 unverified |
| Virginia clock | No deemed-granted clause identified (coded 0); response may be a supplementation request per statute qualifier — supplementation coding is not a separate CSV column, so no "only state" claim is made |
| Annual exception reporting | Coded yes only for Kentucky and Massachusetts of 21 ("none found" elsewhere); Virginia one-off data call |
| Wider context (Aimed Alliance, June 2025, secondary source) | 35 states with some step-therapy reform; 33 requiring exceptions be granted in specified circumstances — this census codes a verified subset, not the universe |

## Covered lives: documents ≠ lives

State shall-grant laws reach state-regulated fully-insured
coverage. Self-funded employer plans (63–67% of
employer-covered workers, KFF 2024/2025) are exempt under
federal ERISA preemption. National commercial fully-insured
group coverage (~47.0–49.9M lives; KFF / Mark Farrah,
definitional swing noted) plus the individual market
(20.5–25.2M) totals ~67.5–75.1M lives — a **national universe
bound** (mixed years/definitions), not shall-grant covered
lives: **19.9–22.1% of U.S. residents even if every such life
sat in a shall-grant state**, so any "≥80% of
Americans covered" claim fails under every swing of these
inputs. Conversely the phenomenon is not trivial: the Virginia
(2023–2025 pooled) and Massachusetts (2024 + 2025) receipts
alone record 95,548 denied/not-authorized requests (requests,
not patients; count only with that period decomposition, no
pooled rate). Exact covered-lives denominators for the
Virginia/Massachusetts reporting universes do not exist in the
receipts.

## Words used

- **Step therapy:** insurer requirement to try a preferred drug
  first before covering the requested drug.
- **Exception request:** a request to skip the required first
  drug. (Some statutes say "exemption"; the counts here use
  "exception.")
- **Shall-grant:** statute wording that the exception *shall*
  (must) be granted when a listed ground is documented.
- **Grounds:** the listed reasons (contraindicated, expected
  ineffective, previously tried, best-interest, stable on the
  requested drug).
- **Fully-insured:** coverage where the insurer bears the risk;
  state insurance law applies. **Self-funded:** the employer
  bears the risk; state insurance mandates generally do not
  apply (ERISA preemption).
- **Denominator:** the total a percentage is divided by.
  Virginia's exact denominator is not stated.
- **Deemed granted:** if the insurer does not respond by the
  deadline, the request counts as granted.
- **Exigent clock:** the faster response deadline for urgent
  cases. **Supplementation clock:** a deadline to ask for more
  information instead of deciding.
- **Pooled:** combined into one rate. Pooling Virginia and
  Massachusetts is barred here (different definitions, missing
  denominator).
- **Preliminary / Settled:** this repository's checking labels.
  Neither means peer-reviewed. See the status note at the top.

## Reproduce

One command, Python 3 standard library only, no downloads:

```bash
python3 reproduce.py
```

It recomputes the headline percentages that have stated
numerator/denominator inputs (Virginia appeal shares;
Massachusetts not-authorized and appeal shares), the census
partition, and the covered-lives bound from the stated inputs
in the script and in `census.csv`, and prints the qualifiers
with the numbers. Massachusetts 42.8% authorized-on-appeal is
as-reported in the draft and is not recomputed. It
does not re-fetch the regulator reports; the source links below
are the public originals. Inputs are regulator-reported
aggregates only — no participant-level data.

## Sources

Primary sources first. Census per-state sources are in
`census.csv` (one URL and qualifier per state).

- Virginia HD10 executive summary:
  https://rga.lis.virginia.gov/Published/2026/HD10
  (the full-report link there resolves to House Document 11, a
  different document — checked 2026-12-30)
- Massachusetts DRAFT October 2026 report:
  https://www.mass.gov/doc/draft-report-of-commission-on-step-therapy-accepted-10062026-accessible/download
- Massachusetts Commission page and October 2026 minutes:
  https://www.mass.gov/info-details/commission-on-step-therapy-protocols ·
  https://www.mass.gov/doc/step-therapy-commission-meeting-minutes-10132026-draft/download
- Virginia statute:
  https://law.lis.virginia.gov/vacode/38.2-3407.9:05/
- Massachusetts statute:
  https://www.mass.gov/info-details/mass-general-laws-c176o-ss-12a
- Kentucky reporting statute and regulation:
  https://law.justia.com/codes/kentucky/2022/chapter-304/subtitle-304-17a/section-304-17a-1631/ ·
  https://apps.legislature.ky.gov/Law/kar/titles/806/017/280/
- Aimed Alliance 2025 state report (secondary map):
  https://aimedalliance.org/wp-content/uploads/2025/06/AA-2025StateReport_June_2025.pdf
- KFF insurer financial performance / NAIC analysis:
  https://www.kff.org/medicare/health-insurer-financial-performance/
- KFF individual-market enrollment:
  https://www.kff.org/affordable-care-act/individual-market-enrollment-continues-to-fall-through-mid-2026/
- Mark Farrah enrollment trends:
  https://www.markfarrah.com/mfa-briefs/five-year-health-enrollment-trends/
- ERISA preemption explainer (Connecticut OLR):
  https://cga.ct.gov/2020/rpt/pdf/2020-R-0214.pdf
- Census QuickFacts, Virginia/Massachusetts (resident-population
  sanity anchors only, not covered lives):
  https://www.census.gov/quickfacts/fact/table/VA,MA/VET605224

## AI-use disclosure

This record was assembled by Muse AI agents directed by
Tanmay Patil, from public regulator reports and statute texts on
2026-12-30, under human direction (Tanmay Patil), with no
contact with any regulator, carrier, or patient. Aggregates
only; no participant-level data. Numbers were recomputed from
the cited sources (`reproduce.py`); interpretive claims are the
agent's and should be independently checked before any use.
AI-agent checking within this programme is not external peer
review. See also `AI_DISCLOSURE.md`.

## License

Code (`reproduce.py`): MIT — see `LICENSE-MIT`.
Written notes, figure, and derived aggregate results
(`results/`, `census.csv` coding): Creative Commons Attribution
4.0 International (CC BY 4.0) — see `LICENSE-CC-BY-4.0`.
The underlying regulator reports and statute texts are public
sources cited above; they are not relicensed here. Attribute
this record and the original regulator source for any number
you reuse, with its qualifiers.

## How to cite

Patil, T. Step-therapy exception requests: what regulators
counted in Virginia and Massachusetts
(`step-therapy-exception-denials/`). Biology Research Records,
Preliminary record, 2026-12-30. Cite the repository URL,
version, and commit you read; no DOI assigned. Quote any number
only with its qualifiers: Massachusetts draft and non-uniform
definition, Virginia executive summary with exact denominator
not stated, no pooled rate, requests not patients,
fully-insured only, and non-compliance unprovable from these
aggregates.
