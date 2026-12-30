# Does the ADA FIB-4 pathway sort fibrosis risk in prediabetes? A referral-burden analysis in NHANES elastography data

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
preliminary warnings and caveats in full before quoting any number.

**Status: Preliminary** — not peer-reviewed, not submitted, and not a
clinical recommendation or medical advice. Headline discrimination for
elevated liver stiffness (elastography surrogate outcome, not biopsy) is
near chance; read the warnings, correction disclosure, and limitations
below before quoting any number. This status holds until the open gates
clear: the Semmler and Liang supplements directly retrieved and checked,
independent clinical/methods review, and the codebook checklist. Produced
with substantial AI assistance (Muse agents directed by Tanmay Patil),
who holds responsibility; no first, discovery, or priority claim is made,
and status does not transfer through citation, grouping, or linking.

Not clinical guidance. Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through citation,
grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Claim, stated exactly](#claim-stated-exactly) ·
[Why this question](#why-this-question) ·
[Headline results](#headline-results) ·
[Methods in brief](#methods-in-brief) ·
[Novelty status](#novelty-status--read-before-citing-any-priority) ·
[Limitations](#limitations) ·
[Correction disclosure](#correction-disclosure-summary) ·
[Reproduce](#reproduce) · [Files](#files) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## Plain-language summary

Diabetes guidelines (ADA) recommend a simple blood-test score called
FIB-4 to screen people with prediabetes for liver scarring (fibrosis),
sending those above a cutoff for a liver stiffness scan. Using a large,
nationally representative US health survey (NHANES 2017–March 2020,
1,911 adults with prediabetes who had a valid liver scan), we checked
whether FIB-4 actually separates higher-risk from lower-risk people in
prediabetes. It mostly does not: people in the "intermediate" FIB-4 band
had the same rate of elevated liver stiffness as people in the
"reassuring" low band (10.0% vs 9.9% — elevated stiffness here means
a liver-stiffness scan result at or above eight kilopascals, a surrogate
for scarring, not a biopsy), the guideline cutoff flags about 32% of
everyone with prediabetes for follow-up while still missing about 65%
of elevated-stiffness cases, and narrowing screening to the
guideline's "prioritized" subgroup does not help because that subgroup
is 96% of the prediabetes group studied. A newer score (SAFE) separated risk
noticeably better in the same data. An Austrian study had already
reported very similar FIB-4 numbers in prediabetes, so this is a US
replication and referral-burden audit, not a first discovery — and it is
preliminary (see banner above and warnings below), not medical advice.

**Words used below:** *ADA* — the American Diabetes Association,
whose guideline recommends this screening pathway. *FIB-4* — a
score computed from age and routine blood tests, used to estimate
liver-scarring (fibrosis) risk. *Prediabetes* — blood sugar above
normal but below the diabetes cutoff. *Elastography* — a scan that
measures liver stiffness; *LSM* is that stiffness measurement, in
kilopascals (kPa), and LSM ≥ 8 kPa is the "elevated stiffness"
outcome here — a stand-in (surrogate) for scarring, not a biopsy.
*AUC* — how well a score sorts higher-risk from lower-risk people:
0.50 is no better than chance, 1.00 is perfect. *Sensitivity* — the
share of true cases a cutoff flags. *PPV* (positive predictive
value) — the share of flagged people who truly have the outcome.
*SAFE* — a newer published liver-risk score, compared here on the
same data. *NHANES* — the National Health and Nutrition Examination
Survey.

> ## ⚠️ Read before citing — warnings, gates, and corrected numbers
>
> **Warnings under the banner above. Not peer reviewed, not submitted,
> not a clinical recommendation.** An independent re-run of the packaged code from a fresh download of the
> public NHANES data (2026-12-29) reproduced every committed table byte-identically, and a
> claims audit passed with minor flags (both since addressed or disclosed below). The record
> nevertheless stays **Preliminary**: the Semmler and Liang supplements have still not been
> directly retrieved (below), and independent clinical/methods review plus the codebook
> checklist in `METHODS_NOTE.md` remain open. It should not be upgraded beyond Preliminary
> until those gates clear.
>
> **Supplement check still owed before any submission-grade claim.** The supplements of
> Semmler et al. (Austrian cohort, below) and Liang et al. (*Ann Hepatol* Dec 2026) have
> **not been directly retrieved** — novelty statements rest on search-index extraction of
> the full texts plus abstracts, i.e. "not found in indexed material," not "checked and
> empty." Directly downloading and checking both supplements is still owed before this work
> is used for submission-grade claims (in particular any novelty/priority claim); it is not
> a condition for this preliminary record to exist. Open checks are listed in
> [`METHODS_NOTE.md`](METHODS_NOTE.md).
>
> **Scoop / priority:** the broad "first prediabetes pathway analysis" claim is **dead**.
> Semmler et al. (*Clin Gastroenterol Hepatol* 2026, Austrian prediabetes cohort n = 996
> (pathway-analysis denominator 984); [PubMed](https://pubmed.ncbi.nlm.nih.gov/40967446/),
> [doi:10.1016/j.cgh.2025.09.008](https://doi.org/10.1016/j.cgh.2025.09.008)) reported
> near-identical pathway numbers first. **No "first" or priority claim is made here.** This
> package is a US nationally representative replication / referral-burden audit, including
> the ADA-prioritized subgroup. See [Novelty
> status](#novelty-status--read-before-citing-any-priority).
>
> **Corrected numbers:** FIB-4 AUC in prediabetes is **0.522**, with LSM ≥ 8 kPa in 9.9% /
> 10.0% / 30.2% across the FIB-4 bands (<1.30 / 1.30–2.67 / >2.67); the ADA-prioritized
> subgroup is 96.0% (weighted) of the eligible prediabetes sample studied (valid
> elastography, complete FIB-4) with FIB-4 AUC 0.520. SAFE AUC in prediabetes is **0.655
> (95% CI 0.602–0.711)** with the published BMI cap applied; an earlier uncapped value was
> wrong — see [Correction disclosure](#correction-disclosure-summary). **Do not quote the
> stale values 0.690 (uncapped SAFE) or 0.456 / 0.454 (clipped-score sensitivity AUCs).**

## Key numbers

Prediabetes arm: n = 1,911, 196 with LSM ≥ 8 kPa (weighted prevalence
10.4%). Full tables in [`results/`](results/).

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Quantity | Value |
|---|---|
| FIB-4 AUC (LSM ≥ 8 kPa) | **0.522** (95% CI 0.472–0.579; 0.50 = no discrimination) |
| LSM ≥ 8 by FIB-4 band (<1.30 / 1.30–2.67 / >2.67) | 9.9% / **10.0%** / 30.2% |
| Guideline flag FIB-4 ≥ 1.3 | flags 31.9%, sensitivity 35.0%, PPV 11.4%, misses 65% of cases |
| SAFE AUC (published formula, BMI capped at 40) | **0.655** (95% CI 0.602–0.711) |
| ADA-prioritized subgroup | 96.0% (weighted) of the eligible prediabetes sample, 99.3% of cases; FIB-4 AUC 0.520, bands 10.3% / 10.3% / 29.8% |
| Prior Austrian cohort (Semmler et al. 2026, cohort n = 996; pathway denominator 984) | FIB-4 ≥ 1.3: sensitivity 37.3%, PPV 8.3%, flags 30.8%, misses 62.7% |

![Grouped bar chart of observed prevalence of liver stiffness measurement at or above 8 kilopascals (elastography surrogate outcome, not biopsy) by FIB-4 band. In prediabetes the bars are 9.9 percent for FIB-4 below 1.30, 10.0 percent for 1.30 to 2.67, and 30.2 percent above 2.67, so the intermediate band does not sort risk above the rule-out band. In type 2 diabetes the same bands are 24.6, 26.3, and 49.6 percent.](figures/fig1_band_yield.png)

*Figure 1. Observed LSM ≥ 8 kPa prevalence by FIB-4 band
([`results/table3_band_yield.csv`](results/table3_band_yield.csv)).*

![Dot-and-whisker plot of survey-weighted AUC for liver stiffness at or above 8 kilopascals (elastography surrogate outcome, not biopsy) in prediabetes, with 95 percent confidence intervals. FIB-4 in all prediabetes is 0.522 and in the ADA-prioritized subgroup 0.520, both near the 0.50 no-discrimination line. NFS is 0.621 and SAFE with BMI capped at 40 is 0.655, both clearly above FIB-4.](figures/fig2_auc.png)

*Figure 2. Discrimination in prediabetes
([`results/table2_discrimination.csv`](results/table2_discrimination.csv),
[`results/table7_ada_prioritized.csv`](results/table7_ada_prioritized.csv);
plotted CIs are the packaged intervals quoted in the text). Figures
regenerate with
`.venv/bin/python code/make_figures.py` (see [Reproduce](#reproduce)).*


Record note (status is set in the banner above): **Preliminary** —
research record, not a submission. Prepared 2026-12-29 for a
standalone research-records repository (`biology-research-records`). Nothing
here has been peer reviewed, submitted, or posted anywhere else. The broad
"first prediabetes pathway analysis" claim is **dead** — an Austrian
prediabetes cohort (Semmler et al., *Clin Gastroenterol Hepatol* 2026)
reported near-identical pathway numbers first (see
[Novelty status](#novelty-status--read-before-citing-any-priority)). This
package is a **US nationally representative replication / referral-burden
audit**, including the ADA-prioritized subgroup. **No priority or "first"
claim is made**. An independent re-run (fresh CDC download,
byte-identical tables) and a claims audit were completed 2026-12-29;
the record stays **Preliminary** on the remaining gates (supplements
not directly retrieved; independent clinical/methods review;
codebook checklist — see `METHODS_NOTE.md`) and should not be
upgraded beyond Preliminary until those clear. Separately, the
supplement live-download check (direct download + check of the
Semmler and Liang supplements, not directly retrieved yet — see
Novelty status) is still owed before any submission-grade claim.

**Public data:** https://wwwn.cdc.gov/nchs/nhanes/ (raw data not redistributed here; download scripts and provenance are in this package).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under their own terms.
**Reproduce:** pinned dependencies in [`requirements.txt`](requirements.txt) — see [Reproduce](#reproduce) below.

## Claim, stated exactly

> In nationally representative NHANES 2017–March 2020 elastography data,
> the ADA-recommended FIB-4 screening pathway did not sort liver-stiffness
> risk across its rule-out/intermediate bands in adults with prediabetes: FIB-4 discrimination for LSM ≥ 8 kPa
> was near-null (survey-weighted AUC 0.522, 95% CI 0.472–0.579), the
> intermediate band (1.30–2.67) carried the same observed LSM ≥ 8
> prevalence as the rule-out band (<1.30) (10.0% vs 9.9%), and the
> guideline flag (FIB-4 ≥ 1.3) flagged 31.9% of prediabetes while
> capturing only 35.0% of LSM ≥ 8 cases (PPV 11.4%; 65% of cases
> missed). The SAFE score (published formula, BMI term capped at 40)
> discriminated materially better in essentially the same sample
> (n = 1,897 with complete SAFE components; AUC 0.655,
> 95% CI 0.602–0.711). The ADA-prioritized subgroup (prediabetes with
> obesity, other cardiometabolic risk factors, or established CVD) is
> 96.0% (weighted) of the eligible prediabetes sample studied (valid
> elastography, complete FIB-4) and 99.3% of LSM ≥ 8 cases, with unchanged
> performance inside it (AUC 0.520; bands 10.3% / 10.3% / 29.8%) — ADA
> prioritization does not narrow the screening pool or save referral
> burden (per 1,000 prediabetes: prioritized-only flags 309, catches 36,
> misses 68, vs screen-all 319 / 36 / 67).

That is a pathway/referral-burden finding about a guideline rule in one
population against an elastography surrogate — not a claim that FIB-4 is
useless in diabetes or liver-clinic populations (where it was validated),
and not a clinical recommendation.

## Why this question

ADA Standards of Care recommend FIB-4 screening for clinically significant
liver fibrosis in type 2 diabetes **or prediabetes** (Standards of Care in
Diabetes—2026, §4, recs. 4.22a/4.23, grade B; numbering and wording unchanged
from the 2025 edition: 4.22a — screen adults with type 2 diabetes or with
prediabetes, particularly those with obesity or other cardiometabolic risk
factors or established cardiovascular disease, for risk of MASH-related
cirrhosis using FIB-4, even if liver enzymes are normal; 4.23 — FIB-4 ≥ 1.3
→ additional risk stratification by transient elastography, or ELF if
unavailable. The age-adjusted ≥ 2.0 cutoff at age ≥ 65 used below is an
ADA-text/literature note, not part of rec. 4.23 itself. Source:
American Diabetes Association, "4. Comprehensive Medical Evaluation
and Assessment of Comorbidities: Standards of Care in Diabetes—2026",
*Diabetes Care* 2026;49(Suppl. 1):S61–S88, doi:10.2337/dc26-S004,
https://pmc.ncbi.nlm.nih.gov/articles/PMC12690184/ ). Prediabetes affects a large share of US adults, so the pathway's
operating characteristics in prediabetes specifically — where fibrosis
prevalence is lower than in diabetes — determine both how many
elastography referrals it generates per true case found and whether the
<1.3 "rule-out" is actually reassuring. ADA rec. 4.22a prioritizes
prediabetes "particularly those with obesity or other cardiometabolic
risk factors or established cardiovascular disease," so this package also
audits that prioritized subgroup directly. A prediabetes pathway
analysis already exists in an Austrian cohort (Semmler et al. 2026,
cohort III of a five-cohort primary-to-tertiary-care study,
n = 996, pathway-analysis denominator 984: FIB-4 ≥ 1.3 sensitivity
37.3%, PPV 8.3%, flags 30.8%, misses
62.7% (elastography surrogate outcome, not biopsy) — near-identical
to the US numbers below); what is examined here
is the nationally representative US replication, its referral burden,
and whether ADA prioritization rescues the pathway (it does not).
Novelty caveats below.

## Headline results

NHANES 2017–Mar 2020 pre-pandemic pooled file; adults ≥ 18, non-pregnant,
valid elastography (≥ 10 measures, LSM IQR/median < 30%); survey-weighted
(MEC weights). Prediabetes = HbA1c 5.7–6.4%, no diagnosed diabetes.
Outcome LSM ≥ 8 kPa (surrogate, not biopsy). Full tables in
[`results/`](results/).

| | Prediabetes | T2D (contrast) | Normoglycemia (contrast) |
|---|---|---|---|
| n | 1,911 | 1,290 | 4,239 |
| LSM ≥ 8 events | 196 | 310 | 242 |
| Weighted LSM ≥ 8 prevalence | 10.4% | 26.2% | 5.4% |
| FIB-4 AUC (LSM surrogate, not biopsy) | **0.522** (0.472–0.579) | 0.570 | 0.556 |
| SAFE AUC (BMI capped at 40) | **0.655** (0.602–0.711) | 0.680 | 0.670 |
| NFS AUC | 0.621 (0.563–0.690) | 0.622 | 0.643 |

CIs: PSU-within-strata cluster bootstrap, B = 2000, seed 20261229;
the intervals quoted here are the packaged run's, identical in the
text, [`results/table2_discrimination.csv`](results/table2_discrimination.csv),
and Figure 2. SAFE uses the published formula with the BMI term capped
at 40; an earlier version of this package omitted the cap and
overstated SAFE AUC (see Correction disclosure). On the complete-case
denominator with both scores (n = 1,897, 193 events), SAFE AUC 0.655
vs FIB-4 AUC 0.518 on the same rows: paired difference **+0.137
(95% CI 0.105–0.167)** (elastography surrogate outcome, not biopsy),
paired PSU bootstrap (same resample for both
scores; B = 2000, fresh rng at seed 20261229;
[`results/table9_paired_safe_fib4.csv`](results/table9_paired_safe_fib4.csv)).
Note the complete-case FIB-4 AUC (0.518) differs slightly from the
headline full-sample value (0.522, n = 1,911; elastography surrogate
outcome, not biopsy) — do not mix denominators.

Observed LSM ≥ 8 prevalence by FIB-4 band (weighted) — the intermediate
band does not sort risk above the rule-out band in prediabetes:

| FIB-4 band | Prediabetes | T2D |
|---|---|---|
| <1.30 | 9.9% (n=1,277) | 24.6% |
| 1.30–2.67 | **10.0%** (n=572) | 26.3% |
| >2.67 | 30.2% (n=62) | 49.6% |

Referral burden in prediabetes (weighted):

On a phone, read each column in full, with its labels and qualifiers, before quoting a number.

| Measure (elastography surrogate outcome, not biopsy) | FIB-4 ≥ 1.3 (guideline) | Age-adjusted (≥2.0 if ≥65) | FIB-4 ≥ 2.67 |
|---|---|---|---|
| Flagged | 31.9% | 17.4% | 2.2% |
| Sensitivity | 35.0% | 27.8% | 6.4% |
| PPV | 11.4% | 16.6% | 30.2% |
| NPV | 90.1% | 90.9% | 90.1% |
| Flagged / true case | 8.8 | 6.0 | 3.3 |
| Cases missed | 65% | 72% | 94% |

Note the NPV arithmetic: pre-test probability of LSM < 8 is already
89.6%, so a "reassuring" FIB-4 < 1.3 raises it only to 90.1% (+0.5
points) while the flag side sends ~9 people to elastography per true
case and still misses two-thirds of cases. In T2D the same ≥1.3 rule
flags 40.5% with PPV 28.7% and 3.5 flagged per true case — the pathway
behaves very differently where prevalence is higher.

### ADA-prioritized subgroup — prioritization is near-vacuous

ADA rec. 4.22a prioritizes prediabetes with obesity, other
cardiometabolic risk factors (CMRFs), or established CVD. Operationalized
here as obesity (BMI ≥ 30) OR ≥ 1 non-glycemic MASLD CMRF (adiposity,
blood pressure, HDL criteria; triglyceride criterion is
fasting-subsample-only and excluded from the primary definition) OR
established CVD. Sensitivity including the triglyceride criterion
where available (fasting triglycerides ≥ 150 mg/dL or lipid-lowering
Rx; measured in 936 of 1,911; MEC weights retained, so a
where-available sensitivity, not a fasting-weighted estimate):
prioritized n = 1,830, 96.5% (weighted) of the eligible sample,
FIB-4 AUC 0.520, bands 10.2 / 10.2 / 29.8%
(elastography surrogate outcome, not biopsy) — unchanged conclusion
(`ada_prioritized_incl_triglyceride_sensitivity` row of
[`results/table7_ada_prioritized.csv`](results/table7_ada_prioritized.csv)).
Definitions in
[`results/table7_ada_prioritized.csv`](results/table7_ada_prioritized.csv)
and [`code/analysis.py`](code/analysis.py). Weighted:

On a phone, read each column in full, with its labels and qualifiers, before quoting a number.

| Measure | Full prediabetes | **ADA-prioritized** | Not prioritized |
|---|---|---|---|
| n | 1,911 | **1,827** | 61 |
| LSM ≥ 8 events | 196 | **193** | 2 |
| Share of prediabetes / of cases | 100% / 100% | **96.0% / 99.3%** | 2.6% / 0.5% |
| FIB-4 AUC (LSM surrogate, not biopsy) | 0.522 | **0.520** (0.469–0.573) | not claimable (2 events) |
| Bands <1.30 / 1.30–2.67 / >2.67 | 9.9 / 10.0 / 30.2% | **10.3 / 10.3 / 29.8%** | 1.5 / 4.3 / 0% |
| Flag ≥1.3: flagged, sens, PPV, NPV, missed | 31.9%, 35.0%, 11.4%, 90.1%, 65.0% | **32.2%, 34.8%, 11.6%, 89.7%, 65.2%** | unstable — do not quote |

(23 participants / 1 event unclassifiable on prioritization; kept in the
full cohort.) The qualifier identifies a tiny low-risk remainder
(prevalence 2.1% vs 10.7% prioritized) but does not shrink the pool:
per 1,000 adults with prediabetes
([`results/table7b_ada_strategy_per1000.csv`](results/table7b_ada_strategy_per1000.csv)),
screen-all tests 1,000, flags 319, catches 36, misses 67;
screen-prioritized-only tests 960, flags 309, catches 36, misses 68
(elastography surrogate outcome, not biopsy) — saving 40 FIB-4s and ~11 flags per 1,000 at the cost of ~0.4 fewer cases
caught. **No meaningful burden saving, and FIB-4 performance inside the
prioritized pool is unchanged** (flat low/mid bands; NPV 89.7% vs 89.3%
pre-test). Narrowing harder is worse: obesity-only (n = 891, 140 events,
prevalence 16.0%) AUC 0.484 (elastography surrogate outcome, not
biopsy), sensitivity 18.5%, NPV 83.2% — below its
84.0% pre-test non-case rate, so FIB-4 < 1.3 does not even rule out
there. ≥ 2 CMRF/CVD: AUC 0.505. Every defensible reading of
"particularly" either ≈ everyone or performs worse.

### Pathway burden per 1,000 (complete-case comparison)

Common complete-case denominator (FIB-4, SAFE, NFS all computable:
n = 1,897, 193 events, 103.1 LSM ≥ 8 cases per 1,000); headline FIB-4
numbers above use the full n = 1,911, so do not mix denominators in one
sentence. Full table:
[`results/table8_pathway_per1000.csv`](results/table8_pathway_per1000.csv).

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Pathway | Flagged /1,000 | Caught | Missed | PPV | NPV |
|---|---|---|---|---|---|
| Flag none (reference) | 0 | 0 | 103.1 | — | 89.7% |
| FIB-4 ≥ 1.30 | 319.2 | 35.7 | 67.4 | 11.2% | 90.1% |
| FIB-4 age-adjusted | 173.5 | 28.2 | 75.0 | 16.2% | 90.9% |
| SAFE ≥ 100 (capped) | 112.3 | 27.1 | 76.0 | 24.2% | 91.4% |
| SAFE ≥ 0 (capped) | 521.8 | 74.2 | 28.9 | 14.2% | 94.0% |
| NFS > 0.676 | 161.4 | 30.1 | 73.0 | 18.7% | 91.3% |

No pathway dominates — this is a burden frontier, not a swap
recommendation. Within-sample at published cutoffs, SAFE ≥ 100 flags
fewer people than age-adjusted FIB-4 for nearly the same yield
(112 vs 174 flagged, 27 vs 28 caught; elastography surrogate
outcome, not biopsy). FIB-4 ≥ 1.30 NPV (90.1%) barely beats
flag-none (89.7%).

Sensitivities (prediabetes, LSM ≥ 8; [`results/table5_sensitivities.csv`](results/table5_sensitivities.csv)):
excluding ever-heavy alcohol use or self-reported hepatitis B/C
(n=1,609, 151 events) FIB-4 AUC falls to 0.474 (bands 9.7% / 7.0% /
25.1%); hepatitis-only exclusion 0.493; age ≥ 20 restriction 0.520
(unchanged); CAP ≥ 274 dB/m steatosis subset (n=954) 0.483. (Earlier
summaries carrying 0.456 / 0.454 for these cells were
clipped-score artifacts; 0.474 / 0.483 are the corrected values.)
Higher LSM thresholds: FIB-4 AUC 0.542 at ≥9.7 kPa (103 events), 0.547
at ≥10 kPa (99 events), 0.640 at ≥12 kPa (59 events, exploratory) —
partial sorting at ≥12 only, and the >2.67 band enriching ~3× must be
conceded; "FIB-4 useless" overclaims. Capped SAFE at the same
thresholds: 0.694 / 0.696 / 0.783 — at ≥12 kPa SAFE essentially ties NFS
(0.777) rather than dominating. No sex or age subgroup
rescues FIB-4 (female 0.477, male 0.561; <65 y 0.534, ≥65 y 0.603
exploratory — note ≥1.3 flags 69.7% of prediabetes aged ≥65). Race
cells mostly fall below the pre-stated 50-event reporting floor and are
not claimed ([`results/table6_subgroups.csv`](results/table6_subgroups.csv)).

Net benefit of the flag rules is small in prediabetes (≤0.017 across
threshold probabilities 0.08–0.15; the age-adjusted rule is best of the
three at 0.08–0.10 and essentially tied with ≥2.67 at 0.15) versus
materially higher in T2D
([`results/net_benefit.csv`](results/net_benefit.csv)).

## Methods in brief

- **Data**: CDC NHANES public-use files, 2017–Mar 2020 pre-pandemic
  pooled (`P_DEMO, P_BMX, P_LUX, P_BIOPRO, P_CBC, P_DIQ, P_GHB, P_ALQ,
  P_HEQ, P_HDL, P_BPQ, P_MCQ, P_BPXO` — four for the ADA-prioritized
  subgroup — plus `P_TRIGLY` for the triglyceride-CMRF sensitivity
  definition only), downloaded 2026-12-29. **No raw data are redistributed here**;
  [`code/download_nhanes.py`](code/download_nhanes.py) fetches them from
  CDC directly. Cohort flow: 15,560 merged → 9,606 adults non-pregnant →
  8,034 valid elastography → 1,911 prediabetes with complete FIB-4.
- **Scores**: FIB-4 = age×AST/(platelets×√ALT); SAFE and NFS by their
  published formulas (exact forms in [`code/analysis.py`](code/analysis.py)
  docstring), including SAFE's BMI term capped at 40
  (`5.99 × min(BMI, 40)`; 9.6% weighted of prediabetes has BMI ≥ 40, so
  the cap binds materially). AST = `LBXSASSI`, ALT = `LBXSATSI` (medians 20/19 U/L,
  sanity-checked; codebook re-confirmation still on the open-checks
  list in [`METHODS_NOTE.md`](METHODS_NOTE.md)).
- **Estimates**: survey-weighted throughout (WTMECPRP). AUCs are weighted
  Mann–Whitney statistics on raw scores. Headline CIs: PSU-within-strata
  cluster bootstrap, B=2000, seed 20261229.
- **"Calibration"** = guideline-category yield. FIB-4 has no published
  absolute-risk equation, so there is no intercept/slope to validate;
  anyone quoting this work as a calibration study should say category
  yield.
- **Kill criteria were stated before outcome numbers were computed**
  (events ≥ 150 in prediabetes — met, 196; novelty re-check; non-null
  contrast vs T2D — met). See [`METHODS_NOTE.md`](METHODS_NOTE.md).

## Novelty status — read before citing any priority

**The broad first claim is dead.** Semmler et al. (*Clin Gastroenterol
Hepatol* 2026;24:3341–3353;
[PubMed 40967446](https://pubmed.ncbi.nlm.nih.gov/40967446/),
[doi:10.1016/j.cgh.2025.09.008](https://doi.org/10.1016/j.cgh.2025.09.008); "Prevalence of fibrosis and
applicability of lab-based noninvasive tests from primary to tertiary
care"), whose Austrian prediabetes cohort (cohort III of five;
n = 996, pathway-analysis denominator 984, LSM ≥ 8 prevalence 6.8%)
already reported the prediabetes
pathway analysis with near-identical operating characteristics
(FIB-4 ≥ 1.3: sensitivity 37.3%, PPV 8.3%, flags 30.8%, misses 62.7%,
with decision-curve and simulated-pathway analyses). "First
prediabetes pathway analysis" is false and must not be claimed.

Adjacent prior work, also not scooped by or scooping this package:
Liang et al. (*Ann Hepatol* Dec 2026, PMID 43143195) report
low-FIB-4/elevated-LSM discordance in operational MASLD across two
NHANES periods — full text has **zero "prediabetes" matches**; tables
cover MASLD + diabetes only, no SAFE, no referral-burden table. Also
adjacent: NHANES glycemic-stratified serum indices (PMID 42560253;
*Diabetol Metab Syndr* 2025), SAFE-vs-FIB-4 in NHANES (*Eur J Gastroenterol Hepatol*
2026), US primary-care FIB-4 burden (*Endocr Pract* 2026). No preprint
found.

Defensible framing, stated exactly: *no prior nationally representative
US prediabetes-restricted analysis of FIB-4 category yield and referral
burden — including within the ADA-prioritized subgroup — was identified
in searches through 29 December 2026; this audit replicates, in a US
population, pathway findings reported in the Austrian prediabetes
cohort (Semmler et al.).*

**Supplement honesty label:** neither the Semmler nor the Liang
supplement PDF was **directly retrieved** in the checks behind this
package (publisher downloads failed; evidence is search-index extraction
of the publisher full texts plus abstracts). As far as indexed, the
Semmler supplement contains single-factor subgroups (diabetes, obesity
separately), no ADA-prioritized prediabetes intersection, no US data,
no SAFE; the Liang supplement is S1/S2 only (excluded-participant
characteristics; 8.6/10.0 kPa threshold sensitivity), MASLD + diabetes
only. That is "not found in indexed material," **not** "checked and
empty." **The supplement live-download check — direct download of
both supplements + grep (prediabetes / SAFE / ADA) — is still owed
before any submission-grade claim**, and this record stays
Preliminary on the remaining gates (supplements not directly
retrieved; independent clinical/methods review; codebook checklist)
even though the independent re-run and claims audit are done
(2026-12-29). Until those gates clear, cite this
as "a US nationally representative prediabetes pathway replication /
referral-burden audit (preliminary)," full stop.

## Limitations

- **LSM is a surrogate reference standard**, not biopsy or MRE.
  Obesity, inflammation, and congestion inflate LSM; some "missed cases"
  may be elastography false positives, and some true fibrosis sits below
  8 kPa. Cross-sectional detection of prevalent stiffness abnormality —
  not prediction of incident cirrhosis or liver events.
- **Valid elastography is BMI-selected**: 92.5% weighted valid overall,
  but 81.8% at BMI ≥ 40 vs 95.6% at BMI < 25 (mean BMI 29.4 valid vs
  33.6 invalid; [`results/elastography_selection.csv`](results/elastography_selection.csv)).
  This likely attenuates LSM prevalence; it does not explain the flat
  FIB-4 bands, but selection on a FIB-4-correlated variable (age/BMI
  structure) cannot be fully excluded.
- **Prediabetes definition** is HbA1c-only (5.7–6.4%, no diagnosed
  diabetes; missing DIQ010 counts as not diagnosed; the arm includes
  122 respondents with DIQ010 = "borderline", and 58 of 1,969 otherwise
  eligible prediabetes participants are excluded for incomplete FIB-4
  components). Fasting-glucose and
  DIQ160-based definitions are pre-specified sensitivities not yet run;
  single-measure HbA1c misclassifies near the boundaries.
- **NFS comparator** fixes the IFG/diabetes term at 1 (correct for
  prediabetes/T2D; slightly overstates NFS in the normoglycemia arm).
  SAFE's diabetes term is 0 in prediabetes by construction, so SAFE's
  advantage there comes from its other components — worth noting before
  reading SAFE-vs-FIB-4 as a pure head-to-head.
- **Subgroups**: race cells mostly < 50 events (not claimable); ≥65 y
  cell is 60 events (exploratory). No subgroup claim should be quoted
  beyond "no subgroup rescues FIB-4."
- **One survey period, one country, pre-2020.** Pathway performance
  could differ in clinic-referred prediabetes (higher pre-test
  prevalence) — which is precisely the referral-burden point, but it
  bounds generalization.
- AST/ALT codebook mapping and design-based (Taylor-linearized) CIs
  remain on the open-checks list; current CIs are cluster bootstrap.

## Correction disclosure (summary)

Two corrections, both disclosed rather than smoothed over (full account
in [`METHODS_NOTE.md`](METHODS_NOTE.md); see also
[`CHANGELOG.md`](CHANGELOG.md)):

1. An earlier internal pipeline clipped raw scores to [0, 1] before
   computing AUCs (elastography surrogate outcome, not biopsy;
   FIB-4 0.486 → corrected 0.522; NFS 0.599 → 0.621;
   sensitivity AUCs 0.456 / 0.454 → corrected 0.474 / 0.483). Band
   yields, threshold metrics, and referral-burden numbers were
   unaffected.
2. An earlier version of this package computed SAFE **without the
   published BMI cap** (`5.99 × BMI` instead of `5.99 × min(BMI, 40)`),
   overstating SAFE discrimination (elastography surrogate outcome,
   not biopsy): prediabetes AUC 0.690 → **0.655**
   (0.602–0.711); ≥9.7 / ≥10 / ≥12 kPa 0.746 / 0.749 / 0.850 →
   0.694 / 0.696 / 0.783; T2D 0.696 → 0.680. The corrected values are
   the ones above and are regenerated by the code in this package. The
   story survives — SAFE still discriminates materially better than
   FIB-4 (paired complete-case difference +0.137, 95% CI 0.105–0.167;
   elastography surrogate outcome, not biopsy;
   [`results/table9_paired_safe_fib4.csv`](results/table9_paired_safe_fib4.csv);
   an earlier +0.133 [0.102–0.162] figure, computed outside the packaged
   code on mixed denominators, is superseded — do not quote it)
   — but at ≥12 kPa SAFE ties NFS
   instead of dominating. Do not quote 0.690 / 0.746 / 0.749 / 0.850.

## Reproduce

You need Python 3 and an internet connection; clean install is
verified on Python 3.12.3 only, and other Python versions are
untested for this record, though the script's fresh-install gate
accepts Python 3.9–3.12, where the pins have wheels, and refuses
3.13+ for a fresh install — that range is wheel availability, not
a verified-version claim.
One command, from this package's folder (uses your python3 if the
dependencies are already importable, otherwise installs them into a
`.venv` in scratch; then downloads, reruns, regenerates figures, and
self-checks the headline numbers):

```bash
bash reproduce.sh
```

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

The same steps by hand: create a local virtual environment, install
the pinned dependencies from [`requirements.txt`](requirements.txt)
(`numpy`, `pandas`, `matplotlib` — the only third-party packages the code
imports), then fetch the NHANES `P_*.xpt` files from CDC into scratch outside
the package (set `OPENBIOLOGY_SCRATCH` first so the download and
analysis steps share it),
rerun the analysis into `results/`, and regenerate the figures:

```bash
export OPENBIOLOGY_SCRATCH=/path/with/room   # raw XPTs live here, outside the package
python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv"
"$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
"$OPENBIOLOGY_SCRATCH/.venv/bin/python" code/download_nhanes.py
"$OPENBIOLOGY_SCRATCH/.venv/bin/python" code/analysis.py
"$OPENBIOLOGY_SCRATCH/.venv/bin/python" code/make_figures.py
```

On Windows, replace `.venv/bin/python` with `.venv\Scripts\python`.
Installing into a `.venv` in scratch (rather than system-wide) also avoids the
"externally-managed-environment" error that a bare `pip install` hits on
many current Linux/macOS setups. Version note: `numpy`/`pandas` are pinned
to the versions that produced the committed results; `matplotlib` is
pinned to 3.8.4 instead of the 3.6.3 used for the committed figures
because 3.6.3 has no Python 3.12 wheel — matplotlib only draws the
figures and does not affect any number in `results/`.

Runtime is a few minutes, dominated by the B=2000 cluster bootstrap.
Every number computed from NHANES in this README — including the
paired SAFE−FIB-4 difference and the triglyceride-CMRF sensitivity —
is regenerated by that run; the committed [`results/`](results/)
tables are its output on 2026-12-29. (External numbers, e.g. the
Semmler cohort's, are cited, not regenerated.)

## Files

- [`README.md`](README.md) — this file
- [`requirements.txt`](requirements.txt) — pinned Python dependencies
  (`numpy`, `pandas`, `matplotlib`) for reproduction
- [`METHODS_NOTE.md`](METHODS_NOTE.md) — pre-stated kill criteria,
  correction history, definitions, open checklist
- [`code/download_nhanes.py`](code/download_nhanes.py) — CDC download script (no raw data in repo)
- [`code/analysis.py`](code/analysis.py) — single self-contained analysis
- [`code/make_figures.py`](code/make_figures.py) — regenerates `figures/` from `results/`
- [`figures/fig1_band_yield.png`](figures/fig1_band_yield.png), [`figures/fig2_auc.png`](figures/fig2_auc.png) — README figures (alt text inline above)
- [`results/table1_cohort.csv`](results/table1_cohort.csv) — arms, events, prevalence
- [`results/table2_discrimination.csv`](results/table2_discrimination.csv) — AUCs by arm/outcome/score (+ headline CIs)
- [`results/table3_band_yield.csv`](results/table3_band_yield.csv) — observed LSM ≥ 8 by FIB-4 band
- [`results/table4_operating_characteristics.csv`](results/table4_operating_characteristics.csv) — flag-rule sens/spec/PPV/NPV/burden
- [`results/table5_sensitivities.csv`](results/table5_sensitivities.csv) — exclusion/subset sensitivities
- [`results/table6_subgroups.csv`](results/table6_subgroups.csv) — sex/age/race subgroups with event-floor flags
- [`results/table7_ada_prioritized.csv`](results/table7_ada_prioritized.csv) — ADA-prioritized subgroup audit (share, AUC, bands, flag metrics)
- [`results/table7b_ada_strategy_per1000.csv`](results/table7b_ada_strategy_per1000.csv) — screen-all vs screen-prioritized-only per 1,000 prediabetes
- [`results/table8_pathway_per1000.csv`](results/table8_pathway_per1000.csv) — pathway burden per 1,000 (complete-case denominator)
- [`results/table9_paired_safe_fib4.csv`](results/table9_paired_safe_fib4.csv) — paired SAFE − FIB-4 AUC difference (complete-case, paired PSU bootstrap)
- [`CHANGELOG.md`](CHANGELOG.md) — version history, including both corrections
- [`results/net_benefit.csv`](results/net_benefit.csv) — decision-curve net benefit of flag rules
- [`results/elastography_selection.csv`](results/elastography_selection.csv) — valid-exam selection by BMI
- [`results/results.json`](results/results.json) — full machine-readable output (strict JSON; undefined quantities such as flag-all NPV — nobody is unflagged, so NPV has no denominator — are `null`, never bare `NaN`)

## AI-use disclosure

This analysis was produced with substantial AI assistance: literature search,
novelty/methods adversarial reviews, analysis code, the verification re-run,
this write-up, and packaging this record were drafted by Muse agents directed by
Tanmay Patil on December 29, 2026, with kill criteria stated before outcome
numbers were computed and a correction history preserved in
[`METHODS_NOTE.md`](METHODS_NOTE.md). Numbers were verified by the producing
team re-running the packaged code end-to-end, and independently: **an
independent re-run (from a fresh download of the public data, by someone
outside the producing analysis; byte-identical tables) and a claims audit
(every headline claim checked against the resulting tables, including
codebook mappings and novelty wording) were completed 2026-12-29, with
minor flags since addressed or disclosed in this package. The record
nevertheless stays Preliminary** — the Semmler and Liang supplements have
still not been directly retrieved, and independent clinical/methods
review plus the codebook checklist remain open — and it should not be
upgraded beyond Preliminary, or used for clinical interpretation, until
those gates clear. It has
not been peer-reviewed. NHANES data are public-use and de-identified; no IRB
applies to this secondary analysis, and no participant-level data are included
here. Responsibility for the work is Tanmay Patil's.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. Does the ADA FIB-4 pathway sort fibrosis risk in prediabetes? A referral-burden analysis in NHANES elastography data. Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: NHANES public-use elastography data (CDC/NCHS).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results/data authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data (e.g. NHANES
public-use data) are not covered by either license, remain under their own
terms, and are not relicensed here; no raw participant-level source data
are included in this package.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
