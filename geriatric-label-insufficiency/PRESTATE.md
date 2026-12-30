# Pre-stated gates & holdout protocol (2026-12-29)

Honesty note: the initial census (denominator, classifier, era rates)
was exploratory. The three validation gates below were specified
before their respective analyses were run, with kill criteria stated
in advance; the holdout protocol was written before adjudication.
This file records them as they stood; it is not a registered
pre-analysis plan for the census itself.

## Gate 1 — Fresh holdout accuracy ≥90% (point estimate)
- Population: ingredient-deduped NMEs approved 2012–2025 with a
  geriatric-use section (n=535). Excluded: all 60 applications in the
  classifier-development sample (`results/dev_excluded_apps.json`).
  Eligible n=475.
- Sampling: era-stratified proportional random (2012–15 / 2016–19 /
  2020 / 2021–25), seed 202612295, n=150. Sheet blinded: classifier
  output withheld; key not opened until manual codes were frozen
  (`results/manual_codes.txt`).
- Adjudication (single adjudicator, semantic, full geriatric text):
  POSITIVE if the section states evidence in ≥65/elderly/geriatric
  patients is insufficient/limited/absent (did-not-include sufficient
  numbers, insufficient numbers/data, not studied/evaluated, no or
  limited experience/data, did not include any patients ≥65, too
  few/limited number to determine response, safety/effectiveness not
  established). Any-indication positive counts. NEGATIVE if only:
  75+-only insufficiency, no-overall-differences statement, %≥65
  reported, dose-caution boilerplate,
  greater-sensitivity-cannot-be-ruled-out, PK no-difference.
  Ambiguous cases coded with a note; primary analysis uses the rule
  above.
- No classifier edits after seeing the holdout before scoring; errors
  reported as-is. Any post-holdout fix requires a new holdout.
- **Result: PASS — 141/150 = 94.0%** (Wilson 89.0–96.8).

## Gate 2 — Relevance kill: relevant-subset rate <15% kills the claim
- Low-relevance exclusions (indication + label self-description):
  largely pediatric/children/young-adult or pregnancy-associated
  disease; contraception/postpartum/reproductive-potential indication;
  age-capped (<65) or premenopausal indication; pediatric-only
  indication. Strict sensitivity additionally excludes acne/ADHD and
  pediatric-onset diseases.
- **Result: NOT TRIGGERED — relevant-broad 38.7% (198/511)**;
  high-geriatric-burden keyword subset 18.4% (41/223).

## Gate 3 — At-approval sensitivity (trend-claim condition)
- Random geriatric-relevant sample, 75 from 2016–2019 + 75 from
  2021–2025, seed 2026122951. Initial label from Drugs@FDA accessdata
  PDFs; same `INS65` classifier on the extracted geriatric section,
  paired against the current label. A clear post-2020 improvement at
  approval would invert/kill the "no detected improvement" claim.
- **Result: DONE, no detected improvement (CI includes no change and
  a small improvement) — 37.7% (2016–19) → 51.4% (2021–25)**,
  difference +13.7 pp (95% CI −2.6 to +30.1); 134/139 unchanged
  initial→current.

Claim discipline: no "first"; dated census framing; insufficiency
statement ≠ unsafe in older adults.
