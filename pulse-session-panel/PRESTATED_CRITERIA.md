# Pre-stated criteria (written before data download, 2026-12-29)

## Predictions
1. Pulse (BPXPLS): PM > AM (circadian sympathetic rise, daytime
   activity/food/caffeine, time since waking).
2. Weight/BMI/waist: PM > AM if meal/fluid/gut contents matter
   (morning session carries a 9 h fasting instruction).
3. Height: AM > PM (disc compression) — mechanistic positive control.
4. Temperature: no modern NHANES body-temperature variable expected;
   declare unavailable if file variable lists confirm. Room temperature
   is not a body-temperature proxy and must not be used as an outcome.
5. Thresholds (obesity BMI ≥30, waist ≥102 cm M / ≥88 cm F, pulse ≥90
   and ≥100 bpm): PM prevalence > AM if mean shifts cross thresholds.

## Design
Cycles 2011–12, 2013–14, 2015–16, 2017–18. Adults ≥20, exclude pregnant.
Exposure is attended session PHDSESN (0/1/2), not assigned session:
assignment was morning vs afternoon/evening, afternoon-vs-evening partly
chosen, rescheduling possible — AM vs PM is an approximate diluted
intention-to-treat contrast; afternoon vs evening is observational.
Survey-weighted linear models, cycle-nested strata/PSU, MEC weight/4,
Taylor linearization. Adjust age, sex, race/ethnicity, cycle.
Sensitivities: +fasting hours (a mediator for weight/waist/pulse via the
session fasting instruction — attenuation would indicate mechanism, not
confounding; see the README bad-control warning for why the
fasting-adjusted anthropometry estimates must never be claimed),
sex-stratified, split-half 2011–14 vs 2015–18, unadjusted weighted means.
Unmeasured confounds: time since waking, caffeine/activity before the
examination, medications (e.g. beta-blockers for pulse), sleep/shift work
(session self-selection).

## Kill criteria (meaningfulness floors)
- Pulse: kill if |adj. PM−AM| < 1.0 bpm, or 95% CI includes 0, or
  split-half sign flip.
- Weight: kill if < 0.30 kg. BMI: kill if < 0.10 kg/m². Waist: kill if
  < 0.5 cm. Height: kill if AM−PM < 0.2 cm.
- Thresholds: kill if adjusted prevalence difference < 0.5 percentage
  points.
- Any candidate: kill the novelty claim if the effect is exactly
  textbook diurnal size with no classification consequence — downgrade to
  methods-note/incremental. (Pulse landed here: methods panel.)
- Temperature: kill outright if no body-temperature variable in the
  2011–18 files. (Confirmed absent; killed.)

## Outcome against criteria
Pulse +1.88 bpm and thresholds +2.76 pp (≥90) / +0.86 pp (≥100) pass all
floors, same sign in both split halves and every cycle — retained as a
methods panel. Weight/BMI/waist/sagittal diameter/waist-to-height/
obesity/high-waist killed (bounded null). Height −0.24 cm is borderline
(CI touches 0) and textbook — not a standalone candidate.
