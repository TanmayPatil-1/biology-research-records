# Kill criteria pretest - AQI breakpoint restatement (written 2026-12-30, before the rerun)

Claim under test (the prior pass, 21/30 wounded): EPA's 2024 PM2.5 AQI breakpoints are
applied retroactively in current AirData files (documented by EPA); 15.08%
(2019) and 15.97% (2023) of PM2.5 county-days (max monitor, 88101) change
category vs contemporaneous breakpoints; median well-monitored county
55–58 changed days/yr. Framing ceiling: quantified re-use audit, never
"silent revision / EPA wrong / air got worse."

## Kill / wound criteria (pre-committed)
- K1 RERUN: fresh-download independent rerun differs from the prior pass headline by
  >0.5 pp or >1% in counts, unexplained by a documented file-vintage change
  → kill headline (wound if explained vintage drift, restate numbers).
- K2 POPULATION COLLAPSE: population-weighted changed share of monitored
  county-days <5% in both years (vs ~15% unweighted) → headline collapses;
  kill. 5–10% → wounded, pop-weighted becomes headline.
- K3 ALL-POLLUTANT DILUTION: overall-AQI (max across pollutants) changed
  share <5% of county-days with any pollutant, or <1/3 of PM-only share →
  PM-only framing is misleading as an "AQI history" claim; kill or reframe
  to PM2.5-subindex only with score cut.
- K4 SCOOP: a prior public source already quantifies national historical
  reclassification under the 2024 breakpoints at comparable granularity
  (county/monitor-days, % changing category, within ~2 pp) → novelty kill;
  residue at most an update census, score ≤18.
- K5 NO NAIVE UPTAKE: EPA warning is unavoidable at point of download AND
  major downstream reusers demonstrably adjust/flag, AND no concrete naive-use
  examples (trend/category-count analyses spanning the splice using restated
  history as if contemporaneous, or category counts quoted without the
  breakpoint caveat) are found → consequence leg dies; score ≤18.
- K6 GENERIC SUBSTITUTE: if the entire result is arithmetic any reader gets
  from EPA's own published impact estimate (i.e. EPA already published the
  % of days changing category nationally) → K4 applies.
- K7 88502 SENSITIVITY: including non-FRM PM2.5 (88502) moves headline
  >2 pp → scope must change; wound until restated.

≤17 kill. Legs: correctness/rerun, magnitude/consequence, novelty residue,
uptake evidence, robustness (pop-weight, all-pollutant, 88502), framing honesty.
Documented-and-expected caps novelty; only quantified magnitude + demonstrated
naive uptake + robustness can lift it above 21.

## Tests planned
1. Fresh download 88101 2019+2023, own code (not the prior pass code verbatim), compare.
2. 88502 added (FRM/FEM + non-FRM, dedupe by county-day max).
3. Population weighting (Census county estimates 2019 & 2023 vintages).
4. All-pollutant overall AQI: 44201 O3, 81102 PM10, 42101 CO, 42401 SO2,
   42602 NO2 file AQI (breakpoints unchanged for these — verify) vs PM2.5
   recomputed old/new; county-day max.
5. Claims/novelty audit + uptake search with URLs.
6. Consequence: Good/Moderate day-count inflation factor, pp splice artifact
   in %Good trend, person-days crossing Good→Moderate (monitored counties,
   whole-county-population assignment caveat inseparable).

Outcomes (2026-12-30): K1 pass (exact rerun match), K2 pass (18.7%), K3 pass (12.8-13.4% of PM county-days), K4 none found, K5 mixed (agencies handle it; naive republication found), K6 no, K7 pass (<=0.54 pp).
