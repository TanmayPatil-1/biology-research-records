# Prestate — written before the census and hand-coding in this record
Written 2026-12-30T16:35Z approx, after reading the prior gated package only.
No publish/outreach/contact/spend/push. Aggregates only; raw/hand dumps with
IDs deleted after coding. Held topics untouched.

## Inherited claim to test (prior gated package)
Interventional hasResults 76,903; >=1 NOT_POSTED outcome 4,106 trials;
secondary NP 11,541 outcomes/2,471 trials (3.21% of trials), other-pre
7,763/1,788 (2.33%),
primary 341/185 (0.24%); stale leg 4,405 secondary NP in COMPLETED trials
results-first-posted pre-2024;
anticipated date missing 71.1% secondary. Caps: other-pre optional 42 CFR
11.48(a)(3),
not-yet-due leg (26.3% secondary NP in ACTIVE_NOT_RECRUITING), NP !=
suppression/non-compliance.

## Estimands (full census, not slice)
Universe: interventional, hasResults, CT.gov API v2, frozen query date
2026-12-30.
Outcome-level denominator: all outcomeMeasures in resultsSection by type
(PRIMARY/SECONDARY/OTHER_PRE_SPECIFIED/POST_HOC) x reportingStatus
(POSTED/NOT_POSTED/other).
Trial-level: trials with >=1 NP of tier / all trials in stratum.
Strata: results-first-post era (<=2018, 2019-21, 2022-23, 2024-25, 2026),
lead sponsor class,
phase (grouped), overallStatus/completion (COMPLETED vs TERMINATED vs
ACTIVE_NOT_RECRUITING vs other),
completion year band. Report outcome-rate and trial-rate separately; never mix.

## Due-date decomposition (secondary NP primary focus; all tiers reported)
Classify each NP outcome, mutually exclusive, in order:
 A documented future-due: anticipatedPostingDate >= 2026-12 (future at freeze)
B documented past-due date: anticipatedPostingDate present and < 2026-12
(date passed, still NP)
C no anticipated date, trial not completed
(ACTIVE_NOT_RECRUITING/RECRUITING/etc) = plausibly not-yet-due, undocumented
D no anticipated date, trial COMPLETED/TERMINATED, results first posted
>=2024 = recent, grace plausible
E no anticipated date, trial COMPLETED, results first posted pre-2024 =
STALE UNDOCUMENTED (headline leg)
F no anticipated date, TERMINATED, results pre-2024 = stale terminated
(reported apart, legit not-collected plausible)
Also cross by completionDate age (>=2y before freeze) as sensitivity.
Headline may only use E (+B stale subset) with qualifiers; A/C/D are the
not-yet-due/grace legs, never counted as shells.

## Kill / wound criteria stated BEFORE testing
K1 (inherited): >=60% of completed/pre-2024 secondary NP adjudicated documented
   not-yet-due/not-collected in dual hand-coding n>=100 -> KILL headline.
K2: stale-undocumented leg E <1,000 secondary outcomes OR <1% of secondary
outcomes
   OR <0.5% of trials -> wound to <=18 (too small to matter).
K3: full-census secondary outcome NP rate <0.5% AND trial rate <2% -> wound
(slice artifact).
K4: prior exact reportingStatus-by-tier census found in uptake/novelty
search -> KILL novelty, cap <=17.
K5: dual-coding agreement <70% or kappa <0.4 on documented-vs-unexplained ->
hand leg unreliable,
   cap 20, human second coder becomes blocking gate (not kill if census leg
   stands alone).
K6: if >50% of E is explained by a single legit semantic class (e.g. long-
term follow-up
   with timeFrame extending beyond completion) on hand-coding ->
   reframe/kill stale framing.
K7: other-pre leg may never carry headline (optional reporting); if
secondary leg dies, whole lead dies,
   no rescue via other-pre volume.
Promotion: score >21 only if E >=2,000 outcomes, hand unexplained >=60% with
kappa>=0.6,
and no prior census; >=22 additionally needs documented downstream
uptake/user harmed
(anyone analysing/filtering on reportingStatus) — absence caps at 21.5.

## Hand-coding design
Sample n=160 secondary NP from stale pool (COMPLETED + results pre-2024),
deterministic
hash sample, IDs stripped before coding, dump deleted after.
Code: documented-explanation (explicit not-collected/not-analysed/not-
reached/terminated-accrual/
future posting stated in description or anticipated date present) vs
unexplained shell;
plus semantic class (long-term/survival, QoL/PRO, safety, PK/PD, efficacy-
other, other).
Pass 1: manual semantic read of title+description+timeFrame.
Pass 2: independent prestated lexical rule coder (dictionary fixed in script
before Pass 1 codes compared),
blind to Pass 1. Report agreement + Cohen kappa; disclose Pass2 is rule, not
second human —
independent human coder remains a gate for >=22.
