# ADA 2027 "at risk for ASCVD" — how the SGLT2 denominator moves across readings

[← Back to the record index](../README.md)

**Status: Preliminary** — AI-assisted analysis, not peer reviewed, not
clinical guidance. Status does not transfer through citation or linking.

## Plain-language summary

In December 2026 the American Diabetes Association (ADA) added a new
Grade A recommendation (Standards of Care 2027, Recommendation 11.5):
"Consider sodium–glucose cotransporter 2 (SGLT2) inhibitors for primary
prevention of CKD for people with type 2 diabetes with or at risk for
atherosclerotic cardiovascular disease."

The phrase "at risk" is given no age, risk-factor count, or risk-score
threshold in §11 (checked 2026-12-30, including the §9 Figures 9.4/9.5
and §11 Figure 11.2 image text). Elsewhere the Standards say "multiple
ASCVD risk factors" (Rec. 10.42) and gloss "high risk for ASCVD" as
end-organ damage or multiple cardiovascular risk factors (§10 Figure
10.6 caption) — still with no count and no closed factor list. The
abridged primary-care edition is not due until spring 2027, and the
Standards app algorithms and pocket chart were not checked, so a
definition there cannot yet be ruled out.

That ambiguity moves the denominator a lot. Among US adults with type 2
diabetes, no chronic kidney disease (CKD) on single-measure labs, and no
self-reported established ASCVD — the group Recommendation 11.5's
"at risk" phrase must resolve (NHANES 2017–March 2020, n=512, weighted
10.67 million complete-case; counts are that era's population, not
2027) — two ADA-anchored harmonisations capture:

- **47.0% (5.02M)** under the ADA/EASD high-risk definition
  (age ≥55 + ≥2 risk factors), and
- **78.6% (8.39M)** under "multiple risk factors" at any age
  (≥2 of hypertension, dyslipidemia, smoking, obesity),

a 1.67× / 3.37M gap from the age gate alone (ratio of point estimates;
no CI for the ratio is computed). "Multiple" itself spans **64.6% to
90.8%** depending on the factor list. Most of the larger group was
already in a recommended SGLT2-and/or-GLP-1 group under Rec. 10.42
before 11.5 existed, so 11.5 mainly adds a kidney-prevention rationale
for them, not new eligibility. "Captured" below means meeting that
reading of the phrase; Rec. 11.5 says "consider", and this record makes
no claim that anyone captured should or should not be treated.

![Horizontal bar chart of share captured by reading, NHANES 2017–March 2020 denominator n=512 weighted 10.67M, whiskers 95% CI: CANVAS trial entry anchor 20.8%, ADA/EASD age 55 plus at least 2 risk factors 47.0%, PREVENT-ASCVD at least 7.5% in the age 30–79 subset 42.2%, multiple risk factors any age 78.6%, broad at least 1 risk factor (ESC 2019, superseded) 98.2%.](figures/ladder.png)

*Figure: definition ladder. The CANVAS bar is a trial-enrichment anchor,
not a guideline reading; the broad bar is a superseded ESC 2019 reading
kept only to show saturation. Regenerate with `python3 code/make_figure.py`.*

## Contents

- [Key numbers](#key-numbers)
- [Claim stated exactly](#claim-stated-exactly)
- [Words used](#words-used)
- [Methods](#methods)
- [Limitations](#limitations)
- [Novelty status](#novelty-status)
- [Reproduce](#reproduce)
- [Gates before Settled](#gates-before-settled)
- [Files](#files)
- [How to cite](#how-to-cite)
- [AI disclosure](#ai-disclosure)
- [Sources](#sources)
- [License](#license)

## Key numbers

Denominator: adults ≥20, nonpregnant, diagnosed type 2 diabetes
(likely type 1 excluded), no CKD on single-measure labs, no
self-reported established ASCVD. NHANES 2017–March 2020, n=512,
weighted 10.67M complete-case (231 of 1,395 with type 2 diabetes,
16.6% unweighted / 8.8% weighted, were missing kidney labs and are
excluded without reweighting, so 10.67M understates the population).

| Reading of "at risk" | Share captured (95% CI) | People, 2017–Mar 2020 |
|---|---|---|
| CANVAS trial entry (age ≥50 + ≥2 of: duration ≥10y, SBP >140 while on antihypertensive, smoking, HDL <38.7 mg/dL) — anchor, not a guideline reading | 20.8% (13.4–28.1) | 2.22M |
| ADA/EASD high risk (age ≥55 + ≥2 of hypertension, dyslipidemia, smoking, obesity) | 47.0% (40.6–53.4) | 5.02M |
| ADA/EASD high risk, strict hypertension/dyslipidemia definitions | 39.6% (32.6–46.7) | 4.23M |
| DECLARE-like (men ≥55 / women ≥60 + ≥1 of hypertension, dyslipidemia, smoking) | 52.2% (44.0–60.4) | 5.57M |
| "Multiple risk factors", strict list (≥2, strict definitions, any age) | 64.6% (58.8–70.3) | 6.89M |
| "Multiple risk factors", no obesity (≥2 of hypertension, dyslipidemia, smoking) | 64.7% (60.1–69.2) | 6.90M |
| "Multiple risk factors" (≥2 of hypertension, dyslipidemia, smoking, obesity, any age; Rec. 10.42 wording) | 78.6% (73.9–83.3) | 8.39M |
| "Multiple risk factors" incl. older age ≥55 as a factor (§10 list) | 90.8% (88.1–93.6) | 9.69M |
| Broad ≥1 risk factor or duration ≥10y (ESC 2019, superseded by SCORE2-Diabetes 2023) | 98.2% (96.8–99.7) | 10.48M |
| Zero of the four risk factors | 2.8% (1.4–4.2) | 0.30M |

A risk score does not resolve the swing; score and threshold choice
reproduce it. In the age 30–79 complete-input subset (86.1% of the
denominator, 9.19M), AHA PREVENT 10-year ASCVD risk ≥10% / ≥7.5% / ≥5%
captures 30.4% / 42.2% / 66.0%, and PREVENT total-CVD ≥5% captures
86.9%. ADA 2027's PREVENT thresholds (§10) are stated for
lipid-lowering intensity and are never cross-referenced from §11.

Why loose readings saturate: hypertension prevalence in the denominator
is 73.3% and dyslipidemia 78.1% under the broad definitions below
(obesity 59.9%, smoking 17.2%), so ≥1 factor is arithmetic, not a
guideline discovery. The only people a broad reading adds beyond
"multiple risk factors" are 19.6 percentage points (2.10M) — the
lowest-risk stratum. Current SGLT2 use in the denominator was 5.4%
(2.4–8.4) in 2017–March 2020; use is descriptive context only.

Replication, NHANES August 2021–August 2023 (denominator n=332,
weighted 11.48M): ADA/EASD high risk 53.1% (47.2–58.9), "multiple
risk factors" 84.0% (78.8–89.1), broad 99.3%, CANVAS anchor 14.5%,
PREVENT-ASCVD ≥7.5% 39.0% (age 30–79 subset, 92.8% coverage). Arm CIs
overlap across cycles: claim swing replication, not widening. Drug
names were not collected in 2021–23 public files, so SGLT2 use cannot
be replicated there.

Sensitivities (2017–March 2020): lab-inclusive type 2 diabetes widens
the denominator to 13.98M with ADA/EASD 48.4% → multiple 80.0%;
CKD-definition variants move the denominator 11.61M–15.79M while the
ADA/EASD-to-multiple gap persists (46.8–49.9% → 77.2–82.7%). Full
tables in `results/results.json`.

## Claim stated exactly

ADA Standards of Care 2027 Recommendation 11.5 recommends considering
SGLT2 inhibitors for primary CKD prevention in type 2 diabetes "with or
at risk for ASCVD" without an operational threshold in §11 or the
checked §9/§11 figures. Harmonising that phrase with the rest of the
document still leaves at least two readings a reasonable clinician,
payer, or EHR builder could implement — ADA/EASD age-gated high risk
(47.0% of the no-CKD, no-established-ASCVD denominator) versus
"multiple risk factors" at any age (78.6%, itself 64.6–90.8% by factor
list) — in NHANES 2017–March 2020, replicated in 2021–2023. This is an
implementation-ambiguity finding about a guideline phrase. It is not
an estimate of benefit, harm, cost-effectiveness, overtreatment, or
ADA intent, and no reading here is claimed to be the intended one.

## Words used

- **ASCVD** — atherosclerotic cardiovascular disease (here:
  self-reported coronary heart disease, angina, heart attack, or
  stroke; peripheral artery disease is not in these NHANES items).
- **CKD** — chronic kidney disease (here: single-measure eGFR <60 or
  urine albumin-to-creatinine ratio ≥30 mg/g; clinical CKD requires
  persistence on repeat measurement).
- **eGFR / UACR** — estimated glomerular filtration rate / urine
  albumin-to-creatinine ratio.
- **SGLT2 inhibitor** — sodium–glucose cotransporter 2 inhibitor
  (e.g. empagliflozin, dapagliflozin, canagliflozin).
- **NHANES** — National Health and Nutrition Examination Survey
  (CDC/NCHS public-use files).
- **CANVAS / DECLARE** — cardiovascular outcome trials whose entry
  criteria are used here only as anchors.
- **PREVENT** — American Heart Association Predicting Risk of CVD
  Events equations (10-year base model).
- **Grade A** — ADA evidence grade for the recommendation.
- **Captured** — meeting a stated reading of "at risk"; not a
  treatment recommendation.

## Methods

NHANES 2017–March 2020 pre-pandemic file (headline) and August
2021–August 2023 (replication), public XPT files from CDC/NCHS.
Type 2 diabetes: self-reported diagnosis, age ≥20, nonpregnant, likely
type 1 excluded (diagnosed <30, on insulin, started within ~1 year of
diagnosis). CKD: 2021 CKD-EPI creatinine eGFR <60 or UACR ≥30 mg/g at
one visit. ASCVD: self-reported CHD/angina/MI/stroke, no
PAD/revascularisation. Risk factors: hypertension = told, on
medication, or single-visit BP ≥130/80 (strict: told/medication only);
dyslipidemia = total cholesterol ≥200, told high cholesterol, or low
HDL (strict: ≥240 or lipid medication); smoking = current; obesity =
BMI ≥30. Missing risk-factor inputs are coded absent. No
contraindication, HbA1c, or cost gating (Rec. 11.5 states none);
heart failure is not excluded (0.4% weighted of the denominator).
Survey-weighted domain ratios (WTMECPRP / WTMEC2YR) with
Taylor-linearised standard errors and t-based 95% CIs. PREVENT
coefficients are the published Khan et al. 2024 supplement Table S12
values, verified against the published worked example in code.

## Limitations

- Complete-case denominator: missing kidney labs excluded (above);
  those excluded are older and sicker, so counts understate.
- Single-measure CKD misclassifies both ways; repeat UACR is required
  clinically.
- ASCVD is self-reported without PAD, so some denominator members have
  established ASCVD by ADA's definition.
- Era-bound counts: 2017–March 2020 (replication 2021–2023), not 2027.
- No benefit/harm/NNT-by-stratum layer: nothing here says who should
  be treated.
- Definition check is search-bounded: §9–§11 text and Figures
  9.4/9.5/9.6/10.3/10.6/11.2 checked directly 2026-12-30; app
  algorithms, pocket chart, and the spring-2027 abridged edition were
  not (the abridged edition does not exist yet).

## Novelty status

Generic SGLT2-eligibility counting is not new and is not claimed:
Tang et al. (Ann Intern Med 2023, same NHANES cycle) already counted
82.3% of type 2 diabetes meeting ADA–EASD SGLT2 criteria with high
risk defined as age ≥55 + ≥2 risk factors; JAHA 2021 and Wittbrodt
2018 published related denominators and trial-eligibility swings.
What is new here is only the range across readings of Rec. 11.5's
undefined phrase on the no-CKD, no-established-ASCVD denominator.
Dated exact-phrase web searches on 2026-12-30 found no post-release
commentary quantifying that denominator or flagging the missing
threshold; that absence is search-bounded, not a priority claim.

## Reproduce

```bash
bash reproduce.sh
```

Downloads the public NHANES files from CDC/NCHS into a scratch
directory outside this package (or `$NHANES_SCRATCH` if set), reruns
`code/analyze.py`, and compares every numeric field against
`results/results.json`. Exit 0 = match, 1 = mismatch/failure.
Requires Python 3 with `requirements.txt` packages. Figure:
`python3 code/make_figure.py`.

## Gates before Settled

1. Standards app algorithms / pocket chart definition check, and the
   abridged edition when it appears (spring 2027).
2. Benefit/harm (NNT-by-stratum) layer before any clinical-meaning
   claim.
3. External (non-team) review. Internal rerun, claims audit, attacker
   pass, PREVENT arms, and 2021–2023 replication are done and were
   used to reframe this record before publication; they are not
   outside review.

## Files

- `README.md` — this record.
- `code/analyze.py` — full analysis (both cycles, ladder, PREVENT,
  sensitivities).
- `code/prevent.py` — published PREVENT coefficients + worked-example
  check.
- `code/make_figure.py` — ladder figure from committed results.
- `results/results.json` — all aggregate results (no participant data).
- `figures/ladder.png` — definition-ladder figure.
- `reproduce.sh`, `requirements.txt`, `CHANGELOG.md`, licenses.

## How to cite

Cite as a Preliminary record in *Biology Research Records*
(TanmayPatil-1/biology-research-records), record
`ada-2027-sglt2-at-risk`, with status and date accessed. Preliminary
means not peer reviewed; do not cite the headline without its
qualifiers.

## AI disclosure

This record was produced with substantial AI assistance (internal
AI-assisted teams, not outside reviewers): literature search, code,
analysis, audit, and drafting. Responsibility for the published
content rests with the repository owner. No priority claim is made.
Inconsistency or ambiguity in a guideline phrase is not evidence of
error or misconduct by its authors; corrections are welcome via
repository issues.

## Sources

- ADA Standards of Care 2027 §11 (Rec. 11.5):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13875158/
- ADA Standards of Care 2027 §10 (Rec. 10.42, Fig. 10.6):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13875151/
- ADA Standards of Care 2027 §9 (Figs. 9.4/9.5, Rec. 9.7):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13875164/
- ADA 2027 release / abridged edition timing:
  https://diabetes.org/newsroom/press-releases/american-diabetes-association-releases-standards-care-diabetes-2027
- Tang et al., Ann Intern Med 2023:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10422868/
- Nargesi et al., JAHA 2021: https://pubmed.ncbi.nlm.nih.gov/33998258/
- Wittbrodt et al. 2018: https://pubmed.ncbi.nlm.nih.gov/29693360/
- CANVAS entry criteria, NEJM 2017:
  https://www.nejm.org/doi/10.1056/NEJMoa1611925
- NHANES public-use files: https://wwwn.cdc.gov/nchs/nhanes/

## License

Code MIT (`LICENSE-MIT`); text, figure, and results CC BY 4.0
(`LICENSE-CC-BY-4.0`). NHANES data are public-use files from CDC/NCHS;
no participant-level data are redistributed here.
