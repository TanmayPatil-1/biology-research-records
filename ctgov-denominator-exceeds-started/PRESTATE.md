# PRE-STATE — HUNT-H3 worker2 CT.gov denominator-exceeds-started (2026-12-30)
Written BEFORE census pull. Known: H2 year-sliced first-100/yr sample
26/711=3.66% primary analyzed >1.05x started, all units=Participants,
mostly legitimate non-participant units mislabeled. B-lane summaries read
(b,b2,b3,b4r ledger/shell prestate): no B record estimates outcome-denominator
vs started. No publish/contact/outreach/spend. Aggregates only in package.

## Estimand / eligibility (H2-comparable, census version)
Frame: ClinicalTrials.gov API v2, HasResults=true, all ResultsFirstPostDate
years (chunked by year, fetched==totalCount asserted per chunk, unique NCT).
Eligible: interventionModel=PARALLEL, exactly 1 participant-flow period,
STARTED sum>0, >=1 PRIMARY outcome with denoms, first primary + first denom
set (H2 rule), denom sum>0. Primary ratio = denom-sum / started-sum.
Headline threshold >1.05; also >1.0, >1.2, >2.0. Strata: era of results
posting, sponsor class, unit label.
Artifact sensitivities (pre-stated): (a) denom sum excluding outcome groups
whose title matches /total/i (double-count check); (b) ratio vs enrollment
count; (c) all-primary-outcomes any-excess variant if cheap.

## Kill / downgrade criteria (apply to census)
- K1 magnitude KILL: >1.05 rate <1.0% of eligible OR <300 excess trials.
- K2 method-artifact KILL/reframe: >50% of excess disappears under
  total-group-excluded denom sum (i.e. my summation, not registry label).
- K3 explained DOWNGRADE to note: >=90% of hand-coded excess sample has
  explicit population-description explanation of non-participant unit AND
  unexplained share <0.2% of eligible (shell-outcomes precedent). Note:
  explicit free-text does not fix structured units=Participants for machine
  reuse; downgrade is about record-worthiness, not truth.
- K4 novelty KILL: prior work already quantifies within-record
  outcome-denominator>started or units-label mismatch at registry scale
  (search-bounded; Hartung 2014 registry-vs-publication does not count).
- K5 concentration DOWNGRADE: >80% of excess pre-2018 (legacy) or one
  sponsor class >80% of excess while <50% of eligible.
- K6 duplication KILL: estimand already covered by B-lane/published records
  (deadline-bunching, posted-but-uninterpretable, design-field-census,
  certain-agreements, nonsystematic-ae, ipd-unresolved, dmc-field-validity)
  or shell-outcomes/removed-countries leads.
- SURVIVE Preliminary if: rate >=1.5%, >=500 excess trials, K2-K6 pass,
  hand-coded taxonomy on stratified sample of excess (target n>=60 or all
  if fewer) with unit categories + unexplained share reported.
Claim ceiling regardless: quantification + unit taxonomy; excess != error;
never non-compliance.
