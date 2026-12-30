# Diet/activity counselling risk-factor pool, documented vs measured: 48.5% documented vs 83.2% measured among 221.27M complete-case adults (NHANES 2021–23), crossed with a 26-document payer census — a documentation-and-intensity gap, not an eligibility count

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — digital research record, 2026-12-30.
Not peer-reviewed. Not clinical guidance. Settled, if later logged, means
independent rerun + claims audit + record-specific gates + promotion —
Settled is not peer review either. Independent fresh-download reruns are
logged in [`CHANGELOG.md`](CHANGELOG.md); no promotion is logged.
A guideline grade or a payer-document gate count is NOT a recommendation
to treat, screen, prescribe, or cover, and NOT evidence anyone was
harmed, under-treated, over-treated, or denied care.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. No first, discovery,
or priority claim. Status does not transfer or inherit through citation,
grouping, or linking. Cite this record, not a bundle, for its numbers.

**Contents:** [In plain language](#in-plain-language) · [Caveats](#caveats--read-first) · [The gates compared](#the-gates-compared) · [Claim, and what is not claimed](#claim-and-what-is-not-claimed) · [Headline results](#headline-results) · [Prior work](#prior-work-and-novelty-stated-narrowly) · [Methods](#methods) · [Data and provenance](#data-and-provenance) · [Limitations](#limitations) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [Repository layout](#repository-layout) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

The USPSTF (2020, Grade B) recommends intensive healthy-diet and
physical-activity counselling — in the trials, a median of 12 contacts,
about 6 hours over 6–18 months — for adults with cardiovascular risk
factors such as hypertension/elevated blood pressure or dyslipidemia
(abnormal blood lipids). This record asks a narrower question: how many
adults meet that risk-factor description on values **measured at an exam**,
versus how many already have the risk factor **documented** (they report
having been told they have hypertension or high cholesterol, or take
medication for it)? And when payers turn the recommendation into billing
rules, which of those two groups can actually trigger the benefit?

Among 221.27M complete-case adults in NHANES 2021–23 (adults with BMI,
blood pressure, total cholesterol, and HDL all measured; n=5,496 — this
denominator is **not** all US adults, and every millions figure in this
record carries that qualifier), 83.22% (184.14M complete-case adults) meet
the measured risk-factor definition, but only 48.54% (107.40M) have a
documented risk factor. The difference — a measured-but-undocumented band
of 34.68 percentage points, 76.74M complete-case adults, 41.7% of the
measured pool — is concentrated at age 18–39 (66.66% measured vs 18.46%
documented). Adding the recommendation's other arms (10-year PCE risk
≥7.5%, LDL/triglycerides, metabolic-syndrome proxy) moves the pool by
about 1 percentage point or less, so the split is not an artefact of
which arm of the guideline one operationalises.

Crossed with how payers operationalise the benefit (26 codable documents;
documents are not covered lives — see caveats), 15 of 26 documents (58%)
require a documented diagnosis/medical-condition code for no-cost-share
processing, none gates on known-vs-measured status as such or on PCE
risk, and explicit intensity caps range from 3 hours/year (half the
trial contact time) to uncapped. Medicare's cardiovascular intensive
behavioural therapy benefit (G0446) is one 15-minute visit per year —
1/24 of trial contact time — with 1.5% claims receipt among traditional
Medicare beneficiaries in 2025. So the band faces a documentation-and-
intensity gap: in about half of documents it must first be converted to
a coded diagnosis at a screening encounter, and even documented adults
often face caps well below trial intensity. That is not a claim that
anyone was denied care, that the full measured pool should receive
counselling, or that commercial intensive-counselling receipt is known —
it is unmeasured in open data, and this record says so rather than
filling it in.

## Caveats — read first

> **Headline and qualifiers are inseparable.** Denominator: 221.27M
> complete-case adults (NHANES 2021–23, age ≥18 with BMI/BP/total
> cholesterol/HDL observed, n=5,496), which is 87.18% of the 253.82M
> weighted adult population — never quote "184M" or any millions figure
> here without "complete-case adults", and never as all US adults or as
> an eligibility count. Documented 48.54% and measured 83.22% are quoted
> together; the 76.74M band is their difference, not a separate
> population. Single-visit BP/lipids overstate persistent risk factors;
> total cholesterol ≥200 mg/dL and isolated low HDL are analyst
> operationalisations of "dyslipidemia"; documented status uses
> told/medicated self-report proxies. The payer census counts documents
> found, not covered lives, market share, or a probability sample;
> documents ≠ lives is inseparable from every census share. Pool ≠
> entitlement ≠ delivery ≠ benefit.

![Stacked bar chart, four groups of NHANES 2021–23 complete-case adults (denominator 221.27M, n=5,496). Blue segment = documented risk factor (told/medicated hypertension or cholesterol); orange segment on top = measured at exam but not documented; bold label = measured total with 95% CI whiskers. All complete-case adults: documented 48.5%, band +34.7pp, measured 83.2%. Age 18–39: documented 18.5%, band +48.2pp, measured 66.7%. Age 40–64: documented 57.5%, band +32.7pp, measured 90.2%. Age 65+: documented 81.8%, band +15.7pp, measured 97.5%. Identical numbers in the key-numbers table below.](figures/fig1_documented_vs_measured.png)

*Figure 1. Documented vs measured USPSTF diet/activity risk-factor pool,
NHANES 2021–23 complete-case adults (221.27M, n=5,496). The orange band
is measured-but-undocumented. Same numbers in the table below.*

### Key-numbers table

| Gate / cell | n (people) | Estimate (95% CI) | Weighted population | Denominator (exact) |
|---|---|---|---|---|
| Documented/known RF (told/medicated HTN or cholesterol) | 3,037 | 48.54% (46.3–50.7) | 107.40M | 221.27M complete-case adults, NHANES 2021–23 (n=5,496) |
| Measured RF (documented, or BP ≥120/80, or TC ≥200/low HDL) | 4,721 | 83.22% (81.6–84.9) | 184.14M | 221.27M complete-case adults (n=5,496) |
| Band: measured but not documented | 1,684 | 34.68pp (33.2–36.1); 41.67% of measured pool | 76.74M | 221.27M complete-case adults (n=5,496) |
| Symmetric strict rung (told/med both arms, BP ≥130/80, TC ≥240/low HDL) | 4,193 | 72.53% (70.0–75.0) | 160.48M | 221.27M complete-case adults (n=5,496) |
| No risk factor (clean complement; Mozaffarian restatement, not claimed) | 563 | 12.69% (10.7–14.7) | 28.07M | 221.27M complete-case adults (n=5,496) |
| Age 18–39 documented / measured | 284 / 1,013 | 18.46% (16.0–21.0) / 66.66% (63.9–69.4) | 14.83M / 53.56M | 80.35M complete-case adults 18–39 (n=1,530) |
| Age 40–64 documented / measured | 1,330 / 2,013 | 57.47% (54.8–60.1) / 90.21% (88.5–91.9) | 53.60M / 84.14M | 93.27M complete-case adults 40–64 (n=2,225) |
| Age 65+ documented / measured | 1,423 / 1,695 | 81.77% (78.5–85.0) / 97.46% (96.6–98.3) | 38.97M / 46.44M | 47.66M complete-case adults 65+ (n=1,741) |
| PCE ≥7.5% increment beyond measured (ages 40–79) | 43 | +0.97pp (0.6–1.4) | 1.27M | 131.71M complete-case adults 40–79 (n=3,694) |
| Payer documents requiring documented diagnosis code | 15 of 26 codable documents | 58% of documents (not lives) | — | 26 codable payer documents found (convenience census) |
| Medicare G0446 claims receipt, 2025 | 390,309 of 25.3M | 1.5% | — | Traditional Medicare beneficiaries (GAO) |

*Survey-weighted; Taylor-linearized SEs (SDMVSTRA/SDMVPSU), MEC weights
(WTMEC2YR); 95% CI = estimate ±1.96·SE. pp = percentage points. Every
NHANES number is in `results/aggregates.csv` and regenerated by
`reproduce.sh`; payer rows are in `results/payer_census.csv`.*

**Public data:** NHANES 2021–23 public files, CDC/NCHS
(https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/) — raw
participant-level data not redistributed; [`download_data.py`](download_data.py)
fetches from source. Payer documents: URLs in `results/payer_census.csv`.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
derived aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data and guideline/payer text under their own terms.
**Reproduce:** `bash reproduce.sh` (scratch outside package).
**Words used below:** *documented/known* = told or medicated hypertension
or cholesterol (self-report proxies); *measured* = documented or exam/lab
value past threshold; *band* = measured but not documented; *codable
document* = payer document stating an operational rule (codes, gate, or
cap), as opposed to restating the guideline; *pp* = percentage points.

## The gates compared

| Source | Gate | Operationalisation here | Unobservable / bias |
|---|---|---|---|
| USPSTF 2020 Grade B, healthy diet/physical activity counselling for adults with high CVD risk | Intensive counselling (median 12 contacts, ~6h) for adults with known hypertension/elevated BP, dyslipidemia, or mixed/multiple risk factors (e.g. metabolic syndrome, 10y CVD risk ≥7.5%) | Measured arm: BP ≥120/80, TC ≥200, low HDL, or told/medicated; documented arm: told/medicated only; PCE/LDL/TG/MetS arms computed as increments | "Known" in guideline text vs exam-measured values is the ambiguity this record sizes; persistent (repeat-visit) RF unobservable in single-visit NHANES — measured pool biased up |
| ACA §2713 preventive mechanism | Non-grandfathered, in-network, reasonable medical management; no cost-share for USPSTF A/B services | Payer census: how documents code the benefit (diagnosis gate, wellness code, caps) | Employer/state/product variation; documents ≠ covered lives; grandfathered plans and age 65+ (46.44M complete-case measured, 25.2% of measured pool) sit outside this mechanism |
| Medicare NCD 210.11 (G0446) / NCD 180.1 (MNT) | G0446: one 15-min primary-care visit/yr, no specific diagnosis; MNT: diabetes/CKD/transplant only, 3h yr1 / 2h later | Census rows + GAO receipt | Claims ≠ delivery; similar counselling may be unbilled/bundled |

## Claim, and what is not claimed

**Claim.** Of 221.27M complete-case adults (NHANES 2021–23 with
BMI/BP/lipids measured, n=5,496), 83.22±0.85% (184.14M) meet the USPSTF
2020 Grade B diet/activity counselling risk-factor criteria on measured
values, but only 48.54±1.12% (107.40M) have a documented (told/medicated)
hypertension or cholesterol risk factor — a 76.74M measured-but-
undocumented band, 41.7% of the measured pool, concentrated at 18–39
(66.66% measured vs 18.46% documented). The symmetric strict rung is
72.53±1.28% (160.48M complete-case adults). Adding PCE ≥7.5% (+0.97pp,
ages 40–79), LDL/TG (+0.65pp fasting subsample), or a metabolic-syndrome
proxy (+0.00pp) barely moves the pool. In a 26-document payer census,
58% of codable documents require a documented diagnosis code, none gates
on known-vs-measured or PCE, and caps range from about 3h/yr (individual-unit reading) to uncapped
against ~6h trial intensity; Medicare G0446 receipt was 1.5% of
traditional beneficiaries in 2025. The band is a documentation-and-
intensity gap, not a guideline-ambiguity or eligibility gap.

**Not claimed:** no untreated-need, benefit, harm, coverage, denial, or
priority claim; the no-risk-factor complement (~12.7%) is Mozaffarian's
(JAMA 2022), reproduced and not claimed; the measured pool is not an
eligibility or entitlement count; census shares are shares of documents,
never of covered lives; commercial intensive (≥12-contact) counselling
receipt is unmeasured in open data and is not estimated here; brief
advice rates are a ceiling, not intensive receipt.

## Headline results

Design-based SEs throughout (Taylor linearization, strata/PSU, MEC
weights; fasting arm WTSAF2YR, percentage points only — fasting weights
rescale millions, which must not be quoted as population counts).
Machine-readable results: `results/aggregates.csv` (50 aggregate rows)
and `results/payer_census.csv` (29 documents: 26 codable, 2
restatement-only, 1 dropped dated/contradictory), columns in `results/DATA-DICTIONARY.md`.

Robustness legs, including the ones that shrink the headline:
- **Symmetric strict rung** (told/medicated in both arms, BP ≥130/80,
  TC ≥240/low HDL): 72.53±1.28%, 160.48M complete-case adults. An
  asymmetric variant (65.77%) exists in the aggregates file labelled
  NOT QUOTABLE; do not quote it.
- **Other guideline arms:** PCE ≥7.5% increment beyond measured
  +0.97±0.20pp (1.27M, ages 40–79, denominator 131.71M complete-case
  adults); measured∪PCE 93.26%. LDL ≥130 ∪ TG ≥150 increment +0.65pp
  (fasting subsample); metabolic-syndrome proxy increment +0.00pp.
  Full B-pool definition ≈ measured + ~1pp.
- **Missingness:** complete cases are 87.18±0.72% of all 253.82M weighted
  adults (by age 84.17% / 90.24% / 86.65%). Documented share among all
  adults (no lab requirement) is 48.19±1.13% vs 48.54% complete-case, so
  complete-case selection does not materially move the documented share;
  the measured share cannot be checked without labs, so millions stay
  complete-case-labelled and are never rescaled to 253.82M.
- **Era replication:** NHANES 2017–Mar2020 gives measured 83.05%,
  documented 49.19%, band 72.45M (complete-case denominator 213.96M) —
  same split, earlier cycle.
- **Payer census:** 26 codable documents. Diagnosis/medical-condition
  gate 15/26 (58%). Sharpest case, with a sourcing caveat: Blue Shield of California
  BI-003 (rev. 2026-12-02) requires applicable diagnosis codes for
  no-cost-share preventive processing; secondary summaries list
  dietitian (97802–97804) preventive diagnoses as lipid/metabolic
  codes only — hypertension alone, Z71.3, and R73.03 do not unlock the
  dietitian benefit (primary diet-section pinpoint owed; code list
  secondary-sourced). Honest counter-examples exist (Priority Health:
  diagnosis not specified, preventive visit limit removed; BCBS
  Minnesota was dropped from the codable census — 2018 document,
  internally contradictory). Explicit caps include Horizon 12 combined
  units/yr (≈3h if all individual 15-min units; group units are
  30 min), Highmark 20 MNT units/yr before continued-service criteria
  with preventive counselling expressly excepted to a separate policy
  (not a 5h preventive cap), Independence 6 visits/yr (2023 guide;
  not all employers), Blue Cross NC 30 visits/yr,
  Florida Blue and Medicare MNT 3h yr1 / 2h later — against USPSTF
  ~6h trial intensity. No document gates on known-vs-measured as such,
  and none gates on PCE.
- **Arm recode (dietitian-MNT vs brief preventive counselling):** the
  diagnosis gate binds mainly the intensive dietitian/MNT arm
  (97802–97804). Of the 26 codable documents, 8 list brief preventive-
  counselling codes (99401–04 and/or G0446): 4 of those 8 carry a
  diagnosis gate, 2 require a designated wellness code, and 2 state no
  specific diagnosis (incl. Medicare G0446, capped at one 15-min
  visit/yr). The other 18 codable documents address the dietitian/MNT
  or bundled benefit without a brief-counselling route in the document;
  silence there is not evidence the preventive arm is gated. So this
  record does **not** claim brief counselling is gated — the claim is
  that the intensive/dietitian route to trial-like contact time is
  diagnosis-gated in 15/26 documents and intensity-capped in several,
  while brief routes, where stated, are short. Commercial intensive
  receipt remains unmeasured.
- **Receipt:** GAO (Nov 2026) — 390,309/25.3M (1.5%) traditional Medicare
  beneficiaries had a G0446 claim in 2025 (claims ≠ delivery). Brief
  advice is far more common (NHANES 2013–16: 42.9% of healthcare-
  utilising adults advised to increase activity) but is a ceiling, not
  intensive receipt. Commercial intensive receipt: unmeasured.

Prestated kill checks (see `PRESTATE.md`): receipt-uniformity kill did
not fire (2/13 newest documents ungated vs 80% threshold); drift kill
did not fire (independent reruns MATCH exact); PCE kill did not fire
(increment ≤1pp vs 5pp threshold).

## Prior work, and novelty stated narrowly

Mozaffarian (JAMA 2022 editorial) already estimated only ~12.2% of US
adults have no cardiovascular risk factors; this record reproduces that
complement (12.69% no measured/documented RF among complete-case adults)
and does not claim it. Awareness-gap literature owns the documented-vs-
measured split in general. The residue claimed here is only the exact
crossing: the documented-vs-measured split inside the USPSTF 2020
Grade B diet/activity pool (complete-case denominator, strict rung,
PCE/LDL/TG/MetS increments bounded) crossed with payer operationalisation
(26-document census) and intensity/receipt (caps vs ~6h; Medicare 1.5%
claims receipt). No priority claim beyond that residue.

## Methods

Estimand and definitions are in the caveats block and `code/compute.py`.
Inclusion: NHANES 2021–23 adults ≥18 with BMI, BP, total cholesterol,
HDL observed (n=5,496 of 8,153 adults; weighted 221.27M of 253.82M).
BP = mean of readings 2–3, fallback reading 1. Documented =
BPQ020/BPQ150/BPQ080/BPQ101D told/medicated items. Measured adds
BP ≥120/80, TC ≥200 mg/dL, HDL <40 (men) / <50 (women). PCE = Goff
et al. 2013 pooled cohort equations, ages 40–79, race/sex-specific,
treated-BP flag from BPQ150, smoking SMQ040, diabetes DIQ010.
Fasting arm uses WTSAF2YR. Weights and Taylor SEs as above; software
pinned in `requirements.txt`. Payer census: convenience sample of
primary payer/policy documents retrieved 2026-12-30, coded for gate
type, diagnosis gate, procedure codes, and cap; full rows with URLs in
`results/payer_census.csv`. Manufacture checks: headline survives the
symmetric strict rung and every other guideline arm; collapse under a
defensible reading would have been reported as the finding.

## Data and provenance

Summary here; full detail in `DATA_PROVENANCE.md`: fresh-download URLs,
access date, SHA-256, and row counts. Aggregates only in this package;
no raw or participant-level data.

## Limitations

Complete-case millions (87.18% of adults; missingness age-graded and
plausibly risk-factor-graded); single-visit BP/lipids overstate
persistent risk factors; TC ≥200/isolated low HDL are analyst choices;
documented status is self-report proxy (told/medicated), not chart
documentation; census is documents found, not lives, market share, or a
probability sample, and plan documents vary by employer/state/product;
BCBS Minnesota (2018, internally contradictory) was dropped from the
codable census (26 codable of 29 rows); NY Medicaid's 1+6 limit is an
Academy secondary summary of internal policy (no formal primary cap
found) and Cigna A004 (eff. 2026-10-01) states no cap (a 2016 guide's
3-visit limit is dated and not quoted); Blue Shield CA dietitian code
list is secondary-sourced pending primary section pinpoint;
commercial intensive-counselling receipt is unmeasured; claims receipt
understates delivery if counselling is unbilled/bundled. What would
change the conclusion: a lives-weighted census showing diagnosis-gated
documents cover <20% of commercial lives, or commercial data showing
≥50% of the documented pool receiving ≥12-contact counselling.

## Reproduction

`bash reproduce.sh` — downloads NHANES 2021–23 public files to scratch
outside the package, recomputes all aggregates and the figure, asserts
the six headline values, diffs regenerated aggregates against the
committed file row for row, prints MATCH/MISMATCH per headline, and
exits non-zero on mismatch. Python 3; deps pinned in
`requirements.txt`.

## AI-use disclosure

Substantial AI assistance: candidate generation, code, census coding,
drafting, and attacker audits by Muse agents directed by Tanmay Patil.
Independent fresh-download reruns with separately written code MATCH the
headlines exactly (logged in `CHANGELOG.md`). Human responsibility for
the work is Tanmay Patil's. Not peer-reviewed.

## Repository layout

- `README.md` — this record. `PRESTATE.md` — prestated kills/save bars.
  `GATES.md` — gates owed before promotion. `DATA_PROVENANCE.md`,
  `ACCESSIBILITY.md`, `CHANGELOG.md`, `INDEX-LINE.md`, `LICENSES.md`,
  `STAGING-ALLOWLIST.md` — house furniture.
- `code/compute.py` — aggregates + headline asserts. `code/figure.py` —
  Figure 1. `download_data.py` — fresh NHANES download to scratch.
  `reproduce.sh`, `requirements.txt`, `staging_screen.sh`.
- `results/aggregates.csv`, `results/payer_census.csv`,
  `results/DATA-DICTIONARY.md` — aggregates only.
- `figures/fig1_documented_vs_measured.png` — Figure 1 (alt text above).

## How to cite

Patil, T. Diet/activity counselling risk-factor pool, documented vs
measured: 48.5% documented vs 83.2% measured among 221.27M complete-case
adults (NHANES 2021–23), crossed with a 26-document payer census.
Preliminary digital research record, 2026-12-30, Biology Research
Records (github.com/TanmayPatil-1/biology-research-records). Quote
numbers only with their qualifiers — in particular "complete-case
adults" with every millions figure, and "documents, not covered lives"
with every census share.

## License

Code MIT; text/figures/derived aggregates CC BY 4.0; source data and
quoted guideline/payer text under their own terms. See `LICENSES.md`.
