# CKM gates: at the guideline's NT-proBNP ≥125 criterion the PREVENT-HF ≥5% gate sorts like a flag-matched age rule; at age-adjusted or ≥250–450 cutoffs it does not

**Status: Preliminary. Not peer reviewed, not clinical guidance.
Settled ≠ peer review, and this record is not Settled.**
AI-assisted analysis under human direction (OpenBiology programme; see
AI disclosure). All numbers below were recomputed 2026-12-30 from fresh
CDC/NCHS downloads by `code/analyze.py` (see `reproduce.sh`); aggregates
only, no raw participant microdata in this package.

## Caveats first (inseparable from any headline)

1. **Both halves, always.** At the guideline's own biomarker criterion
   (NT-proBNP ≥125 pg/mL, NHANES 1999–2004) a flag-matched age ≥62 rule
   slightly *beats* the PREVENT-HF ≥5% gate (yield 43.5% vs 41.2%,
   paired difference −2.3 pp, 95% CI −4.2 to −0.4). At age-adjusted
   (125/250/500) or ≥250/≥300/≥450 pg/mL endpoints the ordering flips
   in point estimate (gate sensitivity +1.8 to +3.2 pp) but every
   paired CI includes 0 (Table 2). Unqualified "age proxy", "eligible",
   "high-yield gate", and "defensible triage" are banned in this record.
   The gate recommendation itself is COR 2a ("can be beneficial",
   selected CKM patients; Ndumele et al. 2026) and ADA Grade B
   ("consider measuring"; Rec 10.40) — discretionary, not a mandate.
2. **Biomarker ≠ outcome.** Yield/sensitivity/specificity are against
   cross-sectional NT-proBNP thresholds, not incident heart failure,
   imaging-defined pre-HF, benefit, or harm. PREVENT-HF was built to
   predict 10-year incident HF (external C ≈ 0.82 in prior work); this
   audit evaluates only operating characteristics for the guideline's
   own biomarker criterion — implementation arithmetic, not validation
   or refutation of PREVENT-HF. NT-proBNP ≥125 is an ESC non-acute
   rule-out cutoff repurposed as a pre-HF rule-in criterion and is
   age/sex-miscalibrated by design (Mu et al. 2023, same NHANES serum:
   healthy 97.5th percentile at 50–59 y is 225 ng/L men / 292 ng/L
   women). Age-equivalence at 125 is therefore partly arithmetic.
3. **The two halves never coexist in one dataset (era inseparability).**
   Every yield number is NHANES 1999–2004 (surplus serum stored
   14–21 years, pre-SGLT2/GLP-1 era); every modern population number is
   NHANES 2017–Mar2020 / 2021–23, which have **no NT-proBNP, BNP, or
   hs-cTn**. There is no modern biomarker-yield endpoint. Era yield ×
   modern burden appears only as a labelled transport scenario (§6)
   under a conditional-exchangeability assumption, with unmeasured era
   forces of unknown net sign. Preliminary by construction.
4. **ADA 2027 narrows, it does not expand (in diabetes).** ADA 2026
   said "consider screening adults with diabetes" with a natriuretic
   peptide (universal, no frequency, NP only). ADA 2027 Rec 10.40
   gates that consideration at PREVENT-HF ≥5% (adding hs-cTn as an
   alternative and lowering the BNP pre-HF threshold in text 50→35
   pg/mL, unquantifiable in modern NHANES). Versus 2026 wording there
   is no newly-flagged diabetic population: the gate retains ~69% of
   PREVENT-applicable diabetics and leaves **31.1%/30.9% =
   6.15M/6.35M** (2017–Mar2020 / 2021–23) outside the explicit
   consider-screening recommendation ("de-flagged" below is shorthand
   for that scope narrowing only — Rec 10.40 does not forbid testing
   below 5%). Those counts include undiagnosed (HbA1c-only) diabetes;
   the diagnosed-diabetes clinical pool is **5.06M (30.5%) / 5.03M
   (29.1%)**, which is the headline count for clinical interpretation. "Yearly-covered",
   "expanded/newly actionable", and bare "eligible" framings are
   retired. The applicable subset is only ~64% of diabetics aged
   30–79 — that qualifier is inseparable from every diabetes count.
5. **Saturation is partly definitional.** Only 6.0%/5.3% of modern
   gate-positive adults lack diabetes, CKD, SBP ≥140, or PREVENT-ASCVD
   ≥5% — but PREVENT inputs (diabetes, SBP, eGFR) overlap that trigger
   list, so ~94% pre-triggered is substantially arithmetic, presented
   as staging-not-trigger framing, not as a discovery. Likewise the
   exact CKM gates flag a majority of adults through near-duplicate
   gates (§5); triage lives in the discretionary
   "selected / can be beneficial / consider" layer.
6. **Corrected cohort; prior era numbers killed.** Earlier internal
   analyses (HUNT-F4/F5) used local 1999–2004 medical-conditions
   (MCQ/MCQ_B/MCQ_C) copies truncated at ~half the SEQN range, coding
   CVD history absent for ~half of each cycle. Re-imposing those caps
   on fresh downloads reproduces the old cohort exactly (n=7,772), proving the mechanism; the flawed-cohort yield/sensitivity
   values are retired and appear nowhere in this record. The
   corrected cohort is **n=7,307** (465 wrongly-included known-CVD
   participants removed); all era numbers here use it. Any other reuse
   of those truncated copies needs the same audit. Modern MCQ files
   are full-length; the modern burden leg was unaffected.
7. **Novelty is search-bounded; no priority claim.** Exact-gate
   operating characteristics, a flag-matched age comparator, and the
   ADA-2027 de-flagging arithmetic were not found in dated searches
   (re-searched 2026-12-30; §7 scoop table). Every ingredient —
   age-alone comparators, threshold saturation, NT-proBNP
   miscalibration, PREVENT reclassification counts, burden — is
   published. ADA 2027 adoption starts a scoop clock.
8. **Inconsistency ≠ fraud; reclassification ≠ harm.** Nothing here
   shows anyone was harmed, under-screened in a clinically adjudicated
   sense, or that any guideline body erred. No benefit/overtreatment
   claim is made or supported.
9. **Aggregates only; design-based inference.** Survey-weighted
   estimates with Taylor-linearized SEs (strata/PSU, domain
   estimation) for every headline number; paired gate-minus-age
   differences use influence functions of both ratio estimators, not
   independent-CI comparisons. Unweighted counts are denominators only.

## Plain-language summary

Two guidelines now point at the same heart-failure risk gate:
PREVENT-HF 10-year risk ≥5% → consider measuring a cardiac biomarker
(2026 CKM guideline, COR 2a; ADA Standards 2027 Rec 10.40, Grade B, in
diabetes). This record audits that gate's arithmetic. In NHANES
1999–2004 (the only cycles with NT-proBNP), the gate flags 18.0% of
adults 30–79 without known CVD and 41.2% of those flagged have
NT-proBNP ≥125 pg/mL (vs 9.6% below the gate) — but an age ≥62 rule
flagging a similar share finds slightly more (43.5%), and the gate
misses 51.4% of all ≥125-positives, who are on average ~20 years
younger than those it captures. At more serious biomarker cutoffs
(age-adjusted, ≥250–450) the gate moves modestly ahead in point
estimate, without statistical separation. In modern NHANES,
35.2M/37.7M PREVENT-applicable adults sit above the gate; in diabetes
the ADA 2027 gate leaves ~5.0M diagnosed diabetics (6.2–6.4M including
undiagnosed) outside ADA 2026's universal consider-screening wording, essentially all under 70, while
above age 60 it rations almost no diabetic. The wider CKM gate system
flags a majority of US adults through several near-duplicate exact
gates (stage ≥2: 65.4%, ~133M; FIB-4 eligibility: 59.9%, Jaccard
0.78), so actual triage happens in the discretionary layer. All
figures Preliminary; caveats above are part of every result.

## 1. Gate operating characteristics vs age (NHANES 1999–2004, corrected n=7,307)

Cohort: age 30–79, NT-proBNP present, surplus weight >0 (frame
n=9,052), excluding self-reported CVD (MCQ160B–F, fresh files),
pregnancy, and incomplete PREVENT inputs → n=7,307. NT-proBNP ≥125
prevalence 15.2% (14.1–16.4), 1,309/7,307.

| Rule | Flag share | Yield (NT ≥125 \| flagged) | Sensitivity | Specificity |
|---|---|---|---|---|
| **PREVENT-HF ≥5% gate** | 18.0% (17.0–18.9) | **41.2% (38.1–44.4)**, 820/2,067 | **48.6% (45.1–52.0)** | 87.5% (86.6–88.5) |
| Below gate (<5%) | 82.0% | 9.6% (8.5–10.7), 489/5,240 | — | — |
| Band 5–<10% | — | 32.0% (28.7–35.3), 328/1,123 | — | — |
| **Age ≥62** (closest flag match, post hoc) | 17.7% (16.5–18.8) | **43.5% (40.3–46.7)** | **50.4% (47.3–53.6)** | 88.2% (87.2–89.3) |
| Sex-specific age (F ≥60 / M ≥65, post hoc) | 17.7% (16.6–18.8) | 45.2% (41.9–48.5) | 52.3% (49.3–55.4) | 88.6% (87.6–89.6) |

Paired gate-minus-age≥62 differences: yield **−2.3 pp (−4.2 to −0.4)**,
sensitivity −1.9 pp (−3.9 to +0.2), specificity −0.7 pp. Against the
sex-specific age rule: yield −4.0 pp (−6.2 to −1.7), sensitivity
−3.8 pp (−6.3 to −1.3). Continuous age discriminates NT ≥125 better
than continuous PREVENT-HF (weighted AUC 0.771 vs 0.755; difference
−0.016, jackknife CI −0.025 to −0.008) — for this biomarker endpoint
only (caveat 2). Mean age 66.7 above the gate vs 44.5 below; missed
NT-positives below the gate average 50.0 y vs 69.7 y captured.

**Discordance (gate × age ≥62):** both 13.8% of cohort, yield 47.0%;
gate-only 4.2%, yield 21.8%, mean age 54.1, 64.7% diabetic, mean HF
risk 8.2%; age-only 3.9%, yield 30.8%, mean age 64.5, 0.6% diabetic,
mean HF risk 3.8%; neither 78.2%, yield 8.5%. The score swaps older
non-diabetics for younger diabetics; on NT yield that swap loses, on
incident-HF risk/actionability it may win — this dataset cannot judge.

**Within age bands** the crude 4.3× yield ratio collapses: 50–59 y
22.4% vs 13.1% (ratio 1.71, 1.23–2.38), 60–69 y 34.9% vs 27.7%
(ratio 1.26, 1.03–1.54); pooled 50–69 ratio 1.93 (1.65–2.26).
Residual sorting is real but modest (adjusted OR 1.92, 1.51–2.43,
5-year age bands + sex). Under 50 the gate flags 1.5% (band yield
5.9%, 4/54); at 70–79 it is saturated (97.8% flagged, below-gate
n=17). Within-band AUCs: HF score 0.614 (30–59) / 0.572 (60–69) /
0.589 (70–79), with within-band age as good or better — even residual
sorting is partly finer age gradient.

**Strata (matched-flag age cutoff within stratum; gate-minus-age):**
female −1.4 pp yield / +0.5 sens (age ≥64); male +0.3 / +1.1 (≥60);
NH White −2.8 / −1.3 (≥63); NH Black +3.2 / **+6.8 (+0.2 to +13.4)**
(≥58) — the one stratum hint the gate adds sorting, wide CIs among 8
strata, report-don't-headline; Hispanic −3.3 / −2.9 (≥61); diabetes
−0.7 / −4.2 (≥50; §4); no diabetes +0.7 / 0.0 (≥64). Sex threshold
artefact: gate yield 51.2% in women vs 31.1% in men at the
sex-neutral 125 cutoff, sensitivity reversed (41.0% vs 70.5%) — a
property of the fixed cutoff plus sex-specific equations, not a
benefit difference. Full strata in `results/summary.json`.

### Age frontier (FIX 2: full frontier, not one birthday)

Age 62 was chosen post hoc to match the gate's flag rate; the whole
frontier brackets it. Yield/sensitivity/specificity for NT ≥125:

| Age rule | Flag | Yield | Sens. | Spec. | | PREVENT-HF rule | Flag | Yield | Sens. | Spec. |
|---|---|---|---|---|---|---|---|---|---|---|
| ≥58 | 23.4% | 38.0% | 58.4% | 82.9% | | ≥4% | 21.6% | 38.5% | 54.6% | 84.3% |
| ≥59 | 22.3% | 39.2% | 57.3% | 84.0% | | **≥5%** | **18.0%** | **41.2%** | **48.6%** | **87.5%** |
| ≥60 | 20.7% | 40.7% | 55.2% | 85.5% | | ≥6% | 15.3% | 44.5% | 44.7% | 90.0% |
| ≥61 | 19.0% | 42.2% | 52.7% | 87.0% | | ≥7.5% | 11.5% | 49.0% | 37.1% | 93.0% |
| **≥62** | **17.7%** | **43.5%** | **50.4%** | **88.2%** | | ≥10% | 7.4% | 54.5% | 26.4% | 96.0% |
| ≥63 | 16.3% | 44.7% | 47.8% | 89.3% | | | | | | |
| ≥64 | 15.1% | 46.0% | 45.4% | 90.4% | | | | | | |
| ≥65 | 13.7% | 47.5% | 42.7% | 91.5% | | | | | | |
| ≥66 | 12.5% | 49.7% | 40.8% | 92.6% | | | | | | |

At every comparable flag rate the age cutoff is on or above the
PREVENT frontier *for this endpoint* (Figure 1B). Paired CIs at
60/61/62/63/65 in `results/summary.json`.

## 2. Threshold table (FIX 3: rerun on corrected n=7,307)

Gate vs age ≥62 (flag 18.0% vs 17.7% throughout). Age-adjusted =
HFA-ESC non-acute ≥125 (<50 y) / ≥250 (50–75 y) / ≥500 (>75 y).

| Endpoint | Prevalence | Gate yield / sens. / spec. | Age ≥62 yield / sens. / spec. | Paired Δyield (pp) | Paired Δsens. (pp) | Below-gate / band yield |
|---|---|---|---|---|---|---|
| NT ≥125 | 15.2% | 41.2 / 48.6 / 87.5 | 43.5 / 50.4 / 88.2 | −2.3 (−4.2, −0.4) | −1.9 (−3.9, +0.2) | 9.6 / 32.0 |
| Age-adj. 125/250/500 | 7.8% | 15.9 / 36.6 / 83.6 | 15.4 / 34.9 / 83.8 | +0.5 (−0.9, +1.9) | +1.8 (−1.0, +4.5) | 6.0 / 11.3 |
| NT ≥250 | 5.0% | 18.2 / 66.0 / 84.5 | 17.9 / 64.0 / 84.7 | +0.3 (−1.1, +1.7) | +2.0 (−2.1, +6.2) | 2.0 / 11.4 |
| NT ≥300 | 3.7% | 14.1 / 69.3 / 84.0 | 13.9 / 66.8 / 84.2 | +0.3 (−0.8, +1.4) | +2.4 (−2.3, +7.2) | 1.4 / 8.4 |
| NT ≥450 | 2.0% | 8.2 / 74.0 / 83.2 | 8.0 / 70.7 / 83.4 | +0.2 (−0.6, +1.0) | +3.2 (−3.2, +9.6) | 0.6 / 4.4 |

Reading, both halves: age-equivalence is a property of the low,
age-miscalibrated 125 cutoff, where "positive" is often normal ageing
(Mu et al. 2023). At serious endpoints the gate is modestly ahead in
point estimate — materially less than the +5 to +8.5 pp sensitivity
gaps seen on the old flawed cohort — and no paired CI excludes 0, so
"the gate beats age at ≥250" is also not claimable. What is claimable:
the ≥125 result must never be quoted without this table.

![Figure 1](figures/fig1-threshold-frontier.png)

**Figure 1 alt text:** "Two panels, NHANES 1999–2004 corrected cohort
n=7,307. Panel A: sensitivity bars with 95% CIs for the PREVENT-HF
≥5% gate versus an age ≥62 rule at five NT-proBNP endpoints: at ≥125
pg/mL age is slightly higher (50.4% vs 48.6%); at age-adjusted
125/250/500 and at ≥250, ≥300, ≥450 the gate is slightly higher
(36.6 vs 34.9, 66.0 vs 64.0, 69.3 vs 66.8, 74.0 vs 70.7), with
overlapping intervals. Panel B: yield of NT-proBNP ≥125 against share
flagged; the integer-age frontier lies on or above the PREVENT-HF
cutoff frontier at every flag rate, with the ≥5% gate at 18.0%
flagged / 41.2% yield and age ≥62 at 17.7% / 43.5%. Preliminary."

## 3. Modern gate population and saturation (2017–Mar2020 / 2021–23)

PREVENT-applicable = age 30–79, nonpregnant, no self-reported CVD,
complete PREVENT inputs (supplement-range clips). Cohort 143.2M /
152.0M; above the ≥5% gate **35.24M (30.44–40.05), 24.6%** /
**37.67M (33.12–42.21), 24.8%**; band 5–<10% 20.68M / 21.54M.
Context only: Sussman et al. 2025 counted HF risk >10% = 15.0M in
2017–Mar2020 — this is a threshold re-cut of that distribution, never
a headline. Gate share by age (all applicable): 30–49 y 1.2%/1.9%,
50–59 15.9%/14.9%, 60–69 54.5%/51.2%, 70–79 **98.3%/97.1%** —
saturation at older ages, close to an age rule by construction above
~70. Gate-positive composition: diabetes 38.7%/37.7%, CKD
(eGFR<60 or UACR≥30) 28.1%/26.8%, PREVENT-ASCVD ≥5% 89.1%/88.4%,
SBP ≥140 33.7%/28.1%, BMI ≥35 29.2%/27.9%; **no trigger** (no
diabetes, no CKD, SBP <140, ASCVD <5%) **6.0% (3.5–8.6) / 5.3%
(3.3–7.2)** — partly definitional (caveat 5).

## 4. Diabetes section rebuilt for ADA 2027 (FIX 4)

Primary text verified (HUNT-F6 W2): ADA Standards of Care 2027 §10
(Diabetes Care 2027;50 Suppl 1:S247–S278, doi:10.2337/dc27-S010),
Rec **10.40 Grade B**: among adults with diabetes and increased
PREVENT 10-year HF risk (≥5%), *consider measuring* BNP, NT-proBNP,
or hs-cTn. ADA 2026 Rec 10.38a (doi:10.2337/dc26-S010) was universal
consider-screening, NP only, abnormal BNP ≥50 / NT-proBNP ≥125, no
frequency ("at least yearly" is the 2022 ADA HF consensus, not the
2026 Standards). 2027 text: BNP ≥35 or NT-proBNP ≥125 = pre-HF/stage
B; no hs-cTn cutoff in §10 text checked; no age bounds stated — the
30–79/no-known-CVD range is imported from PREVENT, hence the
applicable-denominator qualifier everywhere below.

| PREVENT-applicable diabetics | 2017–Mar2020 | 2021–23 |
|---|---|---|
| Denominator | 19.78M, n=926 | 20.56M, n=607 |
| **Meets gate ≥5%** | **68.9% (63.2–74.6), 13.63M** | **69.1% (65.3–72.9), 14.22M** |
| Band 5–<10% / ≥10% | 29.7% (5.87M) / 39.2% (7.76M) | 30.4% (6.24M) / 38.8% (7.98M) |
| **<5% (de-flagged vs 2026)** | **31.1% (25.4–36.8), 6.15M**, n=240 | **30.9% (27.1–34.7), 6.35M**, n=135 |
| Diagnosed-only gate share | 69.5%, 11.54M | 70.9%, 12.28M |
| Diabetics as share of all gate+ | 38.7% | 37.7% |
| Mean age gate+ / de-flagged | 63.2 / 45.3 | 62.8 / 45.3 |

Precision note, not buried: the primary-cycle CI width is 11.4 pp
(near-miss on a pre-stated ≤10 pp criterion); the two cycles agree to
0.2 pp, which is the precision defence. Report both cycles; no pooled
point without CIs.

**Age composition:** de-flagged diabetics are 73.8%/64.6% aged 30–49,
24.2%/32.9% 50–59, ~2% 60–69, **0.0% aged 70–79 in both samples**.
Gate share among diabetics by age: 30–49 y 12.7%/23.7%, 50–59
74.2%/64.7%, 60–69 97.6%/97.2%, 70–79 100%/100%. The gate rations
only under ~60 in diabetes. Yet ~23–24% of de-flagged diabetics have
CKD/albuminuria (CKD 24.3%/22.6%; UACR ≥30 among measured
24.1%/21.5%) — de-flagged ≠ no other indication, and no harm claim
follows (caveat 8). Gate-positive diabetics are trigger-saturated:
CKD 37.9%/32.0%, ASCVD risk ≥5% 91.9%/89.3%, only 6.8%/9.3% with
neither CKD nor ASCVD risk ≥5%.

**Era diabetes comparator (1999–2004, corrected):** gate flags 66.5%
of diabetics, yield 28.0%, sensitivity 89.4%; the 33.5% below the
gate have yield 6.6% (2.7–10.5) — that exclusion is the gate's real
ADA function. But flag-matched age ≥50 in diabetics does as well or
better: flag 67.8%, yield 28.7%, sensitivity 93.6% (paired Δyield
−0.7 pp, Δsens −4.2 pp, CIs include 0). The diabetes rescue fails the
same comparator; state it with flag-rate context, never as a
recommendation. Era diabetics differ from modern (prevalence,
treatment); do not multiply era diabetic yield by modern counts
except as the §6 scenario.

**Broad frame:** all diabetics 30–79 with complete inputs including
CVD history: 26.83M/27.45M, HF history 9.1%/9.1%, any CVD history
26.3%/25.1%; mechanically applying PREVENT-HF there (out of validated
scope, scenario only) puts 75.8%/75.2% ≥5%. Applicable diabetics are
64.0%/64.9% of all diabetics 30–79 in frame (30.92M/31.70M). Ages
<30 and >79, pregnancy, symptomatic HF are outside every number.

## 5. Proper CKM staging and gate census (FIX 5)

Staging operationalized from Ndumele et al. 2026 Table 4 (see
Methods): stage 1 adiposity/prediabetes; stage 2 HTN (≥130/80 or
meds), TG ≥150, MetS, diabetes, or moderate-to-high-risk CKD (KDIGO
G1–G2+A2–A3, G3a+A1–A2, G3b+A1); stage 3 very-high-risk CKD (G4–G5,
G3a+A3, G3b+A2–A3), PREVENT-CVD ≥20%, and (era only) NT-proBNP ≥125;
stage 4 clinical CVD. No CAC/echo/troponin/ABI in NHANES → stage 3
undercounted; persistence (≥3 months) unobservable, single visit;
nonfasting TG; MetS glycemia via HbA1c ≥5.7. This replaces the
earlier proxy staging (diabetes/HTN/CKD only) and the approximate
stage≥2 census; small differences from HUNT-F6 W3 (64.6%/~132M) are
the proper KDIGO bands plus stage 3/4 inclusion on a fixed
core-complete denominator.

**Modern staging, adults ≥20, core-complete** (2021–23: 203.7M,
n=5,020; 2017–Mar2020 in summary.json): stage 0 12.4%, stage 1
22.2%, stage 2 50.1%, stage 3 6.3%, stage 4 9.0%; **stage ≥2 =
65.4% (62.7–68.1), 133.1M**. In the 30–79 PREVENT cohort stage 2–3
is 66.9%, the gate flags 33.3% of stage 2–3, and 91.2% of
gate-positive adults are stage 2–3. **Era staging** (cohort,
core-complete n=7,180): excluding the NT criterion from stage 3
(to avoid circularity), stage 0/1/2/3 = 15.6/19.4/60.2/4.8%, stage
2–3 = 64.9%; gate share in stage 2–3 25.8%, gate yield there 40.6%,
**band 5–<10% yield in stage 2–3 = 31.0% (27.7–34.3)**,
below-gate yield 10.0%, age ≥62 yield 44.2%. (With NT ≥125 as a
stage-3 criterion: stage 3 = 17.3%, band yield 33.6% — tautologically
inflated, shown only for completeness.)

**Gate census (2021–23, adults ≥20 core-complete):** stage ≥2 annual
eGFR+UACR flags **65.4% (~133M)** — saturation, not discrimination;
age does *not* approximate it (age AUC 0.74). FIB-4 eligibility
(diabetes or ≥2 of HTN/TG≥150/low HDL/waist-high/HbA1c≥5.7; the
guideline's "≥2 cardiometabolic risk factors" list is not enumerated
in the recommendation) flags **59.9% (~122M)**, Jaccard **0.78** vs
stage ≥2 — largely the same people; age AUC 0.69. Naive FIB-4 ≥1.3
in 29.0% of those meeting FIB-4 criteria is strongly age-driven, but the guideline's
age-banded referral cutoff (≥1.3 at 35–64, ≥2.0 at ≥65) flags 18.9%
of those ≥35 meeting criteria — the age-banding mechanically neutralizes the age
proxy, a direct contrast with PREVENT-HF ≥5%, which has no such
correction. TG threshold 135→150 mg/dL (2023 advisory → 2026 table)
reclassifies **2.07 pp of adults (~4.2M)** down from stage-2
criteria (66.5% → 64.4% on a fixed denominator); harmonization to
MetS ≥150 is the obvious rationale and a clinic study already noted
the change — footnote material, thin novelty. Operational vs vague
census: staging 1/2/4, biomarker/CAC/KDIGO stage-3 core, PREVENT
thresholds, CKD drug UACR/eGFR gates, and FIB-4 cutoffs are exact;
stage-0 wording, risk enhancers (no count/weighting/action
threshold), "select/uncertain" CAC, echo/low-ABI edges, the FIB-4
risk-factor list, OSA tool choice, combo-therapy "multiple risk
factors", bariatric "appropriately selected", and every COR-2a
"can be beneficial" verb are vague. Merged framing only: **exact
gates flag a majority through near-duplicate gates; triage happens
in the discretionary layer.**

## 6. Era transport scenario (FIX 6 — labelled scenario only)

Gate-positive composition, era vs modern 2017–Mar2020: mean age
66.7 vs 66.5, diabetes 29.8% vs 38.7%, BMI ≥35 20.2% vs 29.2%, mean
SBP 141.1 vs 132.6, flag share 18.0% vs 24.6%. Directly
standardizing era yields to the modern age-decade × sex mix of
gate-positive (band) adults: gate yield 41.2% → **40.0% (37.3–42.7)**
scenario; band yield 32.0% → **30.8% (27.7–33.8)** scenario
(jackknife CIs; measured composition barely moves yield). This is
*not* a modern yield estimate: it assumes conditional
exchangeability of era cell yields, while unmeasured forces
(SGLT2i/GLP-1 era, obesity-related NP suppression vs diabetes/CKD
burden, 14–21 y serum storage) have unknown net sign. Any
"positives found today" multiplication must carry this paragraph in
the same sentence. There is no modern biomarker endpoint (caveat 3).

## 7. Scoop table (FIX 7; re-searched 2026-12-30)

| Prior work | What it reported | What it did not report (residue here) |
|---|---|---|
| Khan et al. 2024, PREVENT derivation/validation (Circulation 149:430–449) | Sex-specific race-free equations, 6.6M adults; validation C ~0.76–0.79 total CVD; ΔC from UACR+HbA1c+SDI +0.004–0.005 | Age-only comparator; operating characteristics at any ≥5% HF gate (none existed) |
| Anderson/Wilson/Sussman, JAMA Intern Med 2024 (+ JAMA 2024 companion) | PREVENT vs PCE reclassification, NHANES 2017–Mar2020; 17.3M fewer statin-recommended; ~53% reclassified lower | HF gate; biomarker endpoint; age comparator. Reviewers will read this record as the HF-gate sequel — same group most likely to scoop |
| Sussman et al. 2025 (Ann Intern Med 178:144–147; Sussman first author) | NHANES 2017–Mar2020 mean HF risk 3.7%, HF >10% = 15.0M | ≥5% cut; biomarker; age comparator. Modern burden here is a re-cut, context only |
| Mu et al. 2023 (J Appl Lab Med) | NT-proBNP reference intervals on the same NHANES serum; 125 ng/L "not suitable for all subgroups" | Gate operating characteristics. Makes the ≥125 age result close to arithmetic — cited as such |
| Shetty 2024; ARIC/MESA 2026; UK Biobank PREVENT-HF + NT-proBNP (JACC Adv 2026) | PREVENT + NT-proBNP *prediction* of incident HF (NT-proBNP HR 1.61, ΔAUC +0.038 in UKB) | Exact-gate yield/sensitivity; flag-matched age rule. Prediction novelty is scooped; none claimed |
| PCP-HF, Khan et al. JACC 2019 | Age-alone C 0.65–0.74 vs full HF equations 0.71–0.88 for *incident HF* | Cross-sectional biomarker sorting. Direction matters: full score beats age for the outcome it was built for |
| PCE age-saturation literature (JACC 2018 etc.) | Age alone crosses statin thresholds at 75–79; discrimination collapses in older strata | PREVENT-HF/CKM specifically. General critique is old |
| ML prediction of NT-proBNP >125, NHANES 1999–2004 (PMC11911594) | AUC 0.862 for elevated NT-proBNP; age among top predictors | Guideline gate audit. Ingredient published |
| Oct 2026 CKM expansion preprint (OpenRxiv 2026.10.22.26366274) | National counts of 4 CKM expansion drug gates | PREVENT-HF biomarker gate; ADA de-flagging. Those counts are taken |
| Ndumele et al. 2026 CKM guideline; ADA Standards 2027 | The ≥5% gate itself (COR 2a / Grade B) | US-national operating characteristics of their own gate — the gap this record fills, search-bounded |

Dated searches 2026-12-30 (exact-gate yield/sensitivity, ADA 2027
de-flagging, PREVENT-HF NT-proBNP operating characteristics) found
guideline summaries and prediction papers only — no exact-gate audit,
no flag-matched age comparator, no ADA de-flagging arithmetic.
"Not found" means not found in those searches, not a priority claim.
Re-search at any draft/publish step; the ADA clock is running.

## Methods in brief

- **Era:** NHANES 1999–2004 public XPTs, fresh CDC downloads (34
  files incl. surplus-serum SSBNP_A; URLs + SHA-256 in
  `results/summary.json`). Pooled surplus weights (WTSSCB4Y×2/3
  1999–2002, WTSSCB2Y×1/3 2003–04), Taylor linearization
  SDMVSTRA/SDMVPSU, df=44, domain estimation. PREVENT-HF/CVD/ASCVD
  Khan et al. 2024 base-model coefficients (transcription inherited
  from earlier internal work, worked-example verified there; not
  re-derived from the supplement here — a coefficient error would
  move gate assignment). Inputs clipped to validated ranges (BMI
  18.5–39.9, SBP 90–200, eGFR 15–150, TC 130–320, HDL 20–100);
  eGFR CKD-EPI 2021 with 1999–2000 creatinine recalibration
  (1.013×Scr+0.147); diabetes = self-report, HbA1c ≥6.5%, or diabetes
  medication; SBP mean of readings; nonfasting serum TG (LBXSTR).
- **Modern:** NHANES 2017–Mar2020 (WTMECPRP, df=25) primary,
  2021–23 (WTMEC2YR, df=15) secondary; same PREVENT build/clips;
  statin from drug names 2017–20, cholesterol-medication proxy
  2021–23 (no drug names); CKD = eGFR<60 or UACR≥30 single visit,
  missing UACR = not CKD (slight undercount) except staging, which
  requires core-complete (BMI, waist, HbA1c, SBP, DBP, TG, HDL,
  eGFR, UACR) with its own denominator stated.
- **Inference:** paired differences via influence functions; AUCs,
  standardized yields, adjusted OR via delete-one-PSU jackknife.
  Small cells flagged where they occur (gate+ under 50 n=66;
  below-gate 70–79 n=17; Other race n=226) — CIs shown, not
  headlined. Complete-case cohorts throughout; surplus-consent and
  missingness handled by weights only as designed.
- **Kill triggers checked:** exact-gate paper/preprint — none found
  2026-12-30; gate significantly worse at ≥125 *and* no better at
  ≥250 — not triggered (worse at 125, +2.0 pp sensitivity point
  estimate at ≥250); proper stage 2–3 band yield <15% — not
  triggered (31.0%); ADA primary text — confirms ≥5% screen. Had any
  fired, this record would be killed, not softened.

## Reproduction

`./reproduce.sh` — one command: fresh-downloads all public NHANES
files into `data/` (not shipped; content-length checked, parallel),
runs `code/analyze.py`, writes aggregate `results/summary.json`,
`results/tables.csv`, and `figures/fig1-threshold-frontier.png`, and
asserts MATCH on the corrected cohort (n=7,307; gate yield 41.2%,
sensitivity 48.6%; age ≥62 yield 43.5%; de-flagged 6.15M/6.35M).
Requires python3 with numpy, pandas, scipy, matplotlib
(`requirements.txt`). Delete `data/*.xpt` before any public staging:
aggregates only, no raw microdata may ship.

## AI disclosure

This package was assembled with AI assistance (OpenBiology programme,
HUNT-F6 worker team + publish-lane worker) under human direction.
Analyses, literature searches, and drafting were AI-performed;
independent rerun and claims audit remain owed before any Settled
status. No participant-level data were accessed beyond public-use
files; only aggregates are reported. Guideline text is cited and
paraphrased with brief fair-use quotation.

## Licensing

Code MIT (`LICENSE-MIT`); text/figures/derived aggregates CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data (NHANES/CDC) remain under their own
terms and are not relicensed; no raw microdata included. See
`LICENSES.md`.
