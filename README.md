# Biology Research Records

Version v0.114.0 · Released 2026-12-31 (first released as v0.1.0-preliminary, 2026-12-29, all Preliminary) · https://github.com/TanmayPatil-1/biology-research-records · No DOI assigned — cite the repository URL, version, and the commit you read.

## Plain-language summary

166 records — 165 analyses and one synthesis of
related analyses (`draw-time-labels`) — of public clinical and
population-health data, by Tanmay Patil, an undergraduate at the
University of Florida, made with substantial AI assistance (see the
[AI-use disclosure](#ai-use-disclosure); each record carries its own).

Most records ask one plain question: **how do labels differ with
measurement and reporting choices?** For example,
the time of day a test is taken, a fixed cutoff, or how a registry form
is filled in.

You do not need a specialist background to read them. Each record starts
with a plain-language summary, then states its exact claim and its
limits.

> **16 of 166 records are Settled (1 of them core-only, with an exploratory appendix still Preliminary); 150 are Preliminary.** Settled means a record has met everything that
> makes it **Settled**: (1) an independent re-run from the source
> data, (2) an audit of its written claims against its results
> files, (3) any record-specific gates its package names beyond
> those two checks, and (4) a promotion logged in the package.
> Passing both checks alone does not make a record Settled. What
> checking is recorded differs by record — see the
> [AI-use disclosure](#ai-use-disclosure). See also
> [Status labels](#status-labels-preliminary-vs-settled). Preliminary
> records are **not clinical guidance**, and their numbers may change as
> checking continues. Status does not transfer or inherit through
> citation, grouping, or linking. Correction logging is not uniform:
> 164 of the 166 records carry a `CHANGELOG.md` recording fixes and
> changes; the other 2 — `draw-time-labels` (the synthesis bundle) and
> `medically-tailored-meals-model-arithmetic-audit` — have no separate changelog, so check the package `README.md` and
> other package docs for any correction note.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Start here](#start-here) · [Records](#records) ·
[Session / draw-time family](#session--draw-time-family-index) ·
[How to read](#how-to-read-3-steps) ·
[Guides and companions](#guides-and-companions) ·
[Words used](#words-used-across-these-records) ·
[Records in detail](#records-in-detail) ·
[Status labels](#status-labels-preliminary-vs-settled) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [Licensing](#licensing) ·
[Contact](#contact)

## Start here

New here? Pick a route — every route leads to the same 166 records (16 Settled, 150 Preliminary; not peer-reviewed, not clinical guidance;
numbers may change), made with substantial AI assistance directed by
Tanmay Patil. No claim of being first, a discovery, or priority is
made. For the exam-session records, label rates differ by attended
time of day; attended session is not assigned session, and no causal
claim is made.

**Read any record in 3 steps:** (1) its plain-language summary;
(2) its exact claim and limits, before quoting any number; (3) its
status. More, including reproducing a record:
[How to read (3 steps)](#how-to-read-3-steps).

- Browse [all 166 records with one-line findings](#records), or the
  [exam-session / draw-time family](#session--draw-time-family-index)
  (eight members: seven Settled components and the Preliminary synthesis bundle; status does not inherit).
- Read by theme or starting point:
  [themes across these records](themes.md) ·
  [reader paths: where to start](reader-paths.md).
- Look up a term in
  [Words used across these records](#words-used-across-these-records).
- Reuse: [how to cite](#how-to-cite) and the full
  [citation bundle](citations.md) — cite the component record, not a
  synthesis, theme, or guide page, for any specific number ·
  [licensing (MIT code; CC BY 4.0 writing/figures)](#licensing).

## Records

166 records: 16 **Settled** (1 core-only, exploratory appendix still Preliminary), 150 **Preliminary**. Among the Preliminary records are any that have passed both Settled checks but still have record-specific gates open, or whose promotion has not been logged yet; passing both checks alone does not make a record Settled (see [Status labels](#status-labels-preliminary-vs-settled)).
Each record below links to its folder, which starts with a
plain-language summary; the same claims in full are under
[Records in detail](#records-in-detail). Quote a number only with its
qualifiers — read the record first. (pp = percentage points;
AE = adverse event; see [Words used](#words-used-across-these-records).)

- **[draw-time-labels](draw-time-labels/)** — **Preliminary** · NHANES (multiple cycles)
  Synthesis (no pooled number — cite the component records): several
  lab/screening labels are much more or less common by attended exam
  session, comparison markers flat — near a cutoff, label rates differ by
  attended time of day (attended session is not assigned session).
  Includes a [wounded cognition companion appendix](draw-time-labels/appendix-cognition.md)
  inside the bundle — not a standalone or component record, and not
  a label claim (its bottom-quartile composite (sample-defined, not a clinical cutoff) showed no detected move).
- **[afternoon-tsh-nhanes](afternoon-tsh-nhanes/)** — **Settled** · NHANES 2007–2012
  A borderline thyroid (subclinical hypothyroidism) label differed by
  attended session (not assigned session): 4.15% morning, 2.07% afternoon,
  and 4.21% evening — an attended-evening rebound to about the morning level.
- **[iron-tsat-session](iron-tsat-session/)** — **Settled** · NHANES 1999–2002; 2017–Mar 2020
  In two eras (1999–2002; 2017–Mar 2020), far more evening than morning
  attendees fell below TSAT <20% (2017–Mar 2020: 20.2% to 39.8%), while
  ferritin stayed flat in both — the iron-deficiency *label* differs by
  attended session, not iron-deficiency anemia.
- **[wbc-session-labels](wbc-session-labels/)** — **Settled** · NHANES 2011–2018
  White-blood-cell labels by attended session, every cycle: "too high" more
  common among evening than morning attendees (2011–12: 2.41% to 6.89%;
  2013–18: 3.46–5.06% to 9.69–11.05%), "too low" less common (2011–12: 3.93%
  to 1.07%; 2013–18: 2.55–3.59% to 0.36–0.88%) — era-split, analyzer changed
  after 2011–12.
- **[htn-session-screening](htn-session-screening/)** — **Settled** · NHANES 2011–2018
  More evening than morning attendees screen positive for high blood
  pressure (adjusted attended-evening +6.49 pp among people not on BP medication;
  +6.67 pp overall) — a screening number, not a diagnosis.
- **[evening-hypokalemia-session](evening-hypokalemia-session/)** — **Settled** · NHANES 2011–2018, with held-out eras
  A low-potassium label (K <3.5) is about twice as common among evening
  attendees as morning attendees (morning 3.49% to evening 6.90%, 2011–2018;
  adjusted attended-evening +3.64 pp, replicated at +2.90 pp in held-out 1999–2010).
- **[pulse-session-panel](pulse-session-panel/)** — **Settled** · NHANES 2011–2018
  Pulse is about 1.9 bpm higher in afternoon/evening attendees than morning
  attendees (adjusted), and more cross round-number cutoffs (≥90 bpm: 7.0%
  morning to 10.9% evening), while weight/BMI show no detectable
  attended-session difference.
- **[session-falsification-nulls](session-falsification-nulls/)** — **Settled** · NHANES 2011–2018; 2007–2012 (anti-TPO)
  Attended-session controls mostly flat: HbA1c, sodium, and MCV pass
  pre-stated bounds; height behaves (adjusted attended-evening −0.14 cm, p = .47; not
  an equivalence pass); two labels inconclusive; but evening-attendee
  anti-TPO (−2.28 pp, adjusted n = 8,491) exceeds its ±2.0 pp bound — "no material selection
  detected," never "selection excluded."
- **[anaemia-cutoff-over65](anaemia-cutoff-over65/)** — **Preliminary** · NHANES 2015–2023
  Braat-inspired: cutoff evidenced only to age 65; at 76–80 the
  healthy-reference 5th centile (not a cutoff) is below it in men (116.5 vs
  130 g/L), while women (118.4 g/L, interval includes 120) do not exclude it
  — conditional on unverified exclusion codings.
- **[fib4-prediabetes](fib4-prediabetes/)** — **Preliminary** · NHANES 2017–Mar 2020
  FIB-4 (liver-fibrosis score) barely sorts prediabetes risk: AUC 0.522
  (0.50 = no discrimination) for LSM ≥ 8 kPa (elastography surrogate, not
  biopsy); LSM ≥ 8 in 9.9% / 10.0% / 30.2% in low/intermediate/high bands —
  supplements unretrieved; clinical/methods + codebook gates open.
- **[single-reading-abi](single-reading-abi/)** — **Settled (core); exploratory appendix Preliminary** · NHANES 1999–2004 + linked mortality
  Ages 40–59: of those flagged PAD/borderline by one ankle-brachial reading,
  42.9% change category under the two-reading average, only 32.2% leave
  PAD/borderline entirely (rest move between them) — consistent with first
  arm reading running high; mortality/≥60/subgroup: exploratory appendix,
  not core.
- **[spirometry-age11-cliff](spirometry-age11-cliff/)** — **Settled** · NHANES 2007–2010
  At age 11, required blowing-out time doubles; FEV1/FVC is lower just after
  in most windows, near zero in quality-A/B tests at ±24 months
  (bandwidth-sensitive; FEV1 itself does not jump); share ≤0.80 rises +6.2
  pp at ±36 months, not significant (p = 0.097); no asthma-control claim.
- **[proxy-self-general-health](proxy-self-general-health/)** — **Preliminary** · NHANES 2001–2018
  Paired general-health answers at ages 12–15 (proxy household vs self examination) are discordant 61.73% vs 42.73% self/self control at 16–19 (excess 19.00pp, SE 1.03; age-group contrast, not randomised); household-better 46.79% vs MEC-better 14.93%; fair/poor 4.83% proxy vs 8.04% self. Johnson & Wang 2008 analysed one cycle; neither respondent is a gold standard.
- **[ige-panel-size-cliff](ige-panel-size-cliff/)** — **Preliminary** · NHANES 2005–2006
  "Sensitized to ≥1 allergen" depends on panel size: ages 6–11 any-of-9 40.83% vs any-of-19 45.31%, inflation +4.48pp (SE 1.21, n=924; complete-panel +4.49pp). Single-year boundary estimates imprecise (difference −0.22pp, SE 5.32) — neither establishes nor rules out a discontinuity. Single cycle; sensitization is not allergic disease.
- **[ptbxl-label-source-audit](ptbxl-label-source-audit/)** — **Settled** · PTB-XL v1.0.3
  In a popular ECG dataset, 26.3% of records (5,743/21,799) are not
  certainly human-validated (potentially machine-only, not proven never
  human-checked) — that group is essentially one site and device,
  and is absent from the validation/test sets (0%). The broad flag is
  already published (Wagner et al.; de Vos et al.; Chatterjee, Chan &
  Komeili); this record claims only an audit of how that known group is
  composed, search-bounded, with no priority claim.
- **[pregnancy-registry-silence](pregnancy-registry-silence/)** — **Preliminary** · ClinicalTrials.gov
  Leaving trials due to pregnancy: audited 7.20 per 1,000 women enrolled
  (4,700/652,907; sensitivity 7.0–7.4; cohort-mix average); safety tables:
  live-birth adverse-event (AE) term 0/1,549 (AE-term search only), refined
  adverse fetal-outcome AE terms 409/1,549 = 26.4%.
- **[deadline-bunching-on-time-invisible](deadline-bunching-on-time-invisible/)** — **Settled** · ClinicalTrials.gov
  Industry bunching at the 12-month deadline (2024 held-out, each trial at
  least 728 days past primary completion at the 2026-12-29 pull, so day-365
  outcomes are fully determined: 447/1,101 = 40.6% in days 331–365 vs
  253/867 = 29.2% for sponsor-class OTHER only — `leadSponsor.class` =
  OTHER, a mixed academic/hospital/nonprofit/other class, with NIH, federal,
  network, individual, other-government and unknown classes excluded —
  +11.42 pp); many submissions made on time (submitted ≤365 days) were not
  posted by day 365 (157/627 = 25.0% industry vs 192/481 = 39.9%
  sponsor-class-OTHER, −14.88 pp); bunching gap attenuates in descriptive
  2025H1 (+1.23 pp) — timing, not rule-breaking (component percentages
  rounded to one decimal; gaps canonical).
- **[ctgov-posted-but-uninterpretable](ctgov-posted-but-uninterpretable/)** — **Settled** · ClinicalTrials.gov
  28.4% of phase 3 randomized multi-group primary outcomes posted, zero
  statistical analyses (99/349); limitations empty 89.6% (1,075/1,200 pooled);
  baseline sex/race present 100% (1,200/1,200 each);
  subgroup-title proxy 0.7% (8/1,200), hand-checked to true demographic
  breakouts in 4/8 proxy hits — 4/1,200 = 0.3% sampled (validation 2/5 hits,
  2/600 = 0.3% of that sample; not a census rate, proxy can miss
  outcome-title breakouts; percentages rounded to one decimal).
- **[ctgov-design-field-census](ctgov-design-field-census/)** — **Settled** · ClinicalTrials.gov
  75.3% of 8,281 trials coded both "randomized" and "single group" list two
  or more arms (exact census). Single-group overall: no census — a
  non-random sample (n=1,000) found 10.1% multi-arm, which may not represent
  all 127,495 — not a registry-wide rate.
- **[pllr-pregnancy-letter-persistence](pllr-pregnancy-letter-persistence/)** — **Settled** · DailyMed / FDA NDC Directory
  492 of 3,481 marketed generic names (14.1% rounded, conservative phrase-based floor)
  have a label revised in 2024 or later still carrying "Pregnancy Category" in its
  pregnancy section, years after removal was due in 2018–2020 — phrase-based
  count, not parser-readable-letter labels.
- **[geriatric-label-insufficiency](geriatric-label-insufficiency/)** — **Settled** · FDA Drugs@FDA / openFDA labels
  About 4 in 10 labels (drugs approved 2012–2025, geriatric-use section
  present) say studies lacked enough patients aged 65+ to tell if they
  respond differently (216 of 535 labels, 40.4%); no detected improvement
  over time (CI includes no change); classifier fresh blinded holdout
  accuracy 141 of 150 (94.0% point estimate; Wilson 95% CI 89.0–96.8,
  lower bound below 90%).
- **[glp1-function-gap](glp1-function-gap/)** — **Settled** · ClinicalTrials.gov
  56 large, long semaglutide/tirzepatide obesity trials, screened from
  891 deduped registry records pulled with no condition filter (not 891
  eligible trials): named grip/chair-stand/walking-speed/strength
  outcomes prespecified: 0 of 56; any objective performance test 5 of 56,
  all heart-failure/kidney-disease trials (post-hoc subset excluding all
  6 heart-failure/kidney-disease trials: 0 of 50, not the headline);
  aged-65+ share extractable: 0 of 20 with posted results.

- **[grip-combined-cutoff](grip-combined-cutoff/)** — **Preliminary** · NHANES 2011–2014
  Applying EWGSOP2 single-hand low-strength cutoffs (<27 kg men, <16 kg women) to NHANES
  combined grip strength `MGDCGSZ` — the sum of the best reading from each hand — suppresses
  low-strength prevalence roughly 40-fold versus the same cutoffs on the maximum single-hand
  trial: age ≥60, 0.14% (SE 0.07) vs 5.61% (SE 0.57), n = 3,020, survey-weighted (ratio ~39×
  at ≥60; ~44–45× at ≥50/65/70; first-trial-only 8.70% at ≥60, so trial choice also matters).
  Variable–cutoff mismatch only — not a sarcopenia prevalence estimate and not a claim about
  which cutoff is clinically correct; dominant-hand-only 7.35% at age ≥60; independent re-run and claims audit logged 2026-12-30, no promotion logged.

- **[ckd-screening-frontier](ckd-screening-frontier/)** — **Preliminary** · NHANES 2011–Aug 2023
  CKD screening eligibility frontier: diabetes-only flagging misses 51.7% [46.4, 57.0] of high-risk
  single-measure findings (UACR≥300 or eGFR<45; single-visit ≠ confirmed CKD), a KDIGO-core subset
  flags 41.8% and captures 88.7% [85.7, 91.2], core-or-age≥55 captures 92.0% at 165 [102, 268]
  incremental flags per extra case. Diagnosed-only core captures 84.5% [81.4, 87.1]. Preliminary,
  not peer reviewed, no screening recommendation.

- **[certain-agreements](certain-agreements/)** — **Preliminary** · ClinicalTrials.gov
  Sponsor restrictions on PI publication rights in results-posted trials (2018–2024) are common — and mostly
  filed as "Other": among interventional records with results first posted
  2018–2024 with at least one PI who was not a sponsor employee, 13,711/25,880 (53.0%) reported a
  sponsor agreement restricting PI discussion/publication, and 9,231/13,711 (67.3%)
  of those restrictions were classified only as "OTHER" (snapshot 2026-12-30).
  Industry lead sponsors report restrictions far more often (79.7%) than
  lead-sponsor class OTHER (heterogeneous, 7.4%). Not suppression, censorship, or proof any
  publication was delayed — bounded LTE60/GT60 are 19.5% of restrictions, the registry summary is not the contract, and the denominator is
  results-posters only; OTHER free-text shares are keyword mentions.
  No priority claim (2009 ClinicalTrials.gov poster, n=594); independent re-run exact,
  hand-coding validation, and claims audit logged; human second coder owed.

- **[curcumin-meta-unit-audit](curcumin-meta-unit-audit/)** — **Preliminary** · Published meta-analysis (Musazadeh et al. 2026, depression pool only)
  The published depression pool (SMD −0.76, p = 0.001; negative = lower
  depression scores in the curcumin arm as coded) pools 13 rows from
  7 trials: rows count 1,623 against 695 unique participants as tabled
  (1,623/695 = 2.34×; GRADE 1,658 additionally includes 35 from an
  excluded trial). One-row-per-trial sensitivities span p = 0.047–0.081
  across row choices (first-listed −0.596, p = 0.052 DL / 0.036 REML);
  one-row-per-trial with the single retained Yu (HDRS) sign reversed —
  consistent with mixed coding — gives −0.843 (Hartung–Knapp CI
  −1.235 to −0.451). Fragile either way; no efficacy verdict.

- **[youth-acr-confirmation](youth-acr-confirmation/)** — **Preliminary** · Among youth 6-19 with both samples, random-positive ACR>=30 was 13.33%, both-positive 1.98%, confirmation 14.88% vs 48.93% at age 50+ (chosen contrast). Not KDIGO persistence or CKD; qualitative phenomenon prior art, observed quantification is the claim.

- **[urine-creatinine-correction-uptake](urine-creatinine-correction-uptake/)** — **Preliminary** · 1/33 full primary + 1/33 partial stated urine correction; 2005-06 albuminuria 9.62% raw to 10.08% corrected (+0.457pp SE 0.126). Trend difference is not statistically significant; stated is not done.

- **[nhanes-weight-identifiability](nhanes-weight-identifiability/)** — **Preliminary** · Only 9/52 (17.3%) identifiably stated the correct weight; 25/52 generic, 11/52 none. Reporting audit only; generic/unstated does not prove wrong, and most papers predate Jan 2026 guidance.

- **[namcs-visit-time](namcs-visit-time/)** — **Preliminary** · NAMCS 2019
  Reported time-with-physician heaps (97.48% multiples of 5 minutes,
  35.06% exactly 15; n=5,487) while model-imputed time is smoothed
  (22.01% multiples of 5, 4.59% exactly 15; n=2,646), PATWT-weighted.
  ≤15 min differs by 13.41 pp by regime, ≥30 min by 7.97 pp. A
  measurement audit, not true visit length; search-bounded novelty.

- **[qt-torsade-monitoring-language](qt-torsade-monitoring-language/)** — **Preliminary** · openFDA labels, snapshot 2026-12-29
  ECG strings absent from six sections in 859/2,474 (34.7%) label documents whose warnings mention torsade/torsades; neither ECG nor electrolyte string in 310/2,474 (12.5%), concentrated in trazodone + mirtazapine templates (210/310). Documents, not drugs; string absence is not proof monitoring was required or omitted in error.

- **[smartwatch-ecg](smartwatch-ecg/)** — **Preliminary** · PhysioNet smartwatch-and-12-lead-ecg v1.0.0
  Inconclusive labels 27.4% post-exercise (89/325) vs 9.9% pre
  (32/322), paired +17.7 pp (bootstrap 95% CI +9.3 to +26.9), in
  32 healthy volunteers with a Garmin Venu 3. Above 100 bpm was 100%
  inconclusive (66/66) by Garmin's documented heart-rate gate. Yield
  quantification only; no AFib accuracy claim, adjudication pending.

- **[sleep-instrument-uptake](sleep-instrument-uptake/)** — **Preliminary** · NHANES 2005–18 + 24-paper uptake sample
  Short sleep <7h 35.65% (2009–14) → 21.79% (2015–18) across the 2015 instrument change already documented by Wang et al. 2023; in a non-representative 24-paper convenience sample, 19/20 classifiable spanning papers pooled without era separation (the one that did is Wang itself). Sample counts, not field prevalence.

- **[cotinine-pool-composition](cotinine-pool-composition/)** — **Preliminary** · NHANES 2007–23
  Current cigarette smokers fell from 75.5% to 57.1% of the cotinine ≥10 ng/mL pool while nonsmokers rose 20.2% → 42.4% (unclassified 4.3% → 0.5%); source of most nonsmoker membership not identified. SMDANY derivation changed 2021–23 despite stale codebook text.

- **[tianeptine-faers](tianeptine-faers/)** — **Preliminary** · FAERS/CAERS via openFDA (snapshot 2026-10-28)
  54 US suspect-drug tianeptine reports ever in FAERS under a
  generic-name query, 0 received in 2023 and 0 in 2024 (brand-broadened
  also 0); CAERS held 52 tianeptine-named reports including 22 in
  2024, so routing explains part of the gap vs ~350 NPDS cases in
  2024 (different definition). No capture ratio; not incidence/causality.

- **[nonsystematic-ae](nonsystematic-ae/)** — **Preliminary** · ClinicalTrials.gov, results posted 2018–2024
  24.3% of typed trials (6,533/26,897; 17.7% of all 36,847) label every typed AE row non-systematic (sponsor-reported); era share 23.2–26.5% of typed. Lower reported proportions are descriptive only — mortality also lower, no undercount magnitude identified. Hand-validation n=100: pipeline error 0, clear discordance 4/40 all-non-systematic.

- **[pfas-nasem-tiers](pfas-nasem-tiers/)** — **Preliminary** · NHANES 2017–2018 vs 2021–2023
  NASEM summed-PFAS tiers in adults ≥20: ≥20 ng/mL high tier 9.3% → 2.6%, <2 tier 2.1% → 9.2%, middle 88.6% → 88.2%; median sum 8.67 → 5.57 ng/mL. Same assay/LLOD both cycles; <2 share fill-dependent; percentages cleaner than population counts (base changed). No causal claim.

- **[rdw-cutoff-transport](rdw-cutoff-transport/)** — **Preliminary** · NHANES 2003–04 origin; 2015–2023 modern
  Claimed RDW >12.7% early-kidney-injury AUC 0.86/sens 87.5%/spec 71.4% does not reproduce: origin case-vs-control AUC 0.633, sens 56.4%, spec 64.7%; modern AUC 0.600, sens 91.8%, spec 12.8%, 87.8% flagged. Cutoff-transport failure; NLR/UHR appendix nulls.

- **[ada-2027-sglt2-at-risk](ada-2027-sglt2-at-risk/)** — **Preliminary** · ADA Standards of Care 2027
  Rec. 11.5 + NHANES 2017–Mar 2020 (replication 2021–2023)
  ADA 2027 Rec. 11.5 "at risk for ASCVD" has no operational threshold; ADA-anchored readings capture 47.0% (ADA/EASD age ≥55 + ≥2 risk factors) vs 78.6% ("multiple risk factors", any age; 64.6–90.8% by factor list) of the no-CKD, no-established-ASCVD denominator (NHANES 2017–Mar 2020, n=512, 10.67M complete-case; replicated 2021–2023). Implementation ambiguity only; most of the larger group was already Rec. 10.42-recommended; no benefit/overtreatment claim.

- **[ipd-unresolved](ipd-unresolved/)** — **Preliminary** · ClinicalTrials.gov, completed + results posted, first posted ≥2016
  ABSENT 5,711/26,506 (21.5%) and, separately, UNDECIDED 1,219/26,506 (4.6%) — never pooled; Start ≥2019 ABSENT 17.1%, UNDECIDED 3.2%. YES all-3 field presence 57.9% (75.9% all-3-or-URL). No statement on record only — not non-compliance, refusal, or actual sharing.

- **[dmc-field-validity](dmc-field-validity/)** — **Preliminary** · ClinicalTrials.gov oversightHasDmc field, snapshot 2026-12-30
  NCI-lead Phase 3 explicit No 71/74 (95.9%) vs other-NIH 0/29; DMC item missing 16.0% vs design fields ≤0.23%. Audited validation: documented DSMBs in ≥15/95 residual explicit-No and ≥20/60 field-missing. Field-validity only — never pooled, not DSMB absence in care or non-compliance.


- **[boxed-warning-discordance-decomposition](boxed-warning-discordance-decomposition/)** — **Preliminary** · openFDA labels, snapshot 2026-12-29
  Boxed-warning field discordance mostly decomposes into artifacts: of 758 multi-label ingredient+route+form units with ≥1 label carrying a `boxed_warning` field, 121 (16.0%) also had a label without one — but removing 62 stub labels (61 from one labeler) leaves 68, and hand-validation of all 69 found only 8 real discordances (30 format-era relocation, 7 bulk-package notices, 13 legitimate splits, 10 other artifacts; 3 of the 8 past-grace). Label documents and units, not drugs; discordance is not proof of noncompliance, fraud, or misconduct, and the 8 count depends on the format-era definition (format-blind ≈34). Preliminary, not peer reviewed, no priority claim.

- **[total-arsenic-reflex-speciation](total-arsenic-reflex-speciation/)** — **Preliminary** · NHANES 2015–March 2020 adults
  At the ≥10 µg/L speciation reflex, 97.7% end toxic <35 µg/L; even at total ≥35 (8.76% of adults, n=508), 91.7% [88.0–95.5] do, but 23.4% remain ≥20 µg/L. Survey-weighted adults, no seafood abstinence; total ≥35 is an analytic stratum, not a lab flag.

- **[stic-breakpoint-tables-retained](stic-breakpoint-tables-retained/)** — **Preliminary** · openFDA snapshot 2026-12-29
  Old zone-diameter susceptibility-methods text persists in 179/2,664 (6.7%) marker-defined systemic antimicrobial labels eight years after FDA's 2018 STIC-removal deadline; 174/179 effective ≥2019, 150/179 repackager-pattern. Marker denominator only — not population noncompliance, no value-wrong/harm claim.

- **[chapman-shaoxing-qtc-bazett-provenance](chapman-shaoxing-qtc-bazett-provenance/)** — **Preliminary** · Chapman–Shaoxing ECG, n=10,646
  Shipped QTCorrected matches undisclosed Bazett within 2 ms in 100% of records (dictionary names no formula; GE MUSE standard). Adults labelled prolonged 21.7% shipped vs 8.7% Fridericia; restricted adult sinus narrow-QRS 12.7% vs 6.0%. Arrhythmia-enriched cohort, prevalence does not generalise.

- **[whtr-vs-waist-measure-choice](whtr-vs-waist-measure-choice/)** — **Preliminary** · NHANES 2017–Mar 2020 + Aug 2021–Aug 2023, pooled n=13,672
  ADA Obesity 2026 sanctioned two non-equivalent alternatives: in the deciding BMI band (n=4,461) WHtR+ 94.2% vs waist+ 55.5%, waist-only 0.1% (5/4,461, all Asian subgroup). Waist-only implementation would classify 58.4% of band men and 15.1% of band women differently (hypothetical single-measure contrast; asymmetry is largely threshold algebra, 13.6 vs 6.7 cm gap at mean band heights). WHtR-only metabolic burden intermediate, not equivalent to both-positive. Prevalence jump already published, context only.

- **[ckm-gates](ckm-gates/)** — **Preliminary** · NHANES 1999–2004 era yield (corrected n=7,307) + modern 2017–2023 burden, never same dataset
  PREVENT-HF ≥5% gate at guideline NT-proBNP ≥125: yield 41.2% vs flag-matched age ≥62 43.5% (paired −2.3pp, CI excl. 0); at age-adjusted/≥250–450 cutoffs gate nominally ahead (+1.8 to +3.2pp sensitivity, all CIs include 0). ADA 2027 narrows vs 2026 universal consider-screening: ~5.0M diagnosed diabetics (6.15M/6.35M incl. undiagnosed) outside explicit recommendation, PREVENT-applicable denominator inseparable. Biomarker sorting ≠ incident-HF validation.

- **[beers-2019-2023-reclassification](beers-2019-2023-reclassification/)** — **Preliminary** · MEPS pooled 2021–2023, age 65+
  Definition ladder, no single delta: strictest unconditional
  **0.00pp** (every 2023 addition is conditional); initiation-aware
  newly flagged **2.54–2.79pp**; naive prevalent-use **3.80pp**
  (glipizide 1.79 / warfarin 1.00 / rivaroxaban 1.01), about
  one-third prevalent-user artefact. Not a prescribing-quality
  finding; nobody's prescribing changed in the calculation.

- **[ra-dmard-concordance](ra-dmard-concordance/)** — **Preliminary** · NHANES 1999–2018 adults 20+, n=54,966
  RA label 4.13% (SE 0.12); broad DMARD past-30-day concordance among RA-labelled 10.31% (SE 0.86) vs OA control 1.12%; DMARD-concordant core 0.43% of adults. Concordant ≠ confirmed; DMARD non-use ≠ false RA. 2011 code flip: naive pooling swaps RA/OA (6.23/8.09 vs harmonised 4.13/10.20). Independent rerun exact; scenario bounds only.

- **[pir-missingness-drift](pir-missingness-drift/)** — **Preliminary** · NHANES adults 20+, 1999–2023
  PIR missing 12.40% (1999–00) → 3.93% trough (2005–06) → 17.87% (2021–23; MEC denominator 13.78%), selected by age/race/education, no sex gradient. MAR-conditional IPW moves ≤~0.9pp among examined estimands; worst-case gradient bounds 15.1→41.1pp, not sign-identified 2021–23. Public-use P_DEMO/DEMO_L no longer release annual income categories for decomposition. Independent rerun matched headlines.

- **[sex-steroid-label-instability](sex-steroid-label-instability/)** — **Preliminary** · NHANES 2011–2023
  CDC testosterone bridging equation (1.021T+18.2) applied to non-pregnant
  women 20–44 moves median 23.4→42.1 ng/dL and T<30 69.8%→8.7%, while raw
  series is continuous; SHBG steps down 9–17% at 2017 in adults and
  children (adjusted child ratio 0.846) with no flagged method change
  (documented LLOD change cannot explain it); recorded-session T<300 in
  men 20–59 is 18.4% morning vs 31.9% afternoon/evening pooled 2011–16
  (diurnal+fasting inseparable). Measurement audit, not reference ranges.

- **[brugada-label-revision](brugada-label-revision/)** — **Preliminary** · PhysioNet Brugada-HUCA v1.0.0/v2.0.0
  86/287 (30.0%) records labelled control in v1 are labelled case in v2 on waveform/header files independently verified byte-identical across versions (726/726 hashes; 363 records, 359 unique waveforms, deduplicated 85/284 = 29.9%); 93/363 codes changed. Label revision, not diagnostic error or accuracy; "verified" is the depositors' description of v2; joined quantification is the search-bounded addition. Preliminary, not peer reviewed, no priority claim.

- **[nhsn-reporting-regimes](nhsn-reporting-regimes/)** — **Preliminary** · CDC NHSN Hospital Respiratory Data (ua7e-t2fy, vdzy-6i9v)
  Headline rate divides reporting-hospitals-only admissions by full jurisdiction population: USA COVID-19 voluntary-period median reporting 34.3% (median rescale uplift +191.6%, a sensitivity scenario) vs 92.8%/90.7% mandated; Nov 2024 boundary (4-week medians) headline 0.77 → 2.35 per 100,000 while admissions/reporting hospital fell 1.64 → 1.48. Quantifies a CDC-flagged caveat, not a discovery; rescale is not a corrected rate. Preliminary, not peer reviewed, no priority claim.

- **[fibroscan-wand-mix](fibroscan-wand-mix/)** — **Preliminary** · NHANES 2017–2023
  In BMI 30–<40 overlap, XL-wand CAP is +17.0 dB/m (2017–Mar 2020) and
  +13.1 (2021–23), while LSM distributions cross: LSM ≥6 is −9.0/−11.6 pp
  with XL, ≥8 is +2.3/+1.0 pp, ≥12 is +4.2/+4.4 pp. CAP-IQR quality also
  differs (~27% XL vs ~58% M exams <30 dB/m). Wand-associated only;
  confounding by body habitus inseparable. Uptake census 0/16 papers
  adjusted for wand (convenience sample).

- **[aldosteronism-screening-discordance](aldosteronism-screening-discordance/)** — **Preliminary** · NHANES 2017–Mar 2020, diagnosed hypertension n=2,980 (72.6M)
  Endocrine Society 2025 screen-all (conditional, low certainty) vs AHA/ACC 2025 targeted gates: Endocrine-only share is a bounded range, not a single number — 71.6% [68.3–74.8] (52.0M) outside observable Class 1 + OSA symptom proxy; 51.1% [48.6–53.5] (37.1M) adding Class 2b as measured stage-2; 13.3% [10.4–16.1] (9.6M) under the broadest stage-2-or-medicated reading. Adrenal/family-history gates unobservable (upper bounds); ESC 2024 aligns with Endocrine, AHA/ACC is the outlier; adjacent sizing already published (Flack/CCJM/Quest). Gate flag ≠ recommendation to screen any individual.

- **[lung-screening-heaping](lung-screening-heaping/)** — **Preliminary** · NHANES 2013–18 (n=2,337) + BRFSS 2022 (n=46,544), pooled 1999–2018 appendix
  Smoking reports heap exactly on the USPSTF lung-screening cliffs: exactly 20 cigarettes/day 28.0% NHANES 2013–18 (19/day 0.06%) and 29.8% BRFSS (19/day 0.04%); quit exactly 15y = 5.8% of NHANES-eligible. Fragile 15–25 pack-years 18.8% modern NHANES, 21.9% BRFSS, 17.3% pooled (fails pre-stated ≥20% bar pooled, co-headlined); ±5 cig/day flip 31.3%/36.6% is illustrative perturbation, not misclassification. Excess-15 ≤4.0% of USPSTF-eligible is an upper bound (net ~half, generic rounding); ACS quit-heap-invariant but pack-year-fragile; ACS-vs-USPSTF count already published (Landy/Liu/Manful), not claimed.
- **[mandated-excipient-warnings](mandated-excipient-warnings/)** — **Preliminary** · openFDA labels, snapshot 2026-12-29
  Mandated excipient warnings: tartrazine warning present 89/110 (80.9%) composition-captured original-packager documents, SPL-genuine absence 17/110 (15.5%, 13 substance-sets) after relocation/stub checks; sulfite contrast 240/258 present, route-present genuine absence 6/245 (2.4%); phenylalanine contrast absent anywhere 2/171 (1.2%). Label documents, not drugs; SPL absence is not proof of regulatory error (approved-PI/carton caveats in record). Preliminary, not peer reviewed, no priority claim.

- **[supplement-assigned-labels](supplement-assigned-labels/)** — **Preliminary** · NHANES 2011–2023, five DSQ cycles; 2021–23 primary (3,762 supplement users)
  16.9% of supplement reports and 31.2% of supplement users (32.7% at 60+, 32.3% of adult users) rest on a reasonable, default, or no-match label; reasonable/default alone reach 28.9% of users, no-match 4.1% (~0 nutrients). Assigned labels carry 19.7% of supplement selenium, 19.1% of iron, 17.1% of zinc (supplement-only denominator); dropping them reclassifies 0.7pp (iron) / 0.9pp (zinc) of adult users on supplement-alone UL classification — dependence, not excess prevalence. Report share replicates NCHS Mar 2025 whitepaper Fig. 3; era drop is a confounded association. Assigned ≠ wrong.

- **[bariatric-payer-discordance](bariatric-payer-discordance/)** — **Preliminary** · NHANES 2021–23, n=6,235 adults with measured BMI
  Among insured adults with known payer, 33.3M (95% CI 29.0–37.6) met ASMBS 2022 criteria but not their payer-template rule (medium comorbidity definition) — 20.6M recommend tier, 12.6M consider tier; Medicare discordant 12.2M exceeds template-eligible 8.7M, the only one of the three large payers where discordant exceeds template-eligible. Discordant-with-template is not a denial, not unmet demand, and not a recommendation for surgery; uninsured reported separately; 2021–23 era, pre-mass-GLP-1.

- **[hrsa-presence-capacity](hrsa-presence-capacity/)** — **Preliminary** · HRSA register snapshot Dec 29, 2026 (18,491 sites) + UDS 2024 volume (disclosed; UDS 2025 now public)
  Only 56.5% of listed sites are full-tier (permanent + freestanding + ≥40 h/week); under that same definition 135 CHR counties with a listed site have no full-tier site (4.61M residents; broader permanent-≥40h floor: 114 / 4.00M, wedge = 1,402 permanent school ≥40h sites). UDS 2024 frame: school sites 26.3% of sites vs school-based patients 3.58% of patients (share ratio ~0.14, allocation not measured volume). Hours-weighting deflates only 1.03–1.06×. No disparity claim (rural gradient collapses in population strata).

- **[isp-ecg-renumbering](isp-ecg-renumbering/)** — **Preliminary** · Zenodo v1 (499 records) -> v2 (475), 24 dropped / 0 added
  432/475 (90.9%) v2 records are a different waveform/record under the same split+file_name; every v2 record exactly matches exactly one v1 record by hash+age/sex/target (475/475). Versioning audit, not an intent or accuracy claim; inconsistency is not fraud. CC BY-ND source, aggregates only. Independent fresh-download rerun exact (MD5-verified).

- **[birthing-friendly-descriptive](birthing-friendly-descriptive/)** — **Preliminary** · CMS CY2025 maternal-health file
  97.7% Yes (2,242 vs 53 No); 26.3% of designated scored hospitals in Bottom Performer quartile for PC-07b vs 25.3% base rate; 95.8% of Bottom hospitals designated. Descriptive only, no safety claim in either direction; Bonheur et al. 2025 credited. Independent rerun exact, reproduce FULL.

- **[hev-igm-audit](hev-igm-audit/)** — **Preliminary** · NHANES 2009-2023
  2021-23 IgM measured only if IgG-positive; population 1.616% is a reflex-assumed floor (IgG-negative untested counted negative, age 6+), vs measured 2.143% in 2017-Mar 2020. Do not quote IgM trend across break.

- **[cms-star-label-transport](cms-star-label-transport/)** — **Preliminary** · CMS Oct 2026
  Dialysis 4-5 stars 22.99% of rated (2017: 55.44%); 38.40% of rated display prior-cycle carryover, essentially one chain (IDATAREPORT first). Hospital 5-star share rose vs 2016 like-for-like. Label transport, not quality proof.

- **[benchmark-prior](benchmark-prior/)** — **Preliminary** · Gu et al. Nat Med 2026 deposit
  JAMA correct answers C 496/1,314 (37.7%) in deposited subset presented order; always-C +12.7pp over uniform guessing. NEJM balanced (p=0.68). No deposit file identifiable as model output; accuracies not recomputable. Not exploitation proof; Chen shuffle bounds realized inflation small.

- **[long-covid-harmonization](long-covid-harmonization/)** — **Preliminary** · BRFSS/NHIS 2023
  Current long COVID BRFSS 7.12% vs NHIS 3.60% valid-response (ratio 1.98; all-adult 1.80). Standardized ratio 2.01; severity a-lot conditional ~20% both. Format consistent with gap, mode confounded; do not average.

- **[rural-gap](rural-gap/)** — **Preliminary** · County Health Rankings 2025
  Median YPLL Black 13,156 to 16,510 and White 8,023 to 12,273 across rural tertiles; ratio 1.62 to 1.35, LE gap -4.5 to -3.1y. Leveling-down replication/extension of Cohen 2024; selected counties, absolute-gap slope null.

- **[gwas-ancestry-multiplicity](gwas-ancestry-multiplicity/)** — **Preliminary** · GWAS Catalog 2026-12-08
  European 91.37% of summed initial-stage row-N 21.263B (not people), UKB 71.7-79.0% of sum; studies 66.27% European-only, publications 51.49%. Update audit, Corpas/Cerezo first, not discovery.

- **[lactation-evidence-ladder](lactation-evidence-ladder/)** — **Preliminary** · openFDA labels (snapshot 2026-12-29)
  Among 1,739 substance-set keys deduplicated from 19,595
  lactation-mentioning harmonized Rx labels, 1,102 (63.4%) are
  classified R1 (label states no data on presence in human milk);
  blinded-validation-adjusted 67.5% (95% CI 62.8-72.3, sole AI coder).
  Counting label documents instead gives 38.8% — repackager-weighted.
  Conditional estimand; absence of label data is not evidence of
  unsafety or non-compliance; not exposure-weighted.

- **[retracted-rct-citation-coding](retracted-rct-citation-coding/)** — **Preliminary** · 2023-retracted RCTs cited by 2024–2026 systematic reviews/meta-analyses (114 pairs, 66 codable)
  After second-coding all originally pooled pairs: 29/66 codable pairs (43.9%) included the retracted trial; 13/66 (19.7%) included it with a literature search dated after the retraction notice and no acknowledgement in the article text (1 ref-title-only). Knowability inseparable: 14/29 pooled searches predated retraction, 2 unknown. Bounds over all 116 pairs: 11.4–53.5%. No corrected estimates; inclusion ≠ conclusions would change; no intent claim. Prior work (Kataoka/Possamai/Tang & Cai/VITALITY) owns the phenomenon — residue is search-date knowability × 2023 cohort × open pair-level data.

- **[ctgov-denominator-exceeds-started](ctgov-denominator-exceeds-started/)** — **Preliminary** · ClinicalTrials.gov census, snapshot Dec 30, 2026 (44,929 frame, 38,080 eligible)
  First-primary-outcome analyzed summed over groups exceeds participants started by >5% in 1,015/38,080 eligible parallel trials (2.67%); 801 (2.10%) after excluding overlap-titled groups. All excess denominators label the unit "Participants". Taxonomy n=80: overlapping groups 36%, anatomical/split-body 20%, screened 14%, repeated/reader 14%, per-regimen recount 10–15%, unexplained 2–6% (two coders, 92.5% agreement). Excess ≠ error; structured-reuse audit only, independent rerun exact.

- **[taste-order-label](taste-order-label/)** — **Preliminary** · NHANES 2013–2014, adults 40+
  Weak-salt (0.32M NaCl) failure 19.7% (SE 2.2, n=1,569) when tasted last vs 3.5% (SE 0.8, n=1,649) first (+16.2 pp); constructed any-of-3 label 33.5% vs 21.8%, but canonical quinine-only label order-invariant (17.6% vs 16.9%). Completers only, single cycle; mechanism inseparable.

- **[finasteride-query-artifact](finasteride-query-artifact/)** — **Preliminary** · FAERS via openFDA (snapshot 2026-10-28)
  Naive mention-level query (finasteride + topical route anywhere in
  report) returns 749 reports received 2019-2024; only 61 (8.1%) have
  a same-entry suspect+topical finasteride entry and 678 (90.5%) have
  no topical finasteride entry at all — 12.3x query inflation, mostly
  oral finasteride with topical minoxidil. Reporting-system audit
  only; no incidence/safety claim; Gupta et al. 2026 prior art.

- **[cgm-identity-fragmentation](cgm-identity-fragmentation/)** — **Preliminary** · MAUDE via openFDA (snapshot 2026-12-09)
  Product code QBJ returns 1,617,364 reports received 2023-2026;
  exact generic name CONTINUOUS GLUCOSE MONITOR captures 71.8%
  (456,078 missed); nine exact strings reach 99.96% of QBJ entries.
  Capture by receipt year 99.5% (2023) to 32.3% (2026 Jan-Nov,
  partial/backfilled) as filer naming shifts. Reporting-system audit
  only; not incidence or brand safety.

- **[dietary-respondent-rd](dietary-respondent-rd/)** — **Preliminary** · NHANES 2005–2023
  At 144 screening months (2005–10, n=2,262) the no-helper share jumps
  +76.2pp (SE 2.9) and reported foods fall -1.79 (0.49); energy -234 kcal
  (89) with bandwidth range disclosed. Height/BMI falsification null;
  2021–23 telephone first stage vanishes, outcome contrast underpowered
  and period-confounded. Reporting-regime change, not true intake change.

- **[ctgov-actual-start-date-heaping](ctgov-actual-start-date-heaping/)** — **Preliminary** · ClinicalTrials.gov ACTUAL start-date day-of-month census (618,020 records, snapshot 2026-12-30)
21.14% of interventional ACTUAL day-precision starts fall on day 1 (55,099/260,630), 6.43x uniform benchmark; excess baseline-dependent, not a placeholder count. Weekend-1st 18.74% vs weekday 22.08%; Jan-1 26.19% of January starts. Month-only ACTUAL entry ~0% for start years >=2018 coincident with day-required rule. Crude sponsor rates unadjusted, no ranking. Flip-risk zone is not misclassification.

- **[recumbent-standing-gap](recumbent-standing-gap/)** — **Preliminary** · NHANES 1999–2023, ages 2–3
  Paired recumbent−standing gap ~0.9 cm through 2013–14, ~1.35 cm in 2015–18, 1.64 cm in 2021–23 (n=197, fragile), vs WHO 0.7 cm correction (illustrative, derived 18–30 mo). Illustrative BMI≥18 label gap +2.93 pp (1999–2006) to +6.07 pp (2015–23) by measurement choice. Mechanism inseparable; not "children changed".

- **[audiometry-retest-capture](audiometry-retest-capture/)** — **Preliminary, wounded** · NHANES 9 cycles 1999–2020pre
  Only 55.7% of 3,456 reconstructed crossover-retest triggers have a released retest (61.1% complete exams), person-level all-or-none — but substituting captured retests moves prevalence ≤0.14 pp. Capture-completeness record, not prevalence error; 1 kHz repeat (−0.418 dB, <1 pp) demoted to context.

- **[lasa-tall-man-pdp](lasa-tall-man-pdp/)** — **Preliminary** · openFDA snapshot 2026-12-30
  In scoped universe (human Rx, original-packager-flagged, effective
  2024-01-01 to 2026-12-30), tall-man-style rendering appears in PDP text
  in 293/515 (56.9%; exact FDA form 202/515) documents whose PDP contains
  one of 38 FDA Name Differentiation Project names; genuine absence 203
  documents / 31 names prestate (197 after repairs); 10 ISMP-only names
  0/253. FDA request is voluntary — absence is not noncompliance;
  documents, not drugs; excluded strata lower (combined Rx PDP 41.3%).

- **[ctgov-removed-countries](ctgov-removed-countries/)** — **Preliminary** · ClinicalTrials.gov 2015–2022 starts, snapshot 2026-12-29
  3,474/14,876 (23.35%) ever-multicountry interventional trials had ≥1
  whole country removed from the record; 8,516/106,895 (7.97%) of
  ever-listed trial-countries. 2017–22 sensitivity 22.50%/6.61%;
  currently-multicountry 19.39%. Record churn only — not site closure,
  enrollment, or conduct; record-history hand-validation still owed.

- **[ctgov-major-qc-first-posting](ctgov-major-qc-first-posting/)** — **Preliminary** · ClinicalTrials.gov major-comment posting census (snapshot 2026-12-29)
  5,820/7,881 = 73.85% of MCP-procedure-eligible ACT-like results submissions (ACT-like reconstructed from public fields, not an NLM determination; study start on or after 2017-01-18; first results submitted 2020-2023; QC-concluded) were first posted publicly with major QC comments before QC review concluded; 74.87% including still-pending submissions (proxy-based lower bound); median public-with-comments duration 49 days among QC-concluded records. Major comments concern the submitted results record, not trial quality, validity, or legal compliance; sponsor-class shares are descriptive and composition-unadjusted, not a ranking; the submission-year rise (65.85% in 2020 to 78.26% in 2023) is descriptive only, cause unidentified.

- **[copd-prompt-ladder](copd-prompt-ladder/)** — **Preliminary** · NHANES 2013–2018
  Same people (n=16,990): two prompts label 6.91% (SE 0.32), three
  prompts 8.34% (0.38), increment +1.43pp (0.13), concentrated in older
  ever-smokers. Era contrast to the combined prompt is period-confounded
  descriptive only. Bounded census: 11/21 spanning papers pool across
  the prompt change with availability unstated.

- **[cervical-hpv-interval](cervical-hpv-interval/)** — **Preliminary** · Self-collected hrHPV interval pool (2026-12-30)
  Self-collected hrHPV repeat interval q3y (ACS 2025, Enduring Consensus 2025, ACOG 2026 conditional) vs q5y (USPSTF Dec 2024 draft, not final; HRSA/WPSI by framework placement, effective plan years 2027, with a not-more-than-once-every-3-years floor so q3y is within covered frequency) implies 1.67x steady-state annual test volume. Hysterectomy-excluded pool women 30-65 = 63.8M (SE 4.3M, NHANES Aug 2021-Aug 2023); 100%-uptake ceiling 12.8M/yr q5y vs 21.3M/yr q3y, difference +8.5M/yr (+67%, ceiling only, not a forecast); realistic-share scenarios +0.6/+1.6/+2.4M/yr at 10/25/37.4% self-collection share (illustrative, mixed denominators stated). Payer criteria found are q5y or silent (documents, not covered lives). Not a safety claim; neither interval recommended here.

- **[colchicine-label-pool](colchicine-label-pool/)** — **Preliminary** · NHANES 2017–Mar2020 (2021–23 replication), US adults ≥20
  Even reading Lodoco's undefined "multiple risk factors" as ≥3 of 5, the label potential pool is 53.1M, 58.5% primary-prevention label-only (rung-specific; 25.7% at ≥4), vs 15.9M CAD pool (guideline-eligible upper bound; 2.41× vs ASCVD pool); payers split 14/25 retain the multiple-RF arm, 0/25 state a numeric count. Potential pools only — not eligible, prescribed, covered, or expected to benefit; ≥2/101.0M is maximum sensitivity only.

- **[dpq-mode-break-uptake](dpq-mode-break-uptake/)** — **Preliminary** · NHANES PHQ-9 CAPI-to-ACASI mode break: literature uptake census + prevalence recomputation
  9/16 codable items naive-unstated (56.3% floor; 9/12 = 75.0% classifiable), 3 acknowledged-only (top outlets bury it in Methods/supplement), 0 harmonised, 4 abstract-only not counted as misuse; PHQ-9 >=10 age 18+ 8.54% (2017-Mar 2020) -> 12.64% (Aug 2021-Aug 2023). Non-identification inseparable: mode, pandemic period, response collapse and eligibility changed together; no causal mode or pandemic effect claimed. Targeted census, not field-wide rate.

- **[cephalosporin-10pct-persistence](cephalosporin-10pct-persistence/)** — **Preliminary** · Cephalosporin label "up to 10%" cross-hypersensitivity figure census (snapshot 2026-12-30)
  312/388 US prescription cephalosporin label documents (SPLs effective 2024-01-01 to 2026-12-30, openFDA snapshot 2026-12-30) carry the 'up to 10%' penicillin cross-hypersensitivity sentence, but the split is by ingredient template: 9/19 ingredients at 100% of documents, 2 partial, 8 at 0% with hypersensitivity caution retained and no number; no document states an alternative figure and none is silent. Dissimilar/unique-R1 carriers 119/121 documents (original-packager 54/56); identical-R1 aminocephalosporins 190/190, where the critique is the undifferentiated 'history of' framing, not the number alone. Documents, not drugs, prescriptions, or patients (cephalexin alone 140/388 documents); presence is not proof of regulatory error or noncompliance, absence of the number with caution retained is not a safety gap; zeros are 2024-floor-bound (older cefuroxime/ceftriaxone documents carry the figure). Not clinical guidance.

- **[brfss-missing-state-pooled-trend-artifact](brfss-missing-state-pooled-trend-artifact/)** — **Preliminary** · BRFSS pooled national trends when states drop out (2021–2025, 25 crude indicators)
  When CA/MS/NV (13.62% of 2024 weighted adults) were missing in 2025, naive pooled vs balanced-panel 2024→2025 trends differed by median 0.209 pp, max 2.890 pp, with 4/25 sign flips counting only trends >0.05 pp in both (8/25 on sign alone). Episodic and California-driven; pooled population-weighted estimates only — a crude state-median construction's artifact was 0.062 pp median. A mirrored CDC program obesity series (33.1→33.5%) numerically matches naive pooled crude values only, construction unverified. Independent rerun exact.

- **[circor-age-group-version-revision](circor-age-group-version-revision/)** — **Preliminary** · CirCor DigiScope training set, PhysioNet v1.0.1→v1.0.2 (942 patients)
  Age group changed for 73/942 patients (7.7%; 8.4% of non-missing) — Infant→Child 65, Young Adult→Adolescent 7, Adolescent→Child 1, Young Adult 7→0 in the training set — while every other shared column was identical. Release notes mention only adding Outcome; the age change was unitemised, released in the Challenge's planned hiatus before the announced official-phase data update. Not an error or concealment claim; corrected height/weight medians favour v1.0.2 as a correction for the Infant→Child block. Independent rerun exact.

- **[falls-increased-risk-pool](falls-increased-risk-pool/)** — **Preliminary** · BRFSS 2023 + 2020, age ≥65 complete case: USPSTF history-or-mobility pool 42.05% vs history-only 27.49% (1.53×, 95% CI 1.51–1.55; 2020: 40.60% vs 26.86%, 1.51×, CI crosses 1.5). Severity strata (injurious 10.73%, recurrent 13.78%) are not eligibility definitions; original cross-construct span falsified and removed. 2023 KY/PA absent; weighted counts are participating-area complete-case counts, not US totals.

- **[alzheimer-bbm-gate](alzheimer-bbm-gate/)** — **Preliminary** · 20 era-current US payer documents / 7 template families accessed 2026-12-30 (documents and families are not covered lives; investigational is not a denial rate) · Alzheimer blood-biomarker confirmatory CSF/PET mandate 0/20, broad-conditional 1/20, narrow single-assay 10/20, investigational incl. 2 partial-named 9/20.

- **[ht-boxed-warning-lag](ht-boxed-warning-lag/)** — **Preliminary** · Menopausal HT boxed-warning lag census (labels in frame incl. repackagers, snapshot 2026-12-30; lag is not noncompliance)
  153/179 labels in a defined openFDA frame (85.5%, retrieved 2026-12-30) still contain 'probable dementia' in boxed_warning; vaginal 34/35, original-packager 63/86 (73.3%) vs repackager 90/93 (96.8%), original oral with application 21/21 (frame-selected: frame contains none of FDA's four clean oral named products, no progesterone-alone labels, no oral Premarin — do not quote oral figures as oral HT generally). MenoCost's daily denominator census already publishes the lag (60/82 excl. repackagers, 198/229 incl.); residue here is reproducible code/aggregates, packager/era/application/dedup splits, relocation anatomy, and DailyMed hand-validation. Lag is not noncompliance; labels, not products/prescriptions/patients; not clinical guidance.

- **[cms-clia-registry-currency](cms-clia-registry-currency/)** — **Preliminary** · CMS CLIA registry currency census (Q3 2026 file as published; tail/gradient; currency is not illegal testing, active-coded is not operating)
  In the CMS Q3 2026 file as published (quarter-end 2026-09-30), 918/299,345 active-coded records (0.31%) had expiration dates before quarter-end, 722 of them <=30 days past (lag-compatible majority; never quote 918 bare). Residue: 134 (0.045%) >90 days past, 47 >365, 22 >730; tail declined slowly 170/150/136/134 across four quarters; Compliance >90-day rate 56/15,237 (0.37%) about 15x Waiver 59/244,230 (0.024%), Registration highest 8/2,023 (0.40%); 16,144 (5.4%) published term >2y+31d (field semantics). QCOR hand-validation n=34 on 2026-12-30: 12 still expired, 8 already renewed, 14 gone — do not describe 134 as currently expired. Currency as published is not evidence of illegal testing or patient harm, and active-coded is not operating; QCOR is authoritative per laboratory.

- **[ctgov-p-only-analyses](ctgov-p-only-analyses/)** — **Preliminary** · ClinicalTrials.gov results-reporting completeness census, interventional trials first posted 2018-2025.
  50,001/145,564 (34.35%) of p-bearing analysis rows report neither an effect estimate nor a CI in the row (clean-broad 28.25%; 13.81% of trials have at least one such row; rows cluster within trials). P-only is expressly permitted for applicable clinical trials' primary/secondary required analyses under 42 CFR 11.48, in a broader census universe — a completeness/reader-burden gap, not evidence of non-compliance and not a sponsor quality ranking (standardized OTHER 49.21% vs INDUSTRY 23.52%, descriptive only, NA-phase parity). Most missing estimates are approximately reconstructible from arm data; exact rebuilds are a minority.

- **[nwss-wval](nwss-wval/)** — **Preliminary** · CDC NWSS open site-level file (atcp-73re, 603,133 site-weeks, 2022-2026, vintage 2026-12-29): influenza A / RSV WVAL is exactly 1.0 in 57.2% / 59.1% of pooled site-weeks (2026: 62.5% / 65.3%; not a hard floor), pinning the all-sites weekly median (not CDC's jurisdictional median) at 1.0 in ~2/3 of weeks since 2024, while the tail reaches 2.66e21 (RSV; 1.66e12 in the most recent week), so arithmetic/population-weighted means are unreadable as activity levels in tail weeks (weekly mean/median p90 61.1x flu / 32.4x RSV / 1.8x SARS-CoV-2 since 2024; state-week mean-vs-median category discordance 19.0%/32.6%/34.3%, of which >=2 categories 4.7%/12.3%/2.1% with SARS-CoV-2 as skew control). CDC's own median/category levels are not distorted (thresholds reproduce 603,133/603,133) - downstream re-use hazard only; live dashboards already guard the floor (FluFollower) and one state publishes a weighted average (Rhode Island, no distortion claimed); quantification, not discovery. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: nhsn-reporting-regimes (Preliminary; status does not transfer).

- **[lsss-monitor-first-band](lsss-monitor-first-band/)** — **Preliminary** · NHANES 2017–Mar 2020
  31.97±1.87M adults with combined hypertension (27.87±0.95%) pass narrow
  salt-substitute exclusions but take an ACE inhibitor/ARB — neither clearly
  included nor excluded by WHO, should-not-use per NICE, monitor-potassium
  gate per 2025 AHA/ACC; pool ratio 1.493x combined (2.123x diagnosed-only,
  1.028x exam-only — quote together; monitor is not exclude, nobody shown denied).

- **[brfss-fmd-threshold](brfss-fmd-threshold/)** — **Preliminary** · BRFSS pooled 2022-2024 (n=1,286,331 valid MENTHLTH; replication 2011-2024, n=6,127,447; design-weighted, Taylor SEs): frequent mental distress (>=14 mentally unhealthy days/30) is mostly three answers - {15, 20, 30} = 83.10% of survey-weighted FMD (SE 0.19pp), exactly 30 = 43.26% (SE 0.25); the 14-day cutoff sits in a valley (p14 0.81% vs p15 3.78%), so 14-vs-15 stability is largely mechanical (5.2% relative). Disparity headlines swing with threshold, direction flipping by grouping (crude ratios): education 1.37 (>=6d) to 2.48 (=30d), swing 1.80; income 2.50 to 5.53, swing 2.21 [2.03-2.40] conditional on reporting income (~1 in 5 no valid income group); age swing 0.61x opposite; sex 0.95x near-flat; swing partly algebra, sign flip is the finding. Heaping and the >=6 cutoff are prior art, credited; exactly-30 may be a real ceiling, no cutoff is the true one - report >=6/>=14/=30 side by side. Survey indicator, not a diagnosis. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: lung-screening-heaping, long-covid-harmonization (Preliminary; status does not transfer).

- **[diet-activity-documented-measured](diet-activity-documented-measured/)** — **Preliminary** · NHANES 2021–23
  Among 221.27M complete-case adults, USPSTF diet/activity risk-factor pool
  is 83.22% measured (184.14M) vs 48.54% documented (107.40M) — a 76.74M
  measured-but-undocumented band; 26-document payer census, diagnosis gate
  15/26 documents (not lives) on the intensive dietitian arm, brief
  counselling not claimed gated; Medicare G0446 receipt 1.5% (2025).

- **[leipzig-chd-ecg-concentration](leipzig-chd-ecg-concentration/)** — **Preliminary** · Leipzig CHD ECG concentration/label-age use-gate audit (PhysioNet v1.0.0; concentration is not dataset-invalid, not clinical guidance)
  In Leipzig Heart Center ECG-Database v1.0.0 (39 patients, 113,924 annotated beats), the top 5 patients — all children — contribute 61.5% of beats and 61.2% of recording time (effective patient count 12.0/39 by beats; top 5 are 72.8% of child beats); child/adult cohort is perfectly confounded with diagnosis family (SVT vs TOF), 9 of 13 beat labels with >=500 beats are child-only, and 95.3% of child beats sit in child-only labels (80.5% of all beats; 17 of 25 labels). In a structured census of early citing/using works (9 listed, 2 split-codable, no prevalence claim), the one codable classification study split by 2-second window and now states explicitly this was not subject-independent and may be optimistic (Chen et al. v1 already warned qualitatively about category concentration); one preprint split by patient in its cross-patient arm. Header durations total 1,107.02 min vs 1,075.85 claimed; child channel counts 18/19/20, not uniformly 19. Concentration/confounding is not dataset-invalid and nothing here is clinical guidance; unstated split is not misuse.

- **[maude-jan1-event-date-heap](maude-jan1-event-date-heap/)** — **Preliminary** · MAUDE Jan-1/first-of-month event-date heap census (reporting artifact, not fabrication; not a safety ranking, no incidence/causality)
  In openFDA device/event (MAUDE, snapshot last_updated 2026-12-09), date_of_event heaps on Jan 1 every year 2015-2025: 0.80-1.69% of dated records, 2.56-5.63x the median day (pooled 189,661/17,378,935 = 1.09%); only date_of_event heaps on Jan 1 (received/report/manufacturer fields 0.01-0.60x). The Jan-1 slice is disproportionately death-coded (1.732% vs 0.595% pooled) and long-lag (median lag 259d vs 28d for Jun 15), but product-code standardization shows the death-coded enrichment is compositional at the Jan-1 mix (expected 3,280 vs 3,284 observed, ratio 1.00; MH OR 1.03) — within product code Jan-1 records are not generally more death-coded, and this is not a device/manufacturer safety ranking. Heap is not fabrication; MAUDE cannot support incidence or causality. Full-text census: 0/3 stated event-date users in a convenience census mention heap handling.

- **[agq030-hay-fever-splice-uptake](agq030-hay-fever-splice-uptake/)** — **Preliminary** · NHANES AGQ030 hay-fever gate/wording splice: recomputation + literature uptake census
  AGQ030 asked of ever-hay-fever only 2005-06 (59.29% among yes/no respondents / 5.99% counting not-asked as not-yes), all age 1+ 2007-12 (14.44-16.80%), current-asthma only 2013-18 (24.50-32.68% / 2.16-3.06%), all age 1+ with told-diagnosis wording 2021-23 (17.98%); purposive census 15 codable (floor met exactly), naive 9/9 classifiable (Wilson 95% CI 70.1-100%; 60.0% of codable), 0 harmonised, 0 acknowledged-only, 6 unstated not counted as misuse, no naive trend receipt; neither coding is a hay-fever trend.

- **[single-dose-vial-discard-statement](single-dose-vial-discard-statement/)** — **Preliminary** · FDA label documents, single-dose vials
  191/1,923 (9.9%) Rx original-packager label documents eff. 2024-2026 presenting a single-dose vial carry no discard/single-use instruction in core fields, MedGuide, or PDP transcription (whole-label floor 9.0%; SDV-only 9.1%). Discordance with FDA Oct 2018 nonbinding guidance only, not noncompliance. Documents, not drugs/vials/patients; carton-image spot-check owed. Not clinical guidance.

- **[sulfonamide-cross-allergy-discordance](sulfonamide-cross-allergy-discordance/)** — **Preliminary** · FDA label documents, non-antibiotic sulfonamides
  Deduped census eff. 2024-2026, original-packager stratum: loop diuretics furosemide 24/33 and bumetanide 22/23 warn while torsemide 0/5 is silent; celecoxib 31/31 and acetazolamide 33/33 contraindication-grade vs sumatriptan 0/29 silent. Updates Ghimire 2013, not a discovery claim. Documents, not drugs/patients; thin denominators flagged; SCAR carve-out, allergist adjudication owed. Not clinical guidance, no rechallenge advice.

- **[ira-did-fragility](ira-did-fragility/)** — **Preliminary** · NHIS 2021-2025 replication audit
  Comparator reproduces exactly; treated sample (n=1,454) not recovered, supplement eMethods unretrieved — no estimate is the paper's exact spec, not a refutation. Treated rebound 2025 (B 7.29→9.67%) vs comparator 6.85→7.12%; 2025-only DiDs attenuated, CIs include 0; pooled A -3.15 [-6.14,-0.15] = treated -0.71 + comparator +2.43pp.

- **[ctgov-multicenter-title-locations](ctgov-multicenter-title-locations/)** — **Preliminary** · ClinicalTrials.gov title-vs-location-list discordance census, completed interventional trials starting 2020-2025, snapshot 2026-12-30.
  1,289/4,511 (28.57%) of completed interventional trials starting 2020-2025 with a multicenter title (four captured spellings) list ≤1 location at the 2026-12-30 snapshot; multicenter-titled trials are 6.05% of the completed population and the flagged 1,289 are 1.73% of it, so the conditional denominator must travel with the headline. Discordance between two record fields only — it does not show which field is wrong (title overclaim vs location-list under-listing unresolved; two independent hand codings n=150 each found explicit multiple-site text in 15.07% weighted / 16.00% of sampled flagged records, a floor not a bound). Concentrated without posted results (37.29% vs 6.94% with results; association, confounded). Never false multicenter claims, non-compliance, or sponsor misconduct. Independent rerun exact; attacker 20.5/30.

- **[lactose-galactose-warning](lactose-galactose-warning/)** — **Preliminary** · EMA zero-threshold galactose warning text vs US oral label documents listing lactose (openFDA census)
  Among 2,864 modern (effective 2024-2026) original-packager US prescription oral label documents whose description lists lactose (lactulose-active excluded; documents, not drugs or patients), 38 (1.3%) mention galactose in warnings/contraindications/precautions and 18 (0.6%, hand-adjudicated) state a lactose amount. For the rare hereditary conditions the EU annex names at zero threshold (galactose intolerance, total lactase deficiency, glucose-galactose malabsorption; not common lactose intolerance), US labeling usually neither warns nor states the dose. No US mandate found (search-bounded; >5 g/day antacid milk-allergy statement excepted), so absence is not noncompliance. No metabolic adjudication has been done; clinical significance at real doses is unjudged.

- **[aqi-breakpoint-restatement](aqi-breakpoint-restatement/)** — **Preliminary** · 15.08% of 177,542 monitored PM2.5 county-days in 2019 (15.97% of 200,832 in 2023) change AQI category under EPA's documented 2024 breakpoints applied to history; 18.66%/18.74% of population-weighted person-days. Documented mechanism, labels not concentrations, orange USG boundary unmoved, monitored counties only; four-pollutant variant 12.79%/13.39% on PM county-days. Not an EPA-error or air-quality-trend claim.

- **[polysorbate-vaccine-own-naming](polysorbate-vaccine-own-naming/)** — **Preliminary** · Polysorbate own-naming in warning sections of US vaccine label documents (DailyMed frame census)
  In a DailyMed name-search frame of 57 original-packager US vaccine label documents (54 brands; documents, not doses or patients), the 25 polysorbate-containing documents never name polysorbate in Contraindications/Warnings/Precautions (0/25) - but 22/25 carry generic any-component allergy language in those sections and 22/25 state the polysorbate amount elsewhere, while yeast (5/25) and neomycin (4/25) are own-named in the same sections. Against EU zero-threshold parenteral policy text (2024 annex entry, phased implementation) this is a naming-placement asymmetry only: no US own-naming mandate found (search-bounded; 21 CFR 610.61 can be met via the enclosed circular), so it is not noncompliance. No allergist adjudication has been done.

- **[epa-sdwis-join-multiplicity](epa-sdwis-join-multiplicity/)** — **Preliminary** · EPA SDWIS/ECHO drinking-water violations file, 2026Q3 vintage (15,550,611 rows)
  The file is a violation × enforcement join: counting rows overstates unique (PWSID, VIOLATION_ID) violations 2.87× (5,417,898 unique; 1,005,694 blank-VIOLATION_ID enforcement-only rows), unevenly by state (1.18×–5.25×), category and era; state rankings shift up to 15 places. Join artifact, not EPA miscounting; among codable published reuse deduplication is the norm. Independent rerun exact.

- **[wuenic-mcv-dropout](wuenic-mcv-dropout/)** — **Preliminary** · Same-year MCV1-MCV2 "dropout" in WUENIC, 2015–2024 (1,771 country-years)
  MCV2 > MCV1 (negative dropout) in 12.0% of country-years — 27.6% where MCV2 is scheduled at age ≥6 vs 6.0% at ≤2y, and 6.0% birth-weighted. Schedule-age/cohort artifact, not coverage error; mechanism already stated by Peck 2019/Yilmaz 2026, quantified here with rankings/threshold consequences. Census: 0/7 assessable papers discuss negatives, 3/8 print them uncommented. Independent rerun exact.

- **[paq-domain-format-splice](paq-domain-format-splice/)** — **Preliminary** · NHANES PAQ domain+format splice census and quantified sign-flip contrast, adults ≥18, 2017–2023.
  NHANES adult activity changed construct Aug 2021–Aug 2023 (GPAQ work+transport+leisure, typical week, ≥10-min bouts → leisure-only NHIS-style frequency×minutes, no bout rule). Meeting ≥150 moderate-equivalent min/week, adults ≥18, interview-weighted: all-domain 2017–18 67.39% (n=5,804) → leisure-only new-format 2021–23 54.75% (n=8,031) is a naive −12.64pp splice, while leisure-restricted both eras 38.11% (n=5,846) → 54.75% is +16.64pp and format-inconsistent; neither contrast estimates true behaviour change — the trend sign is construct-chosen. Search-derived census of papers pooling across the break: 21 codable, 16 classifiable, naive 7/16 = 43.8% of classifiable (33.3% of codable), harmonised 7, acknowledged-only 2, unstated 5 (unstated ≠ misuse); original 16 second-coded 15/16 agreement. Independent fresh-CDC rerun exact pre-2021, headline under missing-excluded handling; reproduce FULL. Attacker 20/30 conditional. No first/priority claim; Whitfield/NHIS/Kaggle prior art credited.

- **[medrxiv-linkage-decay](medrxiv-linkage-decay/)** — **Preliminary** · medRxiv API pull 2026-12-30
  Published field 70.9% (2021) vs 41.0% (2023) is a registry-field gap, not conversion. Detectably-in-journals among API-unpublished 30.0% (90/300, 2023) vs 5.3% (16/300, 2021); sensitivity-adjusted ≈62% vs ≈73% (unequal follow-up); linkage about half to two-thirds of raw gap (point ≈63%, fresh-seed rerun ≈51%, no CI for share).

- **[places-access2-county-crude](places-access2-county-crude/)** — **Preliminary** · CDC PLACES 2022–2025 releases
  County uninsured (ACCESS2) crude sits 3.149 pp below age-adjusted in
  the 2024 release only (vs about −0.53 to −0.66 pp in the other three
  releases checked; unweighted county means, cause not established;
  place/tract/ZCTA normal as far as checked).

- **[arthritis-type-code-swap](arthritis-type-code-swap/)** — **Preliminary** · NHANES arthritis-type code-swap trap, stated-definition census and signature audit, 2009–2012 splice.
  NHANES arthritis type reversed codes in 2011 (pre-2011 1=RA/2=OA; 2011+ 1=OA/2=RA, order flip and longer OA label bundled). Naive code-1 adult share 3.85% (2009–10) → 11.34% (2011–12) is manufactured; harmonised RA flat 3.85% → 3.62%; harmonised OA age-adjusted 9.26% → 12.03% as don't-know falls 8.40% → 5.90%, so OA change is bounded +0.27 to +2.77pp, not a point trend. Census of 32 codable papers pooling across 2011: stated definitions naive 15, harmonised 1, acknowledged-only 2, unstated 14 — 15/16 classifiable (93.8%) naive as stated in a variable-naming-enriched frame, not misuse prevalence, unstated ≠ misuse. Signature audit of the 15 naive-stated papers: 1 proven implemented swap (exact count match), 5 lean swap including one 3-paper duplicate cohort, 5 strong correct, 2 lean correct, 2 indeterminate — implemented range 1–6/15 papers, correct majority, harm minority but real. Dual-coding 32/32 (blind imperfect, disclosed); fresh-download rerun MATCH headline cells. Attacker 22/30 with evidenced flips. No discovery claim; CDC footnote/Foster/Fu prior art credited.

- **[svi-zero-tie-percentile-floor](svi-zero-tie-percentile-floor/)** — **Preliminary** · CDC SVI 2022 (ACS 2018–2022)
  46.20% of ranked tracts sit at percentile 0 for published
  EP_MOBILE = 0.0%; under the zero-groups-only midrank counterfactual
  (not a correction) 4,545 of 83,342 tracts change overall quartile.
  Re-use audit only, not a CDC error claim.

- **[ctgov-outcome-tier-not-posted](ctgov-outcome-tier-not-posted/)** — **Preliminary** · NOT_POSTED outcome shells by tier in 76,903 interventional trials with posted results; stale no-anticipated-date secondary leg.
  Headline is the stale secondary leg: 3,984 NOT_POSTED secondary outcomes (0.90% of 441,049 secondary outcomes, 34.5% of secondary shells, 1,078 trials = 1.40%) in completed trials with results first posted pre-2024 and no anticipated posting date. Tier shell rates: primary 341/174,881 = 0.20%, secondary 11,541/441,049 = 2.62%, other pre-specified 7,763/28,954 = 26.81% (optional reporting, context only). Legs A+C+D+D2 = 52.4% are prestated-rule exclusions. Hand-coding of the 4,405 completed/pre-2024 stale pool (including dated shells, not leg E alone): unexplained 146/160 = 91.3%, second-coder replication 110/120 = 91.7%. NOT_POSTED does not show suppression, non-compliance, switching, or never-collected; applicability not determined, no compliance rate follows. Independent fresh-download rerun MATCH exact headline cells; attacker 20/30 headline-conditional. No first/priority claim; PRS operational use credited.

- **[statin-pregnancy-contraindication-persistence](statin-pregnancy-contraindication-persistence/)** — **Preliminary** · FDA-label census: pregnancy contraindication persistence after the 2021 removal request, decomposed by packager structure, formulation, and NDC-listed status
  195/747 single-ingredient statin label documents (openFDA snapshot 2026-12-29; 195/743 content-bearing) still list pregnancy in Contraindications ~5.5 years after FDA *requested* removal (2021-07-20, no deadline stated in the Drug Safety Communication; FDA still advises most pregnant patients to stop) — label-text persistence, never noncompliance: 184/195 are structurally repackager/relabeler documents (11 original-packager; 37 normalized whole-Contraindications texts; 35 ANDA numbers), and lovastatin tablets (55/55 documents, 70/70 NDC-listed product rows) and fluvastatin capsules (7/7, 9/9) have no updated immediate-release document in the census, while extended-release counterparts updated (Altoprev ER marketing ended 2025-11-30). "Listed" = NDC-Directory-listed 2026-12-30, not dispensing volume.

- **[step-therapy-exception-denials](step-therapy-exception-denials/)** — **Preliminary** · Regulator-published denominated counts of step-therapy exception requests under shall-grant statutes (Virginia executive summary, Massachusetts draft), plus a coded 21-state census subset.
  Virginia HD10 2026 executive summary (2023-2025 pooled, exact denominator not stated, >100,000 requests): 33,722 denied, about 31% across surveyed specialties; 1,473 appealed (4.37% of denied), 750 reversed (50.9% of appeals). Massachusetts DRAFT Oct 2026 (accepted as final Oct 9 but still labeled DRAFT; 14 carriers, non-uniform definition): 2024 22,240/64,972 not authorized (34.2%), appeals 5.7%; 2025 39,586/111,148 (35.6%), appeals 11.0%, 42.8% medical/surgical authorized on appeal as reported. Combined count only with period decomposition (VA 2023-2025 + MA 2024 + MA 2025 = 95,548 denied/not-authorized requests); no pooled rate, requests not patients, state-regulated fully-insured only (Virginia scope inference), replication directional only. Coded 21-state subset (11 template families; California may-include, Connecticut boundary, some codings unresolved): annual exception reporting coded yes only Kentucky and Massachusetts; Virginia was a one-off data call; no third denominated state aggregate found 2026-12-30. Aggregates cannot prove statutory non-compliance (no denial-reason/timeliness coding). Independent rerun MATCH; attacker 20/30 conditional at documents-not-lives cap. Audit/synthesis, no discovery claim; regulators and Aimed Alliance credited.

- **[vaccine-syncope-observation](vaccine-syncope-observation/)** — **Preliminary** · US vaccine labels vs VISs vs standing-order templates: syncope naming vs timed 15-minute observation instruction, 2026-12-30 census.
  Three-document divergence, Preliminary, US only, 2026-12-30 snapshot: marketed-sensitivity label documents named syncope 55/72 (47 warnings-template, 8 postmarketing-only) but timed 15-minute observation instruction 1/72 (Gardasil 9, FDA-requested Merck text 2009); 54/55 named without timed, most carrying untimed 'procedures should be in place' template (10 labeler names — template effective-n, not independent omissions). Adolescent platform 9/9 named, 1/9 timed; broad youth sensitivity 27/29, 1/29. Current VISs 28/34 faint-named, 0/34 timed (present through 2018 editions, absent 2019 onward checked). Immunize.org standing-order templates checked 8/8 carry timed sentence verbatim. ACIP 'should consider' external standard, CDC guidance quoted separately, no generally applicable FDA mandate found; absence is not noncompliance or harm; documents are not practice. Independent rerun MATCH; attacker 20/30 after evidenced flip conditions (documents-only ceiling). No first/discovery claim; 2009 only-HPV-label prior art credited.

- **[noaa-storm-events-join-deletion](noaa-storm-events-join-deletion/)** — **Preliminary** · NOAA/NCEI Storm Events bulk files, 17 sampled years
  Inner join of details to locations retains 21.4% of recorded deaths
  pooled over 13 sampled years 2007–2025 (9.6% distinct in 2024;
  32.4% if summed after joining); heat 34.2% of pooled deaths, 0.0%
  location coverage. Join/grain use-gate, not NOAA miscounting;
  era break bracketed 2005→2007 (2006 locations anomalous).

- **[ctgov-lead-sponsor-name-fragmentation](ctgov-lead-sponsor-name-fragmentation/)** — **Preliminary** · historical lead-sponsor name fragmentation, no public sponsor entity identifier
  All-time raw-name grouping splits the Novartis corporate group ("Novartis Pharmaceuticals" 2,735 + "Novartis" 714 = 3,449 named-fragment subtotal, largest fragment 79.3% of that subtotal and at most 75.0% of the 3,646 search universe) because ClinicalTrials.gov has no public registry/AACT sponsor entity identifier (name + agency class only; canonical IDs are proprietary downstream) — historical scope inseparable: fragment share 51.8% of dated starts before 2010, 2.1% in 2024, 0% in 2025–26, within-2024 control flat (8,562 raw vs about 8,552–8,556 normalized distinct names, industry top-12 identical), known/vendor-solved problem, subsidiary/historical rollups are labelled analyst choices in a sensitivity table (never same-legal-entity claims), 53,398 distinct raw names is context (mostly legitimately distinct sponsors), and the live consequence is a disclosed-design blog league table splitting the two Novartis names (ConductScience ranks 5/13 by total trials).

- **[alternative-funding-program-erisa-split](alternative-funding-program-erisa-split/)** — **Preliminary** · Alternative funding programs (not alpha-fetoprotein): 23-document census, enacted alter-terms laws vs self-funded ERISA split, Vanderbilt access receipt variants, 2026-12-30.
  Preliminary, 2026-12-30, documents and employer counts are not covered lives: enacted alter-terms prohibitions in Indiana (PBM-only, IC 27-1-24.5-27.7(e)), Maryland (terminates 2029-07-01), and New Jersey (self-insured excluded) — none names AFPs, scopes differ — plus Texas AG advisory KP-0555 (non-ERISA, assumed facts) constrain AFP-style coverage alteration only in state-regulated insurance/PBM conduct, not self-funded ERISA plan design (67% of covered workers in self-funded plans, worker share not lives). Vanderbilt receipt, two unreconciled variants never averaged or ranged: cohort 260/500 access 83% vs 95%, median 32 vs 8 days (trade-press); poster 299/547 access 86% vs 97%, median 33 vs 9 days; association not causation, no adjusted estimates, not peer-reviewed full text. AFP exposure in lives unknown; 8-14M figures are illustrative scenarios, not bounds. Attacker 20/30 conditional (documents/respondents-not-lives cap); claims fixes applied in publish lane including Indiana/Maryland enacted-text correction. No first/discovery claim; mechanism, receipt, and state census prior art credited.

- **[physionet-records-index-integrity](physionet-records-index-integrity/)** — **Preliminary** · platform-wide RECORDS-vs-SHA256SUMS census
  149 of 324 API dua=false latest-version projects ship top-level RECORDS (339,086 entries, 2026-12-30): 15,421 duplicate-extra entries in 3 projects (grabmyo lists all 15,351 records twice) and 6,489 hard-unresolved entries in 8 projects excluding the credited PTB-XL fused line (6,490/9 incl.); most hard entries have a shipped counterpart under a different path, at least 140 have none. Index integrity only — not data invalidity, no priority claim.

- **[fertility-preservation-mandate-reach](fertility-preservation-mandate-reach/)** — **Preliminary** · JCO 2026 cohort + Dec 2026 statute census
  Mandate-eligible 165/903 (18.3%) at one CA center; insurers
  inaccurately reported no FP coverage in 42/149 assessable eligible
  (28.2%, misreporting not denial). Modeled eligibility ~27% generic
  mandate state, ~11-16% national; eligibility is not coverage,
  voluntary self-insured coverage unmeasured but bounded.

- **[esc-2024-bp-labels-us-nhanes](esc-2024-bp-labels-us-nhanes/)** — **Preliminary** · NHANES 2021-2023 single-visit label census
  NHANES 2021-2023 adults 20+, single-visit BP: ESC 2024 elevated 57.24%, US-normal-but-ESC-elevated slice 20.59pp, drug-consideration single-visit scenario range 2.30-15.65pp (before confirmation/lifestyle) - a label census, not treatment need or hypertension prevalence.

- **[cdc-cdi-snapshot-splice](cdc-cdi-snapshot-splice/)** — **Preliminary** · CDC CDI Socrata table hksd-2xuw per-year indicator-universe census, 2015-2023, snapshot retrieved 2026-12-30.
  Snapshot splice, Preliminary, 2026-12-30 retrieval: CDC CDI table hksd-2xuw (398,793 rows, 108 questions/19 topics in-table; CDC descriptions conflict at 115 indicators and 113 measures/21 topics, unresolved) contains a different indicator set each year — 2015-2017 only 7 cancer questions/1 topic, 2019 85 questions/18 topics, 2023 48 questions/14 topics with no NVSS-source rows (also absent 2015-2018); missing values (null DataValue) 16.4% to 35.1%; OVERALL stratum only 9.6% of rows. All-rows year averages/state rankings are confounded by which indicators were loaded, in unknown proportion (no decomposition run) — not a health-change estimate. Not a CDC error claim: source cycles explain the splice and CDC 2024 refresh paper warns to exercise caution comparing same-indicator estimates over time, but no per-year universe table is published. Uptake census 9 codable public re-uses (convenience sample, older extracts/vintages): naive pooling 3/9, restrict 6/9 (one restrict item no recorded URL; dropping it 3/8); unstated uncodable, not misuse. Independent fresh rerun MATCH exact; attacker 21/30 conditional. No priority claim.

- **[heart-stroke-atlas-county-rate-availability](heart-stroke-atlas-county-rate-availability/)** — **Preliminary** · CDC Atlas 2022-24 county availability census
  CDC Atlas 2022-24, adults 35+, 3,142 counties (50+DC): heart county rate exists for 99.4% of counties (White) vs 3.1% (NHPI), but all-age population coverage (matched 50+DC counties, territories excluded) is >=97% for Black/Hispanic/Asian vs 61.1% NHPI / 75.2% AIAN - an availability census, not a mortality disparity.

- **[ctgov-cluster-stepped-wedge-nofield](ctgov-cluster-stepped-wedge-nofield/)** — **Preliminary** — No structured allocation/model/masking/purpose value encodes cluster-randomized or stepped-wedge design (WHO TRDS v1.3.1 item 15 has no unit-of-randomization item); phrase cohort anyN 5,017 cluster / 1,143 stepped-wedge is a floor, not a census. Brief titles name the design in 3.6% / 2.4% of anyN; brief-title + official-title + brief-summary + detailed-description (any4) misses 9.4% / 18.6% of anyN, design-model description largest missed source beyond any4. Absence by data-set design, not sponsor non-compliance; missing-code problem named in 2017; no BriefTitle-only victim cohort found; single AI coder hand checks (human coder owed).

- **[benzoyl-peroxide-otc-hypersensitivity](benzoyl-peroxide-otc-hypersensitivity/)** — **Preliminary** · FDA labels / OTC monograph
  Monograph-text lag, not manufacturer noncompliance: OTC benzoyl peroxide documents (eff. 2024-2026, original packager, 2026-12-30) allergic 6/174 (only 2 serious-symptom), hypersensitivity 0/174, optional FDA-encouraged sensitivity-test 31/174; salicylic companion same pattern (15/612, 0/612, 86/612); DailyMed relocation rescue 0/40; trigger ingredient undetermined; documents not patients.

- **[hctz-nmsc-label-lag](hctz-nmsc-label-lag/)** — **Preliminary** · FDA labels / safety-label propagation
  NMSC language absent 6/119 (5.0%) content-bearing original-packager Rx oral HCTZ documents (eff. 2024-2026, 2026-12-30): metoprolol tartrate/HCTZ 4/4 absent (one template family, 4 manufacturers/ANDAs), losartan/HCTZ 1/14, single-agent 1/16, bisoprolol/HCTZ 0/8; DailyMed rescue 0/6; absence not proof of noncompliance (per-ANDA records not retrievable); documents not patients.

- **[levothyroxine-biotin-lag](levothyroxine-biotin-lag/)** — **Preliminary** · openFDA original-packager levothyroxine label documents effective 2024-2026, snapshot 2026-12-29; application/RLD decomposition.
  Preliminary: biotin stop-before-thyroid-testing instruction (Synthroid NDA-021402 SUPPL-38, 2024-02-20) present in 6/17 oral levothyroxine label documents — ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral brands in frame 0/5 (0/3 sponsors), Synthroid 1/1; 5/13 distinct applications. DailyMed full-SPL rescue 0/11 absent; all listed/finished, listed is not dispensing. Sensitivities: Levo-T SUPPL-28 approved 2026-05-04 reclassification 7/17; discontinued-ANDA exclusion 5/16. Documents are not products, prescriptions, or patients; absence is not noncompliance — no FDA class-wide deadline retrieved, other brands hold own NDAs. EMA 2022 class action predates Synthroid supplement. Independent rerun MATCH exact; claims fixes applied; attacker 16/30 as packaged, evidenced flips (dedup reframe, DailyMed 0/11, marketed join, RLD/deadline freeze) to 20/30. AI-assisted, not peer reviewed, not clinical guidance; 2-day figure is the label's, not validated.

- **[ctgov-arm-title-join-cost](ctgov-arm-title-join-cost/)** — **Preliminary** · Registry-structure / join-cost census: protocol arm titles vs participant-flow group titles, positional-join exposure.
  In 80,410 ClinicalTrials.gov trials with posted results and both protocol arms and participant-flow groups (2026-12-30 snapshot), arm title sets matched flow title sets exactly in 36.5% as written and 60.5% after case/punctuation/spacing normalization; normalized-exact or same-count fuzzy (word-overlap ≥0.5) still left 25,607 (31.8%) unjoined by that procedure, including all 10,904 different-count trials where regrouping may be legitimate — failure of the stated procedure, not proof arms cannot be joined, and join-cost/missing-identifier only, never sponsor error or non-compliance. Set-exact-but-reordered trials (2,097; 4.3% of 48,672 set-exact same-count) would be misassigned by a positional join; modeled positional-join exposure ~7,826 (9.7%) using pooled AI-coded MATERIAL share 55/200 same-count mismatches (AI-vs-rule, same-count kappa 0.655, human second coder owed, MATERIAL includes title-indeterminable). No peer-reviewed wrong published number demonstrated; title inconsistency previously documented (Shi & Du 2024; Yazdani et al. 2025), census quantification search-bounded.

- **[brfss-scd-wording-break](brfss-scd-wording-break/)** — **Preliminary** · BRFSS subjective cognitive decline module, 2019–2025 (main + split-sample version files)
  Adjacent balanced 2022→2023 (8 jurisdictions) 11.00%→17.67%, +6.68pp (SE 0.57), ratio 1.61; pooled era 2019–22 vs 2023–24 (39 jurisdictions) +5.79pp (0.22), ratio 1.53. Nine unchanged core items barely moved (placebo DiDs +5.88 to +7.48pp); dilution −8.51pp. Measurement break, not a surge — do not trend/pool across 2022→2023 without an era indicator; no universal bridge. Predicted by randomized split-sample; no discovery claim. Mirror lacks OH/OK/NY 2023; canonical CDC rerun owed before Settled.

- **[benzodiazepine-boxed-harmonization-lag](benzodiazepine-boxed-harmonization-lag/)** — **Preliminary** · FDA label documents, boxed-warning propagation
  Harmonized-2020 boxed text in 414/496 label documents for 11 core benzodiazepine generics (clobazam outside frame); residue 82/496 concentrated in repackager documents (77/370) vs original packagers (5/126), top-4 repackagers 62/82; dependence language elsewhere 81/82; documents not patients, absence not by itself named-holder noncompliance.

- **[methyl-salicylate-burn-warning](methyl-salicylate-burn-warning/)** — **Preliminary** · FDA OTC label documents, monograph-text lag
  122/332 OTC topical methyl salicylate label documents carry neither serious-burn language nor a heat prohibition; hand-adjudicated serious-burn naming 13/332, 12/251 in the high-concentration stratum; monograph M017 requires neither, so absence is not noncompliance; documents not users.

- **[encode-preferred-default-per-analysis](encode-preferred-default-per-analysis/)** — **Preliminary** · ENCODE portal metadata, released GRCh38 bed slice 2026-12-30
  Histone ChIP-seq 5,527 preferred files / 3,071 datasets (1.800x, 79.7% multi-file), TF 1.565x (mostly threshold-variant mixing), DNase 1.482x, GM DNase 2.000x, ATAC/eCLIP exactly 1.000x; per-analysis semantics, not an ENCODE miscount; bulk file-level filtering hazard only, no journal wrong number found.

- **[ctgov-masking-label-who-masked](ctgov-masking-label-who-masked/)** — **Preliminary** · ClinicalTrials.gov masking label vs who-masked census, December 30, 2026 snapshot
  SINGLE participant-masked 38.6% (27,919/72,248; outcomes assessor modal 47.6%); DOUBLE explicit no-participant 13.1% plus empty who list 9.7% (modern explicit 17.9% in 2024-2026). Legitimate count-of-roles semantics, not sponsor error; label-only uptake is one clean family plus two weakened, no explicit participant-blinded percentage receipt, projections cohort-checked; human second coder owed.

- **[salicylic-wart-diabetes-warning](salicylic-wart-diabetes-warning/)** — **Preliminary** · Preliminary census of 217 OTC salicylic-acid wart-remover label documents (openFDA, effective 2024-2026, original packager); AI-assisted, not peer reviewed.
  34/217 documents (15.7%) have no diabetes/circulation language anywhere in the openFDA document, 33/217 (15.2%) after DailyMed full-text rescue of 1/34; monograph eligibility not yet frozen per document, cartons unchecked, documents are not products/patients, absence is not proof of noncompliance.

- **[auq191-tinnitus-age-band-flip](auq191-tinnitus-age-band-flip/)** — **Preliminary** · NHANES questionnaire splice / literature uptake census
  AUQ191 asked ages 20-69 in 2015-16 (15.95%) and 16-19 & 70+ in 2017-18 (70+ 23.06%); naive cross-flip pooling splices disjoint bands (hypothetical fake trend +7.11pp), expanded second-coded census naive 17/18 retrieved classifiable, while the equal two-cycle pooled level 16.93% is barely biased by cancellation — trends/subgroups broken, pooled level not shown wrong.

- **[medqa-answer-key-imbalance](medqa-answer-key-imbalance/)** — **Preliminary** · Canonical MedQA USMLE answer-key census (aggregates only, no questions redistributed)
  USMLE 4-option key: test A27.7/B24.3/C27.2/D20.8 (n=1,273), train D23.4, dev D21.5, pooled D23.0 — a whole-dataset last-position deficit, worst in test (heterogeneity p=0.050); 5-option pooled E17.7, released files show order-preserving deletion contrary to Jin et al.'s stated shuffle (unresolved provenance discrepancy); canonical release verified 2026-12-30; no model evaluated and no published score shown wrong, frontier impact small and sign-dependent.

- **[cdc-art-diagnosis-cell-sparsity](cdc-art-diagnosis-cell-sparsity/)** — **Preliminary** · CDC Socrata Success Rates dataset and downstream use, plus historically documented consumer interface; current CDC web app diagnosis-filter exposure unverified and not claimed
  2023 own-eggs intended-retrieval headline question: no-diagnosis-filter age cells 76.9% plain percentages vs diagnosis-filtered cells 18.8% plain of 14,784 (461 clinics + National; 24.5% of reported; uterine 6.0% raw/9.2% reported vs male factor 40.5%/45.7%); 57.9% fraction-form denominator-under-20, by-design CDC suppression quantified not concealment; 2023 encoding splice (no-cycle 0.0 to N/A/blank, cycle_count dropped, data_value_num zero-share 76.3% to 0.6%) makes naive pooled parseable mean jump +10.1pp; no splice victim or misranking traced.

- **[tka-bmi40-cutoff-turned-away](tka-bmi40-cutoff-turned-away/)** — **Preliminary** · Preliminary audit/synthesis of BMI-40 total knee arthroplasty cutoff gates and denominated turned-away cohorts; synthesis-capped, not a novel discovery.
  Wilson 2022 (pre-guideline, single centre): 136/256 (53.1% of complete follow-up; 47.2% of 288 enrolled) neither underwent TKA nor became eligible within 2 years — not permanent denial — while 64/256 (25.0%) received TKA above BMI 40 anyway (variable enforcement); Springer 2019 hip+knee pooled corroborates low conversion (58/289, 20.1% operated) and is not pooled; survey/policy percentages count respondents/documents, not patients; waiting harm inferred, not measured.

- **[branded-formulary-rejections](branded-formulary-rejections/)** — **Preliminary** · pharmacy-counter rejections of single-source branded drugs (synthesis of Levy et al., JAMA 2026; no new data)
  Preliminary synthesis of Levy et al., JAMA 2026 (no new data): among 2,000,347 initial fill attempts for single-source branded drugs that were paid or formulary-rejected (Jan 2018-Sep 2024, IQVIA Formulary Impact Analyzer 10% person sample; other rejection reasons excluded from denominator), 32.0% were rejected at the pharmacy counter — 14.8% formulary exclusion and 17.2% utilization management, where prior authorization and step therapy are inseparable and a UM rejection usually reflects attempt-before-approval, not a refused authorization request. Within 90 days 48.4% of rejected attempts had no observed same-class (USC5) fill recorded (51.6% after exclusion; 45.7% after UM), and 15.5% of all 2,000,347 analytic attempts had no observed same-class fill within 90 days. No health outcomes were measured, and no observed same-class fill does not establish no treatment (different-class, cash/coupon/compounded, samples, out-of-database, and later fills unseen). Never quote as denied care or a PA-only/step-only rate; never pool with vendor 70% figure.

- **[otp-methadone-takehome-gate](otp-methadone-takehome-gate/)** — **Preliminary** · Preliminary synthesis/audit of methadone take-home receipt under the federal/state site-of-dispensing rule; synthesis-capped, not a novel discovery, not peer reviewed.
  US flexibility take-homes were 13.8% of person-days (total unsupervised 18.6%) among new intakes in 9 OTPs in 2020 and 12.6% of VOICES respondents received >=3 days' supply in 2023-24; US policy-era studies detected no mortality/retention increase (opioid use higher, 64.8% vs 51.1%); Canadian clinician-selected per-patient cohorts associate receipt with lower discontinuation — transport is analogy, no US benefit or lives claim.

- **[ada-diabetes-state-sheets](ada-diabetes-state-sheets/)** — **Preliminary** · ADA June 2026 state diabetes fact sheets (51 jurisdictions) versus their printed national total
  Preliminary, AI-assisted, not peer reviewed: ADA June 2026 state fact sheets (51 jurisdictions, extraction independently verified 51/51) sum to the printed national $412.9B within rounding ($413.25B total / $306.98B direct / $106.47B indirect), but printed indirect cost per diagnosed adult ranges $163 in New York (1.6% share) to $68,750 in Vermont (86.8%) versus about $3,200 nationally (25.7% share); 5 jurisdictions print under 10% indirect share, 9 over 40%, and 18 of 51 sit outside 0.5-2x the national rate, while the sorted indirect column matches sorted national-rate expectations within 0.80-1.51x — consistent with a mis-joined indirect-cost column, exact mechanism/permutation not claimed and intent not established. Same values persisted February 2025 to June 2026; traced use is North Dakota legislative testimony citing its sheet verbatim, with no fiscal calculation using a state total as an arithmetic input and no decision consequence shown. National total is not impugned; state indirect figures and affected state totals should not be quoted state by state until ADA explains or corrects them.

- **[cchd-mandate-reporting-gate](cchd-mandate-reporting-gate/)** — **Preliminary** · CCHD pulse-oximetry screening mandates: 2011-13 policy-form mortality DiD and five-state documented-receipt panel
  Preliminary, AI-assisted synthesis, not peer reviewed: early infant CCHD deaths fell 33.4% (95% CI 10.6-50.3) in 8 states with implemented mandatory screening by 2013 (Abouk JAMA 2017, policy form not per-newborn receipt); ~120/yr is a 2011-13-era extrapolation only (roughly 37-191/yr with CI), never present-tense and never mixed with the unverified ~152/yr absolute framing. Across five non-harmonised state reports documented receipt ranged 63.6% recomputed in Virginia 2022 (same-births hearing 97.7%, bloodspot 98.59%; true screened only bounded [63.6,95.8]%) to 97.1% in Pennsylvania 2023 — reporting gaps, not unscreened rates, and no national screened rate. No post-2013 deaths DiD replication was found in searches run 2026-12-30, and the national quality-indicator denominator was discontinued from April 2023 (NewSTEPs), so no present-day lives figure is supported.

- **[medically-tailored-meals-model-arithmetic-audit](medically-tailored-meals-model-arithmetic-audit/)** — **Preliminary** · Hager et al. JAMA Network Open 2022 national MTM model and Deng et al. 2025 reuse, costing/SE/uncertainty arithmetic only (distinct from generic weak-inputs critiques)
  Preliminary, AI-assisted, not peer reviewed: audit-only incoherence set in Hager et al. 2022 MTM national model (6,309,998 eligible; $38.7B saved, $24.8B cost, $13.6B net printed, $185.1B/10yr) — expenditure pool k=4, 0 RCT, printed SE 6.5 unattainable under IV-RE from supplement cells (recomputed -19.61%, SE 3.27; wider printed SE is conservative), two costing regimes ~419 vs ~315 implied meals/person vs stated 320 dose, five internal 1-year net values {$13.6B,$13.8B,$13.9B,$14.0B,$14.07B}, simulation widths matching independent per-stratum draws not a common effect draw, savings-only discounting pattern, and Deng 2025 identical 47%/19.7% points with supplement/erratum unverified. Triple conservatism may understate net and >97% cost-saving may hold at correct SE; this does not show MTMs do not work, inconsistency is not fraud, and no literal Medicaid §1115 formula reliance was traced in targeted searches (search-grade null; framing/advocacy plus same-team reuse only).

- **[cetirizine-levocetirizine-pruritus-warning-propagation](cetirizine-levocetirizine-pruritus-warning-propagation/)** — **Preliminary** · Preliminary census of exact standardized discontinuation-itching warning phrase in single-substance SPL label documents frozen 2026-12-30; documents not cartons/patients/sales; absence not noncompliance; not peer reviewed.
  In single-substance SPL documents frozen 2026-12-30 effective on/after 2026-09-01, exact warning present in 33/88 cetirizine OTC documents (applications any-present 12/23, all-present 8/23) and 1/17 levocetirizine OTC documents (applications any-present 1/5, 11/17 one application); levocetirizine Rx eff>=2026-01-01 12/17 (different date floor); documents, not cartons, patients, or sales; absence is not noncompliance (no dated OTC deadline identified, ANDA timing unverified).

- **[sepsis-gates-sep1-rory](sepsis-gates-sep1-rory/)** — **Preliminary** · Preliminary synthesis/audit of published aggregates: NY state protocol+reporting mandate (2013) vs federal SEP-1 all-or-none process measure (reporting from Oct 2015, VBP pay from FY2026); different eras, denominators, outcomes, never head-to-head.
  NY crude -1.4pp AND adjusted -3.2pp at Q10 only (Kahn, adults only, pediatric primary null); SEP-1 compliance 50% (2017) to 64% (2024) with ecological population mortality 52.5 to 52.4/100k and no lives estimand, no pooled effect (AIM 2025); Townsend 5.67->4.06pp stringent, shock null, never bare; headline windows zero patient overlap (2015-09-30 / 2015-10-01), deaths never summed; derived VBP swing 0.2875% of base DRG ($28,750/$10M, derived not observed, HAC zero). Preliminary, not peer reviewed.

- **[minoxidil-spl-citation-mismatch](minoxidil-spl-citation-mismatch/)** — **Preliminary** · OTC minoxidil SPL documents effective 2024-2026 in openFDA: cardiac stop-use cluster presence by cited marketing basis (ANDA/NDA vs M016/M032/505G(a)(3))
  Preliminary, AI-assisted, not peer reviewed: among 231 OTC minoxidil SPL documents effective 2024-2026 (openFDA vintage 2026-12-29), 38 lack the entire cardiac stop-use cluster (0/38 on every phrase, DailyMed rescue 0/38); headline intersection is 15 active-listed documents citing a monograph/505G(a)(3) basis that does not cover minoxidil (M016 9 + 505G(a)(3) 6 + M032 0, of 42 active monograph/505G-cited), plus 7 ANDA-cited and 4 no-application-number active residue documents. Documents not products/cartons/patients, cartons unchecked, listed does not mean shipped, absence is not noncompliance, no per-product unapproved assertion; never quote 142/149 vs 28/55 bare (indication-mix manufacture).

- **[michigan-prenatal-syphilis-repeat-screen](michigan-prenatal-syphilis-repeat-screen/)** — **Preliminary** · Michigan Medicaid deliveries 2017-2023 (211,289; continuously enrolled) repeat prenatal syphilis screening receipt joined to statewide synthetic-control congenital syphilis outcome, with US commercial-claims secular counter
  Preliminary, AI-assisted, not peer reviewed: in Michigan Medicaid deliveries, early-third-window (93-30 days pre-delivery, proxy not statutory concordance) syphilis screening rose 37.1% (2017) to 53.7% (2023) and both-window screening 30.1% to 45.0%, about the size of the US commercial multiple-test rise 28.8% to 43.9% (2017-2021, different definitions/payer, do not pool); about 5.1k more 2023 deliveries had an early-third screen than at 2017 rates (descriptive, deliveries not tests, not law-attributable), 46.3% still had none, gains smallest in Wayne County, early/ever screening fell, and statewide congenital syphilis showed no consistent reduction vs synthetic control 2020-2023 (+1.3% main model p=0.64; augmented log +19.2% p=0.02). Medicaid-only process joined ecologically to statewide outcome; treatment unmeasured; no CS cases averted shown.

- **[fluoroquinolone-aortic-warning-lag](fluoroquinolone-aortic-warning-lag/)** — **Preliminary** · Systemic (oral/intravenous) fluoroquinolone SPL documents in openFDA: presence of the 2018 FDA-required aortic aneurysm/dissection warning in warning fields, by document and application
  Preliminary, AI-assisted, not peer reviewed: eight years after FDA's 2018-12-20 Drug Safety Communication requiring an aortic aneurysm/dissection warning for systemic (oral/intravenous) fluoroquinolones, 215/252 systemic SPL documents carry it in warning fields (effective-2026 documents 114/120; any-section companion 217/252 and 115/120), and 39/41 applications (any-listed) have at least one document carrying it — the 2 all-absent applications are ANDA208682 moxifloxacin tablets (3/3 documents absent) and ANDA076126 ciprofloxacin tablets (15/15 absent; combined 18/18, DailyMed full-text rescue 0/18 for the pair), both with active finished-product listings (listed is not shipped). Documents are not cartons/prescriptions/patients, absence is not proven per-holder noncompliance, all 6 effective-2026 absent documents are not flagged original-packager; never quote the all-routes pooled count bare (ophthalmic/otic excluded by design) or the exact-phrase alias trap.

- **[croatia-cmm-budget-impact](croatia-cmm-budget-impact/)** — **Preliminary** · Recomputation of Mucalo et al., Healthcare 2022, pharmacist-led Comprehensive Medication Management (CMM) budget-impact model in Croatia (2022–2024), from its published aggregate inputs
  Preliminary, AI-assisted, not peer reviewed: in Mucalo et al. Healthcare 2022 (Croatia CMM model), Results-text savings €7,787,765.60 (abstract: €7,787,765) exceed the paper's own tables (€7,757,094) by €30,671.60, and Table 11 contains two reference-type substitutions (consistent with locked spreadsheet references; workbook not seen) — correcting only those, assuming Tables 5/6 inputs were intended, flips the modelled 3-year net from +€92,869 (+€0.67 per patient-year) to −€786,632 (−€5.69 per patient-year) over 138,308 patient-years (not unique patients), dominant in-model versus the discussion's 'not necessarily dominant… modest cost'. This is a model correction, not observed savings; affordability is unchanged either way, amounts are small, inconsistency is not fraud, no budget appropriation on the printed figure was traced, and authors/journal were not contacted.

- **[ketoconazole-monograph-citation-mismatch](ketoconazole-monograph-citation-mismatch/)** — **Preliminary** · Census of OTC ketoconazole SPL documents in openFDA effective 2024-2026 (entire OTC corpus) by cited marketing basis
  Preliminary, AI-assisted, not peer reviewed: of 25 OTC ketoconazole SPL documents effective 2024-2026 in openFDA (the entire OTC corpus), 19 documents (76.0% of documents) cite M005 (8), M032 (8), or 505G(a)(3) (3), none of which lists ketoconazole; M005+M032 alone are 16/25 documents. Comparator NDA020310 5 documents/1 labeler, no-application 1, ANDA 0. Documents, not products, cartons, patients, shipments, or sales; listed is not shipped; no individual product is asserted unapproved or noncompliant; no labeler contacted.

- **[dpd-boxed-warning-propagation](dpd-boxed-warning-propagation/)** — **Preliminary** · Listed SPL document census by application for capecitabine (oral) and IV fluorouracil separately, openFDA snapshot 2026-12-29, boxed DPD/DPYD-testing phrase
  Preliminary, AI-assisted, not peer reviewed: in the 2026-12-29 snapshot, about 15 months after the 2025-10-03 Xeloda supplement added boxed DPD/DPYD-testing language, 3 of 9 capecitabine ANDA applications with Prescription status, a listed SPL, and an active NDC listing list only pre-duty SPLs without the phrase — read as 2 plus Accord mechanism-unresolved (six supplements approved 2026-06-09 content unverified; ASHP reported Accord temporarily discontinued 2026-12-16), with MSN the one marketed-verified stale case and Teyro marketing unverified; 6 are applicant-hit (2 mixed). In the separate IV fluorouracil stratum under dated 505(o)(4) letters, 0 of 14 applications are all-miss. Strata never pooled; documents are not patients; listed is not shipped; absence is not noncompliance (no dated capecitabine deadline found); DailyMed rescue 0 of 18.

- **[nhanes-audiometry-age-band-flip](nhanes-audiometry-age-band-flip/)** — **Preliminary** · Audit of Mo et al. BMC Public Health 2024 pooled NHANES 1999-2018 hearing-loss headline against alternating examined age bands
  Preliminary, AI-assisted, not peer reviewed: Mo et al. (2024) pooled 19.1% hearing-loss headline (n=15,498) mixes five NHANES cycles examining ages 20-69 (14.2-15.6%) with three examining ages 70+ (64.5-79.9%); no cycle examined all adults 20+, so 19.1% is a disjoint-band mixture, not an adult prevalence, and pooled severity/subgroup increases do not estimate change in a fixed adult population. Mo disclosed the alternating bands; band-restricted cells are quotable (20-69: 15.6% to 14.9% crude endpoints, no clear change established; 70+: 79.9% to 64.5% across the 2017 instrument change). Sensitivity illustration only, not a corrected prevalence; no correction/critique found in sources searched 2026-12-30.

- **[gwas-catalog-plural-parameter-consumer-receipt](gwas-catalog-plural-parameter-consumer-receipt/)** — **Preliminary** · Audit of EBI GWAS Catalog plural show_child_traits parameter (silently ignored in tested endpoints/traits) and a pinned downstream script in openai/plugins that sends it by default
  Preliminary, AI-assisted, not peer reviewed: EBI GWAS Catalog prose teaches plural show_child_traits while OpenAPI declares singular show_child_trait; in tested endpoints/traits the plural is silently ignored (release 2026-12-08, verified 2026-12-30 ET). A pinned downstream script in openai/plugins (map_locus_to_gene.py, commit e9ae26d8) sends the plural by default: asthma 914 of 4,150 association records (22.0%) not returned, breast cancer 2,422 of 3,141 association records (77.1%) not returned, asthma 67 of 372 study records (18.0%) not returned — records, never people, and no usage denominator is claimed. At default settings the breast-cancer top-25 anchor set flips (trait-query shape 6 of 25 anchors differ; explicit-efo_id shape 8 of 25); asthma top-25 anchors do not flip. Trap novelty is owned by GWASLab/ToolUniverse; the receipt plus flip is the candidate novel unit, no prior report found in searches 2026-12-30. Distinct from gwas-ancestry-multiplicity. Anchor flip only; end-to-end final-gene flip not proven.

- **[va-formulary-decision-lag](va-formulary-decision-lag/)** — **Preliminary** · Census of first dispositions in the VA PBM newsletter (Ez-Minutes) archive, January 2025-October 2026, for the 46 FDA CDER novel drugs approved in 2025
  Preliminary, AI-assisted, not peer reviewed: by October 2026, VA PBM formulary newsletters (21 listed issues, January 2025-October 2026; no September 2025 issue listed, numbering continuous) had published a first disposition for 28 of 46 FDA CDER novel drugs approved in 2025 (60.9%): 24 Not Added, 4 Added with prior authorization, 0 Added without prior authorization (substantially by-design for a novel cohort), and 18 with no decision in the archive as of October 2026 (right-censored, not rejected). Among the 28 decided only, 24/28 (85.7%) were Not Added and median approval-month to newsletter-month lag was 8.5 months (calendar-month index, decided-only, never population rates); among 34 approved by October 2025, 23/34 (67.6%) were decided by October 2026, decided-within-12-months bounded 16/34-26/34. Two blind coders agreed exactly, drug by drug. Formulary status is not dispensing or access: Not Added drugs remain obtainable via VA nonformulary request pathway. Distinct from branded-formulary-rejections and step-therapy-exception-denials; never pool, never a rejection rate. Latest prior systematic look located: GAO-10-776 (2010).

- **[eucast-fda-breakpoint-band](eucast-fda-breakpoint-band/)** — **Preliminary** · Five post-hoc illustrative drug-bug combinations where EUCAST v16.1 and FDA-recognized or FDA-identified MIC criteria assign different categories at one MIC value, applied to public EUCAST MIC distribution histograms (mic.eucast.org)
  Preliminary, AI-assisted, not peer reviewed: in collated EUCAST MIC histograms (multiple sources, geographies and decades; not a US clinical sample), the share of observations sitting exactly at the MIC where EUCAST and FDA criteria disagree ranges across five post-hoc illustrative cells from 26/2,679 (0.97%, P. aeruginosa/cefiderocol MIC 2, small numerator) to 1,046/21,147 (4.95%, K. pneumoniae/piperacillin-tazobactam MIC 16/4, EUCAST ATU 16); E. coli/amikacin MIC 8 is 1,134/28,531 (3.97%, EUCAST wild-type/urinary-S vs FDA intermediate), E. coli/gentamicin MIC 4 is 799/78,136 (1.02%), and E. coli/piperacillin-tazobactam MIC 16/4 is 1,224/51,559 (2.37%, ATU 16). No pooled rate and no all-combinations denominator: other discordant combinations exist. The differences are deliberate (including dosing assumptions and FDA's October 2025 aminoglycoside recognition), not FDA lag or error; a category flip is not a treatment change, and these are not resistance rates. Distinct from stic-breakpoint-tables-retained (label-text retention count); never pool.

- **[elevidys-age-gate](elevidys-age-gate/)** — **Preliminary** · 29-document convenience sample of retrieved public U.S. payer/PBM/state policy documents for Elevidys (delandistrogene moxeparvovec-rokl), full text coded, access date 2026-12-30, no exhaustive search protocol, compared with the current FDA label (ambulatory, 4 years and older, no upper ceiling, after the November 14, 2025 restriction; label is not a coverage mandate)
  Preliminary, AI-assisted, not peer reviewed, document-descriptive only: in a 29-document convenience sample of retrieved public payer/PBM/state policies (document counts only, no enrollment weighting, not covered lives, denial rates, access, or harm), partition 7 cap below age 6 + 2 cap below age 8 (2 documents, 1 Evernorth template) + 12 no upper ceiling as written + 1 Excellus split + 7 no-coverage = 29, against the FDA label ambulatory 4 years and older with no ceiling; sensitivity excluding flagged upcoming/stale/undated documents leaves 25 documents with <6 = 3, and 23 documents with <6 = 3 and no-ceiling = 10, so discordance survives but the unqualified 7 does not; silence is not denial, ambulatory definitions are operationalizations of an undefined label term, same-coder double-code 6/29, and nothing here estimates requests, denials, access, or outcomes. Distinct from bariatric-payer-discordance; never pool.

- **[methylphenidate-boxed-warning-update-residue](methylphenidate-boxed-warning-update-residue/)** — **Preliminary** · openFDA/DailyMed label-document census, snapshot 2026-12-31
  Preliminary, AI-assisted, not peer reviewed, documents only: 10 of 74 PI-bearing methylphenidate hydrochloride SPL documents contained no full-text occurrence of the FDA-required 2023 boxed-warning title phrase "abuse, misuse, and addiction" (9 of 10 original-packager; 6 of 47 applications latest-per-application; 2 of 27 documents effective in 2026; DailyMed rescue 0 of 10). A pre-2023 abuse-and-dependence boxed warning section remains in 8 of the 10; 2 have no boxed-warning section in the SPL at all (abuse/dependence body text present in all 10) — never a uniform "no boxed warning" finding. Hit is not updated; listed is not shipped; absence is not noncompliance and no FDA implementation deadline was retrieved. Documents, not patients or dispensing.

One record synthesizes the exam-session work: `draw-time-labels` (the
plain-language synthesis, including potassium and the nulls panel; it is
the single canonical bundle, superseding an earlier four-label draft
merged into it on 2026-12-29). The component folders
(afternoon-tsh-nhanes, iron-tsat-session, wbc-session-labels,
htn-session-screening, evening-hypokalemia-session) carry the
per-analyte methods, claim/non-claim discipline, and limits, and
should be cited for any analyte-specific number. The pulse methods
panel (pulse-session-panel) is a family member omitted from the
bundle by scope, not because it was null; cite it for pulse numbers. The falsification record
([session-falsification-nulls](session-falsification-nulls/)) carries
the full controls battery behind the bundle's nulls panel and should be
cited alongside any session record when selection is at issue.


- **[topiramate-dress-label-residue](topiramate-dress-label-residue/)** — **Preliminary** · openFDA/DailyMed label-document census, snapshot 2026-12-31
  Preliminary, AI-assisted, not peer reviewed, documents only: 35 of 40 single-ingredient topiramate original-packager label documents effective on/after 2025-10-24 contained the 2025-26 hypersensitivity marker wording "anaphylaxis and angioedema have occurred" (latest original-packager label per application 29 of 33; 4 applications without it, ever-hit 0 of 4; DailyMed rescue 0 of 5; repackager context 38 of 68, never pooled). No ANDA deadline retrieved; absence is lag/discordance, not noncompliance; listed is not shipped; documents, not patients or dispensing.
- **[acetylcysteine-iv-overdosage-label-residue](acetylcysteine-iv-overdosage-label-residue/)** — **Preliminary** · openFDA/DailyMed label-document census, snapshot 2026-12-31
  Preliminary, AI-assisted, not peer reviewed, documents only: 3 of 13 intravenous acetylcysteine label documents contained "hemolytic", the marker for the November 2024 fatal-overdosage wording (latest label per listed application 2 of 8, ANDA-only latest 1 of 7; documents effective on/after 2024-11-01 3 of 6; pre-duty 0 of 7; post-duty residue 2 applications / 3 documents with 2026 effective dates — Glenmark ANDA213693 and Onesource/Hikma ANDA217182; DailyMed rescue 0 of 3; 4 stale pre-duty latest misses excluded from the headline). No ANDA deadline retrieved; absence is lag/discordance, not noncompliance; listed is not shipped; documents, not patients or dispensing.
- **[monofilament-one-site-share](monofilament-one-site-share/)** — **Preliminary** · NHANES 1999–2004 age ≥40: ≥1-site insensate 13.15% vs ≥2 sites 6.20% (2.12×); exactly-1-site is 52.89% (SE 1.80; 95% CI 49.4–56.4%, includes 50%) of positives — about half, not a proven majority. Census: 30/34 plain stated ≥1 primary (32/34 incl. bilateral/implied), ≥2 sensitivity 1/34, one coder, second coder owed. No gold standard; exactly-1 is intermediate, not noise.

- **[ogtt-draw-timing](ogtt-draw-timing/)** — **Preliminary** · NHANES 2007–2016: mean draw 111.38 min, 88.49% before 120 min (n=9,331); adjusted slope −3.30 mg/dL per +10 min (SE 0.59, n=9,265), adjustment-dependent (unadjusted −1.41); model-standardised ≥140 ≈18.8–19.7% / ≥200 ≈4.7–5.0%, ranges not single points. Observational, not re-measurement, not clinical guidance.

- **[sexual-identity-spanish-break](sexual-identity-spanish-break/)** — **Preliminary** · NHANES age 18-59 identity respondents: Spanish-ACASI nonspecific 6.19% (pooled 2009-14, n=1,255) to 30.39% (2015-16, n=441), +24.20pp, driven by I-dont-know-the-answer; English-ACASI flat 1.62% to 2.14%; Asian-language uncertain also jumped. Pattern consistent with would-be-straight respondents not mapping onto revised wording (bundle change, mechanism not identified; qualitative problem credited to Miller & Ryan 2011, Michaels 2017, NORC 2016, NSFG experiment). Pooling census: 2/8 substantive acknowledgement, 0/8 language handling (codable sample). Preliminary, AI-assisted, not peer-reviewed.
- **[chemistry-analyzer-splice](chemistry-analyzer-splice/)** — **Preliminary** · NHANES, census + recompute 2026-12-30
  Chemistry-analyzer splice: in a convenience census of 20 codable 2017-spanning AST/ALT/ALP/GGT/LDH papers, stated CDC bridging adjustment 1/20, acknowledged-only 4/20, no stated handling found 15/20 (second coder analyte-specific: 17/20). Adults 20+ AST>40 2013–16 5.36% vs 2017–18 4.44% unadjusted / 6.51% backward-adjusted — point-estimate contrasts disagree in sign, neither significant alone. Convenience census, not a systematic-review denominator; per-paper conclusions untested; not corrected prevalence. Preliminary, not peer reviewed, no priority claim.

### boxed-warning-discordance-decomposition — Preliminary

[boxed-warning-discordance-decomposition](boxed-warning-discordance-decomposition/) — *Preliminary.*
121/758 (16.0%) multi-label ingredient+route+form units contained both a label with a `boxed_warning` field and a label without one (human Rx original-packager labels effective 2024–2026, marketed floor, openFDA snapshot 2026-12-29); removing 62 stub labels leaves 68, and hand-validation of all 69 found 8 real discordances vs 30 format-era relocations, 7 bulk-package pseudo-boxed notices, 13 legitimate splits, and 10 other artifacts. Documents and units, not drugs; discordance ≠ noncompliance/fraud; 8 depends on the format-era definition. Independent re-run reproduced the census exactly; pre-stated ≥10 validated-unit bar was not met (8) and is stated in the record.

### brugada-label-revision — Preliminary

[brugada-label-revision](brugada-label-revision/) — *Preliminary.*
86/287 (30.0%) v1 controls are v2 cases; 93/363 (25.6%) codes changed (86 binary flips + 7 atypical→case); same-named `basal_pattern` mixes history (v1 values, preserved as v2 `any_basal_pattern`) with included-ECG pattern (v2), 44/363 rows differ; 128/162 v2 cases have non-pathological basal pattern on the distributed ECG. Independent rerun exact; full SHA256 identity check done. Revision ≠ misdiagnosis; v2 not asserted as ground truth.

### nhsn-reporting-regimes — Preliminary

[nhsn-reporting-regimes](nhsn-reporting-regimes/) — *Preliminary.*
Voluntary median reporting 34.3% vs 92.8% mandated-pre / 90.7% mandated-post; median rescale uplift +191.6% vs +7.7%/+10.2% (sensitivity scenario, bounds nothing); Nov 2024 4-week medians per-100k 0.77 → 2.35 (×3.1; ×2.5 dropping transition week) while admissions/reporting hospital fell 1.64 → 1.48 (window-dependent). CDC flags <80% reporting itself — quantification/consolidation, not discovery or CDC error.


### mandated-excipient-warnings — Preliminary

[mandated-excipient-warnings](mandated-excipient-warnings/) — *Preliminary.* Tartrazine (21 CFR 201.20) allergic-type warning present in 89/110 (80.9%) composition-captured original-packager documents; SPL-genuine absence 17/110 (15.5%, 13 sets) after relocation/stub checks, hand-validated 17/17, carton spot-check 0 found/9 not found/8 unavailable. Sulfite (201.22) contrast: 240/258 present, route-present genuine absence 6/245 (2.4%), kits as separate stratum. Phenylalanine (201.21) contrast: absent anywhere 2/171 (1.2%), placement decomposition. Documents, not drugs; SPL absence ≠ proof of regulatory error. Independent re-run exact; Settled gates open.


### chemistry-analyzer-splice — Preliminary

[chemistry-analyzer-splice](chemistry-analyzer-splice/) — *Preliminary.* Convenience census of 20 codable 2017-spanning NHANES AST/ALT/ALP/GGT/LDH papers: stated CDC bridging adjustment 1/20, acknowledged-only 4/20, no stated handling found in searched full text 15/20 (second coder 17/20 analyte-specific; supplements not searched). Adults 20+ AST>40: 5.36% (2013–16) vs 4.44% unadjusted / 6.51% backward-adjusted (2017–18); sign disagreement, neither contrast significant alone. Most census papers are pooled associations, not trends; per-paper harm untested; not corrected prevalence.

## Session / draw-time family index

One family, eight packaged members. Start with the bundle for the
plain-language synthesis, cite the component record (or panel) for any
analyte-specific number, and read the bundle's nulls panel before quoting
any of them — it is the falsification check the whole family must carry. 7 of the eight members are Settled and 1 is Preliminary;
attended session is not assigned session in every member.
Checking recorded per member (2026-12-29): the TSH record's
`CHANGELOG.md` records both Settled checks (independent re-run +
claims audit), and the iron, WBC, HTN screening, potassium, pulse,
and nulls packages likewise record both checks in their
`CHANGELOG.md` files — "independent" meaning a separate team
within the same AI-assisted programme, not peer review. Passing
both checks alone does not make any of them Settled: promotion is logged only for the 7 Settled member(s); 1 stay Preliminary, and the
bundle is promoted last, only after its components, with no
status inheritance in either direction. The bundle's own
per-component status list is in
[draw-time-labels](draw-time-labels/).

In the Role column, **Record** means a standalone packaged write-up that
carries its own claim, limits, results, and reproduction path — cite that
record for its numbers. **Panel** means a packaged supporting or methods
record (here WBC and pulse): its status is whatever its own label says and it is cited
the same way, but it is presented as supporting context or measurement
methods rather than as a standalone headline claim. Role is not a status:
7 member(s) below are Settled and 1 is Preliminary, whatever their role.

Quote a number only with its qualifiers — read the member record first.

- **[TSH — afternoon-tsh-nhanes](afternoon-tsh-nhanes/)**
  - One-line claim: Subclinical hypothyroidism label by attended session: 4.15% morning vs 2.07% afternoon (4.21% evening, an attended-evening rebound), free T4 flat.
  - Role: **Record** (standalone primary)
- **[Iron / TSAT — iron-tsat-session](iron-tsat-session/)**
  - One-line claim: Two-era replicated: TSAT <20% 28.9% morning / 32.4% afternoon / 50.2% evening attendees in 1999–2002 (adjusted attended-evening +21.73 pp) and 20.2% morning to 39.8% evening attendees in 2017–Mar 2020 (adjusted attended-evening +19.14 pp), ferritin flat in both eras.
  - Role: **Record**
- **[WBC — wbc-session-labels](wbc-session-labels/)**
  - One-line claim: Leukocytosis more common and leukopenia less common among evening than morning attendees in all 4 cycles (adjusted attended-evening +5.35 / −2.45 pp pooled; era-split prevalences in the package — analyzer changed after 2011–12; the sole pooled raw pair is the descriptive non-Hispanic Black subgroup note, which mixes analyzer eras and reads only as a within-subgroup session ordering).
  - Role: **Panel** (record-grade; textbook peak, low stakes)
- **[HTN screening — htn-session-screening](htn-session-screening/)**
  - One-line claim: Single-visit BP ≥130/80 screening prevalence higher among evening attendees (adjusted attended-evening +6.49 pp untreated; +6.67 pp overall) — screening only, never diagnosis.
  - Role: **Record**
- **[Potassium — evening-hypokalemia-session](evening-hypokalemia-session/)**
  - One-line claim: K <3.5 label 3.49% morning / 4.95% afternoon / 6.90% evening attendees (2011–2018; adjusted attended-evening +3.64 pp), replicated at +2.90 pp in held-out 1999–2010.
  - Role: **Record**
- **[Pulse — pulse-session-panel](pulse-session-panel/)**
  - One-line claim: Pulse ~+1.88 bpm among afternoon/evening vs morning attendees; ≥90 bpm 7.0% morning attendees → 10.9% evening attendees, weight/BMI flat.
  - Role: **Panel** (methods panel)
- **[Nulls — session-falsification-nulls](session-falsification-nulls/)**
  - One-line claim: Trait-like controls HbA1c, sodium, and MCV pass pre-stated attended-session bounds; height behaves (adjusted attended-evening −0.14 cm, p = .47; not an equivalence pass); HbA1c ≥6.5% and Na <135 labels inconclusive; evening-attendee anti-TPO −2.28 pp (adjusted n = 8,491) exceeds its ±2.0 pp bound (2009–10-driven).
  - Role: **Record** (falsification anchor)
- **[Bundle — draw-time-labels](draw-time-labels/)**
  - One-line claim: Synthesis: near-threshold labels differ by attended session in analyte-specific directions while comparison markers stay flat — label instability, not a pooled effect.
  - Role: **Record** (synthesis; cite components for numbers). The bundle also carries a [wounded cognition companion appendix](draw-time-labels/appendix-cognition.md) — an appendix inside this member, not a ninth family member and not counted in the family or record totals above.

**Nulls / falsification panel (read with every member above):**
the full record is
[session-falsification-nulls](session-falsification-nulls/), summarized
in the nulls panel in [draw-time-labels](draw-time-labels/) — HbA1c mean,
sodium, and MCV are flat by attended session within pre-stated bounds; two binary
labels are inconclusive; anti-TPO positivity is lower among evening
attendees than morning attendees (adjusted −2.28 pp, adjusted n = 8,491), exceeding its
±2.0 pp bound and driven by the 2009–10 cycle. That cell
is printed, not hidden: selection language for this family is "no material
selection detected in-cohort," never "selection excluded."

## How to read (3 steps)

Each folder in the list above is one digital research record, structured
in broadly the same way, so you can read any of them in a few minutes.
They are not all fully self-contained — three records disclose a limit
of that kind in their own package:

- [draw-time-labels](draw-time-labels/) is a synthesis with no analysis
  code of its own; its numbers reproduce from its component records, not
  from this folder alone.
- [glp1-function-gap](glp1-function-gap/) reproduces offline only from
  its shipped frozen derived tables; the 891-record funnel and the
  selection of the 56 trials cannot be rerun offline from raw payloads
  (the raw extracts are not redistributed), though per-step funnel
  lists with exclusion reasons ship in the package so selection is
  auditable record-by-record, and a live re-pull
  (`bash reproduce.sh --live`) will differ as the registry changes.
- [pregnancy-registry-silence](pregnancy-registry-silence/) ships its
  n=30 single-coder hand-validation codes and codebook so they can be
  checked trial by trial, but its `reproduce.sh` verifies those codes
  rather than redoing the hand coding.

1. **Start with the plain-language summary** at the top of the record's
   `README.md`. It says, without jargon, what was asked and what was found.
2. **Read the exact claim, its qualifiers, and the headline table and
   figure.** Every record states the precise claim it is making, what it
   is *not* claiming, and the load-bearing limits (for example,
   "attended session is not assigned session" or "screening prevalence,
   never a diagnosis"). Read those before quoting any number — a number
   without its qualifiers is not the finding — then the full outputs if
   you want detail.
3. **Check the status.** **Preliminary** means at least one Settled
   requirement is still outstanding: not yet through both Settled
   checks — an independent re-run from the source data and an audit
   of the written claims against the results files — or still held
   by a record-specific gate its package names, or no promotion
   logged yet; numbers may change, and the checking recorded so far
   differs by record (see the [AI-use disclosure](#ai-use-disclosure)).
   **Settled** is reserved for records that have passed both checks,
   cleared any such gates, and had a promotion logged in the package
   (see [Status labels](#status-labels-preliminary-vs-settled) below).
   Passing both checks alone does not make a record Settled. Currently 16 of 166 records are Settled (1 of them core-only, with an exploratory appendix still Preliminary) and 150 are Preliminary (see the Records list).

Where things live inside a package (names vary slightly by record; the
record's README is authoritative):

- `README.md` — the write-up: question, claim, methods in brief, results,
  limits, and package-specific reproduction steps. The synthesis record
  (draw-time-labels) has no analysis code of its own and points to its
  component records.
- `code/` or `analysis/` — the analysis scripts, usually numbered in the
  order they should be run. Download scripts (`download_data.py`,
  `download_nhanes.py`, or similar) fetch the public source data.
- `data/` — provenance notes and, where the source terms allow, frozen
  extracts of public registry or label records. Participant-level source
  data (for example NHANES survey microdata or PTB-XL ECG records) are
  **not** redistributed in this repository; you download those from the
  provider yourself. Each package's data notes say which case applies.
- `results/` (sometimes `outputs/`) — the committed result tables and
  summary files the README numbers come from.
- `figures/` — the figures shown in the README.
- `reproduce.sh` and, where present, `requirements.txt` — a one-command
  reproduction chain and the Python dependencies. 152 records have a
  `reproduce.sh` and 14 have Python launchers. In total, 139 of the 166 records carry a `requirements.txt`.
- `CHANGELOG.md` — present in 164 of the 166 records, recording
  fixes and changes for that record. The other 2 records
  (`draw-time-labels`, `medically-tailored-meals-model-arithmetic-audit`)
  have no separate changelog; check its
  `README.md` and other package docs for any correction note.
- License files (`LICENSE-MIT`, `LICENSE-CC-BY-4.0`) — see
  [Licensing](#licensing) for what they cover.
- At the repository root, [`MANIFEST.sha256`](MANIFEST.sha256) lists a
  SHA-256 checksum for shipped files, so any file can be verified against
  this record: run `sha256sum -c MANIFEST.sha256` from the root (the
  manifest does not list itself).

To reproduce a record yourself, open its folder, read its `README.md`
first — it states that record's exact path, including the three
exceptions above — then run `./reproduce.sh` from inside the folder
(`bash reproduce.sh` does the same thing). You need bash, an internet
connection for most records, and Python 3.9–3.12 (the pinned
packages have no ready-made installs for Python 3.13+, so do not
use 3.13+ for a fresh install; that range is wheel availability,
not a verified-version claim — each record's `requirements.txt`
(where it has one) and `reproduce.sh` state the exact Python
version its clean install was verified on, or that none is
verified in that record, and other versions are untested for
that record). Do not
install the dependencies yourself first, and do not use a bare
`pip install`: many current Linux/macOS Pythons refuse that (PEP 668,
"externally managed environment"). The script checks whether the
record's direct pinned versions are already installed; if they are
not, it creates a virtual environment (a `.venv`) in a scratch
folder **outside** the package tree and installs the full pinned
set from `requirements.txt` there only, leaving your system Python
alone. Direct and transitive dependencies are exact-pinned in each
record's `requirements.txt` (20/20 records that have one; the
transitive pins come from a verified clean install on Python
3.12.3), so a fresh virtual-environment install resolves that
pinned set rather than whatever versions are newest that day. Those
transitive pins freeze the verified clean-install environment,
which is not in every case the older audited environment (some
audited versions have no Python 3.12 wheels), and headline checks
in each script remain the guard against silent drift. If your
existing Python already has a record's direct pins, its script may
use that Python as-is without checking every transitive pin; use a
fresh environment if you need the full pinned set enforced. (The
one exception is the synthesis record `draw-time-labels`, which needs
no installs at all.) Downloads and
intermediate files also go to that scratch folder, not into the
package — by default a temporary folder that is deleted when the
script ends; set `OPENBIOLOGY_SCRATCH=/path/with/room` to choose the
location and keep the downloads for reuse (it must be outside the
package folder). The source data remain under their provider's terms
and are not redistributed here. If creating the `.venv` fails on
Debian/Ubuntu, install the venv support first
(`sudo apt install python3-venv`, or the version-matched package such
as `python3.12-venv`) and re-run — never use
`--break-system-packages`. A couple of records need one extra tool or
file (for example poppler, or the GLI workbook); their `README.md`
and script say so.

Exit status means the same thing in every record: **0 = full**
(every output/step the script claims to regenerate or run was
regenerated/run in that run; final line `REPRODUCE_STATUS=FULL`, or
`REPRODUCE_STATUS=FULL scope=...` where a record declares a
reproduction scope — currently `glp1-function-gap`, whose offline
run ends `scope=offline_frozen_inputs` because it regenerates and
asserts the headline tables from shipped derived inputs but does
not rerun the 891-to-56 selection funnel, and whose `--live` run
ends `scope=live_registry_rerun` because it reruns the funnel from
a fresh registry pull and reports drift from the frozen snapshot
rather than asserting the snapshot numbers; the declared scope
is part of the claim, so an exact-match parser of the final line must
accept it),
**1 = hard failure**, and **3 = partial/degraded** (everything that
could run ran, but a named section was not regenerated — currently
possible in `spirometry-age11-cliff` without the GLI tables,
`single-reading-abi` without the NCHS mortality files, and
`pregnancy-registry-silence` — which is PARTIAL-by-default: its
contraception tables' stored inputs are not shipped, so a default
run exits 3, and FULL additionally requires its duplicate search
to succeed in the same run (only fetch unavailability degrades
that step to PARTIAL; other failures are hard exit 1); final
banner `REPRODUCE_STATUS=PARTIAL`, possibly with a
`reason=...` suffix naming what was not regenerated, and any
committed full outputs left on disk are stale copies, not
reproductions). `OPENBIOLOGY_ALLOW_PARTIAL=1` keeps the partial
banner/status line but exits 0 for callers who knowingly accept a
partial run; exit 0 under that flag is not FULL. Most scripts also finish by checking the headline
numbers against the committed record and exit nonzero on a mismatch. Judge the match at
the precision the numbers are printed to: last-digit differences in
result files can occur, and figure files may differ byte-for-byte
because figures are redrawn with matplotlib 3.8.4 while the committed
ones were made with 3.6.3 — that alone is not a mismatch. Records
that pull live registry or label data will also drift as the source
changes; the record's `README.md` says which. If your numbers differ
beyond that, that is exactly the kind of independent check these
records need; please open an issue.

On Windows: these are bash scripts and have not been tested on
Windows. Run them inside WSL (Windows Subsystem for Linux), with
Python 3.9–3.12 installed there (see each record for the exact
version its clean install was verified on). Git Bash is untested
and may fail —
the scripts expect Unix paths such as `.venv/bin/python` — and native
Windows shells (PowerShell, cmd) will not run them at all.

## Guides and companions

Three companion pages and one citation file sit beside this index.
They group, explain, or collect the same 166 records (16 Settled, 150 Preliminary);
they add no new claims.
Status does not transfer or inherit through citation, grouping, or linking.
Being grouped, linked, or summarized
in a companion does not promote a record, and no record inherits
another record's checking. If a companion and a component record
disagree, the component record wins, and any specific number should
be cited to its component record.

- [Themes across these records](themes.md) — the patterns the records
  share, each with its qualifiers.
- [Reader paths: where to start](reader-paths.md) — suggested routes
  through the 166 records for different readers.
- [Citation bundle](citations.md) — a ready-to-copy citation for the
  collection and for each record, with each record's qualifiers
  attached; [`CITATION.cff`](CITATION.cff) carries the same entries
  for citation tools.

## Words used across these records

Plain-language meanings as used in these records (16 Settled, 150 Preliminary; Settled is not peer review). This
list adds no new claims: numbers in it are definitions (a cutoff, a
band, or a scale anchor), not results — for any result, read and cite
the record itself, with its qualifiers.

- **Preliminary** — at least one Settled requirement is still
  outstanding: not yet through both Settled checks (independent
  re-run from source data + claims audit against the results files),
  or still held by a record-specific gate its package names, or no
  promotion logged yet. Passing both checks alone does not make a
  record Settled; numbers may change, and recorded checking differs
  by record (see [Status labels](#status-labels-preliminary-vs-settled)).
- **Settled** — all requirements met and recorded: an independent
  re-run from the source data, an audit of the written claims
  against the results files, any record-specific gates its package
  names cleared, and a promotion logged in the package.
- **Record / Panel** — in the session-family index, a Record is a
  standalone packaged write-up carrying its own claim, limits, results,
  and reproduction path; a Panel is a packaged supporting or methods
  record, cited the same way but not presented as a standalone headline
  claim. Neither word is a status; record status is
  Preliminary, Settled, or Settled (core); exploratory appendix Preliminary as labeled in the Records list.
- **Session** — the examination session a person actually attended
  (morning, afternoon, or evening), not a session they were assigned
  to: attended session is not assigned session. People could switch,
  so session is not randomly assigned, and a difference by attended
  session is not by itself proof that time of day caused it.
- **Draw time** — the time of day blood was drawn. A label that changes with draw time is not, by itself, a
  diagnosis or proof anyone was misdiagnosed.
- **Label / screening** — most records count labels (crossing a fixed
  cutoff on one measurement) or screening results (for example a
  single-visit blood-pressure reading), not diagnoses, which are
  clinical determinations. "Label" also has other senses here — a
  drug's official prescribing information, and the annotation codes
  attached to an ECG record — so say which sense you mean when quoting.
- **Adjusted** — used in two senses, and the sense must travel with
  the number. Usually it means an estimate after statistically
  accounting for measured differences between groups (the exact set
  of factors differs by record). In the pregnancy-registry record,
  "contamination-adjusted" instead means trials judged definite
  contamination, plus a duplicate, were removed before counting —
  no statistical model is involved in that sense.
- **Borderline** — also two senses: a defined ankle-brachial index
  category (0.90–1.00, in the ABI record only), and the generic
  "near a cutoff" (for example a borderline thyroid label). Do not
  carry the 0.90–1.00 range into records that use the generic sense.
- **NHANES** — the National Health and Nutrition Examination Survey, a
  nationally representative U.S. health survey.
- **pp** — percentage points, the arithmetic difference between two
  percentages (40% vs 50% is a difference of 10 pp, not 10%).
- **AUC** — how well a score sorts higher-risk from lower-risk
  people: 0.50 is no better than chance and 1.00 is perfect sorting.
  Those anchors are definitions, not results; a sorting score alone
  does not show a test is clinically useful.
- **Odds ratio (OR) / confidence interval (CI)** — an OR compares
  the odds of a label between groups; odds are not probabilities, so
  an OR is not a percentage-point difference. A CI is an uncertainty
  range around an estimate; if it includes the no-difference value
  (0 for differences, 1 for ratios), the data do not rule out no
  difference. The CI level and method vary by record, so quote them
  with the range rather than citing a bare "CI".
- **Centile** — the value below which a stated share of a group
  falls; the 5th centile is the value below which 5% fall. A centile
  of a healthy-reference group is not itself a clinical cutoff, and
  in the anaemia record it depends on exclusion codings that record
  flags as unverified.
- **SE** — standard error, a measure of uncertainty in an
  estimate. **WBC** — white blood cells.
  **bpm** — beats per minute. **mmHg** — millimetres of mercury,
  the unit blood pressure is measured in.
- **Analyte** — the substance a lab test measures (for example TSH,
  iron markers, potassium).
- **TSAT** — transferrin saturation, an iron measure. **HbA1c** — a
  longer-term blood-sugar measure. **MCV** — average red-blood-cell size.
  **Anti-TPO** — thyroid antibodies. **CKD** — chronic kidney disease.
- **FIB-4 / LSM** — FIB-4 is a liver-scarring (fibrosis) risk score
  computed from age and routine blood tests, grouped in that record
  into low, intermediate, and high bands. LSM (liver stiffness
  measurement, from an elastography scan) is the outcome it is
  checked against there — a surrogate (stand-in) for scarring, not
  a biopsy result.
- **ABI / PAD** — ABI (ankle-brachial index) is ankle blood pressure
  divided by arm blood pressure, a leg-circulation measure. PAD
  (peripheral artery disease, poor leg circulation) is flagged in
  that record by ABI category from the readings taken, so the
  category depends on whether one reading or the average of two
  is used.
- **PLLR / Pregnancy Category** — the PLLR (Pregnancy and Lactation
  Labeling Rule) is the FDA rule that replaced pregnancy letter
  categories with written summaries; the letters were due for
  removal in 2018–2020. Counts of the retired phrase "Pregnancy
  Category" in that record are a phrase-based floor — labels still
  carrying the phrase in a recently revised pregnancy section —
  not a count of labels with a readable letter, and not by itself
  proof of noncompliance.
- **MedDRA** — the standard dictionary of medical terms used to code
  adverse events in trial safety tables. A MedDRA search finds the
  coded terms that were searched for, and only those.
- **AE / SAE** — an adverse event is a harmful or unwanted medical
  occurrence recorded in a trial's safety tables; SAE means serious
  adverse event. Finding no matching AE term is a statement about
  the safety-table terms searched (AE-term search only), not proof
  the outcome never happened.
- **Census vs sample** — a census counts every record matching a
  stated query, so it is exact for that query and snapshot, not for
  all time. A sample counts only some records; where a record uses
  a non-random sample, its rate may not represent the whole
  registry and is not a registry-wide rate.
- **Held-out** — data not used to spot a pattern, kept back to check
  it. The data where a pattern was first estimated are sometimes
  called the discovery set; that is a sample label, not a claim
  that the phenomenon is new or a priority claim.
- **Falsification control / equivalence bound** — a control measure
  that should stay flat if a headline pattern is real; if it moved
  too, the headline would be suspect. An equivalence bound is a
  limit, written down in advance, for how large a difference still
  counts as flat; an estimate inside the bound but too imprecise to
  prove flatness is inconclusive, not proven flat. Passing controls
  support "no material selection detected," never "selection
  excluded."
- **Prespecified / post-hoc** — prespecified (or pre-stated) means
  written down in advance, before the checking analysis; in registry
  records it can mean listed in the current registry record when it
  was pulled, which does not prove it was in the original protocol.
  Post-hoc means decided or looked at after seeing the data, so it
  is descriptive and is not the headline test.
- **Anaemia / haemoglobin** — British spellings of anemia / hemoglobin,
  used in the anaemia record following WHO wording; other records use
  the U.S. spellings. They mean the same thing.

## Records in detail

One-line claims condensed from each package — the package
README is the authoritative statement. 16 of 166 records are Settled (1 of them core-only, with an exploratory appendix still Preliminary), 150 Preliminary; jump to a record's detail section on this page
(these links stay on this page; links to each record's own folder
are under Records above):

[methylphenidate-boxed-warning-update-residue — detail on this page](#methylphenidate-boxed-warning-update-residue) ·
[elevidys-age-gate — detail on this page](#elevidys-age-gate) ·
[eucast-fda-breakpoint-band — detail on this page](#eucast-fda-breakpoint-band) ·
[va-formulary-decision-lag — detail on this page](#va-formulary-decision-lag) ·
[gwas-catalog-plural-parameter-consumer-receipt — detail on this page](#gwas-catalog-plural-parameter-consumer-receipt) ·
[nhanes-audiometry-age-band-flip — detail on this page](#nhanes-audiometry-age-band-flip) ·
[dpd-boxed-warning-propagation — detail on this page](#dpd-boxed-warning-propagation) ·
[ketoconazole-monograph-citation-mismatch — detail on this page](#ketoconazole-monograph-citation-mismatch) ·
[croatia-cmm-budget-impact — detail on this page](#croatia-cmm-budget-impact) ·
[fluoroquinolone-aortic-warning-lag — detail on this page](#fluoroquinolone-aortic-warning-lag) ·
[michigan-prenatal-syphilis-repeat-screen — detail on this page](#michigan-prenatal-syphilis-repeat-screen) ·
[minoxidil-spl-citation-mismatch — detail on this page](#minoxidil-spl-citation-mismatch) ·
[sepsis-gates-sep1-rory — detail on this page](#sepsis-gates-sep1-rory) ·
[cetirizine-levocetirizine-pruritus-warning-propagation — detail on this page](#cetirizine-levocetirizine-pruritus-warning-propagation) ·
[medically-tailored-meals-model-arithmetic-audit — detail on this page](#medically-tailored-meals-model-arithmetic-audit) ·
[cchd-mandate-reporting-gate — detail on this page](#cchd-mandate-reporting-gate) ·
[ada-diabetes-state-sheets — detail on this page](#ada-diabetes-state-sheets) ·
[otp-methadone-takehome-gate — detail on this page](#otp-methadone-takehome-gate) ·
[branded-formulary-rejections — detail on this page](#branded-formulary-rejections) ·
[tka-bmi40-cutoff-turned-away — detail on this page](#tka-bmi40-cutoff-turned-away) ·
[cdc-art-diagnosis-cell-sparsity — detail on this page](#cdc-art-diagnosis-cell-sparsity) ·
[medqa-answer-key-imbalance — detail on this page](#medqa-answer-key-imbalance) ·
[auq191-tinnitus-age-band-flip — detail on this page](#auq191-tinnitus-age-band-flip) ·
[salicylic-wart-diabetes-warning — detail on this page](#salicylic-wart-diabetes-warning) ·
[ctgov-masking-label-who-masked — detail on this page](#ctgov-masking-label-who-masked) ·
[encode-preferred-default-per-analysis — detail on this page](#encode-preferred-default-per-analysis) ·
[methyl-salicylate-burn-warning — detail on this page](#methyl-salicylate-burn-warning) ·
[benzodiazepine-boxed-harmonization-lag — detail on this page](#benzodiazepine-boxed-harmonization-lag) ·
[ctgov-arm-title-join-cost — detail on this page](#ctgov-arm-title-join-cost) ·
[levothyroxine-biotin-lag — detail on this page](#levothyroxine-biotin-lag) ·
[hctz-nmsc-label-lag — detail on this page](#hctz-nmsc-label-lag) ·
[benzoyl-peroxide-otc-hypersensitivity — detail on this page](#benzoyl-peroxide-otc-hypersensitivity) ·
[heart-stroke-atlas-county-rate-availability — detail on this page](#heart-stroke-atlas-county-rate-availability) ·
[cdc-cdi-snapshot-splice — detail on this page](#cdc-cdi-snapshot-splice) ·
[esc-2024-bp-labels-us-nhanes — detail on this page](#esc-2024-bp-labels-us-nhanes) ·
[physionet-records-index-integrity — detail on this page](#physionet-records-index-integrity) ·
[alternative-funding-program-erisa-split — detail on this page](#alternative-funding-program-erisa-split) ·
[ctgov-lead-sponsor-name-fragmentation — detail on this page](#ctgov-lead-sponsor-name-fragmentation) ·
[vaccine-syncope-observation — detail on this page](#vaccine-syncope-observation) ·
[statin-pregnancy-contraindication-persistence — detail on this page](#statin-pregnancy-contraindication-persistence) ·
[arthritis-type-code-swap — detail on this page](#arthritis-type-code-swap) ·
[polysorbate-vaccine-own-naming — detail on this page](#polysorbate-vaccine-own-naming) ·
[lactose-galactose-warning — detail on this page](#lactose-galactose-warning) ·
[cephalosporin-10pct-persistence — detail on this page](#cephalosporin-10pct-persistence) ·
[ht-boxed-warning-lag — detail on this page](#ht-boxed-warning-lag) ·
[cms-clia-registry-currency — detail on this page](#cms-clia-registry-currency) ·
[leipzig-chd-ecg-concentration — detail on this page](#leipzig-chd-ecg-concentration) ·
[maude-jan1-event-date-heap — detail on this page](#maude-jan1-event-date-heap) ·
[single-dose-vial-discard-statement — detail on this page](#single-dose-vial-discard-statement) ·
[sulfonamide-cross-allergy-discordance — detail on this page](#sulfonamide-cross-allergy-discordance) ·
[draw-time-labels — detail on this page](#draw-time-labels) ·
[afternoon-tsh-nhanes — detail on this page](#afternoon-tsh-nhanes) ·
[iron-tsat-session — detail on this page](#iron-tsat-session) ·
[wbc-session-labels — detail on this page](#wbc-session-labels) ·
[htn-session-screening — detail on this page](#htn-session-screening) ·
[anaemia-cutoff-over65 — detail on this page](#anaemia-cutoff-over65) ·
[fib4-prediabetes — detail on this page](#fib4-prediabetes) ·
[single-reading-abi — detail on this page](#single-reading-abi) ·
[ptbxl-label-source-audit — detail on this page](#ptbxl-label-source-audit) ·
[pregnancy-registry-silence — detail on this page](#pregnancy-registry-silence) ·
[spirometry-age11-cliff — detail on this page](#spirometry-age11-cliff) · [ige-panel-size-cliff — detail on this page](#ige-panel-size-cliff) · [proxy-self-general-health — detail on this page](#proxy-self-general-health) ·
[evening-hypokalemia-session — detail on this page](#evening-hypokalemia-session) ·
[pulse-session-panel — detail on this page](#pulse-session-panel) ·
[session-falsification-nulls — detail on this page](#session-falsification-nulls) ·
[deadline-bunching-on-time-invisible — detail on this page](#deadline-bunching-on-time-invisible) ·
[ctgov-posted-but-uninterpretable — detail on this page](#ctgov-posted-but-uninterpretable) ·
[ctgov-design-field-census — detail on this page](#ctgov-design-field-census) ·
[pllr-pregnancy-letter-persistence — detail on this page](#pllr-pregnancy-letter-persistence) ·
[geriatric-label-insufficiency — detail on this page](#geriatric-label-insufficiency) ·
[glp1-function-gap — detail on this page](#glp1-function-gap) ·
[grip-combined-cutoff — detail on this page](#grip-combined-cutoff)
- [ckd-screening-frontier — detail on this page](#ckd-screening-frontier) ·
[certain-agreements — detail on this page](#certain-agreements)
- [curcumin-meta-unit-audit — detail on this page](#curcumin-meta-unit-audit)
- [nhanes-weight-identifiability — detail on this page](#nhanes-weight-identifiability)
- [urine-creatinine-correction-uptake — detail on this page](#urine-creatinine-correction-uptake)
- [youth-acr-confirmation — detail on this page](#youth-acr-confirmation)
- [qt-torsade-monitoring-language — detail on this page](#qt-torsade-monitoring-language) ·
- [cotinine-pool-composition — detail on this page](#cotinine-pool-composition) ·
- [sleep-instrument-uptake — detail on this page](#sleep-instrument-uptake)
- [monofilament-one-site-share — detail on this page](#monofilament-one-site-share)
- [ogtt-draw-timing — detail on this page](#ogtt-draw-timing)

[taste-order-label — detail on this page](#taste-order-label) ·
- [sexual-identity-spanish-break — detail on this page](#sexual-identity-spanish-break)

[recumbent-standing-gap — detail on this page](#recumbent-standing-gap) ·

[audiometry-retest-capture — detail on this page](#audiometry-retest-capture) ·

[ctgov-major-qc-first-posting — detail on this page](#ctgov-major-qc-first-posting) ·
- [nwss-wval — detail on this page](#nwss-wval)

- [lsss-monitor-first-band — detail on this page](#lsss-monitor-first-band)
- [brfss-fmd-threshold — detail on this page](#brfss-fmd-threshold)

- [diet-activity-documented-measured — detail on this page](#diet-activity-documented-measured)

- [agq030-hay-fever-splice-uptake — detail on this page](#agq030-hay-fever-splice-uptake)
- [aqi-breakpoint-restatement — detail on this page](#aqi-breakpoint-restatement)

- [places-access2-county-crude — detail on this page](#places-access2-county-crude)

- [svi-zero-tie-percentile-floor — detail on this page](#svi-zero-tie-percentile-floor)

- [noaa-storm-events-join-deletion — detail on this page](#noaa-storm-events-join-deletion)

- [fertility-preservation-mandate-reach — detail on this page](#fertility-preservation-mandate-reach)

- [ctgov-cluster-stepped-wedge-nofield — detail on this page](#ctgov-cluster-stepped-wedge-nofield)

- [brfss-scd-wording-break — detail on this page](#brfss-scd-wording-break)

<a id="draw-time-labels"></a>

### draw-time-labels — Preliminary

[draw-time-labels](draw-time-labels/) — *Preliminary.*
Several near-threshold labels (subclinical hypothyroidism, TSAT <20%,
leukocytosis/leukopenia, single-visit measured BP ≥130/80, hypokalemia)
move with attended NHANES exam session in analyte-specific directions,
while comparison markers (ferritin <30, free T4, PHQ-9) stay flat and
calcium is flat among evening attendees (small afternoon residual disclosed in
the bundle's nulls panel) — label instability, not a pooled
cross-analyte effect.
Plain-language synthesis of the session records, including potassium
and a nulls panel; cite the component records for analyte-specific
numbers. The bundle's [wounded cognition companion appendix](draw-time-labels/appendix-cognition.md)
is part of this Preliminary record only: its bottom-quartile composite (sample-defined, not a clinical cutoff) showed no detected move by attended session, interview order
changed between cycles, and it adds no standalone record.

<a id="afternoon-tsh-nhanes"></a>

### afternoon-tsh-nhanes — Settled

[afternoon-tsh-nhanes](afternoon-tsh-nhanes/) — *Settled.*
Subclinical hypothyroidism prevalence by attended exam session
(attended session is not assigned session; no causal claim) was 4.15%
among morning attendees, 2.07% among afternoon attendees, and 4.21%
among evening attendees (adjusted afternoon-vs-morning OR 0.50, 95% CI
0.31–0.79), with free T4 flat across attended sessions.

<a id="iron-tsat-session"></a>

### iron-tsat-session — Settled

[iron-tsat-session](iron-tsat-session/) — *Settled.*
By attended exam session (attended session is not assigned session;
no causal claim), in both 1999–2002 (TSAT <20% 28.9% morning / 32.4%
afternoon / 50.2% evening attendees; adjusted attended-evening +21.73 pp) and
2017–Mar 2020 (TSAT <20% rose from 20.2% among morning attendees to
39.8% among evening attendees, adjusted attended-evening +19.14 pp), far more
evening attendees crossed the
TSAT cutoff, while ferritin <30 was flat in both eras (the pooled
women 20–49 ferritin average masks opposite per-cycle contrasts
either side of a 2004 ferritin assay change — disclosed in the iron
record). In plain terms:
the iron-deficiency *label* (TSAT <20% or ferritin <30) is much more
common among evening attendees because of the TSAT part, even though
the stored-iron marker (ferritin) does not move — label instability,
not iron-deficiency anemia, whose label barely moved in either era.

<a id="wbc-session-labels"></a>

### wbc-session-labels — Settled

[wbc-session-labels](wbc-session-labels/) — *Settled.*
Leukocytosis (WBC >11) by attended exam session (attended session is
not assigned session; no causal claim) rose from morning attendees to
evening attendees in every cycle
(2011–12: 2.41% → 6.89%; 2013–18 cycles: 3.46–5.06% → 9.69–11.05%;
pooled adjusted attended-evening +5.35 pp) while leukopenia (WBC <4) fell
(2011–12: 3.93% → 1.07%; 2013–18 cycles: 2.55–3.59% → 0.36–0.88%;
pooled adjusted −2.45 pp), with descriptive race-asymmetric tails. Whole-sample
prevalences are era-split: the CBC analyzer changed after 2011–12 and shifted
levels, so pooled raw percentages would mix analyzer eras (the sole
pooled raw pair in the package is the descriptive non-Hispanic Black
subgroup note, inseparable from that caution).

<a id="htn-session-screening"></a>

### htn-session-screening — Settled

[htn-session-screening](htn-session-screening/) — *Settled.*
Single-visit measured BP ≥130/80 screening prevalence by attended
exam session (attended session is not assigned session; no causal
claim) was 35.9%/39.0%/38.9% among morning/afternoon/evening
attendees overall (adjusted attended-evening +6.67 pp, 95% CI 4.34–9.00) and
29.42%/32.28%/33.84% for morning/afternoon/evening attendees among
adults not taking BP medication (adjusted attended-evening +6.49 pp, 95% CI
4.01–8.97) — screening prevalence only, never a diagnosis claim.

<a id="anaemia-cutoff-over65"></a>

### anaemia-cutoff-over65 — Preliminary

[anaemia-cutoff-over65](anaemia-cutoff-over65/) — *Preliminary.*
Braat-inspired (own pre-stated exclusions, MCV≥80 proxy; not a Braat
replication; mmc1 codings unverified) healthy-reference exclusions: haemoglobin 5th centiles roughly consistent with extrapolated
WHO 130/120 g/L at 66–70; by 76–80 men 116.5 [116.0–120.1] (below 130)
but women 118.4 [115.0–122.0] does not exclude 120; pooled 66–80 headline
downgraded (definition-sensitive).

<a id="fib4-prediabetes"></a>

### fib4-prediabetes — Preliminary

[fib4-prediabetes](fib4-prediabetes/) — *Preliminary.*
FIB-4 did not sort liver-stiffness risk in prediabetes (AUC 0.522 for
LSM ≥ 8 kPa (elastography surrogate, not biopsy); intermediate band
yield equal to the rule-out band, 10.0% vs 9.9%; capped-BMI SAFE AUC
0.655 — 0.690 was a bug, corrected).

<a id="single-reading-abi"></a>

### single-reading-abi — Settled (core); exploratory appendix Preliminary

[single-reading-abi](single-reading-abi/) — *Settled (core); exploratory appendix Preliminary.*
At ages 40–59, where pressures were measured twice, classifying
ankle-brachial index by the single first reading instead of the mean of
two: among those flagged PAD/borderline by the single reading, 42.9%
(weighted) change category under the mean, but only 32.2% (weighted)
exit PAD/borderline entirely — the remaining 10.7 points of that 42.9%
move between PAD and borderline. The pattern is consistent with
first-reading brachial (arm) elevation (+1.89 mmHg weighted; averaging
the arm readings alone removes 81% weighted / 89% unweighted of the PAD
excess; exploratory-appendix mortality hazard ratio for people flagged
only by the single reading: 0.92 base to 1.00 fuller — appendix/
exploratory, Preliminary, not part of the 40–59 core).

<a id="ptbxl-label-source-audit"></a>

### ptbxl-label-source-audit — Settled

[ptbxl-label-source-audit](ptbxl-label-source-audit/) — *Settled.*
26.3% of records (5,743/21,799) are not certainly human-validated
(`validated_by_human=False`; potentially machine-only, not proven never
human-checked); that stratum is near-perfectly confounded
with site/device and is present in training folds (33.0%) but absent from
validation/test folds (0%) — a benchmark-composition caveat, not evidence
of label error. The broad flag is already published (Wagner et al.;
de Vos et al.; Chatterjee, Chan & Komeili); this package claims only
the composition audit of that known stratum, search-bounded, with no
first, discovery, or priority claim.

<a id="pregnancy-registry-silence"></a>

### pregnancy-registry-silence — Preliminary

[pregnancy-registry-silence](pregnancy-registry-silence/) —
*Preliminary.* In plain words: in the safety-table wording searched,
harmful fetal outcomes appear as labelled safety entries while a
live birth never does, and the pooled rate below averages very
different trials together rather than predicting any single trial.
The supplement tallies below count extra files for parts of the
sampled-publication set, not the whole set. Audited pregnancy-withdrawal rate **7.20 per 1,000
women enrolled (4,700/652,907; 95% CI 6.99–7.41; sensitivity
7.0–7.4), a cohort-mix average (stratum rates 1.97–23.29/1,000 by
phase, 2.86–10.50/1,000 by start era)** after removing 22 definite-contamination (pregnant-cohort)
trials + 1 duplicate, true-pregnancy reasons only, sequential-period
sum; the unadjusted 6.86/1,000 is superseded (labelled sensitivity
only). Contamination-adjusted, a live-birth adverse-event term
appears in 0/1,549 trials that recorded pregnancy as a reason for
non-completion (AE-term search only, ≥1 affected; unadjusted
0/1,571; other registry fields not searched cohort-wide for normal
outcomes), while a refined adverse fetal-outcome AE term appears in
409/1,549 = 26.4% (unadjusted 419/1,571 = 26.7%; unrefined
414/1,549 adjusted / 424/1,571 unadjusted sensitivities).
Person-level counting bound (an upper bound, not an estimate):
at most ≤726/4,731 (≤15.35%) of maximum-period
pregnancy-withdrawal events can be accounted for by a refined
adverse-outcome AE count, so ≥84.65% have no adverse outcome
accounted for in the AE tables (constructed maximum-period
denominator, not all pregnancies).
Base: 1,571 of 80,279 completed/terminated trials with results first
posted from 2008 onward (1,549 adjusted / 1,548 audited-rate cohort;
ClinicalTrials.gov snapshot 2026-12-29);
in the 24 sampled located publications, 9/24 report a pregnancy
count, 0/24 any fetal outcome and 0/24 a live-birth count on
material searched as of 2026-12-29 (priority supplements 1/11 retrieved and searched; supplements of the other 13 full-text rows inventoried 13/13 and supplement rows checked 9/13 (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read) — FUTURE 5 supplementary CONSORT reports 1 placebo-arm pregnancy discontinuation and SUPREME supplement reports 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, no fetal/live-birth content in searched/read supplements — 4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved; sampled-publication and supplement searches dated 2026-12-29, so
full texts or supplements not retrieved by then remain unchecked and
the 0/24 counts are scoped to material searched by that date). Lawful attempts on 2026-12-29 left the REPLACE appendix (riociguat in pulmonary arterial hypertension; Hoeper et al. 2021, doi:10.1016/S2213-2600(20)30532-4; NCT02891850; PMID 33773120) not retrieved or searched behind a publisher bot-wall as of 2026-12-29 (not assessable, no silence or zero-hit finding), the AURORA 2 supplement unretrieved behind a publisher bot-wall, ASSURE abstract-only with its full text paywalled (supplement existence not established), and the SLE-BRAVE-I appendix unretrieved and paywalled; none of that unsearched material is counted as silent or as a zero-hit finding, and the priority-supplement tally remained 1/11 retrieved and searched as of that date.
AE-term outcome visibility in safety
tables is adverse-only — a registry-visibility finding, not
evidence about follow-up outside the registry. (The package
`CHANGELOG.md` logs a same-day correction of an earlier strict-term
headline; that superseded figure must not be quoted.)

<a id="spirometry-age11-cliff"></a>

### spirometry-age11-cliff — Settled

[spirometry-age11-cliff](spirometry-age11-cliff/) — *Settled.*
The spirometry protocol doubles the minimum exhalation time at the 11th
birthday (3 s at ages 6–10 → 6 s at ages 11–79); at that birthday forced
expiratory time jumps +1.37 s and FEV1/FVC is lower by ~0.01–0.02 in
most windows (−0.0108 at ±36 months, p = 0.048; near zero, −0.0005, in
quality-A/B tests at ±24 months). The share at or below the 0.80 ratio
line rises +6.2 percentage points at ±36 months, but that rise is not
statistically significant (p = 0.097, primary uniform kernel; interval
includes zero). There is no detectable jump in FEV1 z-score, and no
asthma-control claim is made (the asthma subgroup is
inconclusive/underpowered).

<a id="evening-hypokalemia-session"></a>

### evening-hypokalemia-session — Settled

[evening-hypokalemia-session](evening-hypokalemia-session/) —
*Settled.* Hypokalemia label (K <3.5) by attended exam session
(attended session is not assigned session; no causal claim):
3.49% morning attendees, 4.95% afternoon attendees, 6.90% evening
attendees in NHANES 2011–2018
(adjusted attended-evening − morning +3.64 pp), replicated in
held-out 1999–2010 (adjusted attended-evening − morning +2.90 pp
[95% CI 2.01, 3.78], n = 27,027), positive in all six held-out
cycles and in 10/10 cycles across the held-out and discovery eras;
a single K <3.5 value is a label, not a diagnosis.

<a id="pulse-session-panel"></a>

### pulse-session-panel — Settled

[pulse-session-panel](pulse-session-panel/) — *Settled.*
Adjusted pulse +1.88 bpm among afternoon/evening attendees vs morning
attendees, by attended exam session (attended session is not assigned
session; no causal claim) (NHANES 2011–2018, cohort n=21,399, pulse
available for n=20,592); pulse ≥90 bpm 7.0% among morning attendees,
9.4% among afternoon attendees, 10.9% among evening attendees;
weight/BMI/waist show no detectable attended-session difference. A
methods panel for adjusting by attended session, not a diagnosis
claim.

<a id="session-falsification-nulls"></a>

### session-falsification-nulls — Settled

[session-falsification-nulls](session-falsification-nulls/) —
*Settled.* Falsification controls for the session records
(attended session is not assigned session; no causal claim) against
pre-stated equivalence bounds: HbA1c mean, sodium, and MCV pass;
height behaves (adjusted attended-evening −0.14 cm [−0.53, 0.25], p = .47;
not an equivalence pass); the HbA1c ≥6.5% and Na <135 binary labels
are inconclusive
(estimates inside their bounds, intervals too wide for equivalence);
anti-TPO positivity among evening attendees vs morning attendees
is adjusted −2.28 pp (p = .040; adjusted n = 8,491), exceeding its ±2.0 pp bound,
decomposed as −0.44 / −10.04 / +0.21 pp across
2007–08 / 2009–10 / 2011–12 (20 events among evening attendees
in 2009–10), in the direction opposite the evening-attendee
TSH rebound. Evening attendees are
younger (SMD −0.27); afternoon attendees resemble morning attendees
(|SMD| ≤ 0.045). Licensed wording is "no material selection detected
in-cohort," never "selection excluded"; label-level equivalence is
unproven and no causal claim is made.

<a id="deadline-bunching-on-time-invisible"></a>

### deadline-bunching-on-time-invisible — Settled

[deadline-bunching-on-time-invisible](deadline-bunching-on-time-invisible/) — *Settled.* In a confirmatory held-out cohort (primary completion
in 2024, n=2,049; each trial at least 728 days past primary completion at
the 2026-12-29 pull, so day-365 outcomes are fully determined),
447/1,101 = 40.6% of industry-led trials first submitted results in days
331–365 vs 253/867 = 29.2% of sponsor-class-OTHER trials
(`leadSponsor.class` = OTHER only, a mixed academic/hospital/nonprofit/
other class; NIH, federal, network, individual, other-government and
unknown sponsor classes excluded) (+11.42 pp), and only
157/627 = 25.0% of industry submissions made on time (submitted ≤365 days)
were publicly posted by day 365 vs 192/481 = 39.9% (−14.88 pp) —
submission timing, not
rule-breaking; the
descriptive 2025H1 cohort attenuates (bunching gap +1.23 pp; component percentages rounded to one decimal, gaps canonical).

<a id="ctgov-posted-but-uninterpretable"></a>

### ctgov-posted-but-uninterpretable — Settled

[ctgov-posted-but-uninterpretable](ctgov-posted-but-uninterpretable/) — *Settled.* Among Phase 2/3 trials completed 2018–2023 with results
posted (two disjoint samples of 600, pooled n=1,200), 28.4% (99/349)
of Phase 3 randomized trials with a multi-group primary outcome post
it with zero statistical analyses, the Limitations & Caveats field
is empty in 89.6% (1,075/1,200), and a subgroup-indicating
outcome/adverse-event group title
(a search proxy) appears in 0.7% (8/1,200), hand-checking to true
demographic breakouts in 4 of the 8 proxy hits, i.e. 0.3% of sampled
trials (4/1,200 pooled; validation 2 of 5 hits, 2/600 = 0.3% of that
sample — not a census true rate, as the proxy can miss breakouts
carried in outcome titles), despite baseline sex/race in 100%
(1,200/1,200 each) — visibility in the public record, never
noncompliance, and a persistence composite, not a
discovery (percentages rounded to one decimal).

<a id="ctgov-design-field-census"></a>

### ctgov-design-field-census — Settled

[ctgov-design-field-census](ctgov-design-field-census/) — *Settled.* Among the 8,281 interventional ClinicalTrials.gov
records coded both *Randomized* (allocation) and *Single Group
Assignment* (intervention model), 75.3% list two or more arms and
57.4% list two or more arms including a comparator — in most of these
records at least one design field is wrong, and the arm list usually
shows it is the "single group" label. For single-group records
overall (126,495), there is no census: a non-random era-stratified
sample (first 250 API-returned records per era, n=1,000) found 10.1%
multi-arm (era-reweighted estimate ≈12,855 of 125,965 era-dated
records) — a sample result that may not represent the whole group,
not a registry-wide rate; the reverse error is small
(0.7% of randomized, double-masked records list a single arm). A
registry data-quality audit only: it says nothing about whether any
individual trial was well conducted.

<a id="pllr-pregnancy-letter-persistence"></a>

### pllr-pregnancy-letter-persistence — Settled

[pllr-pregnancy-letter-persistence](pllr-pregnancy-letter-persistence/) — *Settled.* In a 2026-12-29 snapshot of FDA Structured Product
Labels joined to the NDC Directory, 492 of 3,481 marketed generic names
(14.1% rounded, a conservative phrase-based floor) had a label revised in 2024 or later still
carrying the "Pregnancy Category" phrase in its pregnancy section,
years after the PLLR removal deadlines (2018; last cohort 2020) —
persistence in the public label corpus, not proof of noncompliance.

<a id="geriatric-label-insufficiency"></a>

### geriatric-label-insufficiency — Settled

[geriatric-label-insufficiency](geriatric-label-insufficiency/) — *Settled.* In a 2026-12-29 snapshot of current FDA labels for
ingredient-deduped new drugs approved 2012–2025 with a geriatric-use
section, 216 of 535 labels (40.4%) carry a statement that studies did
not include enough patients aged 65+ to determine whether they respond
differently (90 of 210, 42.9%, for 2021–2025 approvals vs 106 of 277,
38.3%, for 2012–2019 — difference +4.6 percentage points, 95% CI
−4.2 to +13.4, so no detected improvement; the interval includes no
change and up to about 4 percentage points of improvement, and does
not establish a rise; 198 of 511,
38.7%, in the geriatric-relevant subset), and only 13 of 535 (2.4%)
mention age 85 at all. Classifier fresh blinded holdout accuracy was
141 of 150 (94.0% point estimate, Wilson 95% CI 89.0–96.8; the lower
bound is below 90%, so this is not ≥90% with 95% confidence) — a dated
census of label text, not evidence about safety or efficacy in older
patients.

<a id="glp1-function-gap"></a>

### glp1-function-gap — Settled

[glp1-function-gap](glp1-function-gap/) — *Settled.* Among
56 large (enrollment ≥100), long (≥52 weeks), phase 2/3
semaglutide/tirzepatide obesity trials (2019–2026 starts,
ClinicalTrials.gov pull 2026-12-29), screened from 891 deduped
interventional semaglutide/tirzepatide registry records pulled with no
condition filter at the query stage (the 891 were not all eligible
trials), named grip, chair-stand,
walking-speed, and strength outcomes were prespecified in 0 of 56
trials and any objective performance test in 5 of 56 (all
heart-failure or kidney-disease trials; the 0 of 50 figure for the
post-hoc subset excluding all 6 heart-failure/kidney-disease trials
is descriptive only, not the headline denominator),
while patient-reported physical function appeared in 26 of 56; in
0 of 20 trials with posted results was the percentage aged 65+
extractable — a registry prespecification/reporting gap, not proof
function was never measured.

<a id="grip-combined-cutoff"></a>

### grip-combined-cutoff — Preliminary

[grip-combined-cutoff](grip-combined-cutoff/) — *Preliminary.*
In NHANES 2011–2014, applying EWGSOP2 single-hand low-strength cutoffs
(<27 kg men, <16 kg women) to combined grip strength `MGDCGSZ` — the sum
of the best reading from each hand — suppresses low-strength prevalence
roughly 40-fold compared with the same cutoffs on the maximum single-hand
trial: age ≥60, 0.14% (SE 0.07) vs 5.61% (SE 0.57), n = 3,020,
survey-weighted (ratio ~39× at ≥60; ~44× at ≥50, ~45× at ≥65, ~44× at
≥70, similar in men and women). First-trial-only gives 8.70% at ≥60, so
trial choice also matters (5.46 pp combined-vs-single gap vs 3.09 pp first-trial gap at age ≥60). Variable–cutoff mismatch only: not a
sarcopenia prevalence estimate, not a claim about which cutoff is
clinically correct (cutoff choice itself is contested), and no health
outcomes assessed. Dominant-hand-only gives 7.35% (SE 0.76) at age ≥60, so the
max-single-hand headline is conservative; independent re-run and claims
audit are logged in its CHANGELOG, with no promotion logged. No prior
correction/audit paper was found in searches dated 2026-12-30 — a
search-bounded statement, not a priority claim.

<a id="ckd-screening-frontier"></a>

### ckd-screening-frontier — Preliminary

[ckd-screening-frontier](ckd-screening-frontier/) — *Preliminary.*
Pooled NHANES 2011–Aug 2023 (n=28,326, known kidney disease excluded): diabetes-only
flagging misses 51.7% [46.4, 57.0] of high-risk single-measure findings
(UACR≥300 or eGFR<45; single-visit ≠ confirmed CKD, persistence unmeasured);
KDIGO-core subset flags 41.8% [40.6, 43.0], captures 88.7% [85.7, 91.2];
core-or-age≥55 captures 92.0% at 165 [102, 268] incremental flags per extra
case. Diagnosed-only core captures 84.5% [81.4, 87.1]. E3 is a lab-criteria-like
phenotype, not SGLT2 eligibility. Prevalent yield only, no screening recommendation.

<a id="certain-agreements"></a>

### certain-agreements — Preliminary

[certain-agreements](certain-agreements/) — *Preliminary.*
Among interventional ClinicalTrials.gov records with results first
posted 2018–2024 with at least one PI who was not a sponsor employee, 13,711/25,880 (53.0%) reported a sponsor agreement
restricting PI discussion/publication, and 9,231/13,711 (67.3%) of
those restrictions were classified only as "OTHER" (snapshot
2026-12-30; all-employee-PI records excluded; restriction type missing 13.2% of restrictions).
Restrictive share by lead-sponsor class: INDUSTRY 79.7%
(12,447/15,625; OTHER 71.5% of its restrictions), NETWORK 60.5%,
NIH 52.8% (mostly ≤60-day embargo; OTHER only 7.8%), OTHER
(heterogeneous) 7.4%, FED 2.8%. Era: 55.3% restrictive
(2018–2020) → 51.1% (2021–2024), OTHER share 69.9% and 65.1% (missing-type artifact: among typed restrictions 77.0% and 78.0%; composition confounds trend).
OTHER free text
(9,242 records; 8,566 with text; regex coding, aggregates only,
categories overlap): 19.9% match a narrow plain-≤90 keyword heuristic (regex-match rate; hand-coded plain-only ≈5.0%); keyword mentions: multi-site terms 32.1%, consent/approval terms 16.5% (denominator all 9,231 OTHER incl. 665 no text). Independent full re-run exact; hand-coding validation n=240. Not suppression,
censorship, or proof any publication was delayed: bounded LTE60/GT60 are 19.5% of restrictions, registry summary is not contract text, 665 OTHER records have no text, denominator is results-posters only (survivorship). Regex shares are keyword mentions, not hand-coded truth. No priority claim: 2009 poster (n=594), Stretton et al. 2016, and Chen, Wang & Zhang 2026 working paper precede it; no all-sponsor-class 2018–2024 OTHER-share census found in searches 2026-12-30 — search-bounded, not firstness.
Independent re-run exact, hand-coding validation, and claims audit
logged at publish; human second coder/external review owed before Settled.

<a id="curcumin-meta-unit-audit"></a>

### curcumin-meta-unit-audit — Preliminary

[curcumin-meta-unit-audit](curcumin-meta-unit-audit/) — *Preliminary.*
Methods audit only, no efficacy claim, depression pool only:
Musazadeh et al. 2026 published SMD −0.76, p = 0.001, 8 RCTs,
N = 1,658 reconstructs as 13 rows from 7 contributing trials, counted
1,623 vs 695 unique participants as tabled (468 excluding the
type-2-diabetes PHQ-9 trial; 1,623/695 = 2.34×; GRADE 1,658 includes
35 from the excluded Sanmukhani contrast). Yaikwawong enters as four
identical rows (32.04% weight, visit unidentifiable); Yu and Panahi
each twice under two scales on the same patients; Lopresti twice for
two dose arms vs one shared control. One-row-per-trial sensitivities
span p = 0.047–0.081 (2 of 8 significant); first-listed −0.596,
p = 0.052 DL / 0.036 REML — a sensitivity range, not a unique
correction or null finding. One-row-per-trial with the single retained
Yu (HDRS) sign reversed, consistent with mixed coding, gives −0.843
(Hartung–Knapp CI −1.235 to −0.451; I² 92.2% → 69.3% B→E). Authors
disclosed repeated rows/13 comparisons and call the effect fragile,
GRADE low; inconsistency is not fraud, no intent imputed, authors
invited to correct via repo issues (not contacted). Depressive-
symptoms pool: 11 comparisons/11 trials, no row-count duplication
apparent, not otherwise audited.

<a id="youth-acr-confirmation"></a>

### youth-acr-confirmation — Preliminary

[youth-acr-confirmation](youth-acr-confirmation/) — *Preliminary.*
Among youth 6-19 with both samples, random-positive ACR>=30 was 13.33%, both-positive 1.98%, confirmation 14.88% vs 48.93% at age 50+ (chosen contrast). Not KDIGO persistence or CKD; qualitative phenomenon prior art, observed quantification is the claim.

<a id="urine-creatinine-correction-uptake"></a>

### urine-creatinine-correction-uptake — Preliminary

[urine-creatinine-correction-uptake](urine-creatinine-correction-uptake/) — *Preliminary.*
1/33 full primary + 1/33 partial stated urine correction; 2005-06 albuminuria 9.62% raw to 10.08% corrected (+0.457pp SE 0.126). Trend difference is not statistically significant; stated is not done.

<a id="nhanes-weight-identifiability"></a>

### nhanes-weight-identifiability — Preliminary

[nhanes-weight-identifiability](nhanes-weight-identifiability/) — *Preliminary.*
Only 9/52 (17.3%) identifiably stated the correct weight; 25/52 generic, 11/52 none. Reporting audit only; generic/unstated does not prove wrong, and most papers predate Jan 2026 guidance.

### namcs-visit-time — Preliminary

[namcs-visit-time](namcs-visit-time/) — *Preliminary.* NAMCS 2019
reported visit times heap on round numbers while imputed times are
smoothed; threshold shares differ by regime (≤15 min 43.52% vs
30.11%). Measurement audit only; multi-year replication and
design-based CIs pending.

<a id="qt-torsade-monitoring-language"></a>

### qt-torsade-monitoring-language — Preliminary

[qt-torsade-monitoring-language](qt-torsade-monitoring-language/) — *Preliminary.*
859/2,474 (34.7%) harmonized US prescription label documents whose
Warnings and Precautions or Warnings section mentions torsade/torsades
contain no ECG string in six checked sections; 310/2,474 (12.5%) contain
neither an ECG nor an electrolyte string there. Documents, not drugs;
string absence is not evidence monitoring was required or omitted in
error. Independent rerun + stratified holdout + claims audit logged;
adversarial correction of first-draft definitions recorded in package.

### smartwatch-ecg — Preliminary

[smartwatch-ecg](smartwatch-ecg/) — *Preliminary.* Post-exercise
inconclusive labels rose to 27.4% (89/325) from 9.9% pre (32/322),
paired +17.7 pp, driven by the documented >100 bpm gate. One device,
healthy young cohort; 12-lead adjudication pending.

<a id="sleep-instrument-uptake"></a>

### sleep-instrument-uptake — Preliminary

[sleep-instrument-uptake](sleep-instrument-uptake/) — *Preliminary.* Short sleep <7h 35.65% (2009–14) → 21.79% (2015–18) across the 2015 instrument change already documented by Wang et al. 2023; in a non-representative 24-paper convenience sample, 19/20 classifiable spanning papers pooled without era separation (the one that did is Wang itself). Sample counts, not field prevalence. Independent rerun + claims/accessibility/attacker audits recorded at publish; record-specific Settled gates named in package remain open.

<a id="cotinine-pool-composition"></a>

### cotinine-pool-composition — Preliminary

[cotinine-pool-composition](cotinine-pool-composition/) — *Preliminary.* Current cigarette smokers fell from 75.5% to 57.1% of the cotinine ≥10 ng/mL pool while nonsmokers rose 20.2% → 42.4% (unclassified 4.3% → 0.5%); source of most nonsmoker membership not identified. SMDANY derivation changed 2021–23 despite stale codebook text. Independent rerun + claims/accessibility/attacker audits recorded at publish; record-specific Settled gates named in package remain open.

### tianeptine-faers — Preliminary

[tianeptine-faers](tianeptine-faers/) — *Preliminary.* FAERS US
suspect count is 54 ever with 0 received in 2023/2024 under stated
queries; CAERS routing shown alongside. Reporting-system count only;
NPDS series and CAERS dedupe pending.

<a id="proxy-self-general-health"></a>

### proxy-self-general-health — Preliminary

[proxy-self-general-health](proxy-self-general-health/) — *Preliminary.* NHANES 2001–2018 paired general health: discordance 61.73% (SE 0.75, n=6,857) at ages 12–15 (proxy household/self MEC) vs 42.73% (SE 0.86, n=6,668) at 16–19 (self/self), excess 19.00pp (SE 1.03), an age-group contrast not a randomised respondent effect. Household-better 46.79% vs control 28.15%; MEC-better 14.93% vs 14.57%. Fair/poor 4.83% proxy vs 8.04% self at 12–15. Johnson & Wang (Pediatrics 2008) analysed NHANES 2001–2002 ages 12–15; pooled nine-cycle/control quantification is this record's contribution, search-bounded. Independent rerun byte-identical and claims audit recorded 2026-12-30; proxy-identity/language gates open.

<a id="ige-panel-size-cliff"></a>

### ige-panel-size-cliff — Preliminary

[ige-panel-size-cliff](ige-panel-size-cliff/) — *Preliminary.* NHANES 2005–2006 protocol assigned 9 allergens ages 1–5 and 19 at 6+. Ages 6–11 (n=924): any-of-9 40.83% (SE 1.86) vs any-of-19 45.31% (SE 2.43), inflation +4.48pp (SE 1.21); complete-panel sensitivity +4.49pp (SE 1.27, n=898). Drivers on analytic sample overlap and do not sum (rye grass 2.92pp largest). Boundary single years 42.09% vs 41.87% harmonised, difference −0.22pp (SE 5.32), imprecise. Salo et al. 2014 published panel-specific prevalences; harmonised inflation search-bounded, supplement unchecked. Independent rerun exact and claims audit recorded 2026-12-30; single-cycle limit permanent.

<a id="nonsystematic-ae"></a>

### nonsystematic-ae — Preliminary

[nonsystematic-ae](nonsystematic-ae/) — *Preliminary.* Among ClinicalTrials.gov interventional trials with results first posted 2018–2024 and at least one typed AE row, 24.3% (6,533/26,897 typed; 17.7% of all 36,847) label every typed AE row non-systematic (sponsor-reported, fuzzy boundary); 9,554 no-row and 396 type-missing trials are excluded from the typed denominator. Era share 23.2–26.5% of typed. Lower reported affected proportions are descriptive only (mortality also lower; no undercount magnitude identified). Independent re-run exact, protocol hand-validation n=100 (pipeline error 0/100; clear discordance 4/40 all-non-systematic, corrected share near 21.9%), claims/novelty/accessibility/attacker audits recorded at publish; condition/oncology sensitivity and larger hand-validation remain open.

### ada-2027-sglt2-at-risk — Preliminary

[ada-2027-sglt2-at-risk](ada-2027-sglt2-at-risk/) — *Preliminary.* ADA 2027 Rec. 11.5 "at risk for ASCVD" has no operational threshold; ADA-anchored readings capture 47.0% (ADA/EASD age ≥55 + ≥2 risk factors) vs 78.6% ("multiple risk factors", any age; 64.6–90.8% by factor list) of the no-CKD, no-established-ASCVD denominator (NHANES 2017–Mar 2020, n=512, 10.67M complete-case; replicated 2021–2023). Implementation ambiguity only; most of the larger group was already Rec. 10.42-recommended; no benefit/overtreatment claim. Independent rerun,
definition gate, PREVENT arms, replication, and claims/accessibility/
attacker audits recorded at publish; Settled gates (app/pocket-chart
and abridged-edition definition check, benefit/harm layer, external
review) remain open.

<a id="ipd-unresolved"></a>

### ipd-unresolved — Preliminary

[ipd-unresolved](ipd-unresolved/) — *Preliminary.* Among 26,506 completed interventional trials first posted ≥2016 with posted results (snapshot 2026-12-30), ABSENT (no IPD module) was 5,711 (21.5%) and UNDECIDED was 1,219 (4.6%), always split, never pooled; Start ≥2019 ABSENT 2,568/14,986 (17.1%), UNDECIDED 485/14,986 (3.2%). YES all-3 field presence 3,461/5,978 (57.9%; 75.9% all-3-or-URL, sponsor ordering reverses, no ranking claimed). Independent rerun exact, hand-check 40/40, claims/attacker audits applied. Not non-compliance/refusal/actual sharing; Chen 2024 and Zhang 2025 prior art cited, no priority claim.

<a id="dmc-field-validity"></a>

### dmc-field-validity — Preliminary

[dmc-field-validity](dmc-field-validity/) — *Preliminary.* The ClinicalTrials.gov `oversightHasDmc` field encodes sponsor-account conventions (NCI-lead Phase 3 2015–24 explicit No 71/74 = 95.9% of Yes+No, 0 missing, vs other-NIH 0/29 with 10/39 missing; NCTN groups 0.0–68.4% across classes) plus selective non-entry (DMC missing 16.0% of 95,004 vs design fields ≤0.23%; 92.0% of DMC-missing have neighbouring FDA item filled). Audited protocol validation: documented DSMBs in ≥15/95 residual explicit-No and ≥20/60 field-missing; only 3/95 confirmed absent. Census rerun exact. Never pool Yes/No/Missing; not DSMB absence in care or non-compliance; corrected residual scenarios ~5–7% secondary with formal bounds 0.31%–~8.25%.

<a id="total-arsenic-reflex-speciation"></a>

### total-arsenic-reflex-speciation — Preliminary

[total-arsenic-reflex-speciation](total-arsenic-reflex-speciation/) — *Preliminary.* NHANES adults n=4,765: reflex ≥10 triggers 31.34%, 97.7% toxic <35; total ≥35 n=508, 91.7% toxic <35 but 23.4% ≥20. No abstinence; analytic stratum not lab flag. Independent rerun exact; claims/attacker/accessibility fixes applied. AI-assisted, not peer reviewed.

<a id="stic-breakpoint-tables-retained"></a>

### stic-breakpoint-tables-retained — Preliminary

[stic-breakpoint-tables-retained](stic-breakpoint-tables-retained/) — *Preliminary.* 179/2,664 (6.7%) marker-defined labels retain zone-diameter text; any-field sensitivity 184/2,810=6.5%. Not population noncompliance. Independent rerun exact; claims/attacker/accessibility fixes applied. AI-assisted, not peer reviewed.

<a id="chapman-shaoxing-qtc-bazett-provenance"></a>

### chapman-shaoxing-qtc-bazett-provenance — Preliminary

[chapman-shaoxing-qtc-bazett-provenance](chapman-shaoxing-qtc-bazett-provenance/) — *Preliminary.* Bazett within 2ms 100%; adults prolonged 21.7% vs 8.7% Fridericia, restricted 12.7% vs 6.0%. Cohort prevalence not generalisable. Independent rerun exact; claims/attacker/accessibility fixes applied. AI-assisted, not peer reviewed.

<a id="whtr-vs-waist-measure-choice"></a>

### whtr-vs-waist-measure-choice — Preliminary

[whtr-vs-waist-measure-choice](whtr-vs-waist-measure-choice/) — *Preliminary.* ADA Obesity Association 2026 Rec 3.3a/3.3b either/or central-adiposity gate audited in pooled NHANES 2017–2023 (n=13,672; deciding band n=4,461): WHtR+ 94.2% (93.0–95.2) vs waist+ 55.5% (53.2–57.9), waist-only 0.1%. Sanctioned waist alternative would classify 58.4% of band men vs 15.1% of band women differently under single-measure implementation — largely threshold algebra (13.6 vs 6.7 cm), not a biological sex finding; Rec 3.3a/3.3c overlap stated. WHtR-only burden intermediate (above neither, below both-positive within sex-by-age cells), no equivalence claim. Independent rerun exact, claims/novelty/accessibility/attacker audits at publish; prevalence consequence already published and not claimed.

<a id="ckm-gates"></a>

### ckm-gates — Preliminary

[ckm-gates](ckm-gates/) — *Preliminary.* PREVENT-HF ≥5% biomarker gate audited both-halves: era NHANES 1999–2004 corrected n=7,307 (truncated-MCQ flaw disclosed, flawed numbers retired), gate yield at NT-proBNP ≥125 is 41.2% vs age ≥62 43.5% (paired −2.3pp, −4.2 to −0.4); at age-adjusted/≥250–450 endpoints gate sensitivity +1.8 to +3.2pp with every paired CI including 0. Modern leg: ADA 2027 Rec 10.40 narrows ADA 2026 universal consider-screening, leaving 5.06M/5.03M diagnosed diabetics (6.15M/6.35M including undiagnosed) outside the explicit recommendation among PREVENT-applicable diabetics (~64% of diabetics 30–79), hs-cTn/BNP offsets stated. Era yield × modern burden is a labelled scenario only; NT+ ≠ incident HF. Independent rerun exact; claims/novelty/accessibility/attacker audits at publish.

### beers-2019-2023-reclassification — Preliminary

[beers-2019-2023-reclassification](beers-2019-2023-reclassification/) — *Preliminary.*
MEPS 2021–2023, civilian non-institutionalized adults 65+: strictest
unconditional Beers 2019→2023 delta 0.00pp; initiation-aware newly
flagged 2.54–2.79pp vs naive prevalent-use 3.80pp, glipizide-led
(upper-bound proxy, barriers exception unobservable). Aspirin
scenario-only. Qualified-baseline primary and external review pending.

<a id="ra-dmard-concordance"></a>

### ra-dmard-concordance — Preliminary

[ra-dmard-concordance](ra-dmard-concordance/) — *Preliminary.* RA label 4.13%, DMARD concordance 10.31% vs OA 1.12%, concordant core 0.43%; concordant ≠ confirmed, non-use ≠ false RA; 2011 code-flip trap quantified. Independent rerun exact/matched, claims/novelty/accessibility/attacker audits at publish, fixes applied. AI-assisted, not peer-reviewed, not clinical guidance.

<a id="pir-missingness-drift"></a>

### pir-missingness-drift — Preliminary

[pir-missingness-drift](pir-missingness-drift/) — *Preliminary.* PIR missing 12.40%→3.93% trough→17.87% (MEC 13.78%), selected; IPW modest MAR-conditional, worst-case gradient bounds 41.1pp not sign-identified; public decomposition lost in P_DEMO/DEMO_L. Independent rerun exact/matched, claims/novelty/accessibility/attacker audits at publish, fixes applied. AI-assisted, not peer-reviewed, not clinical guidance.

### sex-steroid-label-instability — Preliminary

[sex-steroid-label-instability](sex-steroid-label-instability/) — *Preliminary.*
Bridging-equation trap at female testosterone levels, 2017 SHBG era step
(including children 6–11), and recorded-session label differences in men,
with Taylor SEs and independent rerun. Representative uptake audit pending.

### fibroscan-wand-mix — Preliminary

[fibroscan-wand-mix](fibroscan-wand-mix/) — *Preliminary.* CAP elevation
with XL wand plus LSM threshold crossing (not a single-sign label bias)
in the BMI 30–<40 overlap band, with uptake census. Census second coding
and heterogeneity decomposition pending.

<a id="aldosteronism-screening-discordance"></a>

### aldosteronism-screening-discordance — Preliminary

[aldosteronism-screening-discordance](aldosteronism-screening-discordance/) — *Preliminary.* Endocrine Society 2025 screen-all-hypertensives (conditional, low certainty, no numeric threshold) vs AHA/ACC 2025 targeted Class 1 / stage-2 Class 2b gates, NHANES 2017–Mar 2020 diagnosed hypertensives (n=2,980, 72.6M): Endocrine-only 71.6% [68.3–74.8] vs observable Class 1 + witnessed-apnea OSA proxy, 51.1% [48.6–53.5] adding measured stage-2 Class 2b, 13.3% [10.4–16.1] under stage-2-or-medicated reading — quote the range, never a single number. Combination pills split into classes; adrenal/family-history unobservable so figures are upper bounds; ESC 2024 broadly aligns with Endocrine. Independent rerun exact; no priority claim; not clinical guidance.

<a id="lung-screening-heaping"></a>

### lung-screening-heaping — Preliminary

[lung-screening-heaping](lung-screening-heaping/) — *Preliminary.* Heap-at-cliff audit of USPSTF 2021 lung-screening gates (age 50–80, ≥20 pack-years, quit ≤15y): intensity heap at exactly 20/day (28.0% NHANES 2013–18, 29.8% BRFSS 2022, neighbours ≈0), quit-exactly-15y = 5.8% of NHANES 2013–18 eligible (5.5% pooled); fragile 15–25 pack-years 18.8% modern / 21.9% BRFSS / 17.3% pooled (pooled fails ≥20% bar); ±5 cig/day flips are perturbation sensitivity, not misclassification. Excess-15 4.0% of USPSTF-eligible is an upper bound (generic 5y rounding, net plausibly ~half); ACS 2023 is quit-heap-invariant but pack-year-fragile at its added margin; ACS-vs-USPSTF counts scooped (Landy/Liu/Manful), not claimed. Independent rerun exact (11/11).

<a id="supplement-assigned-labels"></a>

### supplement-assigned-labels — Preliminary

[supplement-assigned-labels](supplement-assigned-labels/) — *Preliminary.* NHANES dietary-supplement label matching audited across five cycles (2011–2023): in Aug 2021–Aug 2023, 31.2% (SE 1.7) of supplement users (n=3,762) had at least one reasonable/default/no-match label (codes 4–6), 28.9% reasonable/default alone, 4.1% no-match alone; 16.9% of supplement reports assigned. Assigned labels carry about one-sixth to one-fifth of mean-daily supplement nutrient intake (selenium 19.7%, iron 19.1% with top-product concentration disclosed, zinc 17.1%, folate 16.8%, iodine 16.6%; B6 20.4% wide CI, not ranked). Supplement-alone UL classification dependence: iron 3.8%→3.2%, zinc 4.5%→3.6% under the extreme drop bound — not excess-intake prevalence (ULs are total-intake). Report-level distribution and era break already published by NCHS (Mar 2025 whitepaper Fig. 3); residue is user rates, nutrient shares with SEs, and UL sensitivity, search-bounded, no priority claim. Independent fresh-download rerun exact; claims/novelty/accessibility/attacker audits at publish.

<a id="bariatric-payer-discordance"></a>

### bariatric-payer-discordance — Preliminary

[bariatric-payer-discordance](bariatric-payer-discordance/) — *Preliminary.* NHANES 2021–23 person-level census crossing measured BMI × payer-as-administered × ASMBS 2022 tier × NIH/CMS payer template: insured discordant 33.26M [28.98–37.55] (recommend tier 20.64M + consider tier 12.63M, medium comorbidity definition), 51.4% of insured ASMBS-any; Medicare 12.15M / 58.2% vs template-eligible 8.73M (only one of the three large payers where discordant exceeds template-eligible; small other-gov/military also exceeds, sensitivity-only). Tier flip under crossed definitions, plan-mix bounds, pooled-cycle sensitivity; plain ASMBS-vs-NIH expansion already published (STEPS 2026), not claimed. Independent fresh-download rerun 189/189 cells exact; attacker re-score 21/30 conditional. Discordant ≠ denied, demand, or recommendation for surgery; not clinical or coverage guidance.

<a id="hrsa-presence-capacity"></a>

### hrsa-presence-capacity — Preliminary

[hrsa-presence-capacity](hrsa-presence-capacity/) — *Preliminary.* HRSA health-center register (warehouse Dec 29, 2026; 18,491 active sites) tier census joined to UDS 2024 volume and CHR 2025 counties: full-tier (permanent + freestanding + ≥40 h/week) 10,443 = 56.5%; permanent ≥40h any setting 64.5%, permanent ≥30h 69.3%. Thin presence under the headline full-tier definition: 135 CHR counties / 4.61M residents with a listed site but no full-tier site (broader floor 114 / 4.00M; all-FIPS counts in CSV). Volume translation (UDS 2024, newer UDS 2025 disclosed): school sites 26.3% of 17,074 sites vs school-based patients 3.58% of 33.85M, share ratio ~0.14 by allocation with overlap/suppression caveats; hours deflation only 1.03–1.06×; org gradient demoted as largely mechanical (elasticities 0.83 vs 0.13). School share/seasonal counts/missingness already published Dec 2026 (Factbook; AcademyHealth May 2026; gov.house/KFF on UDS 2025) — residue is tier census, thin counties with strata collapse, and the volume join. No rural/poverty/race disparity claim. Independent fresh-download rerun exact; claims/novelty/accessibility/attacker audits at publish.

<a id="isp-ecg-renumbering"></a>

### isp-ecg-renumbering — Preliminary

[isp-ecg-renumbering](isp-ecg-renumbering/) — *Preliminary.* 432/475 (90.9%) renumbered under same split+file_name, 475/475 exact v1 match; undocumented in version descriptions, latest-version currency unresolved; CC BY-ND aggregates only. Independent rerun exact/matched, claims/novelty/accessibility/attacker audits at publish, fixes applied. AI-assisted, not peer-reviewed, not clinical guidance.

<a id="birthing-friendly-descriptive"></a>

### birthing-friendly-descriptive — Preliminary

[birthing-friendly-descriptive](birthing-friendly-descriptive/) — *Preliminary.* 97.7% Yes (2,242/53); designated Bottom share 26.3% vs 25.3% base; descriptive only, no safety claim either direction; Bonheur 2025 credited. Independent rerun exact/matched, claims/novelty/accessibility/attacker audits at publish, fixes applied. AI-assisted, not peer-reviewed, not clinical guidance.

### hev-igm-audit — Preliminary

[hev-igm-audit](hev-igm-audit/) — *Preliminary.* Reflex design break makes NHANES HEV IgM non-trend-comparable; 1.616% floor vs 2.143% measured predecessor; incidence arithmetic fails under stated assumptions.

### cms-star-label-transport — Preliminary

[cms-star-label-transport](cms-star-label-transport/) — *Preliminary.* Cross-program juxtaposition + verified era baselines; Dec 2026 prior reporting credited; carryover chain-confounded.

### benchmark-prior — Preliminary

[benchmark-prior](benchmark-prior/) — *Preliminary.* Deposited JAMA subset correct-answer C share 37.7% (496/1,314) vs balanced NEJM; deposit audit finds no file identifiable as model output. Exact instance + contrast + audit only, no exploitation claim.

### long-covid-harmonization — Preliminary

[long-covid-harmonization](long-covid-harmonization/) — *Preliminary.* 2023 current long COVID 7.12% BRFSS vs 3.60% NHIS valid-response (1.80 all-adult); report survey-specifically, do not average, BRFSS 2022-2023 not a trend.

### rural-gap — Preliminary

[rural-gap](rural-gap/) — *Preliminary.* Absolute levels lead: both groups worst high-rural, ratio compresses 1.62 to 1.35 by faster White worsening. Descriptive replication, not rural equity, not causal.

### gwas-ancestry-multiplicity — Preliminary

[gwas-ancestry-multiplicity](gwas-ancestry-multiplicity/) — *Preliminary.* Dated update audit with denominator ladder and UKB attribution range; summed N never quotable without denominator + UKB share.

### lactation-evidence-ladder — Preliminary

[lactation-evidence-ladder](lactation-evidence-ladder/) — *Preliminary.*
Classified R1 (no human-milk data stated) for 63.4% of 1,739
substance-set keys vs 38.8% of label documents; validation-adjusted
67.5%. Human validation pending; Byrne 2020 / Patel 2023 prior art.

<a id="retracted-rct-citation-coding"></a>

### retracted-rct-citation-coding — Preliminary

[retracted-rct-citation-coding](retracted-rct-citation-coding/) — *Preliminary.* 66 RCTs retracted in 2023 cited 114 times by 2024–2026 systematic reviews/meta-analyses/guidelines; 66 pairs codable from open full text. Second-coding of all 34 originally pooled pairs corrected pooled 34→29/66 (43.9%) and flagged pooled+search-after-retraction+no text acknowledgement 14→13/66 (19.7%, Wilson 11.9–30.8; strict quantitative-pooling sensitivity 11/66). Pooled search-before 14/29, unknown 2/29 — knowability inseparable. Excluded 15/66, cited-only 15/66, unclear 7/66 (those roles not second-coded). Manski bounds over all 116: 11.4–53.5%. No corrected estimates computed, no intent/fraud claim, guideline citations uncodable. VITALITY/Possamai/Kataoka/Tang & Cai own the phenomenon and materiality; residue is search-date knowability on the 2023 cohort into 2024–2026 with open pair-level data, search-bounded, no priority claim.

<a id="ctgov-denominator-exceeds-started"></a>

### ctgov-denominator-exceeds-started — Preliminary

[ctgov-denominator-exceeds-started](ctgov-denominator-exceeds-started/) — *Preliminary.* ClinicalTrials.gov API v2 census (HasResults, PARALLEL, results 2008–2026; frame 44,929, eligible 38,080): first-primary analyzed summed over groups >1.05× started in 1,015 (2.67%), >2× in 228 (0.60%), median excess ratio 1.89; 801 (2.10%) remain after excluding overlap-titled groups (rerun-corrected from 799). All excess units labelled "Participants". Hand-coded taxonomy n=80, second-coded 92.5% category agreement: overlapping 36%, anatomical 20%, screened 14%, repeated/reader 14%, per-regimen 10–15%, unexplained 2–6%. Parallel single-period only, first primary only, era/sponsor unadjusted. Excess ≠ error or non-compliance; claim is about naive structured reuse. Independent fresh census rerun exact; search-bounded novelty, no priority claim.

<a id="monofilament-one-site-share"></a>

### monofilament-one-site-share — Preliminary

[monofilament-one-site-share](monofilament-one-site-share/) — *Preliminary.* NHANES 1999–2004 age ≥40: ≥1-site insensate 13.15% vs ≥2 sites 6.20% (2.12×); exactly-1-site is 52.89% (SE 1.80; 95% CI 49.4–56.4%, includes 50%) of positives — about half, not a proven majority. Census: 30/34 plain stated ≥1 primary (32/34 incl. bilateral/implied), ≥2 sensitivity 1/34, one coder, second coder owed. No gold standard; exactly-1 is intermediate, not noise.

<a id="ogtt-draw-timing"></a>

### ogtt-draw-timing — Preliminary

[ogtt-draw-timing](ogtt-draw-timing/) — *Preliminary.* NHANES 2007–2016: mean draw 111.38 min, 88.49% before 120 min (n=9,331); adjusted slope −3.30 mg/dL per +10 min (SE 0.59, n=9,265), adjustment-dependent (unadjusted −1.41); model-standardised ≥140 ≈18.8–19.7% / ≥200 ≈4.7–5.0%, ranges not single points. Observational, not re-measurement, not clinical guidance.

<a id="taste-order-label"></a>

### taste-order-label — Preliminary

[taste-order-label](taste-order-label/) — *Preliminary.* Weak-salt failure 19.7% last vs 3.5% first (+16.2 pp); any-of-3 label 33.5% vs 21.8%, quinine-only label invariant. Completers, single cycle.

### finasteride-query-artifact — Preliminary

[finasteride-query-artifact](finasteride-query-artifact/) — *Preliminary.*
749 naive hits vs 61 same-entry suspect+topical reports (12.3x);
post-alert counts decompose into stimulated reporting, manufacturer
route-miscoding contamination, and duplicates. No safety claim.

### cgm-identity-fragmentation — Preliminary

[cgm-identity-fragmentation](cgm-identity-fragmentation/) — *Preliminary.*
Exact generic-name search misses 28.2% of QBJ reports; 2026 capture
collapse is a naming/backfill/partial-year artifact. QBJ alone is
not the CGM universe; adjacent codes listed.

### dietary-respondent-rd — Preliminary

[dietary-respondent-rd](dietary-respondent-rd/) — *Preliminary.*
Screening-age birthday RD: helper loss +76.2pp, foods -1.79, energy
range-disclosed, falsification/placebo/donut checks logged. Day-2
replication and uptake census pending.

<a id="ctgov-actual-start-date-heaping"></a>

### ctgov-actual-start-date-heaping — Preliminary

[ctgov-actual-start-date-heaping](ctgov-actual-start-date-heaping/) — *Preliminary.* Full ClinicalTrials.gov census (618,020 records, snapshot 2026-12-30): 21.14% of interventional ACTUAL day-precision start dates fall on day 1 (55,099/260,630), 6.43x the month-length-adjusted uniform benchmark (3.29%); excess is baseline-dependent (14.1-18.5pp) and is not a placeholder count. Month-only ACTUAL entry collapses for start years >=2018 coincident with the day-required rule (timing only, no causal claim). Crude sponsor-class rates differ (OTHER 25.64%, INDUSTRY 7.01%, NIH 4.12%; era-standardized similar) with phase/status standardization pending - no sponsor ranking. Flip-risk zone 2.01% (first-posted clock) is a zone of possible ordering flips, not observed misclassification. Heaping is a property of the recorded distribution; no individual date is called erroneous. AI-assisted, not peer-reviewed, not clinical guidance.

<a id="sexual-identity-spanish-break"></a>

### sexual-identity-spanish-break — Preliminary

[sexual-identity-spanish-break](sexual-identity-spanish-break/) — *Preliminary.* NHANES age 18-59 identity respondents: Spanish-ACASI nonspecific 6.19% (pooled 2009-14, n=1,255) to 30.39% (2015-16, n=441), +24.20pp, driven by I-dont-know-the-answer; English-ACASI flat 1.62% to 2.14%; Asian-language uncertain also jumped. Pattern consistent with would-be-straight respondents not mapping onto revised wording (bundle change, mechanism not identified; qualitative problem credited to Miller & Ryan 2011, Michaels 2017, NORC 2016, NSFG experiment). Pooling census: 2/8 substantive acknowledgement, 0/8 language handling (codable sample). Preliminary, AI-assisted, not peer-reviewed.

<a id="recumbent-standing-gap"></a>

### recumbent-standing-gap — Preliminary

[recumbent-standing-gap](recumbent-standing-gap/) — *Preliminary.* Paired gap ~0.9 cm through 2013–14, ~1.35 cm 2015–18, 1.64 cm 2021–23 (n=197) vs WHO 0.7 cm; BMI label sensitivity era-dependent. Mechanism inseparable.

<a id="audiometry-retest-capture"></a>

### audiometry-retest-capture — Preliminary

[audiometry-retest-capture](audiometry-retest-capture/) — *Preliminary.* 55.7% of 3,456 reconstructed crossover triggers captured (61.1% complete exams); substitution impact ≤0.14 pp. Completeness, not prevalence error.

### lasa-tall-man-pdp — Preliminary

[lasa-tall-man-pdp](lasa-tall-man-pdp/) — *Preliminary.* Scoped PDP
presence census of FDA voluntary tall-man list vs ISMP-only contrast,
exact/variant split, partition and excluded-strata sensitivities.
Carton-image spot-check owed before Settled.

### ctgov-removed-countries — Preliminary

[ctgov-removed-countries](ctgov-removed-countries/) — *Preliminary.*
Removed-country census at trial and country-instance grain, footprint
gradient, era regime break, clustering, and per-country raw rates.
Record-history hand-validation owed; no mechanism language.

<a id="ctgov-major-qc-first-posting"></a>

### ctgov-major-qc-first-posting — Preliminary

[ctgov-major-qc-first-posting](ctgov-major-qc-first-posting/) — *Preliminary.* 5,820/7,881 = 73.85% of MCP-procedure-eligible ACT-like results submissions (ACT-like reconstructed from public fields, not an NLM determination; study start on or after 2017-01-18; first results submitted 2020-2023; QC-concluded) were first posted publicly with major QC comments before QC review concluded; 74.87% including still-pending submissions (proxy-based lower bound); median public-with-comments duration 49 days among QC-concluded records. Major comments concern the submitted results record, not trial quality, validity, or legal compliance; sponsor-class shares are descriptive and composition-unadjusted, not a ranking; the submission-year rise (65.85% in 2020 to 78.26% in 2023) is descriptive only, cause unidentified.

### copd-prompt-ladder — Preliminary

[copd-prompt-ladder](copd-prompt-ladder/) — *Preliminary.* Within-person
prompt-count ladder +1.43pp with strata and bounded uptake census;
era fall attribution rejected on adversarial check. Second census
coder pending.

<a id="cervical-hpv-interval"></a>

### cervical-hpv-interval — Preliminary

[cervical-hpv-interval](cervical-hpv-interval/) — *Preliminary.* Self-collected hrHPV repeat interval q3y (ACS 2025, Enduring Consensus 2025, ACOG 2026 conditional) vs q5y (USPSTF Dec 2024 draft, not final; HRSA/WPSI by framework placement, effective plan years 2027, with a not-more-than-once-every-3-years floor so q3y is within covered frequency) implies 1.67x steady-state annual test volume. Hysterectomy-excluded pool women 30-65 = 63.8M (SE 4.3M, NHANES Aug 2021-Aug 2023); 100%-uptake ceiling 12.8M/yr q5y vs 21.3M/yr q3y, difference +8.5M/yr (+67%, ceiling only, not a forecast); realistic-share scenarios +0.6/+1.6/+2.4M/yr at 10/25/37.4% self-collection share (illustrative, mixed denominators stated). Payer criteria found are q5y or silent (documents, not covered lives). Not a safety claim; neither interval recommended here.

<a id="colchicine-label-pool"></a>

### colchicine-label-pool — Preliminary

[colchicine-label-pool](colchicine-label-pool/) — *Preliminary.* NHANES 2017–Mar2020, US adults ≥20: reading the Lodoco label's undefined "multiple risk factors" as ≥3 of 5 common risk factors, the label potential pool is 53.1M (95% CI 47.9–58.2), 3.34× the 15.9M CAD pool (guideline-eligible upper bound) and 2.41× the 22.0M ASCVD pool; 58.5% (31.1M) is primary-prevention label-only at this rung (25.7% at the ≥4 strict reading, primary-only count 7.6M). The ≥2/101.0M reading is maximum sensitivity only. A 25-document payer census splits 14/25 retaining the multiple-risk-factor arm vs 11/25 secondary-only, 0/25 stating a numeric risk-factor count, 0/25 an hsCRP requirement (documents, not covered lives). Potential pool ≠ eligible ≠ prescribed ≠ covered ≠ benefit; receipt is orders of magnitude below any pool (723 Medicare Part D Lodoco claims in 2024, CMS primary-verified). Independent fresh-download rerun exact; claims/novelty/accessibility/attacker audits at publish (attacker 20/30 conditional Preliminary after F14 edits evidenced in staging).

<a id="dpq-mode-break-uptake"></a>

### dpq-mode-break-uptake — Preliminary

[dpq-mode-break-uptake](dpq-mode-break-uptake/) — *Preliminary.* 9/16 codable items naive-unstated (56.3% floor; 9/12 = 75.0% classifiable), 3 acknowledged-only (top outlets bury it in Methods/supplement), 0 harmonised, 4 abstract-only not counted as misuse; PHQ-9 >=10 age 18+ 8.54% (2017-Mar 2020) -> 12.64% (Aug 2021-Aug 2023). Non-identification inseparable: mode, pandemic period, response collapse and eligibility changed together; no causal mode or pandemic effect claimed. Targeted census, not field-wide rate.

<a id="cephalosporin-10pct-persistence"></a>

### cephalosporin-10pct-persistence — Preliminary

[cephalosporin-10pct-persistence](cephalosporin-10pct-persistence/) — *Preliminary.* 312/388 US prescription cephalosporin label documents (SPLs effective 2024-01-01 to 2026-12-30, openFDA snapshot 2026-12-30) carry the 'up to 10%' penicillin cross-hypersensitivity sentence, but the split is by ingredient template: 9/19 ingredients at 100% of documents, 2 partial, 8 at 0% with hypersensitivity caution retained and no number; no document states an alternative figure and none is silent. Dissimilar/unique-R1 carriers 119/121 documents (original-packager 54/56); identical-R1 aminocephalosporins 190/190, where the critique is the undifferentiated 'history of' framing, not the number alone. Documents, not drugs, prescriptions, or patients (cephalexin alone 140/388 documents); presence is not proof of regulatory error or noncompliance, absence of the number with caution retained is not a safety gap; zeros are 2024-floor-bound (older cefuroxime/ceftriaxone documents carry the figure). Not clinical guidance.

<a id="brfss-missing-state-pooled-trend-artifact"></a>

### brfss-missing-state-pooled-trend-artifact — Preliminary

[brfss-missing-state-pooled-trend-artifact](brfss-missing-state-pooled-trend-artifact/) — *Preliminary.* BRFSS 2021–2025: pooling whichever states are present vs a balanced panel, the 2024→2025 trend artifact across 25 crude indicators (including two demographic shares) had median 0.209 pp and max 2.890 pp when CA/MS/NV (13.62% of 2024 weighted adults; TN returning) were missing; 4/25 sign flips at >0.05 pp in both trends, 8/25 on sign alone. California-driven (drop-CA median 0.177 pp), episodic (prior rotations 0.03–0.08 pp median), pooled population-weighted only — crude state-median artifact 0.062 pp. Mirrored CDC program obesity 33.1→33.5% matches naive pooled crude rounding only; construction unverified. Independent fresh-download rerun exact; balanced panel is not truth.

<a id="circor-age-group-version-revision"></a>

### circor-age-group-version-revision — Preliminary

[circor-age-group-version-revision](circor-age-group-version-revision/) — *Preliminary.* CirCor DigiScope training metadata v1.0.1 (2022-01-28) vs v1.0.2 (2022-04-29): same 942 patients, Age changed for 73 (7.7%; 73/868 non-missing), Young Adult 7→0 in the training set, all other shared columns 0/942 changed; recordings unchanged by hash. Release notes mention only adding Outcome (quoted in record); age change unitemised, released during the Challenge's planned Apr 9–30 hiatus before the announced official-phase updated data. Undocumented revision, not error/concealment; anthropometry favours correction for Infant→Child. Independent rerun exact.

### falls-increased-risk-pool — Preliminary

[falls-increased-risk-pool](falls-increased-risk-pool/) — *Preliminary.*
USPSTF pragmatic history-or-mobility vs history-only pool sizing in BRFSS
2023 with 2020 replication (falls items rotating-core, absent 2021/2022/
2024/2025), paired ratio CIs, discordant-cell and definition-dependent
sex-ratio panels. External review and next fielded-year replication pending.

<a id="alzheimer-bbm-gate"></a>

### alzheimer-bbm-gate — Preliminary

[alzheimer-bbm-gate](alzheimer-bbm-gate/) — *Preliminary.* Among 20 era-current primary payer documents (7 template families; accessed 2026-12-30), 0 mandated confirmatory CSF/PET after a positive Alzheimer blood-biomarker result; 1/20 broad-conditional, 10/20 narrow single-assay, 9/20 investigational incl. 2 partial-named. Documents/families are not covered lives; investigational is not a denial rate; enrollment-proxy bounds within a 157.9M national-enrollment frame are 52.9% broad / 71.6% investigational (not covered/eligible lives). Independent rerun MATCH, second coding zero recodes, attacker 21/30 conditional with receipt leg (69,907 index orders, no results, no denial series). AI-assisted, not peer reviewed, not clinical guidance.

<a id="ht-boxed-warning-lag"></a>

### ht-boxed-warning-lag — Preliminary

[ht-boxed-warning-lag](ht-boxed-warning-lag/) — *Preliminary.* 153/179 labels in a defined openFDA frame (85.5%, retrieved 2026-12-30) still contain 'probable dementia' in boxed_warning; vaginal 34/35, original-packager 63/86 (73.3%) vs repackager 90/93 (96.8%), original oral with application 21/21 (frame-selected: frame contains none of FDA's four clean oral named products, no progesterone-alone labels, no oral Premarin — do not quote oral figures as oral HT generally). MenoCost's daily denominator census already publishes the lag (60/82 excl. repackagers, 198/229 incl.); residue here is reproducible code/aggregates, packager/era/application/dedup splits, relocation anatomy, and DailyMed hand-validation. Lag is not noncompliance; labels, not products/prescriptions/patients; not clinical guidance.

<a id="cms-clia-registry-currency"></a>

### cms-clia-registry-currency — Preliminary

[cms-clia-registry-currency](cms-clia-registry-currency/) — *Preliminary.* In the CMS Q3 2026 file as published (quarter-end 2026-09-30), 918/299,345 active-coded records (0.31%) had expiration dates before quarter-end, 722 of them <=30 days past (lag-compatible majority; never quote 918 bare). Residue: 134 (0.045%) >90 days past, 47 >365, 22 >730; tail declined slowly 170/150/136/134 across four quarters; Compliance >90-day rate 56/15,237 (0.37%) about 15x Waiver 59/244,230 (0.024%), Registration highest 8/2,023 (0.40%); 16,144 (5.4%) published term >2y+31d (field semantics). QCOR hand-validation n=34 on 2026-12-30: 12 still expired, 8 already renewed, 14 gone — do not describe 134 as currently expired. Currency as published is not evidence of illegal testing or patient harm, and active-coded is not operating; QCOR is authoritative per laboratory.

<a id="ctgov-p-only-analyses"></a>

### ctgov-p-only-analyses — Preliminary

[ctgov-p-only-analyses](ctgov-p-only-analyses/) — *Preliminary.* 50,001/145,564 (34.35%) of p-bearing analysis rows report neither an effect estimate nor a CI in the row (clean-broad 28.25%; 13.81% of trials have at least one such row; rows cluster within trials). P-only is expressly permitted for applicable clinical trials' primary/secondary required analyses under 42 CFR 11.48, in a broader census universe — a completeness/reader-burden gap, not evidence of non-compliance and not a sponsor quality ranking (standardized OTHER 49.21% vs INDUSTRY 23.52%, descriptive only, NA-phase parity). Most missing estimates are approximately reconstructible from arm data; exact rebuilds are a minority.

<a id="nwss-wval"></a>

### nwss-wval — Preliminary

[nwss-wval](nwss-wval/) — *Preliminary.* CDC NWSS open site-level file (atcp-73re, 603,133 site-weeks, 2022-2026, vintage 2026-12-29): influenza A / RSV WVAL is exactly 1.0 in 57.2% / 59.1% of pooled site-weeks (2026: 62.5% / 65.3%; not a hard floor), pinning the all-sites weekly median (not CDC's jurisdictional median) at 1.0 in ~2/3 of weeks since 2024, while the tail reaches 2.66e21 (RSV; 1.66e12 in the most recent week), so arithmetic/population-weighted means are unreadable as activity levels in tail weeks (weekly mean/median p90 61.1x flu / 32.4x RSV / 1.8x SARS-CoV-2 since 2024; state-week mean-vs-median category discordance 19.0%/32.6%/34.3%, of which >=2 categories 4.7%/12.3%/2.1% with SARS-CoV-2 as skew control). CDC's own median/category levels are not distorted (thresholds reproduce 603,133/603,133) - downstream re-use hazard only; live dashboards already guard the floor (FluFollower) and one state publishes a weighted average (Rhode Island, no distortion claimed); quantification, not discovery. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: nhsn-reporting-regimes (Preliminary; status does not transfer).

<a id="lsss-monitor-first-band"></a>

### lsss-monitor-first-band — Preliminary

[lsss-monitor-first-band](lsss-monitor-first-band/) — *Preliminary.* US census of the ACEi/ARB monitor-first band for potassium salt substitutes: 31.97±1.87M (27.87±0.95% of combined hypertension, NHANES 2017–Mar 2020, creatinine-measured floors), 30.92M diagnosed/medicated-only and 1.05M exam-only co-reported. Xu 2024 own guideline discordance, Wei 2026 use, Huang 2026 global modelling; residue is the US band, denominator dependence, monitoring-yield substrata, and exclude-vs-monitor-vs-include operational split (12 sources + payer null). Not denied/harmed/under-treated; not clinical guidance.

<a id="brfss-fmd-threshold"></a>

### brfss-fmd-threshold — Preliminary

[brfss-fmd-threshold](brfss-fmd-threshold/) — *Preliminary.* BRFSS pooled 2022-2024 (n=1,286,331 valid MENTHLTH; replication 2011-2024, n=6,127,447; design-weighted, Taylor SEs): frequent mental distress (>=14 mentally unhealthy days/30) is mostly three answers - {15, 20, 30} = 83.10% of survey-weighted FMD (SE 0.19pp), exactly 30 = 43.26% (SE 0.25); the 14-day cutoff sits in a valley (p14 0.81% vs p15 3.78%), so 14-vs-15 stability is largely mechanical (5.2% relative). Disparity headlines swing with threshold, direction flipping by grouping (crude ratios): education 1.37 (>=6d) to 2.48 (=30d), swing 1.80; income 2.50 to 5.53, swing 2.21 [2.03-2.40] conditional on reporting income (~1 in 5 no valid income group); age swing 0.61x opposite; sex 0.95x near-flat; swing partly algebra, sign flip is the finding. Heaping and the >=6 cutoff are prior art, credited; exactly-30 may be a real ceiling, no cutoff is the true one - report >=6/>=14/=30 side by side. Survey indicator, not a diagnosis. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: lung-screening-heaping, long-covid-harmonization (Preliminary; status does not transfer).

<a id="diet-activity-documented-measured"></a>

### diet-activity-documented-measured — Preliminary

[diet-activity-documented-measured](diet-activity-documented-measured/) — *Preliminary.* Documented-vs-measured split inside the USPSTF 2020 Grade B diet/activity pool (48.54% documented vs 83.22% measured of 221.27M complete-case adults, NHANES 2021–23; strict rung 72.53%; PCE/LDL/TG/MetS add about 1pp or less) crossed with payer operationalisation (26 codable documents, diagnosis gate 15/26 on the intensive dietitian arm, documents not lives) and intensity/receipt (caps vs about 6h trial intensity; Medicare G0446 one 15-min visit/yr, 1.5% claims receipt 2025; commercial intensive receipt unmeasured). Documentation-and-intensity gap, not an eligibility count.

<a id="leipzig-chd-ecg-concentration"></a>

### leipzig-chd-ecg-concentration — Preliminary

[leipzig-chd-ecg-concentration](leipzig-chd-ecg-concentration/) — *Preliminary.* In Leipzig Heart Center ECG-Database v1.0.0 (39 patients, 113,924 annotated beats), the top 5 patients — all children — contribute 61.5% of beats and 61.2% of recording time (effective patient count 12.0/39 by beats; top 5 are 72.8% of child beats); child/adult cohort is perfectly confounded with diagnosis family (SVT vs TOF), 9 of 13 beat labels with >=500 beats are child-only, and 95.3% of child beats sit in child-only labels (80.5% of all beats; 17 of 25 labels). In a structured census of early citing/using works (9 listed, 2 split-codable, no prevalence claim), the one codable classification study split by 2-second window and now states explicitly this was not subject-independent and may be optimistic (Chen et al. v1 already warned qualitatively about category concentration); one preprint split by patient in its cross-patient arm. Header durations total 1,107.02 min vs 1,075.85 claimed; child channel counts 18/19/20, not uniformly 19. Concentration/confounding is not dataset-invalid and nothing here is clinical guidance; unstated split is not misuse.

<a id="maude-jan1-event-date-heap"></a>

### maude-jan1-event-date-heap — Preliminary

[maude-jan1-event-date-heap](maude-jan1-event-date-heap/) — *Preliminary.* In openFDA device/event (MAUDE, snapshot last_updated 2026-12-09), date_of_event heaps on Jan 1 every year 2015-2025: 0.80-1.69% of dated records, 2.56-5.63x the median day (pooled 189,661/17,378,935 = 1.09%); only date_of_event heaps on Jan 1 (received/report/manufacturer fields 0.01-0.60x). The Jan-1 slice is disproportionately death-coded (1.732% vs 0.595% pooled) and long-lag (median lag 259d vs 28d for Jun 15), but product-code standardization shows the death-coded enrichment is compositional at the Jan-1 mix (expected 3,280 vs 3,284 observed, ratio 1.00; MH OR 1.03) — within product code Jan-1 records are not generally more death-coded, and this is not a device/manufacturer safety ranking. Heap is not fabrication; MAUDE cannot support incidence or causality. Full-text census: 0/3 stated event-date users in a convenience census mention heap handling.

<a id="agq030-hay-fever-splice-uptake"></a>

### agq030-hay-fever-splice-uptake — Preliminary

[agq030-hay-fever-splice-uptake](agq030-hay-fever-splice-uptake/) — *Preliminary.* AGQ030 asked of ever-hay-fever only 2005-06 (59.29% among yes/no respondents / 5.99% counting not-asked as not-yes), all age 1+ 2007-12 (14.44-16.80%), current-asthma only 2013-18 (24.50-32.68% / 2.16-3.06%), all age 1+ with told-diagnosis wording 2021-23 (17.98%); purposive census 15 codable (floor met exactly), naive 9/9 classifiable (Wilson 95% CI 70.1-100%; 60.0% of codable), 0 harmonised, 0 acknowledged-only, 6 unstated not counted as misuse, no naive trend receipt; neither coding is a hay-fever trend. Independent fresh-download rerun matched every cell; blind second coding of the final 15 owed before Settled. Not peer-reviewed; no discovery or priority claim.

<a id="single-dose-vial-discard-statement"></a>

### single-dose-vial-discard-statement — Preliminary

[single-dose-vial-discard-statement](single-dose-vial-discard-statement/) — *Preliminary.* 191/1,923 (9.9%) Rx original-packager label documents eff. 2024-2026 presenting a single-dose vial carry no discard/single-use instruction in core fields, MedGuide, or PDP transcription (whole-label floor 9.0%; SDV-only 9.1%). Discordance with FDA Oct 2018 nonbinding guidance only, not noncompliance. Documents, not drugs/vials/patients; carton-image spot-check owed. Not clinical guidance.

<a id="sulfonamide-cross-allergy-discordance"></a>

### sulfonamide-cross-allergy-discordance — Preliminary

[sulfonamide-cross-allergy-discordance](sulfonamide-cross-allergy-discordance/) — *Preliminary.* Deduped census eff. 2024-2026, original-packager stratum: loop diuretics furosemide 24/33 and bumetanide 22/23 warn while torsemide 0/5 is silent; celecoxib 31/31 and acetazolamide 33/33 contraindication-grade vs sumatriptan 0/29 silent. Updates Ghimire 2013, not a discovery claim. Documents, not drugs/patients; thin denominators flagged; SCAR carve-out, allergist adjudication owed. Not clinical guidance, no rechallenge advice.

### ira-did-fragility — Preliminary

[ira-did-fragility](ira-did-fragility/) — *Preliminary.* Replication-with-fragility audit of Marinacci et al. 2026 in declared reconstructions only; exact treated spec unrecovered, supplement gate open; 2025 is a different-policy extension, neither validates nor refutes 2024 estimand.

<a id="ctgov-multicenter-title-locations"></a>

### ctgov-multicenter-title-locations — Preliminary

[ctgov-multicenter-title-locations](ctgov-multicenter-title-locations/) — *Preliminary.* 1,289/4,511 (28.57%) of completed interventional trials starting 2020-2025 with a multicenter title (four captured spellings) list ≤1 location at the 2026-12-30 snapshot; multicenter-titled trials are 6.05% of the completed population and the flagged 1,289 are 1.73% of it, so the conditional denominator must travel with the headline. Discordance between two record fields only — it does not show which field is wrong (title overclaim vs location-list under-listing unresolved; two independent hand codings n=150 each found explicit multiple-site text in 15.07% weighted / 16.00% of sampled flagged records, a floor not a bound). Concentrated without posted results (37.29% vs 6.94% with results; association, confounded). Never false multicenter claims, non-compliance, or sponsor misconduct. Independent rerun exact; attacker 20.5/30.

<a id="lactose-galactose-warning"></a>

### lactose-galactose-warning — Preliminary

[lactose-galactose-warning](lactose-galactose-warning/) — *Preliminary.* Among 2,864 modern (effective 2024-2026) original-packager US prescription oral label documents whose description lists lactose (lactulose-active excluded; documents, not drugs or patients), 38 (1.3%) mention galactose in warnings/contraindications/precautions and 18 (0.6%, hand-adjudicated) state a lactose amount. For the rare hereditary conditions the EU annex names at zero threshold (galactose intolerance, total lactase deficiency, glucose-galactose malabsorption; not common lactose intolerance), US labeling usually neither warns nor states the dose. No US mandate found (search-bounded; >5 g/day antacid milk-allergy statement excepted), so absence is not noncompliance. No metabolic adjudication has been done; clinical significance at real doses is unjudged.

<a id="aqi-breakpoint-restatement"></a>

### aqi-breakpoint-restatement — Preliminary

[aqi-breakpoint-restatement](aqi-breakpoint-restatement/) — *Preliminary.* 15.08% of 177,542 monitored PM2.5 county-days in 2019 (15.97% of 200,832 in 2023) change AQI category under EPA's documented 2024 breakpoints applied to history; 18.66%/18.74% of population-weighted person-days. Documented mechanism, labels not concentrations, orange USG boundary unmoved, monitored counties only; four-pollutant variant 12.79%/13.39% on PM county-days. Not an EPA-error or air-quality-trend claim.

<a id="polysorbate-vaccine-own-naming"></a>

### polysorbate-vaccine-own-naming — Preliminary

[polysorbate-vaccine-own-naming](polysorbate-vaccine-own-naming/) — *Preliminary.* In a DailyMed name-search frame of 57 original-packager US vaccine label documents (54 brands; documents, not doses or patients), the 25 polysorbate-containing documents never name polysorbate in Contraindications/Warnings/Precautions (0/25) - but 22/25 carry generic any-component allergy language in those sections and 22/25 state the polysorbate amount elsewhere, while yeast (5/25) and neomycin (4/25) are own-named in the same sections. Against EU zero-threshold parenteral policy text (2024 annex entry, phased implementation) this is a naming-placement asymmetry only: no US own-naming mandate found (search-bounded; 21 CFR 610.61 can be met via the enclosed circular), so it is not noncompliance. No allergist adjudication has been done.

<a id="epa-sdwis-join-multiplicity"></a>

### epa-sdwis-join-multiplicity — Preliminary

[epa-sdwis-join-multiplicity](epa-sdwis-join-multiplicity/) — *Preliminary.* EPA SDWA_VIOLATIONS_ENFORCEMENT.csv (2026Q3): 15,550,611 rows vs 5,417,898 unique (PWSID, VIOLATION_ID) violations — naive row counting overstates 2.87×, rows-with-ID 2.68×; 1,005,694 rows (6.5%) are blank-VIOLATION_ID enforcement-only rows. State naive factors 1.18×–5.25×, health-based 3.54× vs 2.58×, era 1.42× pre-1990 to ~3.0× in the 2010s; rank shifts up to 15 (count) / 18 (rate, rank comparison only). In six audited EPA documentation sources the grain is inferable but never stated as a counting warning. Join artifact, not EPA miscounting. Independent fresh-download rerun exact.

<a id="wuenic-mcv-dropout"></a>

### wuenic-mcv-dropout — Preliminary

[wuenic-mcv-dropout](wuenic-mcv-dropout/) — *Preliminary.* WUENIC 2025 revision, 2015–2024: same-year MCV2 > MCV1 in 212/1,771 country-years (12.0%; 6.0% of births), by scheduled MCV2 age 6.0% (≤2y) / 14.4% (3–5y) / 27.6% (≥6y). Raw vs lag-aligned 2024 rankings ρ=0.835, median shift 7.5 places, 26/191 change >10% class (24/191 with lagged denominator); unweighted country-mean trend robust, levels/ranks not. Not coverage fraud/error; Peck 2019/Yilmaz 2026 own the mechanism. Census 0/7 assessable discuss negatives, 3/8 print them uncommented, truncation 3 proven-no/5 unknown. Independent rerun exact.

<a id="paq-domain-format-splice"></a>

### paq-domain-format-splice — Preliminary

[paq-domain-format-splice](paq-domain-format-splice/) — *Preliminary.* NHANES adult activity changed construct Aug 2021–Aug 2023 (GPAQ work+transport+leisure, typical week, ≥10-min bouts → leisure-only NHIS-style frequency×minutes, no bout rule). Meeting ≥150 moderate-equivalent min/week, adults ≥18, interview-weighted: all-domain 2017–18 67.39% (n=5,804) → leisure-only new-format 2021–23 54.75% (n=8,031) is a naive −12.64pp splice, while leisure-restricted both eras 38.11% (n=5,846) → 54.75% is +16.64pp and format-inconsistent; neither contrast estimates true behaviour change — the trend sign is construct-chosen. Search-derived census of papers pooling across the break: 21 codable, 16 classifiable, naive 7/16 = 43.8% of classifiable (33.3% of codable), harmonised 7, acknowledged-only 2, unstated 5 (unstated ≠ misuse); original 16 second-coded 15/16 agreement. Independent fresh-CDC rerun exact pre-2021, headline under missing-excluded handling; reproduce FULL. Attacker 20/30 conditional. No first/priority claim; Whitfield/NHIS/Kaggle prior art credited.

### medrxiv-linkage-decay — Preliminary

[medrxiv-linkage-decay](medrxiv-linkage-decay/) — *Preliminary.* Post-2022 published-field completeness drop quantified with validation samples; linkage incompleteness known since 2021; residual gap not proven real decline (unequal follow-up, maturity-equalised comparison owed).

<a id="places-access2-county-crude"></a>

### places-access2-county-crude — Preliminary

[places-access2-county-crude](places-access2-county-crude/) — *Preliminary.* CDC PLACES county uninsured (ACCESS2, adults 18–64) crude prevalence sits 3.149 percentage points below its age-adjusted value in the 2024 release (2022 data) only, versus about −0.53 to −0.66 pp in the 2022, 2023 and 2025 releases checked (unweighted county means; not a population estimate and not a claim about the true uninsured rate). Place-level gap is normal (−0.581 pp) and tract/ZCTA crude means show no dip, so the anomaly is county-file-specific as far as checked; cause is not established (wider-denominator account is labelled inference, untested against population shares) and no published erratum was found in a bounded search on 2026-12-30. CDC cautions PLACES does not support tracking local change over time. Independent fresh-pull re-run matched exactly and same-day re-pull confirmed the anomaly still present; population-weighted sensitivity owed before Settled.

<a id="arthritis-type-code-swap"></a>

### arthritis-type-code-swap — Preliminary

[arthritis-type-code-swap](arthritis-type-code-swap/) — *Preliminary.* NHANES arthritis type reversed codes in 2011 (pre-2011 1=RA/2=OA; 2011+ 1=OA/2=RA, order flip and longer OA label bundled). Naive code-1 adult share 3.85% (2009–10) → 11.34% (2011–12) is manufactured; harmonised RA flat 3.85% → 3.62%; harmonised OA age-adjusted 9.26% → 12.03% as don't-know falls 8.40% → 5.90%, so OA change is bounded +0.27 to +2.77pp, not a point trend. Census of 32 codable papers pooling across 2011: stated definitions naive 15, harmonised 1, acknowledged-only 2, unstated 14 — 15/16 classifiable (93.8%) naive as stated in a variable-naming-enriched frame, not misuse prevalence, unstated ≠ misuse. Signature audit of the 15 naive-stated papers: 1 proven implemented swap (exact count match), 5 lean swap including one 3-paper duplicate cohort, 5 strong correct, 2 lean correct, 2 indeterminate — implemented range 1–6/15 papers, correct majority, harm minority but real. Dual-coding 32/32 (blind imperfect, disclosed); fresh-download rerun MATCH headline cells. Attacker 22/30 with evidenced flips. No discovery claim; CDC footnote/Foster/Fu prior art credited.

<a id="svi-zero-tie-percentile-floor"></a>

### svi-zero-tie-percentile-floor — Preliminary

[svi-zero-tie-percentile-floor](svi-zero-tie-percentile-floor/) — *Preliminary.* In SVI 2022 national tract ranking (83,342 ranked tracts), the documented smallest-rank tie rule assigns percentile 0 to zero groups covering up to 46.20% of tracts (published EP_MOBILE = 0.0%; EP published rounded to 0.1%), a 0.4622 percentile cliff at the smallest positive value. Under the zero-groups-only midrank counterfactual (sensitivity only, not a correction or proposed index; neither convention is correct), 4,545 tracts (5.45%) change overall quartile and 1,326 cross the 0.75 cutoff (population figures are total tract populations, not eligibility counts). Downstream funding cutoffs are dated: none was live in an open round as of the 2026-12-30 recheck; CDC map quartile classes remain documented. Independent re-run matched exactly; canonical-CSV parity owed before Settled.

<a id="ctgov-outcome-tier-not-posted"></a>

### ctgov-outcome-tier-not-posted — Preliminary

[ctgov-outcome-tier-not-posted](ctgov-outcome-tier-not-posted/) — *Preliminary.* Headline is the stale secondary leg: 3,984 NOT_POSTED secondary outcomes (0.90% of 441,049 secondary outcomes, 34.5% of secondary shells, 1,078 trials = 1.40%) in completed trials with results first posted pre-2024 and no anticipated posting date. Tier shell rates: primary 341/174,881 = 0.20%, secondary 11,541/441,049 = 2.62%, other pre-specified 7,763/28,954 = 26.81% (optional reporting, context only). Legs A+C+D+D2 = 52.4% are prestated-rule exclusions. Hand-coding of the 4,405 completed/pre-2024 stale pool (including dated shells, not leg E alone): unexplained 146/160 = 91.3%, second-coder replication 110/120 = 91.7%. NOT_POSTED does not show suppression, non-compliance, switching, or never-collected; applicability not determined, no compliance rate follows. Independent fresh-download rerun MATCH exact headline cells; attacker 20/30 headline-conditional. No first/priority claim; PRS operational use credited.

<a id="statin-pregnancy-contraindication-persistence"></a>

### statin-pregnancy-contraindication-persistence — Preliminary

[statin-pregnancy-contraindication-persistence](statin-pregnancy-contraindication-persistence/) — *Preliminary.* 195/747 single-ingredient statin label documents (openFDA snapshot 2026-12-29; 195/743 content-bearing) still list pregnancy in Contraindications ~5.5 years after FDA *requested* removal (2021-07-20, no deadline stated in the Drug Safety Communication; FDA still advises most pregnant patients to stop) — label-text persistence, never noncompliance: 184/195 are structurally repackager/relabeler documents (11 original-packager; 37 normalized whole-Contraindications texts; 35 ANDA numbers), and lovastatin tablets (55/55 documents, 70/70 NDC-listed product rows) and fluvastatin capsules (7/7, 9/9) have no updated immediate-release document in the census, while extended-release counterparts updated (Altoprev ER marketing ended 2025-11-30). "Listed" = NDC-Directory-listed 2026-12-30, not dispensing volume.

<a id="step-therapy-exception-denials"></a>

### step-therapy-exception-denials — Preliminary

[step-therapy-exception-denials](step-therapy-exception-denials/) — *Preliminary.* Virginia HD10 2026 executive summary (2023-2025 pooled, exact denominator not stated, >100,000 requests): 33,722 denied, about 31% across surveyed specialties; 1,473 appealed (4.37% of denied), 750 reversed (50.9% of appeals). Massachusetts DRAFT Oct 2026 (accepted as final Oct 9 but still labeled DRAFT; 14 carriers, non-uniform definition): 2024 22,240/64,972 not authorized (34.2%), appeals 5.7%; 2025 39,586/111,148 (35.6%), appeals 11.0%, 42.8% medical/surgical authorized on appeal as reported. Combined count only with period decomposition (VA 2023-2025 + MA 2024 + MA 2025 = 95,548 denied/not-authorized requests); no pooled rate, requests not patients, state-regulated fully-insured only (Virginia scope inference), replication directional only. Coded 21-state subset (11 template families; California may-include, Connecticut boundary, some codings unresolved): annual exception reporting coded yes only Kentucky and Massachusetts; Virginia was a one-off data call; no third denominated state aggregate found 2026-12-30. Aggregates cannot prove statutory non-compliance (no denial-reason/timeliness coding). Independent rerun MATCH; attacker 20/30 conditional at documents-not-lives cap. Audit/synthesis, no discovery claim; regulators and Aimed Alliance credited.

<a id="vaccine-syncope-observation"></a>

### vaccine-syncope-observation — Preliminary

[vaccine-syncope-observation](vaccine-syncope-observation/) — *Preliminary.* Three-document divergence, Preliminary, US only, 2026-12-30 snapshot: marketed-sensitivity label documents named syncope 55/72 (47 warnings-template, 8 postmarketing-only) but timed 15-minute observation instruction 1/72 (Gardasil 9, FDA-requested Merck text 2009); 54/55 named without timed, most carrying untimed 'procedures should be in place' template (10 labeler names — template effective-n, not independent omissions). Adolescent platform 9/9 named, 1/9 timed; broad youth sensitivity 27/29, 1/29. Current VISs 28/34 faint-named, 0/34 timed (present through 2018 editions, absent 2019 onward checked). Immunize.org standing-order templates checked 8/8 carry timed sentence verbatim. ACIP 'should consider' external standard, CDC guidance quoted separately, no generally applicable FDA mandate found; absence is not noncompliance or harm; documents are not practice. Independent rerun MATCH; attacker 20/30 after evidenced flip conditions (documents-only ceiling). No first/discovery claim; 2009 only-HPV-label prior art credited.

<a id="noaa-storm-events-join-deletion"></a>

### noaa-storm-events-join-deletion — Preliminary

[noaa-storm-events-join-deletion](noaa-storm-events-join-deletion/) — *Preliminary.* NOAA/NCEI Storm Events three-file join audit, 17 sampled years (1996, 2000, 2005–2010, 2015, 2018–2025), pinned vintages. Inner join of details to locations retains 21.4% of recorded deaths pooled over the 13 sampled years 2007–2025 (distinct events; 64.0% if summed after joining via repetition), 9.6% distinct in 2024 (110/1,141; summed 370). Heat/Excessive Heat are 34.2% of pooled recorded deaths with 0.0% location coverage in every sampled year 2007–2025; county-designated coverage breaks after 2020 (96.7% to 58.4% in 2024). Summing details death columns after joining to fatalities inflates totals by a median 6.43x across sampled years. One public double-merge analysis reproduced exactly (826/137/174 vs recorded 118/53/35) against 4 correct in a convenience sample. Join/grain use-gate only, not NOAA miscounting; zone exclusion is legitimate design, bulk documents checked do not warn. Owed before Settled: systematic uptake sweep, unsampled-year census, BEGIN_LAT/state cross-tabs.

<a id="ctgov-lead-sponsor-name-fragmentation"></a>

### ctgov-lead-sponsor-name-fragmentation — Preliminary

[ctgov-lead-sponsor-name-fragmentation](ctgov-lead-sponsor-name-fragmentation/) — *Preliminary.* All-time raw-name grouping splits the Novartis corporate group ("Novartis Pharmaceuticals" 2,735 + "Novartis" 714 = 3,449 named-fragment subtotal, largest fragment 79.3% of that subtotal and at most 75.0% of the 3,646 search universe) because ClinicalTrials.gov has no public registry/AACT sponsor entity identifier (name + agency class only; canonical IDs are proprietary downstream) — historical scope inseparable: fragment share 51.8% of dated starts before 2010, 2.1% in 2024, 0% in 2025–26, within-2024 control flat (8,562 raw vs about 8,552–8,556 normalized distinct names, industry top-12 identical), known/vendor-solved problem, subsidiary/historical rollups are labelled analyst choices in a sensitivity table (never same-legal-entity claims), 53,398 distinct raw names is context (mostly legitimately distinct sponsors), and the live consequence is a disclosed-design blog league table splitting the two Novartis names (ConductScience ranks 5/13 by total trials).

<a id="alternative-funding-program-erisa-split"></a>

### alternative-funding-program-erisa-split — Preliminary

[alternative-funding-program-erisa-split](alternative-funding-program-erisa-split/) — *Preliminary.* Preliminary, 2026-12-30, documents and employer counts are not covered lives: enacted alter-terms prohibitions in Indiana (PBM-only, IC 27-1-24.5-27.7(e)), Maryland (terminates 2029-07-01), and New Jersey (self-insured excluded) — none names AFPs, scopes differ — plus Texas AG advisory KP-0555 (non-ERISA, assumed facts) constrain AFP-style coverage alteration only in state-regulated insurance/PBM conduct, not self-funded ERISA plan design (67% of covered workers in self-funded plans, worker share not lives). Vanderbilt receipt, two unreconciled variants never averaged or ranged: cohort 260/500 access 83% vs 95%, median 32 vs 8 days (trade-press); poster 299/547 access 86% vs 97%, median 33 vs 9 days; association not causation, no adjusted estimates, not peer-reviewed full text. AFP exposure in lives unknown; 8-14M figures are illustrative scenarios, not bounds. Attacker 20/30 conditional (documents/respondents-not-lives cap); claims fixes applied in publish lane including Indiana/Maryland enacted-text correction. No first/discovery claim; mechanism, receipt, and state census prior art credited.

<a id="physionet-records-index-integrity"></a>

### physionet-records-index-integrity — Preliminary

[physionet-records-index-integrity](physionet-records-index-integrity/) — *Preliminary.* 149 of 324 API dua=false latest-version projects ship top-level RECORDS (339,086 entries, 2026-12-30): 15,421 duplicate-extra entries in 3 projects (grabmyo lists all 15,351 records twice) and 6,489 hard-unresolved entries in 8 projects excluding the credited PTB-XL fused line (6,490/9 incl.); most hard entries have a shipped counterpart under a different path, at least 140 have none. Index integrity only — not data invalidity, no priority claim.

<a id="fertility-preservation-mandate-reach"></a>

### fertility-preservation-mandate-reach — Preliminary

[fertility-preservation-mandate-reach](fertility-preservation-mandate-reach/) — *Preliminary.* State fertility-preservation mandates reach a minority: 165/903 (18.3%) mandate-eligible at one California NCI center (2021-2024); insurers inaccurately reported no FP coverage in 42/149 assessable eligible cases (28.2%, misreporting not wrongful denial). Dated Dec 2026 census of 26 documents (19 current general mandates of 22 states+DC coded; FL partial, NV/HI future, NY Medicaid submitted-not-observed, UT Medicaid waiver observed). Modeled eligibility ~27% in a generic non-Medicaid mandate state at US-average mix and ~11-16% nationally. Eligibility is not coverage: voluntary self-insured coverage unmeasured but bounded (generic-state cap ~65.7% covered even at 100% voluntary). Derivative policy record, attacker 20/30 conditional. Owed before Settled: second-state cohort or measured self-insured audit, full-text exact counts, census dual-coding.

<a id="esc-2024-bp-labels-us-nhanes"></a>

### esc-2024-bp-labels-us-nhanes — Preliminary

[esc-2024-bp-labels-us-nhanes](esc-2024-bp-labels-us-nhanes/) — *Preliminary.* NHANES 2021-2023 adults 20+, single-visit BP: ESC 2024 elevated 57.24%, US-normal-but-ESC-elevated slice 20.59pp, drug-consideration single-visit scenario range 2.30-15.65pp (before confirmation/lifestyle) - a label census, not treatment need or hypertension prevalence.

<a id="cdc-cdi-snapshot-splice"></a>

### cdc-cdi-snapshot-splice — Preliminary

[cdc-cdi-snapshot-splice](cdc-cdi-snapshot-splice/) — *Preliminary.* Snapshot splice, Preliminary, 2026-12-30 retrieval: CDC CDI table hksd-2xuw (398,793 rows, 108 questions/19 topics in-table; CDC descriptions conflict at 115 indicators and 113 measures/21 topics, unresolved) contains a different indicator set each year — 2015-2017 only 7 cancer questions/1 topic, 2019 85 questions/18 topics, 2023 48 questions/14 topics with no NVSS-source rows (also absent 2015-2018); missing values (null DataValue) 16.4% to 35.1%; OVERALL stratum only 9.6% of rows. All-rows year averages/state rankings are confounded by which indicators were loaded, in unknown proportion (no decomposition run) — not a health-change estimate. Not a CDC error claim: source cycles explain the splice and CDC 2024 refresh paper warns to exercise caution comparing same-indicator estimates over time, but no per-year universe table is published. Uptake census 9 codable public re-uses (convenience sample, older extracts/vintages): naive pooling 3/9, restrict 6/9 (one restrict item no recorded URL; dropping it 3/8); unstated uncodable, not misuse. Independent fresh rerun MATCH exact; attacker 21/30 conditional. No priority claim.

<a id="heart-stroke-atlas-county-rate-availability"></a>

### heart-stroke-atlas-county-rate-availability — Preliminary

[heart-stroke-atlas-county-rate-availability](heart-stroke-atlas-county-rate-availability/) — *Preliminary.* CDC Atlas 2022-24, adults 35+, 3,142 counties (50+DC): heart county rate exists for 99.4% of counties (White) vs 3.1% (NHPI), but all-age population coverage (matched 50+DC counties, territories excluded) is >=97% for Black/Hispanic/Asian vs 61.1% NHPI / 75.2% AIAN - an availability census, not a mortality disparity.

<a id="ctgov-cluster-stepped-wedge-nofield"></a>

### ctgov-cluster-stepped-wedge-nofield — Preliminary

No structured allocation, model, masking, or purpose value encodes cluster-randomized or stepped-wedge design on ClinicalTrials.gov (snapshot 2026-12-30, interventional only; WHO TRDS v1.3.1 item 15 has no unit-of-randomization item). Phrase cohort anyN (11 text sources) 5,017 cluster / 1,143 stepped-wedge — a floor, not a census; capture shares are of anyN, not of all true trials. Brief title 3.6% / 2.4%, either title 35.8% / 22.8%, brief summary 44.1% / 36.5%, keyword 6.5% / 7.3% of anyN; detailed description alone 56.3% / 58.3%. any4 misses 471 / 213 anyN records (9.4% / 18.6%); design-model description +417 / +188 beyond any4. Detailed-only precision 88.0% cluster-only (pooled 86.9%); stepped-wedge detailed-or-model pooled 92.0%. Not sponsor non-compliance; problem named in 2017; no BriefTitle-only victim cohort; single AI coder, human second coder and modern gold-set recall owed before Settled. Independent rerun 182/182 census cells exact; attacker 20.0/30 at gate with wording locks applied.

<a id="benzoyl-peroxide-otc-hypersensitivity"></a>

### benzoyl-peroxide-otc-hypersensitivity — Preliminary

[benzoyl-peroxide-otc-hypersensitivity](benzoyl-peroxide-otc-hypersensitivity/) — *Preliminary.* Monograph-text lag, not manufacturer noncompliance: OTC benzoyl peroxide documents (eff. 2024-2026, original packager, 2026-12-30) allergic 6/174 (only 2 serious-symptom), hypersensitivity 0/174, optional FDA-encouraged sensitivity-test 31/174; salicylic companion same pattern (15/612, 0/612, 86/612); DailyMed relocation rescue 0/40; trigger ingredient undetermined; documents not patients.

<a id="hctz-nmsc-label-lag"></a>

### hctz-nmsc-label-lag — Preliminary

[hctz-nmsc-label-lag](hctz-nmsc-label-lag/) — *Preliminary.* NMSC language absent 6/119 (5.0%) content-bearing original-packager Rx oral HCTZ documents (eff. 2024-2026, 2026-12-30): metoprolol tartrate/HCTZ 4/4 absent (one template family, 4 manufacturers/ANDAs), losartan/HCTZ 1/14, single-agent 1/16, bisoprolol/HCTZ 0/8; DailyMed rescue 0/6; absence not proof of noncompliance (per-ANDA records not retrievable); documents not patients.

<a id="levothyroxine-biotin-lag"></a>

### levothyroxine-biotin-lag — Preliminary

[levothyroxine-biotin-lag](levothyroxine-biotin-lag/) — *Preliminary.* Preliminary: biotin stop-before-thyroid-testing instruction (Synthroid NDA-021402 SUPPL-38, 2024-02-20) present in 6/17 oral levothyroxine label documents — ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral brands in frame 0/5 (0/3 sponsors), Synthroid 1/1; 5/13 distinct applications. DailyMed full-SPL rescue 0/11 absent; all listed/finished, listed is not dispensing. Sensitivities: Levo-T SUPPL-28 approved 2026-05-04 reclassification 7/17; discontinued-ANDA exclusion 5/16. Documents are not products, prescriptions, or patients; absence is not noncompliance — no FDA class-wide deadline retrieved, other brands hold own NDAs. EMA 2022 class action predates Synthroid supplement. Independent rerun MATCH exact; claims fixes applied; attacker 16/30 as packaged, evidenced flips (dedup reframe, DailyMed 0/11, marketed join, RLD/deadline freeze) to 20/30. AI-assisted, not peer reviewed, not clinical guidance; 2-day figure is the label's, not validated.

<a id="ctgov-arm-title-join-cost"></a>

### ctgov-arm-title-join-cost — Preliminary

[ctgov-arm-title-join-cost](ctgov-arm-title-join-cost/) — *Preliminary.* In 80,410 ClinicalTrials.gov trials with posted results and both protocol arms and participant-flow groups (2026-12-30 snapshot), arm title sets matched flow title sets exactly in 36.5% as written and 60.5% after case/punctuation/spacing normalization; normalized-exact or same-count fuzzy (word-overlap ≥0.5) still left 25,607 (31.8%) unjoined by that procedure, including all 10,904 different-count trials where regrouping may be legitimate — failure of the stated procedure, not proof arms cannot be joined, and join-cost/missing-identifier only, never sponsor error or non-compliance. Set-exact-but-reordered trials (2,097; 4.3% of 48,672 set-exact same-count) would be misassigned by a positional join; modeled positional-join exposure ~7,826 (9.7%) using pooled AI-coded MATERIAL share 55/200 same-count mismatches (AI-vs-rule, same-count kappa 0.655, human second coder owed, MATERIAL includes title-indeterminable). No peer-reviewed wrong published number demonstrated; title inconsistency previously documented (Shi & Du 2024; Yazdani et al. 2025), census quantification search-bounded.

<a id="brfss-scd-wording-break"></a>

### brfss-scd-wording-break — Preliminary

[brfss-scd-wording-break](brfss-scd-wording-break/) — *Preliminary.* BRFSS subjective cognitive decline (age 45+) jumped at the 2023 module wording revision: adjacent balanced 2022-2023 (8 jurisdictions) 11.00% to 17.67%, +6.68pp (SE 0.57), ratio 1.61; pooled era 2019-22 vs 2023-24 (39 jurisdictions) +5.79pp (SE 0.22), ratio 1.53; nine unchanged core items barely moved (placebo DiDs +5.88 to +7.48pp); DECIDE-positive among SCD-positive fell 51.67% to 43.16% (-8.51pp), consistent with milder cases captured. Measurement break, not a surge: do not trend or pool across 2022-2023 without an era indicator; no universal bridge factor (state jumps +3.50 to +8.61pp). Wording effect was predicted by a randomized split-sample experiment; no discovery claim. Mirror 2023 version files lack OH/OK/NY; canonical CDC rerun owed before Settled; 2024-2025 same-wording +3.20pp unexplained, do not trend either. Independent fresh-download rerun exact on point estimates (caught and fixed a float32 PSU SE distortion; corrected SEs shipped); reproduce.sh FULL observed. Not peer-reviewed.

<a id="benzodiazepine-boxed-harmonization-lag"></a>

### benzodiazepine-boxed-harmonization-lag — Preliminary

[benzodiazepine-boxed-harmonization-lag](benzodiazepine-boxed-harmonization-lag/) — *Preliminary.* Harmonized-2020 boxed text in 414/496 label documents for 11 core benzodiazepine generics (clobazam outside frame); residue 82/496 concentrated in repackager documents (77/370) vs original packagers (5/126), top-4 repackagers 62/82; dependence language elsewhere 81/82; documents not patients, absence not by itself named-holder noncompliance.

<a id="methyl-salicylate-burn-warning"></a>

### methyl-salicylate-burn-warning — Preliminary

[methyl-salicylate-burn-warning](methyl-salicylate-burn-warning/) — *Preliminary.* 122/332 OTC topical methyl salicylate label documents carry neither serious-burn language nor a heat prohibition; hand-adjudicated serious-burn naming 13/332, 12/251 in the high-concentration stratum; monograph M017 requires neither, so absence is not noncompliance; documents not users.

<a id="encode-preferred-default-per-analysis"></a>

### encode-preferred-default-per-analysis — Preliminary

[encode-preferred-default-per-analysis](encode-preferred-default-per-analysis/) — *Preliminary.* Histone ChIP-seq 5,527 preferred files / 3,071 datasets (1.800x, 79.7% multi-file), TF 1.565x (mostly threshold-variant mixing), DNase 1.482x, GM DNase 2.000x, ATAC/eCLIP exactly 1.000x; per-analysis semantics, not an ENCODE miscount; bulk file-level filtering hazard only, no journal wrong number found.

<a id="ctgov-masking-label-who-masked"></a>

### ctgov-masking-label-who-masked — Preliminary

[ctgov-masking-label-who-masked](ctgov-masking-label-who-masked/) — *Preliminary.* SINGLE participant-masked 38.6% (27,919/72,248; outcomes assessor modal 47.6%); DOUBLE explicit no-participant 13.1% plus empty who list 9.7% (modern explicit 17.9% in 2024-2026). Legitimate count-of-roles semantics, not sponsor error; label-only uptake is one clean family plus two weakened, no explicit participant-blinded percentage receipt, projections cohort-checked; human second coder owed.

<a id="salicylic-wart-diabetes-warning"></a>

### salicylic-wart-diabetes-warning — Preliminary

[salicylic-wart-diabetes-warning](salicylic-wart-diabetes-warning/) — *Preliminary.* 34/217 documents (15.7%) have no diabetes/circulation language anywhere in the openFDA document, 33/217 (15.2%) after DailyMed full-text rescue of 1/34; monograph eligibility not yet frozen per document, cartons unchecked, documents are not products/patients, absence is not proof of noncompliance.

<a id="auq191-tinnitus-age-band-flip"></a>

### auq191-tinnitus-age-band-flip — Preliminary

[auq191-tinnitus-age-band-flip](auq191-tinnitus-age-band-flip/) — *Preliminary.* AUQ191 asked ages 20-69 in 2015-16 (15.95%) and 16-19 & 70+ in 2017-18 (70+ 23.06%); naive cross-flip pooling splices disjoint bands (hypothetical fake trend +7.11pp), expanded second-coded census naive 17/18 retrieved classifiable, while the equal two-cycle pooled level 16.93% is barely biased by cancellation — trends/subgroups broken, pooled level not shown wrong.

<a id="medqa-answer-key-imbalance"></a>

### medqa-answer-key-imbalance — Preliminary

[medqa-answer-key-imbalance](medqa-answer-key-imbalance/) — *Preliminary.* USMLE 4-option key: test A27.7/B24.3/C27.2/D20.8 (n=1,273), train D23.4, dev D21.5, pooled D23.0 — a whole-dataset last-position deficit, worst in test (heterogeneity p=0.050); 5-option pooled E17.7, released files show order-preserving deletion contrary to Jin et al.'s stated shuffle (unresolved provenance discrepancy); canonical release verified 2026-12-30; no model evaluated and no published score shown wrong, frontier impact small and sign-dependent.

<a id="cdc-art-diagnosis-cell-sparsity"></a>

### cdc-art-diagnosis-cell-sparsity — Preliminary

[cdc-art-diagnosis-cell-sparsity](cdc-art-diagnosis-cell-sparsity/) — *Preliminary.* 2023 own-eggs intended-retrieval headline question: no-diagnosis-filter age cells 76.9% plain percentages vs diagnosis-filtered cells 18.8% plain of 14,784 (461 clinics + National; 24.5% of reported; uterine 6.0% raw/9.2% reported vs male factor 40.5%/45.7%); 57.9% fraction-form denominator-under-20, by-design CDC suppression quantified not concealment; 2023 encoding splice (no-cycle 0.0 to N/A/blank, cycle_count dropped, data_value_num zero-share 76.3% to 0.6%) makes naive pooled parseable mean jump +10.1pp; no splice victim or misranking traced.

<a id="tka-bmi40-cutoff-turned-away"></a>

### tka-bmi40-cutoff-turned-away — Preliminary

[tka-bmi40-cutoff-turned-away](tka-bmi40-cutoff-turned-away/) — *Preliminary.* Wilson 2022 (pre-guideline, single centre): 136/256 (53.1% of complete follow-up; 47.2% of 288 enrolled) neither underwent TKA nor became eligible within 2 years — not permanent denial — while 64/256 (25.0%) received TKA above BMI 40 anyway (variable enforcement); Springer 2019 hip+knee pooled corroborates low conversion (58/289, 20.1% operated) and is not pooled; survey/policy percentages count respondents/documents, not patients; waiting harm inferred, not measured.

<a id="branded-formulary-rejections"></a>

### branded-formulary-rejections — Preliminary

[branded-formulary-rejections](branded-formulary-rejections/) — *Preliminary.* Preliminary synthesis of Levy et al., JAMA 2026 (no new data): among 2,000,347 initial fill attempts for single-source branded drugs that were paid or formulary-rejected (Jan 2018-Sep 2024, IQVIA Formulary Impact Analyzer 10% person sample; other rejection reasons excluded from denominator), 32.0% were rejected at the pharmacy counter — 14.8% formulary exclusion and 17.2% utilization management, where prior authorization and step therapy are inseparable and a UM rejection usually reflects attempt-before-approval, not a refused authorization request. Within 90 days 48.4% of rejected attempts had no observed same-class (USC5) fill recorded (51.6% after exclusion; 45.7% after UM), and 15.5% of all 2,000,347 analytic attempts had no observed same-class fill within 90 days. No health outcomes were measured, and no observed same-class fill does not establish no treatment (different-class, cash/coupon/compounded, samples, out-of-database, and later fills unseen). Never quote as denied care or a PA-only/step-only rate; never pool with vendor 70% figure.

<a id="otp-methadone-takehome-gate"></a>

### otp-methadone-takehome-gate — Preliminary

[otp-methadone-takehome-gate](otp-methadone-takehome-gate/) — *Preliminary.* US flexibility take-homes were 13.8% of person-days (total unsupervised 18.6%) among new intakes in 9 OTPs in 2020 and 12.6% of VOICES respondents received >=3 days' supply in 2023-24; US policy-era studies detected no mortality/retention increase (opioid use higher, 64.8% vs 51.1%); Canadian clinician-selected per-patient cohorts associate receipt with lower discontinuation — transport is analogy, no US benefit or lives claim.

<a id="ada-diabetes-state-sheets"></a>

### ada-diabetes-state-sheets — Preliminary

[ada-diabetes-state-sheets](ada-diabetes-state-sheets/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: ADA June 2026 state fact sheets (51 jurisdictions, extraction independently verified 51/51) sum to the printed national $412.9B within rounding ($413.25B total / $306.98B direct / $106.47B indirect), but printed indirect cost per diagnosed adult ranges $163 in New York (1.6% share) to $68,750 in Vermont (86.8%) versus about $3,200 nationally (25.7% share); 5 jurisdictions print under 10% indirect share, 9 over 40%, and 18 of 51 sit outside 0.5-2x the national rate, while the sorted indirect column matches sorted national-rate expectations within 0.80-1.51x — consistent with a mis-joined indirect-cost column, exact mechanism/permutation not claimed and intent not established. Same values persisted February 2025 to June 2026; traced use is North Dakota legislative testimony citing its sheet verbatim, with no fiscal calculation using a state total as an arithmetic input and no decision consequence shown. National total is not impugned; state indirect figures and affected state totals should not be quoted state by state until ADA explains or corrects them.

<a id="cchd-mandate-reporting-gate"></a>

### cchd-mandate-reporting-gate — Preliminary

[cchd-mandate-reporting-gate](cchd-mandate-reporting-gate/) — *Preliminary.* Preliminary, AI-assisted synthesis, not peer reviewed: early infant CCHD deaths fell 33.4% (95% CI 10.6-50.3) in 8 states with implemented mandatory screening by 2013 (Abouk JAMA 2017, policy form not per-newborn receipt); ~120/yr is a 2011-13-era extrapolation only (roughly 37-191/yr with CI), never present-tense and never mixed with the unverified ~152/yr absolute framing. Across five non-harmonised state reports documented receipt ranged 63.6% recomputed in Virginia 2022 (same-births hearing 97.7%, bloodspot 98.59%; true screened only bounded [63.6,95.8]%) to 97.1% in Pennsylvania 2023 — reporting gaps, not unscreened rates, and no national screened rate. No post-2013 deaths DiD replication was found in searches run 2026-12-30, and the national quality-indicator denominator was discontinued from April 2023 (NewSTEPs), so no present-day lives figure is supported.

<a id="medically-tailored-meals-model-arithmetic-audit"></a>

### medically-tailored-meals-model-arithmetic-audit — Preliminary

[medically-tailored-meals-model-arithmetic-audit](medically-tailored-meals-model-arithmetic-audit/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: audit-only incoherence set in Hager et al. 2022 MTM national model (6,309,998 eligible; $38.7B saved, $24.8B cost, $13.6B net printed, $185.1B/10yr) — expenditure pool k=4, 0 RCT, printed SE 6.5 unattainable under IV-RE from supplement cells (recomputed -19.61%, SE 3.27; wider printed SE is conservative), two costing regimes ~419 vs ~315 implied meals/person vs stated 320 dose, five internal 1-year net values {$13.6B,$13.8B,$13.9B,$14.0B,$14.07B}, simulation widths matching independent per-stratum draws not a common effect draw, savings-only discounting pattern, and Deng 2025 identical 47%/19.7% points with supplement/erratum unverified. Triple conservatism may understate net and >97% cost-saving may hold at correct SE; this does not show MTMs do not work, inconsistency is not fraud, and no literal Medicaid §1115 formula reliance was traced in targeted searches (search-grade null; framing/advocacy plus same-team reuse only).

<a id="cetirizine-levocetirizine-pruritus-warning-propagation"></a>

### cetirizine-levocetirizine-pruritus-warning-propagation — Preliminary

[cetirizine-levocetirizine-pruritus-warning-propagation](cetirizine-levocetirizine-pruritus-warning-propagation/) — *Preliminary.* In single-substance SPL documents frozen 2026-12-30 effective on/after 2026-09-01, exact warning present in 33/88 cetirizine OTC documents (applications any-present 12/23, all-present 8/23) and 1/17 levocetirizine OTC documents (applications any-present 1/5, 11/17 one application); levocetirizine Rx eff>=2026-01-01 12/17 (different date floor); documents, not cartons, patients, or sales; absence is not noncompliance (no dated OTC deadline identified, ANDA timing unverified).

<a id="sepsis-gates-sep1-rory"></a>

### sepsis-gates-sep1-rory — Preliminary

[sepsis-gates-sep1-rory](sepsis-gates-sep1-rory/) — *Preliminary.* NY crude -1.4pp AND adjusted -3.2pp at Q10 only (Kahn, adults only, pediatric primary null); SEP-1 compliance 50% (2017) to 64% (2024) with ecological population mortality 52.5 to 52.4/100k and no lives estimand, no pooled effect (AIM 2025); Townsend 5.67->4.06pp stringent, shock null, never bare; headline windows zero patient overlap (2015-09-30 / 2015-10-01), deaths never summed; derived VBP swing 0.2875% of base DRG ($28,750/$10M, derived not observed, HAC zero). Preliminary, not peer reviewed.

<a id="minoxidil-spl-citation-mismatch"></a>

### minoxidil-spl-citation-mismatch — Preliminary

[minoxidil-spl-citation-mismatch](minoxidil-spl-citation-mismatch/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: among 231 OTC minoxidil SPL documents effective 2024-2026 (openFDA vintage 2026-12-29), 38 lack the entire cardiac stop-use cluster (0/38 on every phrase, DailyMed rescue 0/38); headline intersection is 15 active-listed documents citing a monograph/505G(a)(3) basis that does not cover minoxidil (M016 9 + 505G(a)(3) 6 + M032 0, of 42 active monograph/505G-cited), plus 7 ANDA-cited and 4 no-application-number active residue documents. Documents not products/cartons/patients, cartons unchecked, listed does not mean shipped, absence is not noncompliance, no per-product unapproved assertion; never quote 142/149 vs 28/55 bare (indication-mix manufacture).

<a id="michigan-prenatal-syphilis-repeat-screen"></a>

### michigan-prenatal-syphilis-repeat-screen — Preliminary

[michigan-prenatal-syphilis-repeat-screen](michigan-prenatal-syphilis-repeat-screen/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: in Michigan Medicaid deliveries, early-third-window (93-30 days pre-delivery, proxy not statutory concordance) syphilis screening rose 37.1% (2017) to 53.7% (2023) and both-window screening 30.1% to 45.0%, about the size of the US commercial multiple-test rise 28.8% to 43.9% (2017-2021, different definitions/payer, do not pool); about 5.1k more 2023 deliveries had an early-third screen than at 2017 rates (descriptive, deliveries not tests, not law-attributable), 46.3% still had none, gains smallest in Wayne County, early/ever screening fell, and statewide congenital syphilis showed no consistent reduction vs synthetic control 2020-2023 (+1.3% main model p=0.64; augmented log +19.2% p=0.02). Medicaid-only process joined ecologically to statewide outcome; treatment unmeasured; no CS cases averted shown.

<a id="fluoroquinolone-aortic-warning-lag"></a>

### fluoroquinolone-aortic-warning-lag — Preliminary

[fluoroquinolone-aortic-warning-lag](fluoroquinolone-aortic-warning-lag/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: eight years after FDA's 2018-12-20 Drug Safety Communication requiring an aortic aneurysm/dissection warning for systemic (oral/intravenous) fluoroquinolones, 215/252 systemic SPL documents carry it in warning fields (effective-2026 documents 114/120; any-section companion 217/252 and 115/120), and 39/41 applications (any-listed) have at least one document carrying it — the 2 all-absent applications are ANDA208682 moxifloxacin tablets (3/3 documents absent) and ANDA076126 ciprofloxacin tablets (15/15 absent; combined 18/18, DailyMed full-text rescue 0/18 for the pair), both with active finished-product listings (listed is not shipped). Documents are not cartons/prescriptions/patients, absence is not proven per-holder noncompliance, all 6 effective-2026 absent documents are not flagged original-packager; never quote the all-routes pooled count bare (ophthalmic/otic excluded by design) or the exact-phrase alias trap.

<a id="croatia-cmm-budget-impact"></a>

### croatia-cmm-budget-impact — Preliminary

[croatia-cmm-budget-impact](croatia-cmm-budget-impact/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: in Mucalo et al. Healthcare 2022 (Croatia CMM model), Results-text savings €7,787,765.60 (abstract: €7,787,765) exceed the paper's own tables (€7,757,094) by €30,671.60, and Table 11 contains two reference-type substitutions (consistent with locked spreadsheet references; workbook not seen) — correcting only those, assuming Tables 5/6 inputs were intended, flips the modelled 3-year net from +€92,869 (+€0.67 per patient-year) to −€786,632 (−€5.69 per patient-year) over 138,308 patient-years (not unique patients), dominant in-model versus the discussion's 'not necessarily dominant… modest cost'. This is a model correction, not observed savings; affordability is unchanged either way, amounts are small, inconsistency is not fraud, no budget appropriation on the printed figure was traced, and authors/journal were not contacted.

<a id="ketoconazole-monograph-citation-mismatch"></a>

### ketoconazole-monograph-citation-mismatch — Preliminary

[ketoconazole-monograph-citation-mismatch](ketoconazole-monograph-citation-mismatch/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: of 25 OTC ketoconazole SPL documents effective 2024-2026 in openFDA (the entire OTC corpus), 19 documents (76.0% of documents) cite M005 (8), M032 (8), or 505G(a)(3) (3), none of which lists ketoconazole; M005+M032 alone are 16/25 documents. Comparator NDA020310 5 documents/1 labeler, no-application 1, ANDA 0. Documents, not products, cartons, patients, shipments, or sales; listed is not shipped; no individual product is asserted unapproved or noncompliant; no labeler contacted.

<a id="dpd-boxed-warning-propagation"></a>

### dpd-boxed-warning-propagation — Preliminary

[dpd-boxed-warning-propagation](dpd-boxed-warning-propagation/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: in the 2026-12-29 snapshot, about 15 months after the 2025-10-03 Xeloda supplement added boxed DPD/DPYD-testing language, 3 of 9 capecitabine ANDA applications with Prescription status, a listed SPL, and an active NDC listing list only pre-duty SPLs without the phrase — read as 2 plus Accord mechanism-unresolved (six supplements approved 2026-06-09 content unverified; ASHP reported Accord temporarily discontinued 2026-12-16), with MSN the one marketed-verified stale case and Teyro marketing unverified; 6 are applicant-hit (2 mixed). In the separate IV fluorouracil stratum under dated 505(o)(4) letters, 0 of 14 applications are all-miss. Strata never pooled; documents are not patients; listed is not shipped; absence is not noncompliance (no dated capecitabine deadline found); DailyMed rescue 0 of 18.

<a id="nhanes-audiometry-age-band-flip"></a>

### nhanes-audiometry-age-band-flip — Preliminary

[nhanes-audiometry-age-band-flip](nhanes-audiometry-age-band-flip/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: Mo et al. (2024) pooled 19.1% hearing-loss headline (n=15,498) mixes five NHANES cycles examining ages 20-69 (14.2-15.6%) with three examining ages 70+ (64.5-79.9%); no cycle examined all adults 20+, so 19.1% is a disjoint-band mixture, not an adult prevalence, and pooled severity/subgroup increases do not estimate change in a fixed adult population. Mo disclosed the alternating bands; band-restricted cells are quotable (20-69: 15.6% to 14.9% crude endpoints, no clear change established; 70+: 79.9% to 64.5% across the 2017 instrument change). Sensitivity illustration only, not a corrected prevalence; no correction/critique found in sources searched 2026-12-30.

<a id="gwas-catalog-plural-parameter-consumer-receipt"></a>

### gwas-catalog-plural-parameter-consumer-receipt — Preliminary

[gwas-catalog-plural-parameter-consumer-receipt](gwas-catalog-plural-parameter-consumer-receipt/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: EBI GWAS Catalog prose teaches plural show_child_traits while OpenAPI declares singular show_child_trait; in tested endpoints/traits the plural is silently ignored (release 2026-12-08, verified 2026-12-30 ET). A pinned downstream script in openai/plugins (map_locus_to_gene.py, commit e9ae26d8) sends the plural by default: asthma 914 of 4,150 association records (22.0%) not returned, breast cancer 2,422 of 3,141 association records (77.1%) not returned, asthma 67 of 372 study records (18.0%) not returned — records, never people, and no usage denominator is claimed. At default settings the breast-cancer top-25 anchor set flips (trait-query shape 6 of 25 anchors differ; explicit-efo_id shape 8 of 25); asthma top-25 anchors do not flip. Trap novelty is owned by GWASLab/ToolUniverse; the receipt plus flip is the candidate novel unit, no prior report found in searches 2026-12-30. Distinct from gwas-ancestry-multiplicity. Anchor flip only; end-to-end final-gene flip not proven.

<a id="va-formulary-decision-lag"></a>

### va-formulary-decision-lag — Preliminary

[va-formulary-decision-lag](va-formulary-decision-lag/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: by October 2026, VA PBM formulary newsletters (21 listed issues, January 2025-October 2026; no September 2025 issue listed, numbering continuous) had published a first disposition for 28 of 46 FDA CDER novel drugs approved in 2025 (60.9%): 24 Not Added, 4 Added with prior authorization, 0 Added without prior authorization (substantially by-design for a novel cohort), and 18 with no decision in the archive as of October 2026 (right-censored, not rejected). Among the 28 decided only, 24/28 (85.7%) were Not Added and median approval-month to newsletter-month lag was 8.5 months (calendar-month index, decided-only, never population rates); among 34 approved by October 2025, 23/34 (67.6%) were decided by October 2026, decided-within-12-months bounded 16/34-26/34. Two blind coders agreed exactly, drug by drug. Formulary status is not dispensing or access: Not Added drugs remain obtainable via VA nonformulary request pathway. Distinct from branded-formulary-rejections and step-therapy-exception-denials; never pool, never a rejection rate. Latest prior systematic look located: GAO-10-776 (2010).

<a id="eucast-fda-breakpoint-band"></a>

### eucast-fda-breakpoint-band — Preliminary

[eucast-fda-breakpoint-band](eucast-fda-breakpoint-band/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed: in collated EUCAST MIC histograms (multiple sources, geographies and decades; not a US clinical sample), the share of observations sitting exactly at the MIC where EUCAST and FDA criteria disagree ranges across five post-hoc illustrative cells from 26/2,679 (0.97%, P. aeruginosa/cefiderocol MIC 2, small numerator) to 1,046/21,147 (4.95%, K. pneumoniae/piperacillin-tazobactam MIC 16/4, EUCAST ATU 16); E. coli/amikacin MIC 8 is 1,134/28,531 (3.97%, EUCAST wild-type/urinary-S vs FDA intermediate), E. coli/gentamicin MIC 4 is 799/78,136 (1.02%), and E. coli/piperacillin-tazobactam MIC 16/4 is 1,224/51,559 (2.37%, ATU 16). No pooled rate and no all-combinations denominator: other discordant combinations exist. The differences are deliberate (including dosing assumptions and FDA's October 2025 aminoglycoside recognition), not FDA lag or error; a category flip is not a treatment change, and these are not resistance rates. Distinct from stic-breakpoint-tables-retained (label-text retention count); never pool.

<a id="elevidys-age-gate"></a>

### elevidys-age-gate — Preliminary

[elevidys-age-gate](elevidys-age-gate/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed, document-descriptive only: in a 29-document convenience sample of retrieved public payer/PBM/state policies (document counts only, no enrollment weighting, not covered lives, denial rates, access, or harm), partition 7 cap below age 6 + 2 cap below age 8 (2 documents, 1 Evernorth template) + 12 no upper ceiling as written + 1 Excellus split + 7 no-coverage = 29, against the FDA label ambulatory 4 years and older with no ceiling; sensitivity excluding flagged upcoming/stale/undated documents leaves 25 documents with <6 = 3, and 23 documents with <6 = 3 and no-ceiling = 10, so discordance survives but the unqualified 7 does not; silence is not denial, ambulatory definitions are operationalizations of an undefined label term, same-coder double-code 6/29, and nothing here estimates requests, denials, access, or outcomes. Distinct from bariatric-payer-discordance; never pool.

<a id="methylphenidate-boxed-warning-update-residue"></a>

### methylphenidate-boxed-warning-update-residue — Preliminary

[methylphenidate-boxed-warning-update-residue](methylphenidate-boxed-warning-update-residue/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed, documents only: 10 of 74 PI-bearing methylphenidate hydrochloride SPL documents contained no full-text occurrence of "abuse, misuse, and addiction" (9 of 10 original-packager; 6 of 47 applications latest-per-application; 2 of 27 documents effective in 2026; DailyMed rescue 0 of 10). A pre-2023 boxed warning section remains in 8 of the 10; 2 have no boxed-warning section in the SPL. Listed is not shipped; absence is not noncompliance.

<a id="topiramate-dress-label-residue"></a>

### topiramate-dress-label-residue — Preliminary

[topiramate-dress-label-residue](topiramate-dress-label-residue/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed, documents only: 35 of 40 single-ingredient topiramate original-packager documents effective on/after 2025-10-24 contained "anaphylaxis and angioedema have occurred" (latest per application 29 of 33; DailyMed rescue 0 of 5). No ANDA deadline retrieved; absence is lag/discordance, not noncompliance; listed is not shipped.


<a id="acetylcysteine-iv-overdosage-label-residue"></a>

### acetylcysteine-iv-overdosage-label-residue — Preliminary

[acetylcysteine-iv-overdosage-label-residue](acetylcysteine-iv-overdosage-label-residue/) — *Preliminary.* Preliminary, AI-assisted, not peer reviewed, documents only: 3 of 13 intravenous acetylcysteine label documents contained "hemolytic" (latest per listed application 2 of 8; effective on/after 2024-11-01 3 of 6; DailyMed rescue 0 of 3). No ANDA deadline retrieved; absence is lag/discordance, not noncompliance; listed is not shipped.


<a id="pfas-nasem-tiers"></a>

### pfas-nasem-tiers — Preliminary

[pfas-nasem-tiers](pfas-nasem-tiers/) — *Preliminary.* See the record for its summary, qualifiers, and status limits.

<a id="rdw-cutoff-transport"></a>

### rdw-cutoff-transport — Preliminary

[rdw-cutoff-transport](rdw-cutoff-transport/) — *Preliminary.* See the record for its summary, qualifiers, and status limits.

## Status labels: Preliminary vs Settled

**Settled** requires all of: (1) an independent re-run from the
source data, (2) an audit of the written claims against the results
files, (3) any record-specific gates the package names, and (4) a
promotion logged in the package. Passing both checks alone does not
make a record Settled. **Preliminary** includes records that have
passed both checks but still have named gates open, and records
whose promotion has not been logged yet. Status depends on all of
these, applied to the record itself:

- **Preliminary** — at least one requirement is still outstanding: a
  Settled check not recorded as passed in the package, or a
  record-specific gate the package names (for example, retrieving a
  cited supplement, an independent clinical/methods review, a
  codebook checklist, a core-vs-appendix scope limit, or checking
  exclusion codings against a supplement such as Braat mmc1), or no
  promotion has been logged yet. Numbers may change. Correction logging differs
  by record: 164 of the 166 records carry a `CHANGELOG.md` recording fixes
  and changes; the other 2 (`draw-time-labels`,
  `medically-tailored-meals-model-arithmetic-audit`) have no separate changelog, so check the package `README.md` and other package
  docs for any correction note.
  Currently 16 of 166 records are Settled (1 of them core-only, with an exploratory appendix still Preliminary) and 150 are Preliminary — including, among the Preliminary records, any that
  has passed both checks but still has named gates open, and any
  that has passed both checks with no promotion logged. Passing
  the checks does not by itself change the label.
- **Settled** — only when all requirements are met and recorded in
  the package: (1) an independent re-run from the source data (fresh
  environment, scripts in order; for a synthesis record, a re-run of its
  component records) reproduces the reported numbers, (2) an audit of
  the README's claims against the results files passes, (3) any
  record-specific gates the package names have cleared and are recorded
  as cleared, and (4) a promotion has been logged in the package.
  Passing both checks alone does not make a record Settled, whether
  because named gates remain open or because no promotion has been
  logged yet. A record whose
  rerun packaging is unfinished cannot pass check (1) until that lands.
  Promotion is a logged changelog event, not a silent edit — recorded
  in the package's `CHANGELOG.md`, created at promotion if the package
  does not have one yet (currently 2 of the 166 records do not).
  Publishing
  a record, or any person's sign-off, neither promotes it nor is
  required to promote one.

Why the remaining records are Preliminary today (Settled records keep their limits listed):

- **draw-time-labels** — synthesis of the session records; it
  carries their limits (attended session is not assigned session; fasting
  is bundled with session; no gold-standard session; no pooled cross-analyte
  effect; eras differ, so counterfactual label counts are not summable).
  The iron era question is closed, not pending: the evening TSAT excess
  replicated across two eras (1999–2002, +21.73 pp; 2017–Mar 2020,
  +19.14 pp, ferritin flat in both), and the iron record's four named
  checks (balance/reweighting, low-inflammation subset, era-difference
  test, conference-abstract search) are now run — see
  [iron-tsat-session](iron-tsat-session/). No re-run of the synthesis
  itself is recorded in its package (it has no analysis code of its
  own), and no claims audit is recorded for it. The bundle is promoted
  last, only after its component records; status does not transfer or
  inherit through citation, grouping, or linking, in either direction.
- **afternoon-tsh-nhanes** — **Settled** (see [afternoon-tsh-nhanes/CHANGELOG.md](afternoon-tsh-nhanes/CHANGELOG.md)); former Preliminary rationale, retained as limits: its `CHANGELOG.md` records both Settled
  checks: an independent re-run (recorded; fresh download, reproduced
  all 6 result files and 3 figures byte-identically in that rerun's
  environment — SCH 4.15% / 2.07% / 4.21%, adjusted afternoon-vs-morning
  OR 0.496; byte-identity is not claimed under the later pinned
  environment, where a recorded cold run was numeric-exact at printed
  precision: 3 result CSVs byte-identical, 3 JSONs float noise only,
  figure bytes differing under the pinned matplotlib) and a claims-audit pass
  (completed 2026-12-29, with its three conditional README fixes
  applied and verified), and the free-T4 falsification check behaves
  as predicted. Promotion to Settled is logged 2026-12-30; limits remain, and
  known limits remain (attended session is not assigned session;
  session is bundled with fasting state; no exact clock time).
- **iron-tsat-session** — **Settled** (see [iron-tsat-session/CHANGELOG.md](iron-tsat-session/CHANGELOG.md)); former Preliminary rationale, retained as limits: full package (code, results, figures); the two-era contrast is
  replicated, ferritin is flat in both eras, and its four named checks are
  now run with no named check outstanding, and it is Settled with limits: the
  TSAT threshold sits near the median (discordance framing), sessions were
  attended not assigned, fasting is collinear with session, and 2021–23
  TSAT is unmeasurable in NHANES. No misdiagnosis, false-positive, harm,
  or iron-deficiency-anaemia claim is made. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **wbc-session-labels** — **Settled** (see [wbc-session-labels/CHANGELOG.md](wbc-session-labels/CHANGELOG.md)); former Preliminary rationale, retained as limits: full package (code, results, figures); held-out-cycle replication
  and matched-fasting contrasts support the label-burden claim, but
  neutropenia is secondary (not significant fasting-adjusted), the ≥65
  leukocytosis contrast is not significant, and Hispanic evening rates are
  exploratory. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **htn-session-screening** — **Settled** (see [htn-session-screening/CHANGELOG.md](htn-session-screening/CHANGELOG.md)); former Preliminary rationale, retained as limits: the outcome is
  single-visit screening prevalence, never diagnosis, cycle heterogeneity
  exists (2017–2018 weakest, not significant), and session mix is stable
  over time, so this is not a trend explanation. Its package now
  records both Settled checks — an independent re-run and a
  claims-audit pass (2026-12-29; see its `CHANGELOG.md` for scope).
  Passing both checks alone does not make it Settled by itself; promotion was logged
  2026-12-30, so it is Settled with the limits above.
- **anaemia-cutoff-over65** — explicitly Preliminary. Replication work found
  per-cycle heterogeneity (including a 2021–23 reversal in women),
  sensitivity of the pooled men's estimate to the "healthy" exclusion
  definition (124 → 127–129 g/L under stricter exclusions), and an MCV
  proxy for ferritin; the reframed, Braat-inspired claim is conditional
  on checking the exclusion codings against the Braat mmc1 supplement (unverified; age-band
  design CIs are now computed). The age-graded pattern (centiles fall
  steeply after 70) is the robust signal; the pooled headline is not
  settled, and a 5th centile is not a clinical cutoff. Its
  `CHANGELOG.md` records an independent re-run (figure hash identical,
  headline matched exactly); a claims audit is not yet recorded, and
  the Braat mmc1 gate above is still open.
- **fib4-prediabetes** — its package records
  both Settled checks completed 2026-12-29 — an independent re-run
  (fresh CDC/NCHS download) reproducing, in that recorded rerun, all
  result files and both figures byte-identically to the
  then-committed copies (byte-identity scoped to that rerun and those
  committed files; see its `CHANGELOG.md`), and a
  claims audit that passed with minor flags (since addressed or
  disclosed in the package). It stays Preliminary on its other named
  gates, not for lack of a claims audit: the Semmler and Liang
  supplements have not been directly retrieved, and independent
  clinical/methods review plus the codebook checklist in its
  `METHODS_NOTE.md` remain open. A prior clipping bug and stale
  sensitivity values had to be corrected during packaging (disclosed in
  `METHODS_NOTE.md`), and the outcome is an elastography surrogate, not
  biopsy. No priority claim is made.
- **single-reading-abi** — **Settled (core); exploratory appendix Preliminary** (see [single-reading-abi/CHANGELOG.md](single-reading-abi/CHANGELOG.md)); rationale retained as limits: the package itself is labeled an exploratory
  research record. The 40–59 duplicate-measurement result is direct and
  the robustness appendix script has been run end-to-end, but transporting
  the error structure to age ≥60 (where only single readings exist) is an
  assumption, and the age-60 discontinuity appendix is fragile and not
  headlined. Its `CHANGELOG.md` records an independent re-run
  reproducing the regenerated result files and figure PNGs
  byte-identically to the committed copies in that recorded rerun,
  except `results_appendix.json`
  (only its `runtime_sec` timing field, never byte-identical
  between runs), `results_variant_cis.json` (provenance hashes),
  and figure PDFs (embedded creation date) — byte-identity is not
  claimed for those excepted files; see its `CHANGELOG.md` — and a
  claims-audit pass
  that is core-scoped only: the package's written scope partition
  limits the checked core to the ages 40–59 duplicate-measurement
  result, while the age-60, age-≥60 transport, mortality, subgroup,
  and robustness material is exploratory appendix (mortality placed
  wholly in the appendix under Option A owner confirmation). It is Settled (core); exploratory appendix Preliminary; a bare Settled label would overclaim the
  appendix.
- **ptbxl-label-source-audit** — **Settled** (see [ptbxl-label-source-audit/CHANGELOG.md](ptbxl-label-source-audit/CHANGELOG.md)); former Preliminary rationale, retained as limits: metadata-only analysis, newly packaged.
  Its `CHANGELOG.md` records both Settled checks: an independent
  re-run reproducing the result CSVs and `summary.json`
  byte-identically (byte-identity scoped to the results, not the
  figure PNGs: the committed figures were drawn with an earlier
  matplotlib than the pinned one, so a rerun under the pinned
  requirements regenerates the same figures with different PNG
  bytes, numbers unaffected; see its `CHANGELOG.md`) and a
  claims-audit pass (completed 2026-12-29, conditional fixes applied
  and verified). Promotion to Settled is logged 2026-12-30; limits remain.
  "Not certainly human-validated" means *potentially* machine-only labels
  (the broad 26.3% flag is already published: Wagner et al. 2020; de Vos
  et al. 2023; Chatterjee, Chan & Komeili, PatchECG, Sci Rep 2026,
  doi:10.1038/s41598-026-41549-5 — this package claims only the composition
  audit, search-bounded), and label source is near-perfectly confounded
  with site/device, so the result shows domain shift, not label error. Any
  model-performance claim would need waveform-level work with a custom
  split, which has not been done.
- **pregnancy-registry-silence** — hand validation (n=30, single coder;
  blind AI replication κ=1.00 on substantive registry fields),
  publication spot-check (24/29 found), expanded MedDRA scan, top-51
  contamination audit, cohort-wide period-logic/reason audit (audited
  rate 7.20/1,000, cohort-mix average), and definite-contamination-adjusted visibility
  (409/1,549 refined adverse, 0/1,549 live-birth AE term) are done; the
  claim was reframed to adverse-vs-live-birth AE-term visibility.
  Phase/era/intervention-type stratification is done
  (`results/table16_stratification.csv` in the package).
  Contraception classifier v2 is adopted (code, tables 10–11, and
  figure regenerated; panel wording updated): rebuild passed fresh
  held-out validation — required sensitivity 0.988 event / 0.999
  non-event, from a single blinded AI coder (not human; a human
  second coder is still owed); v2 required rates 42.5% event vs
  43.9% non-event, sign of the difference not established;
  superseded keyword-hit rates are not prevalence. Still pending:
  a human second coder; supplement checks (1/11 retrieved and
  searched, no pregnancy matches; 3 confirmed-but-unretrieved as of 2026-12-29 (REPLACE, AURORA 2, SLE-BRAVE-I; REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding; including other bot-wall/paywall-blocked material, not counted as silent or zero-hit);
  7/24 still abstract-level incl. ASSURE recheck attempted 2026-12-29 still abstract-only, 1 further
  full-text row relinked; other 13 full-text-row supplements inventoried 13/13, 9/13 rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read), 4/13 no supplement in retrieved PMC version, 0/13 confirmed but unretrieved); and drug-class (ATC)
  stratification (open — open-source mapping hits a structural
  coverage ceiling, so mapped-subset class rates would be
  selection-biased). The record stays Preliminary. Duplicate search
  and prior-work citation verification are done. Checking recorded in
  the package is partial only: its audited-rate algorithm and duplicate
  search verified against frozen inputs, not a full independent re-run
  against the live registry, and no claims audit is recorded. The rate is
  a lower-bound-style per-enrolled-woman measure, not a pregnancy
  incidence or follow-up rate, and registry silence does not mean no
  follow-up occurred.
- **spirometry-age11-cliff** — **Settled** (see [spirometry-age11-cliff/CHANGELOG.md](spirometry-age11-cliff/CHANGELOG.md)); former Preliminary rationale, retained as limits: magnitude is bandwidth-sensitive (quote
  FEV1/FVC −0.01 to −0.02, not a precise point estimate; the quality-A/B
  ±24-month estimate is near zero, and the ≤0.80 share rise of +6.2 pp at
  ±36 months is not statistically significant, p = 0.097), the
  discontinuity is local with no persistence claim, and the asthma
  subgroup is inconclusive/underpowered, so no asthma-control
  reclassification claim is made. The no-prior-paper statement covers
  targeted searches dated 2026-12-29 only; a full literature sweep remains
  outstanding. Its `CHANGELOG.md` records both Settled checks: an
  independent re-run reproducing, in that recorded rerun, the
  `results/` files and figure PNGs byte-identically (figure PDFs
  differing only in embedded metadata; plus a later full spot rerun
  with headlines exact and figure PDFs differing only in
  creation-date bytes — see its `CHANGELOG.md` for file-level scope)
  and a claims-audit
  pass with the stated qualifiers load-bearing. Promotion to
  Settled is logged 2026-12-30; the literature sweep above remains
  outstanding as a disclosed limitation.

- **evening-hypokalemia-session** — **Settled** (see [evening-hypokalemia-session/CHANGELOG.md](evening-hypokalemia-session/CHANGELOG.md)); former Preliminary rationale, retained as limits: write-up, code, and results are now
  packaged. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above. Attended session is not
  assigned session, fasting is bundled with session, and a single
  K <3.5 value is a label, not a diagnosis.
- **pulse-session-panel** — **Settled** (see [pulse-session-panel/CHANGELOG.md](pulse-session-panel/CHANGELOG.md)); former Preliminary rationale, retained as limits: methods-panel grade by design: a diurnal pulse
  rise is known physiology, the 2017–18 cycle estimate is larger than the
  others for unexplained reasons, and threshold crossings are labels, not
  diagnoses. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **session-falsification-nulls** — **Settled** (see [session-falsification-nulls/CHANGELOG.md](session-falsification-nulls/CHANGELOG.md)); former Preliminary rationale, retained as limits: the anti-TPO attended-evening
  cell (adjusted −2.28 pp, adjusted n = 8,491, vs its ±2.0 pp pre-stated bound) is a
  standing strict failure of that bound, decomposed but not
  erased; binary-label intervals admit roughly ±1.4–3.4 pp of selection,
  so label-level equivalence is unproven; anti-TPO was measured in a
  subsample with MEC rather than subsample weights; decomposition and
  sensitivity checks are post-hoc. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope), and its frozen-tree re-assertion rerun
  (recorded, numeric-exact, anti-TPO −2.28 pp vs its ±2.0 pp bound
  intact) is now recorded in-package, closing that gate. Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **deadline-bunching-on-time-invisible** — **Settled** (see [deadline-bunching-on-time-invisible/CHANGELOG.md](deadline-bunching-on-time-invisible/CHANGELOG.md)); former Preliminary rationale, retained as limits: the 2018–2024 pattern was
  confirmed in a disjoint held-out cohort under pre-stated thresholds, but
  the 2025H1 cohort attenuates and censoring explanations cannot be
  separated yet; registry timing only, no sponsor-intent claim. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **ctgov-posted-but-uninterpretable** — **Settled** (see [ctgov-posted-but-uninterpretable/CHANGELOG.md](ctgov-posted-but-uninterpretable/CHANGELOG.md)); former Preliminary rationale, retained as limits: all four legs confirmed in a
  disjoint validation sample under pre-stated criteria, but the
  no-analysis leg is a decade-old finding being replicated, analysis entry
  is only conditionally required, and the subgroup leg is a group-title
  proxy. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **ctgov-design-field-census** — **Settled** (see [ctgov-design-field-census/CHANGELOG.md](ctgov-design-field-census/CHANGELOG.md)); former Preliminary rationale, retained as limits: the headline (75.3% of the 8,281
  randomized-plus-single-group records list ≥2 arms) is census-grade,
  but the wider ~1-in-10 figure is only what a non-random
  era-stratified sample (first 250 API-returned per era, n=1,000)
  showed; it is not a measured rate for all 127,495 single-group
  records, and a full census of that group has not been done.
  Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (Team A7, 2026-12-29; logged
  2026-12-30 by Tanmay Patil, see its `CHANGELOG.md` for scope,
  including the Methods 56-to-57 later-start correction). Passing
  both checks alone does not make it Settled: no promotion is
  logged yet at logging, so it stayed Preliminary then.
- **pllr-pregnancy-letter-persistence** — **Settled** (see [pllr-pregnancy-letter-persistence/CHANGELOG.md](pllr-pregnancy-letter-persistence/CHANGELOG.md)); former Preliminary rationale, retained as limits: single-day snapshot
  (2026-12-29); shares are phrase-based conservative floors (numerator requires a
  2024+ label revision, denominator is all marketed generics), "marketed"
  means listed as marketed in the NDC Directory, and exemptions or
  listing artifacts may explain individual labels — persistence is not
  proven noncompliance. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **geriatric-label-insufficiency** — **Settled** (see [geriatric-label-insufficiency/CHANGELOG.md](geriatric-label-insufficiency/CHANGELOG.md)); former Preliminary rationale, retained as limits: single-day snapshot
  (2026-12-29); raw label text/PDFs are not redistributed, so
  reproduction re-fetches from FDA and numbers are snapshot-dependent.
  The classifier holdout is 141 of 150 (94.0%) as a point estimate,
  with its confidence-interval lower bound (89.0%) below the gate.
  Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.
- **glp1-function-gap** — **Settled** (see [glp1-function-gap/CHANGELOG.md](glp1-function-gap/CHANGELOG.md)); former Preliminary rationale, retained as limits: registry prespecification only: absence from
  the ClinicalTrials.gov record does not prove strength/function was
  never measured. Raw registry extracts are not redistributed, so a
  fresh re-pull will differ as the registry changes; the 0 of 50
  subset excluding heart-failure/kidney-disease trials is post-hoc. Its package now records both Settled checks — an independent
  re-run and a claims-audit pass (2026-12-29; see its
  `CHANGELOG.md` for scope). Passing both checks alone does not
  make it Settled by itself; promotion was logged 2026-12-30, so it is Settled with the limits above.

- **grip-combined-cutoff** — explicitly Preliminary. Independent re-run
  (96/96 cells exact), claims/novelty/dominance/attacker audits are logged
  in its `CHANGELOG.md` (2026-12-30), but no promotion is logged, so it
  stays Preliminary. Limits that remain either way: the near-zero wrong-pairing
  estimates rest on very few labelled participants, so their SEs and the
  exact ratios are imprecise (the qualitative ~40-fold gap is not in
  doubt); cutoff choice itself is contested and this record takes no
  position on which cutoff is clinically right; cross-sectional label
  prevalence only, no outcomes. The no-prior-correction statement is
  bounded to searches dated 2026-12-30, not a priority claim.

- **ckd-screening-frontier** — explicitly Preliminary. Pooled frontier with design CIs, diagnosed-only co-primary, treatment-use layer, independent re-run of original analysis exact, claims/novelty and adversarial audits recorded at publish; transient-albuminuria bounds, pre-registered tiers, and external review still owed.
- **certain-agreements** — explicitly Preliminary. Census with independent re-run exact, claims/novelty audit, hand-coding validation
  (ClinicalTrials.gov API v2, snapshot 2026-12-30) recorded at publish; human second coder and external review still owed, so it cannot be Settled. Limits: registry summary is not contract text; 665 OTHER records have no text; regex shares are keyword mentions, not hand-coded truth; lead-sponsor class is not funder and OTHER sponsor class is heterogeneous; results-posted survivorship and era composition confound trend reading; per-PI variation is invisible (most restrictive agreement). Prevalence and category opacity only — not suppression, censorship, or proof any publication was delayed. No priority claim (2009 poster, Stretton 2016, Chen et al. 2026 precede it).

- **curcumin-meta-unit-audit** — explicitly Preliminary. Independent
  re-run exact and claims/novelty/attacker audits logged 2026-12-30;
  author correction route and external review owed, no promotion
  logged. No efficacy verdict either direction.

- **sleep-instrument-uptake** — explicitly Preliminary. Independent rerun exact, claims/novelty/accessibility/attacker audits recorded at publish; Settled gates in package remain open.

- **cotinine-pool-composition** — explicitly Preliminary. Independent rerun exact, claims/novelty/accessibility/attacker audits recorded at publish; Settled gates in package remain open.

## AI-use disclosure

These records were produced with substantial AI assistance (Muse agents
directed by Tanmay Patil, December 29–30, 2026): AI tools were used in
proposing candidate questions, literature and novelty checks, adversarial
try-to-break reviews, writing analysis code, drafting these write-ups,
and packaging these records. Where code is packaged, reported numbers
are outputs of the committed scripts on the cited public-use data; the
synthesis record's numbers come from its component records. Responsibility
for the work is Tanmay Patil's. Each package README carries its own
specific disclosure, and each package's README and `CHANGELOG.md` (where
present) are the authoritative record of what checking it has had —
checking differs by record, as follows. Two scope rules for the lists
below: (a) "independent" means a separate team within the same
AI-assisted programme, not an external reviewer and not peer review;
(b) the lists count only checking recorded in the package itself
(its `README.md` or `CHANGELOG.md`). A re-run or audit run elsewhere
in the programme but not yet logged in the package does not count
toward the Settled checks, and is not credited here, until it is
logged in that package.

- **Independent re-run recorded (18 records):**
  `afternoon-tsh-nhanes`, `anaemia-cutoff-over65`,
  `ctgov-design-field-census`, `ctgov-posted-but-uninterpretable`,
  `deadline-bunching-on-time-invisible`,
  `evening-hypokalemia-session`, `fib4-prediabetes`,
  `geriatric-label-insufficiency`, `glp1-function-gap`, `grip-combined-cutoff`,
  `htn-session-screening`, `iron-tsat-session`, `pllr-pregnancy-letter-persistence`,
  `ptbxl-label-source-audit`, `pulse-session-panel`,
  `session-falsification-nulls`, `single-reading-abi`,
  `spirometry-age11-cliff`, and `wbc-session-labels` each record
  in their package an independent re-run (a separate team within
  this programme, packaged code, source data re-fetched where the
  package requires it) reproducing their headline numbers. The
  scope differs by record and is stated in each package: the
  NHANES/PTB-XL records reproduce their committed results
  byte-identically or numeric-exact within the tolerance their
  package states (`anaemia-cutoff-over65`: figure hash
  identical, headline exact; `single-reading-abi`: except
  `runtime_sec` in `results_appendix.json`, provenance hashes in
  `results_variant_cis.json`, and figure-PDF creation dates); the registry- and label-snapshot
  records (`ctgov-posted-but-uninterpretable`,
  `deadline-bunching-on-time-invisible`,
  `geriatric-label-insufficiency`, `glp1-function-gap`, `grip-combined-cutoff`,
  `pllr-pregnancy-letter-persistence`) reproduced their
  headlines on a live re-pull, and a later re-pull is expected
  to move as the source changes. That is one of the two Settled
  checks, not peer review. Seventeen of the eighteen also record a
  claims-audit pass completed 2026-12-29 — all of the above
  except `anaemia-cutoff-over65` — including
  `single-reading-abi` core-scoped to the ages 40–59
  duplicate-measurement result, with its appendix exploratory
  (see its scope partition), and `fib4-prediabetes` (passed
  with minor flags, since addressed or disclosed). Passing both
  checks alone does not make a record Settled: promotion is logged only for those of the seventeen named Settled above (ABI core-scoped if flipped), `fib4-prediabetes` remains Preliminary on its other named gates — the Semmler and Liang
  supplements not directly retrieved, independent
  clinical/methods review, and the codebook checklist — and the rest of the seventeen are still Preliminary. The eighteenth,
  `anaemia-cutoff-over65`, records no claims audit yet and still
  has its Braat mmc1 gate open.
- **Partial internal check recorded (1 record):**
  `pregnancy-registry-silence` records its audited-rate
  algorithm and duplicate-registration search verified against
  frozen inputs — not a full re-run against the live registry,
  which will drift.
- **No re-run recorded (1 record):** `draw-time-labels` (the
  synthesis, which has no analysis code of its own and no
  `CHANGELOG.md` yet) records no re-run or claims audit of its
  own in its README; its offline checker is a partial
  transcription guard against its component records, not either
  Settled check.

Record status (Preliminary/Settled) follows the definition above
(16 Settled, 1 of them core-only with an exploratory appendix still Preliminary, 150 Preliminary); no record here has been
peer-reviewed. Nineteen records record both Settled
checks (independent re-run plus claims audit) completed on
2026-12-29/30 — `afternoon-tsh-nhanes`,
`ctgov-design-field-census`, `ctgov-posted-but-uninterpretable`,
`deadline-bunching-on-time-invisible`,
`evening-hypokalemia-session`, `fib4-prediabetes`,
`geriatric-label-insufficiency`, `glp1-function-gap`, `grip-combined-cutoff`,
`htn-session-screening`, `iron-tsat-session`, `pllr-pregnancy-letter-persistence`,
`ptbxl-label-source-audit`, `pulse-session-panel`,
`session-falsification-nulls`, `single-reading-abi` (claims audit
core-scoped, appendix exploratory), `spirometry-age11-cliff`, and
`wbc-session-labels` — and of those nineteen, only the ones named Settled above have a promotion logged (passing both checks alone does not make a record Settled); `fib4-prediabetes` has other named gates still open and `grip-combined-cutoff` has no promotion logged. For the other 3 records
(`anaemia-cutoff-over65`, `draw-time-labels`,
and `pregnancy-registry-silence`), a claims audit is not yet recorded.
Independent checking is welcomed and should
precede any citation or clinical use.

## How to cite

Cite the repository, the specific record, and the date you accessed it —
and, because numbers may change and statuses are dated, the
commit you read and the record's status (Preliminary, Settled, or Settled (core); exploratory appendix Preliminary). For example:

> Patil, T. (2026). Subclinical hypothyroidism labels differ by attended exam session: near-threshold TSH classification in NHANES 2007–2012 [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`afternoon-tsh-nhanes/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (2026-12-30; no DOI assigned). Accessed on the date you accessed it, at the commit you read. Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2007–2012 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms.

In short: author, year, record title and folder, this repository,
"Preliminary/Settled research record" (as labeled), commit hash, and access date.

Ready-to-copy citations for the collection and every record, with
qualifiers attached, are in the [citation bundle](citations.md);
[`CITATION.cff`](CITATION.cff) carries the same entries for citation
tools.

Carry the record's load-bearing qualifiers (the "read before citing"
limits in each package README) into any citation. Do not cite a synthesis
record (`draw-time-labels`) for an
analyte-specific number; cite the component record instead.

## Licensing

In plain terms: you may reuse the code, and you may reuse the writing and
figures with credit. The underlying datasets are not ours to license.

- **Code** (analysis and download scripts): MIT License — see
  [`LICENSE`](LICENSE) (per-package copies are named `LICENSE-MIT`).
- **Written notes, figures, and derived aggregate results/data**:
  Creative Commons Attribution 4.0 International (CC BY 4.0) — see
  [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).
- **Third-party data are not relicensed here.** Source datasets (NHANES,
  PTB-XL, ClinicalTrials.gov, FDA label sources, and linked mortality
  files) remain under their providers' terms. Packages cite provenance
  and redistribute no participant-level data; where a package ships a
  frozen extract of public trial- or label-level records, that extract
  stays under its provider's terms and is not covered by the CC BY 4.0
  grant above.
  If you reuse a result, credit this repository
  as above and the original data provider as the record specifies.

## Contact

Tanmay Patil — via GitHub issues on this repository.

---

[Back to top](#biology-research-records) · [Records](#records) · [How to read](#how-to-read-3-steps) · [Words used](#words-used-across-these-records) ·
[Records in detail](#records-in-detail) · [Status labels](#status-labels-preliminary-vs-settled)
