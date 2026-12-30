# Low-dose colchicine (Lodoco): even reading the label's undefined "multiple risk factors" as at least 3 of 5, the potential pool is 53.1M US adults, 58.5% primary-prevention label-only, vs a 15.9M CAD pool (guideline-eligible upper bound) and a 6.7M LoDoCo2-like pool (NHANES 2017–Mar2020, adults aged 20+; potential pools only — not eligible, prescribed, covered, or expected to benefit)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — digital research record, 2026-12-30. Staging
copy; not yet published. Not peer-reviewed. Not clinical guidance.
Settled, if later logged, means independent rerun + claims audit +
record-specific gates + promotion — Settled is not peer review either.
No promotion is logged; gate state is in [`GATES.md`](GATES.md). A
label/guideline/trial/payer gate count is NOT a recommendation to treat,
screen, prescribe, or cover, and NOT evidence anyone was harmed,
under-treated, over-treated, or denied care.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. No first,
discovery, or priority claim. Status does not transfer or inherit
through citation, grouping, linking, or between arms of a combined
record. Cite this record, not a bundle, for its numbers.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [The gates compared](#the-gates-compared) ·
[Payer operationalisation](#payer-operationalisation) ·
[Claim, and what is not claimed](#claim-and-what-is-not-claimed) ·
[Headline results](#headline-results) ·
[Prior work](#prior-work-and-novelty-stated-narrowly) ·
[Methods](#methods) · [Data and provenance](#data-and-provenance) ·
[Limitations](#limitations) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

Low-dose colchicine 0.5 mg (Lodoco) was approved by the FDA in June 2023
to reduce heart attack, stroke, coronary revascularisation, and
cardiovascular death in adults "with established atherosclerotic
disease **or with multiple risk factors for cardiovascular disease**."
The pivotal trial behind the label, LoDoCo2, studied only people with
stable coronary artery disease (CAD). US and European guidelines
likewise recommend considering colchicine only for chronic coronary
disease (secondary prevention). The label, however, never says which
risk factors count, or how many "multiple" means. In every public FDA
document retrieved — the current label (revised 8/2024), the original
06/2023 label, the approval letter, and the FDA summary (CDTL) review —
the phrase was applicant-proposed verbatim and no risk-factor list,
count, or risk floor is given. The separate full FDA clinical review
has not yet been read, so this record says "no definition in the
label, approval letter, or summary review," never "the FDA never
defined it anywhere."

**Headline (one estimand, a stress test).** Even under a
stricter-than-literal reading of "multiple" — at least 3 of 5 common
risk factors (hypertension, diabetes, told high cholesterol, current
smoking, BMI ≥30) counted in NHANES 2017–Mar2020 — the label's
potential pool is **53.1M US adults aged 20+** (95% CI 47.9–58.2M),
**3.34× the 15.9M CAD pool** (the guideline-eligible upper bound;
guidelines add qualifiers this pool does not apply) and about 8× the
6.7M LoDoCo2-like pool. **58.5% of that headline pool (31.1M people)
is primary-prevention label-only**: no established atherosclerotic
cardiovascular disease (ASCVD), a population no pivotal colchicine
trial studied. That is an evidence-transport gap — the label reaches
far beyond the studied population — not evidence those people would
benefit or be harmed. The pool is a gross potential pool:
contraindications are not subtracted, so it overstates any treatable
count.

Other readings of "multiple" are sensitivities, not headlines. The
**maximum (literal-minimum) reading**, at least 2 of 5 risk factors,
gives a 101.0M potential pool, 78.2% primary-prevention label-only —
quote it only as the maximum sensitivity reading. A stricter reading,
at least 4 of 5, still gives 29.6M, 1.87× the CAD pool. Every reading
exceeds the CAD and trial-like pools; the headline does not depend on
choosing the largest one.

Payers, who must operationalise the undefined arm, split. In a census
of 25 codable publicly posted US coverage documents (accessed
2026-12-30), 11 (44.0%) restrict to established atherosclerotic
disease / secondary prevention and 14 (56.0%) retain a
multiple-risk-factor arm, usually with extra gates. **No document
(0/25) states a numeric risk-factor count**, and the risk-factor lists
that do appear disagree with each other. This is a
convenience sample of documents, not covered lives — see
[Payer operationalisation](#payer-operationalisation).

**Potential pool ≠ eligible ≠ prescribed ≠ covered ≠ benefit.** Actual
receipt is orders of magnitude below any pool: under 1% of eligible
CAD in published uptake studies, and 723 Medicare Part D Lodoco claims
in 2024 (CMS Medicare Part D Spending by Drug 2024, primary-verified 2026-12-30: 723 claims, 294 beneficiaries; Part D is one payer slice, not a national
user count). No public aggregate was found splitting
colchicine-for-cardiovascular-disease receipt by primary vs secondary
prevention, so no primary-prevention exposure number is estimated
here. Nothing in this record shows overtreatment or undertreatment.

![Horizontal bar chart, single panel, potential pools only (not eligible, prescribed, covered, or expected to benefit). Survey-weighted millions of US adults aged 20 or older, NHANES 2017 to March 2020, whiskers are 95 percent confidence intervals. Top to bottom: LoDoCo2-like approximate pool 6.7M (4.9 to 8.5M); CAD pool, guideline-eligible upper bound, 15.9M (12.5 to 19.3M); ASCVD pool, CAD or stroke, 22.0M (18.5 to 25.5M); sensitivity, strict reading, label pool at least 4 of 5 risk factors, grey hatched, 29.6M (25.8 to 33.4M); headline stress test, label pool at least 3 of 5 risk factors, solid with thick outline, 53.1M (47.9 to 58.2M); of which headline pool, primary-prevention label-only, no ASCVD and at least 3 of 5 risk factors, dotted, 31.1M (27.9 to 34.2M); sensitivity, maximum reading, label pool at least 2 of 5 risk factors, grey hatched, 101.0M (92.2 to 109.9M). Same numbers in the key-numbers table below.](figures/fig1_colchicine_pools.png)

*Figure 1. Potential pools only — not eligible, prescribed, covered, or
expected to benefit. NHANES 2017–Mar2020, adults ≥20, survey-weighted
millions, whiskers 95% CI. The ≥3-of-5 bar is the headline stress
test; the ≥2 maximum and ≥4 strict readings are grey-hatched
sensitivities, labelled in text so the distinction does not depend on
colour. Same numbers in the table below; alt text in
[`ACCESSIBILITY.md`](ACCESSIBILITY.md).*

## Key numbers

NHANES 2017–Mar2020 primary, adults ≥20, Taylor-linearised SEs;
95% CI = estimate ± 1.96 × SE. Full machine-readable table:
[`results/colchicine_pools.csv`](results/colchicine_pools.csv).

### Headline estimand and comparators

| Pool (potential pool only) | n (people) | Millions (95% CI) | Denominator / note |
|---|---:|---:|---|
| **Headline: label pool, "multiple" = ≥3 of 5 risk factors** | **2,292** | **53.1 (47.9–58.2)** | **US adults ≥20; 3.34× CAD pool (95% CI 2.8–3.9)** |
| **Of which: primary-prevention label-only (no ASCVD, ≥3 RF)** | **1,334** | **31.1 (27.9–34.2)** | **58.5% (54.4–62.6) of headline label pool** |
| CAD pool (guideline-eligible upper bound; self-report CHD/angina/MI) | 668 | 15.9 (12.5–19.3) | US adults ≥20; guideline qualifiers not applied |
| ASCVD pool (CAD or stroke) | 958 | 22.0 (18.5–25.5) | US adults ≥20 |
| LoDoCo2-like approximate pool (CAD 35–82, statin, no heart failure, eGFR ≥50) | 245 | 6.7 (4.9–8.5) | Upper bound; angiographic proof, stability, run-in unobserved |

### Sensitivity readings (never headline)

| Reading (potential pool only) | n (people) | Millions (95% CI) | Note |
|---|---:|---:|---|
| Maximum reading: label pool, "multiple" = ≥2 of 5 RF | 4,046 | 101.0 (92.2–109.9) | 6.37× CAD; quote only as maximum sensitivity |
| Of which: primary-prevention label-only (no ASCVD, ≥2 RF) | 3,088 | 79.0 (71.5–86.5) | 78.2% (75.3–81.1) of ≥2 label pool |
| Strict reading: label pool, "multiple" = ≥4 of 5 RF | 1,320 | 29.6 (25.8–33.4) | 1.87× CAD |
| Alt risk-factor set: ASCVD or ≥2 of 3 clinical factors (hypertension/diabetes/told high cholesterol) | 2,658 | 61.8 | Sensitivity; see CSV for SE |
| Age ≥50 and (ASCVD or ≥2 RF) | 2,946 | 67.6 | Sensitivity; see CSV for SE |

Comparator note: against the ASCVD pool (22.0M, the label's own established-disease arm) the ≥3 headline ratio is 2.41×, not 3.34×; the majority-primary share is rung-specific (58.5% at ≥3, 25.7% at the ≥4 strict reading), while the primary-only count remains 7.6M even at ≥4.

Replication (NHANES 2021–23, same definitions): headline ≥3 label pool
55.2M; CAD pool 15.3M; primary-prevention label-only (≥3) 33.7M,
61.0% of the ≥3 label pool; maximum-reading ≥2 pool 100.0M. Structure
and levels replicate. Full table in the CSV.

### Conditional sensitivity — hsCRP (not a current rule)

The ACC 2025 Scientific Statement on Inflammation lists hsCRP ≥2 mg/L
as a marker of residual inflammatory risk and, in a separate bullet,
says colchicine "can be considered" in chronic stable CAD. **It does
not state an hsCRP gate for colchicine.** The numbers below are
conditional only: *if* hsCRP ≥2 mg/L were used as a gate, 42.5%
(95% CI 36.7–48.4; 2021–23: 49.3%) of the CAD pool **with hsCRP
measured** (denominator 14.9M, n=618 — not the full 15.9M CAD pool)
would fall below it, although LoDoCo2 and COLCOT enrolled with no
hsCRP entry threshold. The hsCRP 2–10 mg/L variant (excluding
acute-phase values >10) is 45.0% (36.9–53.1) of CAD with hsCRP
measured, so the split is not an acute-inflammation artefact.
LoDoCo2-like with hsCRP <2 mg/L: 47.3% (42.2–52.3). Never quote this
as "the gate excludes 42.5%" — no such gate is stated.

**Public data:** NHANES via CDC
(https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/ and
…/2021/DataFiles/) — raw participant-level data not redistributed;
[`download_data.py`](download_data.py) fetches from source.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
derived aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data and label/guideline/payer text under their own terms.
**Reproduce:** `bash reproduce.sh` (scratch outside package).
**Words used below:** *label pool* = people inside the FDA indication
wording under a stated reading; *potential pool* = a headcount inside
a gate, before eligibility, prescribing, coverage, or benefit;
*primary-prevention label-only* = inside the label pool only via the
multiple-risk-factor arm, with no established ASCVD;
*evidence transport* = applying trial results beyond the studied
population; *survey weight / strata / PSU* = NHANES design variables
used for population totals and standard errors.

## The gates compared

| Gate | Source (verified 2026-12-30) | Text | Operationalised here | Unobservable / bias |
|---|---|---|---|---|
| FDA label | Lodoco USPI rev. 8/2024 (DailyMed; original 06/2023); approval letter; FDA summary/CDTL review | "established atherosclerotic disease or with multiple risk factors for cardiovascular disease" — applicant-proposed verbatim; no risk-factor list, count, or risk floor in label, approval letter, or summary review; full clinical review not yet read | ASCVD (CAD/stroke self-report) or ≥3 of 5 RF headline; ≥2 maximum and ≥4 strict sensitivities | PAD/TIA/revascularisation not captured → ASCVD understated, primary-only share overstated (direction known) |
| Guideline (chronic coronary) | 2023 AHA/ACC chronic coronary disease guideline, §4.3.4, Class 2b, LOE B-R | "In patients with CCD, the addition of colchicine for secondary prevention may be considered to reduce recurrent ASCVD events." | CAD self-report pool = guideline-eligible upper bound | Very-high-risk / maximal-GDMT qualifiers unapplied → pool overstates guideline-concordant count |
| Guideline (post-ACS) | 2025 ACC/AHA/ACEP/NAEMSP/SCAI acute coronary syndromes guideline, §11.4, Class 2b, B-R | "In patients after ACS, low-dose colchicine may be reasonable to reduce risk of MACE." | Qualitative; secondary prevention only | Post-ACS timing unobserved in NHANES |
| Guideline (ESC) | ESC 2024 chronic coronary syndromes, Class IIa, Level A | Low-dose colchicine 0.5 mg daily "should be considered" in CCS with atherosclerotic CAD (wording as tabulated in secondary sources; verify against Eur Heart J 2024;45:3415–3537 before quoting) | Qualitative contrast | — |
| Trial | LoDoCo2 (label §14): stable CAD, 35–85, clinically stable ≥6 months; COLCOT post-MI | No hsCRP entry threshold in either trial | CAD 35–82, on statin, no heart failure, eGFR ≥50 (upper bound) | Angiographic proof, stability, run-in unobserved → overstates trial-like count |
| Biomarker | ACC 2025 Scientific Statement on Inflammation (ACC summary, 1 Dec 2025) | Separate bullets: hsCRP ≥2 mg/L = residual inflammatory risk; "Colchicine can be considered … in patients with chronic stable CAD." **No hsCRP gate on colchicine stated.** | Conditional sensitivity only (see above) | Single hsCRP measurement; missingness handled by measured denominator |
| Payer | 25-document census, [`results/census.csv`](results/census.csv) | Split: 11/25 secondary-only, 14/25 retain multiple-RF arm; 0/25 numeric RF count; 0/25 hsCRP requirement | Qualitative census; documents, not covered lives | Convenience sample; 0/25 Part D documents retrieved |
| EU label (contrast) | EMA SmPC, authorised 24 Jul 2026 | "secondary prevention … coronary disease stable for at least 6 months" — no multiple-risk-factor arm | Qualitative contrast | — |

## Payer operationalisation

Census of publicly posted US Lodoco coverage documents, accessed
2026-12-30 under pre-stated coding rules
([`results/census.csv`](results/census.csv),
[`results/aggregates.csv`](results/aggregates.csv)). Denominator:
43 documents found = 25 codable + 6 no-coverage/excluded + 12
criteria-not-public. Of the 25 codable: **11 (44.0%) secondary-only**
(established atherosclerotic disease / secondary prevention) and
**14 (56.0%) retain the multiple-risk-factor arm**. Sensitivities
agree: template-deduplicated 10/17 retain the arm (58.8%);
no-coverage-inclusive 14/31 (45.2%); generic-policy-excluded 11/22
(50.0%); weaker-source-excluded 13/23 (56.5%).

Within the 14 multiple-risk-factor documents: background/GDMT therapy
required 8/14, specialist 5/14, step therapy 5/14, statin-specific
2/14, risk-factor lists appear in some documents (lists disagree; count pending recode), 2 with no extra
friction at all. **Numeric risk-factor count required: 0/25. hsCRP
requirement: 0/25.** No Part D prior-authorisation criteria were
retrieved publicly (0/25). This is a convenience sample of publicly
posted criteria — document counts, not enrollment or market-share
weights — and that caveat is inseparable from the split. It shows
operationalisation heterogeneity, not how many covered lives sit
under each gate, and not that anyone was denied care.

Receipt, for scale: published uptake under 1% of eligible CAD
(single-system, to Jun 2023); cardiologists 2.8–4% of US colchicine
prescriptions 2018–Feb 2024; 1.2% of ASCVD adults on any colchicine
(Epic COSMOS, 2023–Apr 2026); Medicare Part D 723 Lodoco claims /
$605,582 in 2024 (CMS Medicare Part D Spending by Drug 2024, primary-verified; do not convert to a national
user count). In NHANES 2017–Mar2020, 0.7% (n=9) of the CAD pool
reported a colchicine prescription for any indication — pre-label,
mostly gout-era use, context only. No public aggregate splitting
receipt by primary vs secondary prevention was found.

## Claim, and what is not claimed

**Claim.** Even reading the Lodoco label's undefined "multiple risk
factors" more strictly than its literal minimum (≥3 of 5 common risk
factors), the label potential pool is 53.1M US adults aged 20+
(NHANES 2017–Mar2020; 95% CI 47.9–58.2M), 3.34× the 15.9M CAD pool
(guideline-eligible upper bound) and about 8× the 6.7M LoDoCo2-like
pool, and 58.5% of that pool (31.1M) is primary-prevention
label-only — no established ASCVD, a population no pivotal colchicine
trial studied. Payers operationalise the undefined arm
inconsistently (14/25 codable documents retain it, 11/25 restrict to
secondary prevention, 0/25 state a numeric count). Potential pool ≠
eligible ≠ prescribed ≠ covered ≠ benefit; actual receipt is under
about 1%.

**Not claimed:** that anyone in the label pool is eligible in a
clinical sense, should be prescribed colchicine, would benefit, was
over- or under-treated, or was denied coverage; that hsCRP ≥2 mg/L is
an ACC condition for colchicine (it is not stated as one) or should
be a prescribing gate; any estimate of primary-prevention prescribing
(no public aggregate found); any priority/first claim. CLEAR SYNERGY
(post-MI, neutral, HR 0.99) further separates label breadth from
settled evidence — cited for context, direction not overclaimed.

## Headline results

Design-based SEs: Taylor linearisation over SDMVSTRA/SDMVPSU, MEC
weights (WTMECPRP 2017–Mar2020; WTMEC2YR 2021–23); ratio SEs by
linearisation; 95% CI = estimate ± 1.96 × SE. Machine-readable
results in [`results/colchicine_pools.csv`](results/colchicine_pools.csv),
payer census in [`results/census.csv`](results/census.csv) and
[`results/aggregates.csv`](results/aggregates.csv); columns in
[`results/DATA-DICTIONARY.md`](results/DATA-DICTIONARY.md). Prestated
kill criteria and verdicts: [`PRESTATE.md`](PRESTATE.md). The
2021–23 replication of the headline estimand (55.2M) is a replication,
not a second headline.

## Prior work, and novelty stated narrowly

The qualitative "label broader than trials" point is owned in
reviews; the CAD-on-statin / LoDoCo2-eligible census is owned by JACC
Advances 2025 (9.2M CAD on statin, 6.9M eligible, uptake <1% — the
LoDoCo2-like 6.67M here validates against their 6.9M). Residue
claimed here, search-bounded: no crossed label-ladder
(undefined-risk-factor-count, single-estimand stress test) ×
guideline × trial census with a payer operationalisation census was
found in the searches run 2026-12-30 (queries in
[`GATES.md`](GATES.md)). A primary-prevention meta-analysis abstract
(ACC 2026) exists; it does not size the label pool.

## Methods

Adults ≥20 with MEC weight >0. CAD = self-report CHD/angina/MI
(MCQ160C/D/E); ASCVD = CAD or stroke (MCQ160F). Risk-factor set =
hypertension (BPQ020, ever told), diabetes (DIQ010, ever told), told
high cholesterol (BPQ080), current smoking (SMQ040, every day or some
days), BMI ≥30 (BMXBMI) — analyst-chosen because the label defines
none; the headline is the pre-declared ≥3 stress test, with ≥2
maximum and ≥4 strict readings as labelled sensitivities, and no
number should be quoted without its reading. Missing items count as
absent (conservative for pool size; per-row denominators in the CSV).
LoDoCo2-like is an upper bound (see gate table). eGFR by CKD-EPI
2021. The 2021–23 public file has no drug names, so statin/trial/
receipt legs are primary-cycle only. The label says "adult"; ages
18–19 are excluded by the ≥20 design. Software pinned in
[`requirements.txt`](requirements.txt).

## Data and provenance

Summary; full detail in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md):
NHANES public XPT files downloaded 2026-12-30 from CDC, aggregates
only shipped, raw participant-level data never redistributed. Payer
documents accessed 2026-12-30, URLs in `results/census.csv`.
Label/guideline sources verified 2026-12-30 as dated in the gate
table.

## Limitations

Self-report CAD/ASCVD misclassification moves levels, not the
multi-fold ratio. The ASCVD definition misses PAD, TIA, and
revascularisation history, so the primary-prevention label-only share
is overstated in a known direction. Risk-factor operationalisation is
analyst-made — a defensible narrower reading (for example a risk-score
floor the label does not state) would shrink the pool; the ≥4 strict
sensitivity (29.6M, 1.87× CAD) bounds that direction within this
risk-factor set. Contraindications (renal failure, severe hepatic
impairment, interacting drugs) are not subtracted — pools are gross
potential pools, overstated as treatable counts. Single hsCRP
measurement; hsCRP missingness handled by measured-denominator
shares. Era transport: NHANES 2017–2023 pools vs a 2023 label. The
payer census is a convenience sample of public documents, not a
market-share-weighted census, with no Part D documents retrieved.
The full FDA clinical review has not been read; provenance wording is
bounded accordingly. The Part D receipt figure is a secondary
tabulation pending primary CMS verification. What would change the
conclusion: a definition of "multiple" in the full clinical review,
or a payer census weighted by covered lives showing near-uniform
secondary-only restriction.

## Reproduction

`bash reproduce.sh` — downloads public NHANES files to scratch
outside the package, regenerates `results/colchicine_pools.csv` and
Figure 1, prints MATCH/MISMATCH vs packaged values, exits non-zero
on mismatch. The payer census CSVs are a dated manual census and are
not regenerated by the script. Raw participant-level data are never
redistributed; aggregates only. Python 3.12; deps pinned in
`requirements.txt`.

## AI-use disclosure

Substantial AI assistance: candidate generation, code, drafting, and
audits by Muse agents directed by Tanmay Patil. Independent
recomputation reproduced every headline number exactly (see
[`CHANGELOG.md`](CHANGELOG.md)); attacker audit and gate state in
[`GATES.md`](GATES.md). Human responsibility: Tanmay Patil.

## Repository layout

`README.md` this record · `PRESTATE.md` kill criteria · `GATES.md`
gate ledger · `CHANGELOG.md` · `DATA_PROVENANCE.md` ·
`ACCESSIBILITY.md` figure alt text and accessibility notes ·
`INDEX-LINE.md` · `STAGING-ALLOWLIST.md` · `LICENSES.md` ·
`LICENSE-MIT` · `LICENSE-CC-BY-4.0` · `code/compute.py` ·
`download_data.py` · `reproduce.sh` · `requirements.txt` ·
`results/colchicine_pools.csv` · `results/census.csv` ·
`results/aggregates.csv` · `results/DATA-DICTIONARY.md` ·
`figures/fig1_colchicine_pools.png`.

## How to cite

Patil T. Low-dose colchicine (Lodoco): even reading the label's
undefined "multiple risk factors" as at least 3 of 5, the potential
pool is 53.1M US adults, 58.5% primary-prevention label-only, vs a
15.9M CAD pool (guideline-eligible upper bound) (NHANES 2017–Mar2020;
potential pools only — not eligible, prescribed, covered, or expected
to benefit). Preliminary, 2026-12-30. Quote numbers only with their
qualifiers and risk-factor reading; quote 101.0M / 78.2% only as the
maximum (≥2) sensitivity reading.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); text, figures, derived
aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data and quoted label/guideline/payer text under their own
terms. See [`LICENSES.md`](LICENSES.md).
