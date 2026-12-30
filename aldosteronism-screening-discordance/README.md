# Primary aldosteronism screening discordance — Endocrine Society 2025 screen-all vs AHA/ACC 2025 targeted gates, NHANES 2017–Mar 2020 (Preliminary; discordance is a bounded range, not a single number)

**Status: Preliminary.** AI-assisted (Muse agents directed by Tanmay
Patil), not peer-reviewed, not clinical guidance. No priority claim.
Being flagged by an eligibility gate is not a recommendation to
screen any individual, and "discordant" does not mean "under-screened"
or "should be screened" — the Endocrine Society suggestion is
conditional, based on low-certainty evidence.

## In one paragraph

Primary aldosteronism is a hormone condition that can cause high
blood pressure. One 2025 guideline suggests testing everyone with
high blood pressure for it; another recommends testing only
targeted groups. This record counts how many U.S. adults with
diagnosed high blood pressure fall between those two rules. The
answer is a range, not one number, because it depends on how one
weak recommendation is read — the headline below gives the full
range with its qualifiers, and a fuller plain-language section
follows it. Bracketed ranges like [68.3–74.8] are 95% confidence
intervals (CIs): the range the true value plausibly lies in,
allowing for survey sampling.

## Headline (qualifiers inseparable — do not quote a single number)

Among **diagnosed** hypertensive adults (NHANES 2017–Mar 2020,
n=2,980, weighted 72.6M), the share flagged by the Endocrine Society
2025 screen-all rule but **not** by the AHA/ACC 2025 gates depends on
how the weak stage-2 (Class 2b) gate is read, and diagnosed sleep
apnea (OSA) is not directly measured in NHANES (symptom proxy used):

- vs AHA/ACC **Class 1 (strong) only**, observable gates
  (resistant hypertension with combination pills split into drug
  classes, hypokalemia) plus witnessed apnea ≥3 nights/week counted
  as OSA: **71.6% [95% CI 68.3–74.8], 52.0M** Endocrine-only.
- Adding Class 2b as **currently measured** BP ≥140/90:
  **51.1% [48.6–53.5], 37.1M** (60.3% [58.4–62.1], 43.8M before the
  OSA symptom proxy).
- Adding Class 2b under the broadest reading, measured ≥140/90
  **or on antihypertensive medication** (overstates stage 2, since
  many medicated patients were stage 1): **13.3% [10.4–16.1], 9.6M**
  (15.3% [12.9–17.7], 11.1M before the OSA proxy).

So the defensible statement is a **range: roughly 13–51% of diagnosed
hypertensives (9.6–37.1M) are Endocrine-only after the OSA proxy,
depending on the stage-2 reading; 71.6% are outside the strong
Class 1 gate alone.** Adrenal incidentaloma and family history remain
unobservable, so every figure is still an upper bound with respect to
those gates. Europe's ESC 2024 (consider screening all confirmed
hypertension ≥140/90) is broadly aligned with the Endocrine Society;
the AHA/ACC targeted approach is the outlier.

## In plain language

Primary aldosteronism is a hormone condition that can cause high
blood pressure (hypertension). Two 2025 guidelines disagree on who
should be screened (tested) for it. The **Endocrine Society** suggests
screening **everyone** with hypertension (conditional, low certainty;
no numeric BP cutoff — the cutoffs below are the analysts'). The
**AHA/ACC** strongly recommends screening only targeted groups
(resistant hypertension, hypokalemia/low potassium, OSA/sleep apnea,
adrenal incidentaloma, family history of early hypertension or stroke
<40) — **Class 1** — and weakly ("may be considered", **Class 2b**)
for stage-2 hypertension (BP ≥140/90 mm Hg). This record counts, person
by person in NHANES, how many hypertensive adults fall between those
gates, under crossed hypertension definitions and both stage-2
readings. Adjacent quantities are already sized in the literature
(Flack et al.; CCJM reviews; Quest — links below); the residue claimed
here is only this person-level gate census, the discordant profile,
and the stage-2-reading range. No novelty beyond that is claimed.

## Results (design-based 95% confidence intervals)

CIs use Taylor linearization, the standard method for uncertainty
from a complex survey design (accounting for its sampling strata
and clusters).

Endocrine-only discordant share; combination pills split into classes
in all rows except "original drug-row count". OSA proxy = witnessed
snort/gasp/stop-breathing (P_SLQ SLQ040); NHANES 2017–Mar 2020 has no
diagnosed-OSA item (SLQ060/SLQ070A were dropped after 2007–08), and a
symptom proxy is broader than diagnosed OSA, so proxy rows are
conservative (they shrink discordance more than a true OSA gate
would, with respect to OSA alone).

Measured-stage-2 readings (Class 2b = currently measured BP ≥140/90):

| Hypertension definition | n / weighted | Class 1+2b | + OSA proxy ≥3 nights/wk | + OSA proxy 5+ nights/wk |
|---|---:|---:|---:|---:|
| Diagnosed only | 2,980 / 72.6M | **60.3%** [58.4–62.1], 43.8M | **51.1%** [48.6–53.5], 37.1M | 55.5% [52.8–58.1], 40.3M |
| ≥130/80, diagnosed, or medicated | 4,555 / 115.8M | **61.0%** [59.0–63.0], 70.6M | **52.9%** [50.8–55.1], 61.3M | 56.8% [54.4–59.1], 65.7M |
| ≥140/90, diagnosed, or medicated | 3,597 / 88.5M | **49.4%** [47.2–51.6], 43.8M | **41.9%** [39.6–44.1], 37.1M | 45.5% [43.0–48.0], 40.3M |

Broadest stage-2 reading and strong gate alone (both + OSA proxy ≥3 nights/wk):

| Hypertension definition | 2b as stage2-or-medicated | Class 1 only |
|---|---:|---:|
| Diagnosed only | **13.3%** [10.4–16.1], 9.6M | **71.6%** [68.3–74.8], 52.0M |
| ≥130/80, diagnosed, or medicated | **27.6%** [24.7–30.4], 31.9M | **77.8%** [75.3–80.3], 90.1M |
| ≥140/90, diagnosed, or medicated | **10.9%** [8.5–13.2], 9.6M | **74.4%** [71.4–77.3], 65.8M |

Notes inseparable from the table: (i) the ≥140/90 and diagnosed-only
rows share the same discordant numerator under measured-stage-2
readings (medication implies diagnosis in BPQ050A), so they are not
independent checks; (ii) the ≥130/80 denominator includes undiagnosed
single-visit elevations neither guideline can yet reach, which is why
diagnosed-only leads; (iii) original cheap-test values (drug-row
count, no OSA proxy) were 61.9%/50.5%/61.6% — independent rerun with
an expanded antihypertensive list gives 61.8%/50.5%/61.6%, and
combination-pill class-splitting moves them to 61.0%/49.4%/60.3%
(resistant hypertension 6.2%→7.8% of ≥130/80 hypertensives);
(iv) an extreme symptom bound that is **not** a guideline gate —
frequent snoring or any witnessed apnea ≥1 night/week counted as
Class 1 — gives 31.9% diagnosed-only; snoring is not OSA and this row
must not be quoted as the OSA-adjusted estimate; (v) single-visit
measured BP overcounts stage 2 relative to confirmed BP, biasing
measured-stage-2 discordance down, opposite to the unobservable-gate
bias.

Discordant profile (≥130/80, measured-stage-2 reading, combo-split):
mean age 52.0 [50.8–53.2] years, mean systolic BP 122.7 [122.1–123.4]
mm Hg, 42.3% [38.9–45.8] aged <50, 61.9% [58.3–65.6] diagnosed,
43.9% [40.5–47.3] on antihypertensive medication. Component shares
(≥130/80): resistant (classes) 7.8%, hypokalemia 3.0%, measured
stage 2 33.1%, witnessed apnea 5+ nights/wk 6.7%, ≥3 nights/wk 13.3%.
Full estimates: `results/results.csv`.

![Bar chart, Endocrine-only discordant share by hypertension definition and gate reading, Preliminary, OSA not directly measured. Diagnosed only: 60.3% observable Class 1+2b measured stage 2, 55.5% adding witnessed apnea 5+ nights/week, 51.1% adding witnessed apnea 3+ nights/week. Hypertension at least 130/80 or diagnosed/medicated: 61.0%, 56.8%, 52.9%. Hypertension at least 140/90 or diagnosed/medicated: 49.4%, 45.5%, 41.9%. Red dashed pre-stated kill line at 35%; all nine bars are above it. Error bars are design-based 95% confidence intervals from the table above.](figures/fig1_discordance.png)

## Methods

NHANES 2017–Mar 2020 pre-pandemic public-use files P_DEMO, P_BPQ,
P_BPXO, P_BIOPRO, P_RXQ_RX, P_SLQ (fresh download 2026-12-30; row
counts 15,560 / 10,195 / 11,656 / 10,409 / 32,962 / 10,195 in
`results/meta.json`). Adults ≥18 with MEC weight WTMECPRP>0 and
measured BP; BP = mean of up to 3 oscillometric (automated cuff)
readings. Resistant
hypertension = ≥3 antihypertensive classes with BP ≥130/80, or ≥4
classes; ingredients split on ";" in RXDDRUG and mapped to 13 classes
(ophthalmic preparations excluded). Hypokalemia = serum potassium
<3.5 mmol/L (missing counted as not hypokalemic). CIs: Taylor
linearization over the full adult design frame (24 strata, 49 PSUs,
df=25), domain estimation. No raw participant-level data are included
in this package; aggregate results only.

Pre-stated kill criterion (worker3, before this rerun): kill if
discordance <35% under diagnosed-only after P_SLQ merge +
combination-pill splitting. **Not triggered: 51.1%** with the
≥3-nights/week witnessed-apnea proxy (55.5% at 5+). The
stage2-or-medicated sensitivity (13.3–15.3% diagnosed-only) is below
35% but was not the pre-stated kill operationalization and overstates
the Class 2b gate; it is co-headlined as the lower bound of the range
instead. See `GATES.md`.

## Data and sources

- NHANES: https://wwwn.cdc.gov/nchs/nhanes/ ; P_SLQ codebook:
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_SLQ.htm
- Endocrine Society 2025: https://www.endocrine.org/clinical-practice-guidelines/primary-aldosteronism-2
- AHA/ACC 2025 slide set: https://professional.heart.org/en/-/media/PHD-Files-2/Science-News/2/2025/2025-High-Blood-Pressure-GL/2025-High-Blood-Pressure-Guideline-Slide-Set.pdf
- Adjacent sizing: Flack et al. https://www.ahajournals.org/doi/10.1161/HYPERTENSIONAHA.125.25461 ;
  CCJM https://www.ccjm.org/content/93/9/525 and https://www.CCJM.org/content/93/12/724 ;
  Quest https://www.questdiagnostics.com/healthcare-professionals/about-our-tests/endocrine-disorders/primary-aldosteronism

## Reproduction

`bash reproduce.sh` — downloads the six public NHANES files into
scratch outside the package (`OPENBIOLOGY_SCRATCH` or a temp dir),
runs `code/01_analysis.py` and `code/02_make_figures.py`, and checks
the headline values above (prints MATCH/MISMATCH, nonzero exit on
mismatch). Verified 2026-12-30 on Python 3.12.3, pandas 2.1.4,
numpy 1.26.4, scipy 1.11.4, matplotlib 3.6.3 (`requirements.txt`).

## Licenses and disclosure

Code: MIT (`LICENSE-MIT`). Notes, figures, derived aggregate results:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). See `LICENSES.md`. Source data remain
under their own terms and are not relicensed. AI-assisted record
(Muse agents directed by Tanmay Patil); independent rerun means a
separate agent team within the same programme, not external peer
review. Status remains **Preliminary**; no promotion is logged.
