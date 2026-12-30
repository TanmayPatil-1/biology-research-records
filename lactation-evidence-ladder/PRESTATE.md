# PRESTATE — lactation evidence ladder (definitions + kill criteria)

Dated 2026-12-30, before the gated dedupe/hand-validation pulls. Honesty note:
the label-level feasibility counts in the README were exploratory (HUNT-D
worker 7 cheap test + HUNT-A worker 1/6 probes, same day); the gates below
were pre-stated in those reports before any ingredient-level pull, and are
frozen here before Workers 1–2 (HUNT-D2) report. No headline rate exists yet.

Candidate: lactation-evidence-ladder. Section: SPL §8.2 Lactation (text in
`use_in_specific_populations` ∪ `nursing_mothers`). Unit (finished record):
one label per ingredient+route. Snapshot: openFDA last_updated 2026-12-29.
Nearest covered record: pllr-pregnancy-letter-persistence — difference:
§8.2 evidence content vs §8.1 legacy letter persistence. Nearest prior work:
Byrne et al. JAMA Network Open 2020 (290 NMEs 2010–19; human lactation data
2.8%) and 422-NME 2001–2020 study (human data 5%) — difference: current
marketed-label census, ingredient-deduped, ladder split (i)/(ii)/(iii),
relevance stratum. Replication/update framing mandatory.

Definitions frozen:
- Rung (i): label states no data / not known / no information on presence of
  drug (or metabolites) in human milk.
- Rung (ii): human or animal milk-presence data described, but no data on
  effects in breastfed infant and/or milk production.
- Rung (iii): any human infant-outcome data described.
- Recommendation class (secondary): not recommended / discontinue vs
  benefit-risk statement vs silent. "Advises against" ≠ evidence of harm.
- Denominator: harmonized Rx labels → original-packager + listed-as-marketed
  (NDC join) → one per ingredient+route (most recent revision; RLD/brand
  sensitivity) → relevance strata (plausibly used by lactating people =
  headline; male-only/non-systemic = falsification stratum, reported, not
  dropped silently).
- Era: approval era via Drugs@FDA application join; revision date
  (`effective_time`) reported separately, never as approval era.
- Marketed = listed-as-marketed, not units sold.

KILL if any:
1. Relevance-relevant deduplicated denominator <300 ingredients.
2. Hand-validation accuracy <90% (fresh blinded holdout), or annotator
   agreement on rungs <90%, or human-data rung (iii) recall <90% on enriched
   holdout. If only (iii) fails: headline (i) vs (ii) only (pre-stated).
3. Prior marketed-label census of same estimand surfaces (novelty kill);
   relabel as pure replication or stop.
4. Era-stratified post-2015 rate within ±5 pp of published 2010–19 base rate
   AND no relevance-stratum contrast (boilerplate rediscovery).
5. >10% of headline denominator is pre-2001-approval, OTC, or repackager.
6. Denominator attrition bounds [all/none] include a trivial rate →
   inconclusive, not headline.
7. Falsification stratum shows same pattern as headline stratum in a way that
   removes the relevance interpretation (report, downgrade claim).

Claim discipline: no "first/novel" unqualified ("no census found in searches
on 2026-12-30"); absence ≠ unsafe ≠ non-compliant ≠ never measured anywhere;
every % with n/N; gaps in pp; classifier dev sample excluded from holdout;
no post-holdout classifier edits without a new holdout.

Result: GATED — feasibility PASS (2026-12-30); dedupe + handval pending.

## Outcome update (2026-12-30, PUBLISH-D2 worker 1)
- Original phrase-pair hand-validation GATE FAILED 44/60 (73.3%, kappa 0.47);
  corrected co-carry 7,468/19,591 = 38.1% (7,486 omitted the lactation
  requirement). Phrase pair is compositionally wrong both ways vs ladder.
- Blinded validation pre-state written before coding (stratified 30/rung,
  substance-set representatives, seed 20261231, thresholds: weighted R1
  accuracy >=90% and kappa >=0.80; collapsed 85-90% = descriptive caveat).
  Classifier v1 FAILED blinded (weighted R1 accuracy 85.2%, weighted kappa
  0.686). Per this prestate's "no post-holdout edits without a new holdout"
  rule, v1 sample became development set; classifier v2 (general guards,
  no per-drug rules) frozen and validated on a fresh blinded sample
  excluding v1 keys (seed 20270102): weighted R1 accuracy 91.6%, weighted
  kappa 0.815, unweighted kappa 0.583 (equal-strata design; reported),
  collapsed weighted 86.0% (descriptive-with-caveat zone). Sole coder was
  an AI agent, blinded to predictions. Validation-adjusted R1 67.5%
  (95% CI 62.8-72.3) vs classified 63.4% (1,102/1,739 substance-set keys).
- Status promoted gated-draft -> Preliminary with qualifiers inseparable.
  Full metrics: results/handval_summary.json. LactMed cross-check n=12:
  1/10 monographs found discordant. See README.
