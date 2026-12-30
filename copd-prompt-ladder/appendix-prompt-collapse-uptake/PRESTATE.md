# PRESTATE — COPD prompt-collapse uptake census (written before census coding / recomputation)

Date: 2026-12-30. Written before census coding / recomputation.

## Instrument facts carried from prior work (to re-verify, not assume)
- MCQ160G emphysema-ever + MCQ160K chronic-bronchitis-ever through 2017–18;
  MCQ160O separate COPD item added 2013–14; 2021–23 single combined
  MCQ160P "COPD, emphysema, or chronic bronchitis" (G/K/O gone).
- Prior numbers to verify: three-prompt any-of G/K/O 9.30% (SE 0.73) 2017–18
  age 20+ → combined 5.62% (0.49) 2021–23, splice −3.68pp; 40+ −4.61pp;
  2013–14 same-cycle +1.35pp from adding O.

## Census eligibility (frozen)
Paper/report is codable iff it uses NHANES self-reported COPD / chronic
bronchitis / emphysema questionnaire items AND either (a) pools or trends
across a wording boundary (pre-2013 cycles pooled/trended with 2013–18
three-prompt era, or any pre-2021 era pooled/trended with 2021–23 combined
era), or (b) pools multiple cycles within an era using a definition whose
handling of the boundary is stated/testable, or (c) explicitly discusses
the wording change. Single-cycle papers with no pooling/trend and no
boundary discussion are screened out (logged, not codable), except a
single-cycle 2021–23 paper that compares its estimate to a pre-2021
estimate (that is a splice). Spirometry-only COPD definitions excluded.
NHIS-only excluded (Ward scoop noted separately).

## Coding categories (mutually exclusive, primary code)
1. harmonised — restricts to items available in all pooled cycles, or
   era-splits, or sensitivity/bridge analysis, or explicitly refuses trend.
2. acknowledged-only — notes wording/availability change but still pools/
   trends the non-comparable definition as headline.
3. naive pooled-trend — pools/trends across boundary with a definition
   that changes meaning across it (e.g. any-of G/K/O applied to cycles
   lacking O; three-prompt any-of spliced to MCQ160P) with no
   acknowledgement found in accessible text.
4. unstated — definition/boundary handling not determinable from
   accessible text (abstract-only or methods silent). **Unstated ≠ misuse.**
   Never counted in naive numerator.
5. not codable — screened out per eligibility (logged with reason).

Evidence standard: verbatim quote (≤25 words) + real URL per paper;
full-text where accessible, else flagged abstract-only provisional.
Single coder (me) — second-coder need flagged regardless of result.

## Kill / promote criteria (pre-stated)
- Census floor: ≥15 codable papers required for any standalone claim.
  Below floor → no standalone claim.
- Promote (still gated on second coder): naive
  ≥1/3 of classifiable (harmonised+acknowledged+naive; unstated excluded
  from denominator, sensitivity with codable denominator also reported)
  AND recomputed splice magnitude ≥1.0pp at 2021 boundary (20+) AND
  no duplication in live published repo.
- Kill standalone: naive <10% of classifiable.
- Demote to appendix/bundle: ≥90% harmonised/correct among classifiable.
- Middle zone (10% ≤ naive < 1/3): wounded/bundle candidate, package as
  report as a bounded/wounded result, no standalone claim.
- Recomputation failure: if splice <1.0pp or sign flips under correct
  weights/ages, kill regardless of census.
- Framing bars (inseparable caveats): never a prevalence-trend claim;
  2021 boundary is confounded with COVID period, response-rate and
  design changes — prompt effect not separately identified at the splice;
  only same-cycle contrasts (2013–14 +O gap; definition spread) are
  within-person identified. Period confounding stated wherever −3.68pp
  (or recomputed value) appears.

## Search plan (frozen queries, to log verbatim)
PubMed/web queries combining NHANES + COPD/chronic bronchitis/emphysema +
trend/prevalence/pooled + cycle spans including 2021–2023 and pre-2013
spans; backward check of prior mini-census receipts; MCQ160O/MCQ160P
variable-name searches. Purposive census — no prevalence-of-misuse
population claim beyond the codable set found.
