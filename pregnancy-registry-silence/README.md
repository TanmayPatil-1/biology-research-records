# Pregnancy is recorded as a reason for leaving trials, but a live-birth adverse-event term appears in 0 of 1,549 contamination-adjusted trials' safety tables (adverse-event-term search only)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 29, 2026.
Not peer-reviewed. Not clinical guidance. Registry-visibility audit only.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**License:** code MIT; written notes, figures, and derived results
CC BY 4.0 — see [License](#license). **To reproduce:** run
`./reproduce.sh` (one command; see [Reproduction](#reproduction)
for what its exit codes mean).

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Figures](#figures) ·
[Correction and pending checks](#correction-and-pending-checks) ·
[Claim](#claim) · [Headline results](#headline-results) · [Methods](#methods) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[Related record](#related-record)

**Key subsections:** [Stratification](#stratification) ·
[Adverse vs live-birth visibility](#adverse-vs-live-birth-visibility) ·
[Contraception panel](#contraception-requirements-in-eligibility-text-v2-validated-for-requiredtier-dualmale-descriptive-different-base-read-the-caveats-first) ·
[Which base each number uses](#which-base-each-number-uses-do-not-mix-bases)

## Plain-language summary

This summary is in short headed parts, so it can be read or
navigated a part at a time on a phone or with a screen reader.
Read each part with its caveats before quoting any number.

Jump to a part: [What we looked at](#what-we-looked-at) ·
[What the safety tables show](#what-the-safety-tables-show) ·
[How much can be accounted for in the safety tables](#how-much-can-be-accounted-for-in-the-safety-tables) ·
[What sampled publications showed](#what-sampled-publications-showed) ·
[How often pregnancy withdrawal was recorded](#how-often-pregnancy-withdrawal-was-recorded) ·
[Words used below](#words-used-below)

### What we looked at

Clinical trials usually exclude pregnant people, but pregnancies still
happen during trials. We looked at the public ClinicalTrials.gov record
for trials that recorded pregnancy as a reason a participant left. The
registry shows that the pregnancy happened. Sometimes its safety tables
also contain an adverse fetal-outcome term, but those adverse-event (AE) counts cannot
be linked to individual pregnancy withdrawals, so they do not show that
any particular recorded pregnancy ended badly.

### What the safety tables show

In those same safety
tables it never shows a live birth as an adverse-event term: after removing 22
trials that enrolled pregnant or pregnancy-seeking participants (so
pregnancy was the population, not an unintended in-trial event), **a
live-birth AE term (≥1 affected participant) appears in 0 of 1,549
such trials** (unadjusted 0 of 1,571), while an adverse fetal outcome
(for example spontaneous abortion or ectopic pregnancy) appears in
**409 of 1,549 (26.4%)** (unadjusted 419 of 1,571, 26.7%). That zero is an
AE-term search result only: it does not mean live birth or other
normal outcomes are absent from every other registry field, which
were not searched cohort-wide for normal-outcome counts.

### How much can be accounted for in the safety tables

Counting affected
participants in those safety tables on the adjusted base, **at most
726 of 4,731 maximum-period pregnancy-withdrawal events (≤15.35%) can be
accounted for by a refined adverse-outcome AE count, so at least 4,005
(≥84.65%) have no adverse outcome accounted for in the AE tables**
(unadjusted: at most 921/5,521 (≤16.7%) accounted, at least
4,600/5,521 (≥83.3%) with no adverse outcome in AE tables).

The 4,731
(5,521 unadjusted) denominator is constructed, not a count of all
pregnancies: it is the sum over trials of each trial's maximum single
participant-flow period pregnan* withdrawal count (pregnan* is the
search stem for pregnancy/pregnant words; all pregnan* reason
types), so ≤15.35%/≥84.65% are bound shares of that constructed maximum-period
denominator — not of the sequential-period true-pregnancy total behind
the 7.20/1,000 cohort-mix-average rate, and not of all in-trial pregnancies.

That is an
upper bound on the accounted share, not an estimate of it: the share
actually accounted cannot be read off these aggregates, because AE
affected counts cannot be linked to individual withdrawals (see
"Accounted-outcome bound" below).

That does not mean nobody
followed up — sponsors may hold outcomes in systems the public cannot
see. It means AE-term visibility in the safety tables is
adverse-only under the searches used — a broad multi-term adverse
pattern versus AE terms containing the exact phrase "live birth";
other normal-outcome AE wording (for example "normal delivery") was
not searched, so "adverse-only" is pattern-relative, not a claim about
every possible normal-outcome term.

Anyone reading safety from those
tables alone sees adverse fetal outcomes in over a quarter of these trials and no
live-birth AE term at all.

### What sampled publications showed

Different groups are counted in this part, and they are not
interchangeable. The sampled publications are the whole small set
that was checked. Within that set, the priority supplements are the
extra files sought for the part first seen only in short-summary
(abstract) form, while the other full-text rows are the rest of the
set, whose main articles were read in full and whose extra files
were tallied separately. So a supplement tally never counts the
whole sampled set, and a tally over the whole sampled set never
counts supplements alone. Trial names written in
capitals in the detailed sections are labels for sampled trials,
not findings.

In a small sampled check of 24 located
publications, 9 reported a pregnancy count, 0 reported any fetal
outcome and 0 reported a live-birth count on material searched as
of 2026-12-29 (no fetal outcome reported in 12/12 where the registry safety table had
an adverse fetal outcome) — 24 sampled publications only,
supplements largely unchecked (only 1/11 priority supplements
retrieved and searched, no pregnancy matches; supplements for the
other 13 full-text rows were inventoried 13/13 on 2026-12-29 but
9/13 supplement rows were checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated (the bracketed labels name a subgroup and a figure inside that extra file), other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read), so an unsearched
supplement is not evidence that it says nothing about pregnancy),
so outcomes reported elsewhere cannot be excluded.

### How often pregnancy withdrawal was recorded

The audited pregnancy-withdrawal rate is
**7.20 per 1,000 women enrolled (4,700/652,907; 95% CI 6.99–7.41;
sensitivity 7.0–7.4, the range under alternative assumptions)** — a
cohort-mix average over very different
trials (stratum — subgroup — rates range 1.97–23.29/1,000 by phase and
2.86–10.50/1,000 by start era), not a per-trial expectation; a lower
bound in the sense below, not an incidence rate (see qualifiers and
"Stratification").

### Words used below

- *Adverse event (AE)* — a harmful or unwanted medical occurrence recorded in a trial's safety tables.
- *AE term* — the wording or label under which an adverse event is
  listed in a safety table; searching AE terms means searching those
  labels, not every field of the registry record.
- *Cohort-mix average* — one pooled average over very different
  kinds of trials mixed together; it describes that mix as a whole,
  not what to expect in any single trial.
- *Upper bound* — the highest value the counting allows; the true
  share could be lower, so an upper bound is a ceiling, not a best
  guess or estimate.
- *Supplement* — an extra file published alongside a journal
  article, such as an appendix with added tables. A *priority
  supplement* here is the extra file sought for a sampled
  publication first seen only in short-summary (abstract) form; a
  *full-text row* is a sampled publication whose main article was
  read in full. Those supplement groups are parts of the sampled
  set, not the whole set.
- *Trial names in capitals* — labels for individual sampled
  trials, not findings or verdicts; a named trial whose extra
  file could not be retrieved is not counted as saying nothing
  about pregnancy.
- *Appendix / webappendix* — an extra file published alongside
  an article, like a supplement; *publisher-only* means that
  extra file was found only on the publisher's site, not in the
  freely available copy that was read.
- *Inventoried / text-searched / read in sections* — inventoried
  means checked whether an extra file exists; text-searched means
  the whole retrieved file was searched as text; read in sections
  means the file was read part by part, so statements cover only
  the parts read, not a whole-file search.
- *Abstract-only / abstract-level* — only the short summary of a
  publication was available or searched, not its full text;
  *relinked* means a sampled row was matched to a different
  publication than first recorded.
- *Bot-wall / zero-hit finding* — a bot-wall means the
  publisher's site would not let the extra file be retrieved, so
  it was not searched; that is never counted as the file saying
  nothing (a zero-hit finding would mean a searched file with no
  matches). Subgroup and figure labels quoted from inside an
  extra file name parts of that file, not new findings.
- *MedDRA* — the standard dictionary of medical terms used to code adverse events; this audit searched those coded terms.
- *Lower bound* — the true number is at least this large, because some cases are not recorded in the registry at all.
- *Registry visibility* — what a member of the public can see on ClinicalTrials.gov, which is not the same as what sponsors may hold privately. 
- *Participant flow / reason-not-completed* — the registry table recording why participants left a trial; "pregnancy" there is the signal this audit counted.
- *SAE* — serious adverse event.
- *ART* — assisted reproductive technology (fertility treatment).
- *IUD* — intrauterine device (a contraceptive device).
- *Pharmacovigilance* — sponsors' safety monitoring systems outside the public registry.
- *CI* — confidence interval, a range around an estimate.
- *ATC* — the standard classification system for drugs, used below for drug-class grouping.
- *CONSORT* — the standard reporting guideline/flow diagram for trial publications.
- *κ (kappa)* — an agreement score between two coders or classifications (1.00 is perfect agreement).
- *NCT / PMID* — public identifier numbers for a trial record / a publication.
- *Stratum* — a subgroup of trials (for example by phase or start era).
- *Sensitivity range* — how far a number moves under alternative assumptions.
- *hCG* — the hormone pregnancy tests detect.
- *PMC OA* — the PubMed Central Open Access subset, freely available full texts of publications.
- *Classifier sensitivity / specificity* — of the cases truly present, the share a text classifier finds (sensitivity), and of the cases truly absent, the share it correctly leaves out (specificity); different from the sensitivity range above.
- *Contamination-adjusted* — after removing trials that enrolled pregnant or pregnancy-seeking participants, so pregnancy was the population studied rather than an unintended in-trial event. Percentages below are shown with their counts (for example 409/1,549); percentages quoted from prior work keep the denominators of those studies.

## Key numbers

- **Trials screened (completed/terminated, results posted ≥2008)**
  - Result: 80,279
  - Base: ClinicalTrials.gov snapshot 2026-12-29
- **Trials recording pregnancy as reason-not-completed (kept, unadjusted)**
  - Result: 1,571
  - Base: After excluding 79 pregnancy-condition/contraceptive trials
- **Definite-contamination trials removed (adjusted visibility base)**
  - Result: 22 trials / 790 events
  - Base: Pregnant/seeking-pregnancy/ART/pregnancy-outcome cohort at enrollment (+1 IUD trial); adjusted base 1,549 trials / 4,731 maximum-period events
- **Events per 1,000 women enrolled (audited headline, cohort-mix average)**
  - Result: **7.20 (95% CI 6.99–7.41; sensitivity 7.0–7.4)**
  - Base: **4,700 true-pregnancy events / 652,907 women, 1,511 denominator trials; 1,548-trial cohort (22 definite + 1 duplicate removed)**
- **Adverse fetal-outcome AE term present (refined)**
  - Result: **409/1,549 = 26.4% adjusted** (419/1,571 = 26.7% unadjusted)
  - Base: Expanded MedDRA scan excl. partner/threatened/imminent terms
- **Live birth as AE term**
  - Result: **0/1,549 adjusted** (0/1,571 unadjusted)
  - Base: Serious/other AE terms containing “live birth”, ≥1 affected — AE-term search only, not other registry fields
- **Adverse outcome accounted in AE tables vs maximum-period events (upper bound)**
  - Result: **≤15.35% (≤726/4,731) adjusted** (≤16.7%, ≤921/5,521 unadjusted)
  - Base: Person-level counting bound, not an estimate; share of the constructed maximum-period denominator (per-trial maximum single period, all pregnan* reason types), not of all pregnancies; accounted share not identifiable (AE counts not linkable to withdrawals); missing/null `numAffected` (the registry's affected-count field) treated as 0
- **No adverse outcome accounted in AE tables (lower bound)**
  - Result: **≥84.65% (≥4,005/4,731) adjusted** (≥83.3%, ≥4,600/5,521 unadjusted)
  - Base: Complement of the upper bound on the same constructed denominator; AE tables only, not a registry-wide search for normal outcomes
- **Sampled publications reporting a pregnancy count**
  - Result: 9/24
  - Base: 24 located primary publications from sampled trials, on material searched as of 2026-12-29 (11/24 first abstract-only; main texts of 4 of those 11 since searched; supplements rechecked 2026-12-29: 1/11 priority supplements retrieved and searched (STRATEGY-PI webappendix, no pregnancy matches), 3 confirmed to exist but still unretrieved (REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding), no supplement found for 7 abstract-only rows (ASSURE recheck attempted 2026-12-29, still abstract-only, supplement existence not established), and supplements for the other 13 full-text rows inventoried 13/13 but 9/13 supplement rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read) (4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved) — unsearched supplements are not counted as silent; 7/24 still abstract-level incl. 1 abstract-level relinked row; 1 further full-text row relinked)
- **Sampled publications reporting any fetal outcome**
  - Result: 0/24
  - Base: Same 24 sampled located publications, on material searched as of 2026-12-29 (supplements largely unchecked — see row above); sampled publications only — cannot exclude outcomes in unsampled publications or unsearched supplements
- **Sampled publications reporting a live-birth count**
  - Result: 0/24
  - Base: Same 24 sampled publications, on material searched as of 2026-12-29; same scope limit (supplements largely unchecked — see pregnancy-count row above)
- **Sampled publication reporting no fetal outcome on material searched as of 2026-12-29 where registry SAE table had an adverse fetal outcome**
  - Result: 12/12
  - Base: Sampled trials with both a registry adverse SAE term and a located publication; scoped to material searched as of 2026-12-29 — unsearched supplements are not counted as reporting no outcome

## Figures

Each figure description below is detailed on purpose, so the
plotted numbers are available without seeing the image. Read
each description with its caption and caveats, which travel
with the numbers.

Jump to a figure: [Rate and visibility figure](#rate-and-visibility-figure) ·
[Accounted-outcomes figure](#accounted-outcomes-figure)

### Rate and visibility figure

![Figure 1 (snapshot 2026-12-29), pregnancy-withdrawal rate 7.20 per 1,000 women (4,700 of 652,907; 95% CI 6.99 to 7.41; sensitivity 7.0 to 7.4; cohort-mix average); adverse fetal AE terms 409 of 1,549 adjusted (26.4%; unadjusted 419 of 1,571, 26.7%) vs live-birth AE term 0 of 1,549 adjusted (0 of 1,571 unadjusted; AE-term search only); sampled publications: pregnancy 9 of 24, fetal outcome 0 of 24, live-birth 0 of 24; as of 2026-12-29. Supplements largely unchecked; details below.](figures/fig1_rate_and_visibility.png)

**Figure in words and numbers:** Figure 1 (snapshot 2026-12-29). Two panels: left, audited pregnancy-withdrawal rate per 1,000 women enrolled (primary audited 4,700 events / 652,907 women) (pooled cohort-mix average; stratum rates range 1.97 to 23.29 per 1,000 by phase and 2.86 to 10.50 per 1,000 by start era) — realistic lower 7.04, minus probable contamination 7.07, primary audited 7.20 with 95 percent CI 6.99 to 7.41, upper 7.38, sensitivity band 7.0 to 7.4; right, adverse-versus-live-birth AE-term visibility with refined adverse fetal-outcome AE terms in 409 of 1,549 contamination-adjusted trials (26.4 percent) and 419 of 1,571 unadjusted trials (26.7 percent), a live-birth AE term in 0 of 1,549 adjusted trials (AE-term search only), and a live-birth count in 0 of 24 sampled located publications on material searched as of 2026-12-29 (sampled publications only, supplements largely unchecked — only 1 of 11 priority supplements retrieved and searched, no pregnancy matches, and supplements for the other 13 full-text rows inventoried 13 of 13 on 2026-12-29 but 9 of 13 supplement rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read), so an unsearched supplement is not evidence that it says nothing about pregnancy; outcomes in unsampled publications or unsearched supplements cannot be excluded). 

Search asymmetry: the adverse side used a broad multi-term pattern, the live-birth side only AE terms containing the exact phrase live birth; other normal-outcome AE wording was not searched.

*Figure 1: left, audited pregnancy-withdrawal rate (pooled
cohort-mix average, not a per-trial expectation — stratum rates
1.97–23.29/1,000 by phase, 2.86–10.50/1,000 by start era) and
sensitivities (the superseded unadjusted 6.86/1,000 is not plotted as
a headline);
right, adverse-versus-live-birth AE-term visibility in safety tables,
contamination-adjusted (1,549 trials) alongside unadjusted (1,571
trials), plus the 24 sampled located publications (pregnancy count
9/24, fetal outcome 0/24, live-birth count 0/24 on material
searched as of 2026-12-29, no fetal outcome reported in 12/12 where the registry SAE
table had an adverse fetal outcome; sampled publications only,
supplements largely unchecked (only 1/11 priority supplements
retrieved and searched, no pregnancy matches; supplements for the
other 13 full-text rows inventoried 13/13 on 2026-12-29 but 9/13
supplement rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read)) — outcomes elsewhere cannot be
excluded). The
live-birth zero is an AE-term search result only (≥1 affected), not a
search of other registry fields for normal outcomes. The comparison is
search-asymmetric: a broad multi-term adverse pattern versus AE terms
containing the exact phrase "live birth" only; other normal-outcome AE
wording (for example "normal delivery", "healthy baby") was not
searched, so "adverse-only" here is pattern-relative. Generated by
`code/make_figures.py` from
`results/table7_contamination_audit_variants.csv` and
`results/table9_adverse_only_visibility.csv`.*

### Accounted-outcomes figure

![Figure 2. Person-level counting bound — the accounted share is an upper bound, not an estimate. Two stacked bars: adjusted base (1,549 trials), at most 726 of 4,731 maximum-period pregnancy-withdrawal events (15.35 percent) can be accounted for by an adverse-outcome AE count and at least 4,005 (84.65 percent) cannot; unadjusted (1,571 trials), at most 921 of 5,521 (16.7 percent) accounted and at least 4,600 (83.3 percent) not. Full numbers and caveats below.](figures/fig2_accounted_outcomes.png)

**Figure in words and numbers:** Figure 2. Two horizontal stacked bars of maximum-period pregnancy-withdrawal events (constructed denominator: sum over trials of each trial's maximum single participant-flow period pregnan\* withdrawal count, all pregnan\* reason types; accounted share is an upper bound by counting because AE counts cannot be linked to individual withdrawals, so the accounted share itself is not identifiable and could be well below the upper bound). 

Adjusted base (1,549 trials, 4,731 events): at most 15.35 percent (726) can be accounted for by a refined adverse-outcome AE count, so at least 84.65 percent (4,005) have no adverse outcome accounted for in AE tables. 

Unadjusted comparison (1,571 trials, 5,521 events): at most 16.7 percent (921) accounted, at least 83.3 percent (4,600) with no adverse outcome in AE tables.

*Figure 2: person-level counting bound on the share of the
constructed maximum-period denominator (sum over trials of each
trial's maximum single participant-flow period pregnan* withdrawal
count, all pregnan* reason types) accounted for by a refined
adverse-outcome AE count (upper bound, red) versus no adverse outcome
accounted for in AE tables (lower bound, grey), contamination-adjusted
versus unadjusted. The accounted share itself is not identifiable from
registry aggregates (AE affected counts cannot be linked to individual
withdrawals) and could be well below the upper bound. Generated by
`code/make_figures.py` from
`results/table7_contamination_audit_variants.csv`.*

## Correction and pending checks

> **Correction (2026-12-29, audited rate + contamination-adjusted
> visibility):** the headline rate is **7.20 pregnancy-withdrawal events
> per 1,000 women enrolled (4,700/652,907; Poisson 95% CI 6.99–7.41;
> sensitivity 7.0–7.4/1,000), a cohort-mix average — not a per-trial
> expectation (stratum rates 1.97–23.29/1,000 by phase and
> 2.86–10.50/1,000 by start era; see "Stratification" below)** after removing 22 definite-contamination
> (pregnant-cohort) trials and 1 duplicate record, counting true-pregnancy
> reasons only, and summing sequential participant-flow periods. The
> earlier 6.86/1,000 (sometimes rounded to 6.9) is **superseded and must
> not be quoted as the headline**; it is retained below only as a labelled
> unadjusted sensitivity. Headline visibility is adverse-vs-live-birth
> AE-term visibility on the definite-contamination-removed base — **a
> live-birth adverse-event (AE) term in 0/1,549** event trials
> (unadjusted 0/1,571), a refined adverse fetal-outcome AE term in
> **409/1,549 = 26.4%** (unadjusted 419/1,571 = 26.7%; unrefined
> 414/1,549 = 26.7% adjusted and 424/1,571 = 27.0% unadjusted are
> labelled sensitivities only). An earlier same-day
> strict substring-search figure was a **term-list artifact** — its term
> list missed most adverse-outcome terms, so it understated visibility.
> It has been **removed from this README's results, the tables, and the
> figure, and scrubbed from `results/summary.json` and
> `results/summary_addendum.json`** (replaced there by a labelled
> artifact warning with no quotable value; the strict fields in
> `results/summary_primary.json` are renamed
> `artifact_strict_substring_DO_NOT_QUOTE__*`). The only retained mention
> of the superseded figure is the clearly labelled artifact warning in
> [CHANGELOG.md](CHANGELOG.md); it must not be quoted.

> **PENDING — preliminary record, not final.** The headline numbers below
> are the audited 2026-12-29 snapshot on the stated bases. Still owed
> before this record is treated as settled (in addition to the
> repository's Settled checks — an independent re-run, a claims audit,
> and a logged promotion — none of which is recorded for this record): (1) drug-class
> stratification (phase/era/intervention-type stratification done
> 2026-12-29 — see "Stratification" below; drug class still needs a
> validated ATC/class mapping). The contraception-text classifier gate
> is now substantively closed for the contraception-required and tier
> measures: the rebuilt v2 classifier passed a fresh held-out
> validation (blinded, n=199, disjoint from the earlier tuning sample;
> single AI coder, not human — see the panel's validation statement
> below), so the panel below reports v2-validated eligibility-text
> rates for required/tier (42.5% event vs 43.9% non-event; sign of
> the difference not established), while the dual-method and
> male-partner sub-panels stay descriptive/cautioned. That validation
> does not close the human-second-coder gate; (2) a human
> second coder for the n=30 hand validation, contamination calls,
> publication check, and duplicate-pair adjudication (a blind AI
> second-coder replication of the n=30 registry coding, 2026-12-29,
> agreed 30/30 on event counts, verdicts, contamination, and
> adverse/live-birth AE terms, κ=1.00, and 22/30 on
> denominator-verdict labels, κ=0.56, disagreements definitional; its
> abstract-level publication check could not validate the full-text
> publication codes, which remain single-coder — narrowed, not closed);
> (3) supplement/CONSORT appendix checks — main texts of 4/11
> originally abstract-only publications now searched (2026-12-29;
> 2 report a pregnancy discontinuation count, none reports a fetal
> outcome or live birth on material searched as of 2026-12-29) and
> 1/11 priority supplements retrieved and searched (STRATEGY-PI
> webappendix, no pregnancy matches), but 3 further supplements are
> confirmed to exist yet still unretrieved after rechecks on
> 2026-12-29 (REPLACE, AURORA 2, SLE-BRAVE-I; REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding), no supplement was
> found for 7 abstract-only rows (ASSURE recheck attempted
> 2026-12-29, still abstract-only, supplement existence not
> established), supplements for the other 13 full-text rows were
> inventoried 13/13 on 2026-12-29 but 9/13 supplement rows were checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read) (4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved;
> unsearched supplements are not counted as silent), and 7/24 rows are
> still abstract-level (7 of the original 11), including one
> abstract-level relinked row
> (ASSURE, not AIM; see CHANGELOG) whose correct publication still
> needs full-text/supplement retrieval, and one further full-text row
> was relinked (CHORDS, not CASTING/ENSEMBLE) — gate open, narrowed
> not closed; (4) [done
> 2026-12-29 — systematic duplicate-registration search over all 1,571
> event trials found no duplicate beyond the one substudy pair already
> removed; rerun script shipped as `code/08_duplicate_search.py`,
> aggregate record `results/table17_duplicate_search.csv`; see Methods
> and Limitations]; (5) [done 2026-12-29 — prior-work citation
> details checked and re-verified against publisher/PubMed/registry
> sources and the corrections applied (see "Prior work" and
> CHANGELOG); the underlying searches were web-only and English-only,
> dated 2026-12-29, and the acknowledged near-neighbour works were
> not audited, so that scope limit stands]. (The cohort-wide period-logic fix and
> definite-contamination removal are now applied to the headline rate
> and visibility numbers.)

## Claim

> Among 80,279 completed/terminated ClinicalTrials.gov trials with results
> first posted from 2008 onward (snapshot 2026-12-29), 1,571 trials recorded
> "Pregnancy" (or a pregnan* variant) as a participant-flow
> reason-not-completed (5,521 maximum-period events, unadjusted). After
> removing 22 definite-contamination trials that enrolled pregnant or
> pregnancy-seeking participants and 1 duplicate record, counting
> true-pregnancy reasons only, and summing sequential participant-flow
> periods (with overall/cumulative-period exceptions), the audited
> pregnancy-withdrawal rate is **7.20 events per 1,000 women enrolled
> (4,700/652,907; Poisson 95% CI 6.99–7.41; sensitivity 7.0–7.4/1,000)**,
> a cohort-mix average, not a per-trial expectation (stratum rates
> 1.97–23.29/1,000 by phase and 2.86–10.50/1,000 by start era),
> counting only pregnancies that caused a recorded withdrawal. The
> unadjusted 6.86/1,000 is superseded and retained only as a labelled
> sensitivity. AE-term outcome visibility in the same public record is
> **adverse-only**: on the definite-contamination-removed base, an
> adverse fetal-outcome adverse-event term (abortion spontaneous/induced/
> missed, ectopic pregnancy, foetal death, stillbirth, congenital anomaly
> in offspring, …; refined scan excluding partner/threatened/imminent
> terms) with ≥1 affected participant appears in **409 of 1,549
> event trials (26.4%; unadjusted 419/1,571 = 26.7%)**, but **live birth
> as an AE term (≥1 affected) appears in 0 of 1,549 (unadjusted
> 0/1,571)**. That zero is scoped to the AE-term search: other registry
> fields (outcome measures, descriptions, flow reasons) were not searched
> cohort-wide for live-birth or other normal-outcome counts, so it is not
> a claim that normal outcomes are absent from the registry as a whole. A
> counting bound, **at most 15.35% of maximum-period
> pregnancy-withdrawal events (≤726/4,731 adjusted; unadjusted
> ≤921/5,521, ≤16.7%) can be accounted for by a refined adverse-outcome
> AE count, so at least 84.65% (≥4,005/4,731; unadjusted ≥4,600/5,521,
> ≥83.3%) have no adverse outcome accounted for in the AE tables** —
> shares of the constructed maximum-period denominator (per-trial
> maximum single period, all pregnan* reason types; defined under
> "Accounted-outcome bound" below), not of all in-trial pregnancies. The
> accounted share itself is not identifiable from these aggregates and
> could be well below that upper bound.
> In the 24 sampled located primary publications (from the stratified
> n=30 hand-validation sample, 1 IVF trial excluded), **9/24 reported a
> pregnancy count** (5 as first coded, +2 found only in full-text
> CONSORT profiles: REPLACE (main text only; REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding) and STRATEGY-PI, +1 in the FUTURE 5
> supplementary CONSORT: 1 placebo-arm pregnancy discontinuation,
> +1 in the SUPREME supplement: 1 pregnancy discontinuation (CORE,
> after Week 4, PASI90 fast responders, Fig S2), no outcome stated), **0/24 reported any fetal
> outcome, and 0/24 reported a live-birth count**, on material
> searched as of 2026-12-29;
> where the registry SAE table contained an adverse fetal outcome, the
> sampled publication reported no fetal outcome in **12/12** cases.
> That is a statement about those 24 sampled publications only
> (11/24 first checked abstract-only; main texts of 4 of those 11 since
> searched; supplements largely unchecked — supplements rechecked
> 2026-12-29: only 1/11 priority supplements retrieved and searched
> (STRATEGY-PI webappendix, no pregnancy matches), 3 confirmed to
> exist but still unretrieved (REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding), no supplement found for 7
> abstract-only rows (ASSURE recheck attempted 2026-12-29, still
> abstract-only, supplement existence not established), and
> supplements for the other 13 full-text rows inventoried 13/13 but
> 9/13 supplement rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read) (4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved; unsearched supplements are not
> counted as silent); 7/24 still abstract-level incl. 1 abstract-level relinked row and 1 further full-text relinked row, single
> coder): it cannot exclude fetal or
> live-birth outcomes reported in unsampled publications, supplements,
> or other venues.
> This is a statement about public registry visibility, not about whether
> anyone followed up: outcomes may exist in clinical study reports or
> sponsor pharmacovigilance systems the registry was not designed to hold.

Three qualifiers are load-bearing and should never be dropped when citing
this work:

1. **Lower bound, wrong-denominator rate.** The numerator misses pregnancies
   that did not cause withdrawal, were coded as withdrawal by subject /
   physician decision, continued on study, or were partner pregnancies.
   Participant-flow reasons are optional/conditionally required (Reason
   Not Completed Type is conditionally required in ClinicalTrials.gov
   results reporting; "Pregnancy" is a standard type), so capture
   varies by era and sponsor. The denominator is all women enrolled at
   baseline — not women of childbearing potential, and not woman-time — so
   7.20/1,000 (cohort-mix average) is not a contraception-failure or incidence rate and is not
   comparable across fields with different age mixes. It is also a
   cohort-mix average: stratum rates range 1.97–23.29/1,000 by phase
   and 2.86–10.50/1,000 by start era (see "Stratification"), so it is
   not a per-trial expectation. The audited
   sensitivity range is **7.0–7.4/1,000** (hard bounds 6.4–7.4; see
   contamination/period/reason audit below). The Poisson CI ignores
   between-trial clustering — one dengue-vaccine trial contributes 505
   audited events and one 57k-woman obesity registry dilutes the other
   way — so the sensitivity range, not the CI, is the honest uncertainty.
2. **Registry silence ≠ no follow-up.** Pregnancy outcomes may be
   collected through pharmacovigilance forms and pregnancy registries
   outside ClinicalTrials.gov (in-trial pregnancies are reportable to
   regulators in at least some settings; see Prior work), and regulatory
   dossiers do contain case-level outcomes. The finding is that the registry AE tables
   do not show a live-birth AE term (the exact-phrase AE-term search
   above), and that the 24 sampled located
   publications showed no fetal outcome (pregnancy count 9/24,
   fetal outcome 0/24, live-birth count 0/24 on material searched
   as of 2026-12-29, supplements largely unchecked (only 1/11
   priority supplements retrieved and searched; supplements for the
   other 13 full-text rows inventoried 13/13 but 9/13 supplement
   rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read));
   no fetal outcome reported in 12/12 where the registry SAE table had an adverse fetal
   outcome) — which cannot exclude outcomes in unsampled
   publications, supplements, or other venues — and that
   what leaks through AE safety tables is adverse-only (adverse terms
   present, no live-birth AE term), which biases any safety reading
   taken from the public record alone.
3. **Adverse visibility is leakage, not follow-up.** The adjusted 26.4%
   (unadjusted 26.7%) reflects serious-adverse-event MedDRA tables, not
   structured pregnancy follow-up: affected counts cannot be linked to
   individual flow withdrawals, may include pregnancies that did not cause
   withdrawal, and rise with event count (adjusted unrefined-scan strata:
   146/896 = 16.3% of 1-event trials, 162/469 = 34.5% of 2–4-event
   trials, 106/184 = 57.6% of ≥5-event trials, summing to the adjusted
   unrefined 414/1,549, not the refined primary 409/1,549; unadjusted
   strata 148/899, 164/474, 112/198 sum to 424/1,571)
   exactly as incidental SAE capture would. "Congenital" substring hits are
   mostly boilerplate serious-adverse-event definition text, not outcomes.

No registry-wide participant-flow study of in-trial pregnancy occurrence and
fetal-outcome visibility was found in searches dated 2026-12-29 (see
[Prior work](#prior-work)). That is a statement about those searches, not a
claim of priority; prior work on pregnancy *exclusion* and on
regulatory-dossier pregnancy outcomes exists and is cited below.

## Headline results

Cohort flow (`results/table1_cohort_flow.csv`): 80,279 trials screened →
1,650 with a pregnan* reason-not-completed (>0 subjects) → 79 excluded as
pregnancy-condition/contraceptive trials by condition/intervention keywords →
**1,571 kept event trials** (1,412 completed, 159 terminated). Unadjusted
events: 5,521 counting the maximum single period per trial (median 1 per
trial, max 348; distribution in `results/table5_events_per_trial.csv`); baseline female denominator available for 1,534/1,571
trials (97.6%): 764,095 women, 5,244 maximum-period events in that subset
→ 6.86 per 1,000 women, **superseded** (labelled sensitivity only).
Audited headline: remove 22 definite-contamination trials (790
maximum-period events; 110,515 women) and 1 duplicate record, count
true-pregnancy reasons only, and sum sequential periods — **1,548 trials,
4,979 true-pregnancy events in all trials, 4,700 events / 652,907 women
in 1,511 denominator trials → 7.20 per 1,000 women (95% CI 6.99–7.41;
sensitivity 7.0–7.4), a cohort-mix average (see "Stratification"
below)**. Contamination removal raises the rate because the
removed pregnant-cohort trials carry 14.5% of the female denominator;
fixing period logic adds 454 events and the reason filter removes 661
non-true-pregnancy reasons — the corrections roughly cancel, netting
+0.34/1,000 versus the superseded figure.

<a id="stratification"></a>

### Stratification: the pooled rate is a cohort-mix average (`results/table16_stratification.csv`)

The pooled 7.20/1,000 averages over trials that differ a lot from each
other, so quote it only as a **cohort-mix average — not a per-trial
expectation**. Split by trial phase, stratum rates range
**1.97–23.29/1,000**; split by trial start era, **2.86–10.50/1,000**
(table below; rate base 1,548 trials / 1,511 with denominator /
4,700 events / 652,907 women; visibility base 1,549 trials). Phase 3
alone supplies 66% of the women in the denominator, so the pooled
figure mostly reflects that mix; leaving one era out moves it by
about ±1.2/1,000 (leave-≥2020-out 8.31; leave-2015–2019-out 5.98).
These stratum differences are descriptive only: denominators are
women enrolled, not woman-time, exposure and follow-up length are
unobserved, and the era pattern is confounded by composition (for
example ≥2020 trials have shorter follow-up) — do not read it as a
time trend. Two visibility findings hold in every stratum: adverse
fetal-outcome AE-term visibility is flat across eras (23–29% per era;
χ²=2.4, df 3, p=0.49), so the silence is not an old-registry artifact,
and a **live-birth AE term appears in 0 trials in every phase, era,
and intervention-type stratum**. The no-adverse-outcome-accounted
lower bound is **≥75% in every phase stratum** (≥78.9% in every
intervention-type stratum, ≥83.6% in every era; bound percentages in
the table below are floored to 1 decimal place so each printed
inequality is strict-true — see the rounding note below the table).
The two phase strata printing exactly 75.0% are exact, not floored
or capped: 27/36 maximum-period events (Early Phase 1 / Phase 1)
and 66/88 (Phase 2/3). Intervention type below is a whole-cohort
proxy only — it is **not** drug class. **Drug-class stratification
remains an open gate and no `code/09_stratification.py` is shipped:**
open-source ATC mapping reaches only 65.1% of active
drug/biological/combination intervention instances, and fully-mapped
trials hold only 41.4% of denominator women, with missingness
patterned by approval status, phase, and intervention type
(pre-approval agents and vaccine products largely have no ATC
assignment in open sources), so drug-class rates on the mapped
subset would be selection-biased; drug class must not be
keyword-classified unvalidated.

On a phone, this table may scroll sideways. Each row reads, left
to right: stratum; rate per 1,000 women with 95% CI; events/women;
adverse AE term (refined); live-birth AE term; no adverse outcome
accounted (lower bound). The pooled row is first.

| Stratum | Rate/1,000 [95% CI] | Events/women | Adverse AE term (refined) | Live-birth AE term | No adverse outcome accounted (lower bound) |
|---|---|---|---|---|---|
| **Pooled (cohort-mix average)** | **7.20 [6.99–7.41]** | **4,700/652,907** | **409/1,549 = 26.4%** | **0/1,549** | **≥84.65%** |
| Early Phase 1 / Phase 1 | 23.29 [16.31–32.24] | 36/1,546 | 8/33 = 24.2% | 0/33 | ≥75.0% |
| Phase 1/2 | 21.34 [15.38–28.85] | 42/1,968 | 7/30 = 23.3% | 0/30 | ≥82.9% |
| Phase 2 | 11.72 [10.78–12.72] | 575/49,049 | 61/305 = 20.0% | 0/305 | ≥82.9% |
| Phase 2/3 | 1.97 [1.59–2.42] | 92/46,604 | 15/36 = 41.7% | 0/36 | ≥75.0% |
| Phase 3 | 7.17 [6.92–7.43] | 3,096/431,771 | 279/850 = 32.8% | 0/850 | ≥81.9% |
| Phase 4 | 8.55 [7.59–9.60] | 286/33,440 | 28/124 = 22.6% | 0/124 | ≥87.6% |
| Phase not applicable (NA) | 18.81 [17.00–20.75] | 396/21,057 | 6/140 = 4.3% | 0/140 | ≥98.3% |
| Phase missing/not listed | 2.62 [2.25–3.04] | 177/67,472 | 5/31 = 16.1% | 0/31 | ≥97.7% |
| Start ≤2009 | 7.58 [7.17–8.00] | 1,294/170,739 | 116/431 = 26.9% | 0/431 | ≥86.6% |
| Start 2010–2014 | 6.81 [6.42–7.21] | 1,174/172,449 | 113/393 = 28.8% | 0/393 | ≥83.9% |
| Start 2015–2019 | 10.50 [10.02–10.99] | 1,851/176,359 | 136/536 = 25.4% | 0/536 | ≥83.6% |
| Start ≥2020 | 2.86 [2.58–3.16] | 381/133,360 | 44/189 = 23.3% | 0/189 | ≥84.2% |
| Drug-containing (intervention-type proxy) | 9.12 [8.82–9.43] | 3,531/387,084 | 340/1,232 = 27.6% | 0/1,232 | ≥83.1% |
| Biological, no drug (proxy) | 3.41 [3.15–3.69] | 628/184,249 | 60/171 = 35.1% | 0/171 | ≥78.9% |
| Device, no drug/biological (proxy) | 15.19 [12.37–18.46] | 101/6,650 | 5/60 = 8.3% | 0/60 | ≥97.3% |
| Other types only (proxy) | 21.78 [19.54–24.22] | 343/15,746 | 3/77 = 3.9% | 0/77 | ≥98.8% |
| No intervention type listed (proxy) | 1.64 [1.33–2.00] | 97/59,178 | 1/9 = 11.1% | 0/9 | ≥97.9% |

Aggregate stratum counts only (no trial-level rows) are in
`results/table16_stratification.csv`, with per-stratum bound counts
and the full rounding statement in
`results/table16_stratification_notes.md`. Rounding/flooring note
for the bound column: in the CSV, `no_adverse_lb_pct` is the exact
stratum lower-bound share — 100 × (maximum-period events − accounted
upper bound) / maximum-period events — rounded to the nearest 0.01
percentage point; it is **not floored, truncated, or capped at any
minimum** (the two 75.0 values are the exact fractions 27/36 and
66/88 above). Because round-to-nearest can print up to 0.005 points
above the exact share, do not quote a CSV value itself with a ≥
sign; the table above floors each exact share to 1 decimal place,
which is conservative. The generating stratification script
(`code/09_stratification.py`) is not shipped in this freeze for the
ATC-coverage reason above. Small-denominator early-phase
rates rest on few events (78 combined for Early Phase 1/Phase 1 and
Phase 1/2) and are fragile in absolute terms. Stratification does not
move any headline number; it bounds how the pooled rate may be read.

<a id="adverse-vs-live-birth-visibility"></a>

### Adverse vs live-birth AE-term visibility (`results/table9_adverse_only_visibility.csv`)

Expanded MedDRA scan of adverse-event modules for all 1,571 event trials
(exact count, not a sample), then definite-contamination removal applied:
the 22 removed trials carried 10 refined-adverse trials, 10 unrefined-
adverse trials, 0 live-birth trials, and 285 of the AE affected cell sum
(defined under "Accounted-outcome bound" below).
Refined adverse fetal-outcome term (excluding partner/threatened/imminent
terms) with ≥1 affected: **409/1,549 = 26.4% contamination-adjusted — the
headline figure** (unadjusted 419/1,571 = 26.7%, labelled comparison).
The unrefined scan, which also counts partner/threatened/imminent terms,
gives 414/1,549 = 26.7% adjusted (424/1,571 = 27.0% unadjusted) and is
retained in the tables as a sensitivity only. Top terms by distinct trials
(unadjusted 1,571 base; ranking not recomputed after removal)
(`results/table12_top_ae_terms.csv`, which also gives AE row hits — a term
can appear in both serious and other AE tables, so row hits are higher:
e.g. abortion spontaneous 277 rows in 273 trials): abortion spontaneous
273, abortion induced 75, ectopic pregnancy 74, abortion 30, abortion
missed 30, foetal death 20, stillbirth 6, congenital anomaly (either
wording) 5. "Pregnancy"/"pregnancy of partner" as an AE term appears in
92 trials (58 with no adverse fetal-outcome term; table12, unadjusted
base). **Live birth as an AE term (serious/other AE tables, term
containing “live birth”, ≥1 affected): 0/1,549 adjusted (0/1,571
unadjusted)** — an AE-term search result only; other registry fields were
not searched cohort-wide for live-birth or other normal-outcome counts.
Fetal/pregnancy outcome-measure titles matching the same pattern
(unadjusted): 5/1,571 trials (12 titles;
`results/table13_outcome_measure_titles.csv`), of which 4 are
pregnancy-target trials (10 titles; all 4 are definite-contamination,
including the preeclampsia-prevention trial in pregnant participants)
and 1 is a false positive ("ectopic" ventricular/supraventricular beats)
— so adjusted, 1/1,549 matching titles, all false-positive, and no
genuine fetal/pregnancy outcome-measure title.

**Accounted-outcome bound (person-level, AE tables only).** How many of
the withdrawal events could possibly be accounted for by a refined
adverse-outcome AE count? In each trial, the accounted events are
distinct people who each contribute at least one to the sum of
`numAffected` over all refined AE term/group cells (serious + other
tables, all event groups; the trial's *cell sum*), so accounted in
that trial cannot exceed its cell sum, and cannot exceed its
withdrawal events either: accounted ≤ Σᵢ min(eventsᵢ, cell-sumᵢ).
Here eventsᵢ is itself a constructed quantity: trial *i*'s
maximum-period pregnan* count — the largest single participant-flow
period's pregnan* reason-not-completed subjects, summed over all
pregnan* reason types (core, wish/planning, composite, partner,
outcome-as-reason, …; `events_max_period` from `code/01`). The bound's
denominator (4,731 adjusted, 5,521 unadjusted) is Σᵢ eventsᵢ, so
≤15.35%/≥84.65% are bound shares of that constructed maximum-period denominator
— not shares of the sequential-period true-pregnancy total behind the
7.20/1,000 cohort-mix-average headline rate, not shares of all pregnancy withdrawals
(maximum-period counting drops events in other periods while the
all-reason count includes non-true-pregnancy reasons, so the net
direction versus true pregnancy withdrawals is not signed), and not
shares of all in-trial pregnancies. Assumption: a missing or null
`numAffected` in an AE cell is treated as 0 affected
(`code/03`: `st.get("numAffected") or 0`), and a refined term with no
positive cell contributes nothing to the cell sum and does not set the
refined-visibility flag. If a missing count were truly >0, the cell
sum would be understated and the accounted upper bound too tight; the
bound is valid conditional on missing meaning zero.
Every overcount in the cell sum — the same person under several terms
or groups, affected participants whose pregnancy never caused a
withdrawal, pregnancy-target cohorts — only inflates the bound, so it
stays valid. On the definite-contamination-removed base (1,549 trials,
4,731 maximum-period events, cell sum 1,093) this gives **accounted
≤ 726/4,731 (≤15.35%), so at least 4,005/4,731 (≥84.65%) of events have
no adverse outcome accounted for in the AE tables**; unadjusted
(1,571 trials, 5,521 events, cell sum 1,378): **accounted
≤ 921/5,521 (≤16.7%), at least 4,600/5,521 (≥83.3%) with no adverse
outcome in AE tables** (`results/table7_contamination_audit_variants.csv`,
`results/table9_adverse_only_visibility.csv`). Removing the duplicate
record as well (0 adverse terms) gives accounted ≤726/4,714 (≤15.41%)
and no adverse outcome in AE tables ≥3,988/4,714 (≥84.59%) on 1,548
trials (409/1,548 = 26.4% refined, 0/1,548 live-birth AE term). This
replaces an earlier same-day figure that summed per-term maximum
affected counts and read the total as accounted events (and its
complement as events with no outcome); that sum double-counts people
across terms and includes non-withdrawal and pregnancy-target affected
counts, so it bounded nothing in either direction and must not be
quoted. There is no corresponding lower bound on the accounted share:
the overlap between AE-affected participants and withdrawal events is
unobserved, so the accounted share is not identifiable from registry
aggregates and could be well below the 15.35% upper bound. (A valid lower bound does
exist for a different quantity: at least 609 distinct participants on
the adjusted base — 737 unadjusted — appear with a refined adverse
term, from the largest single AE cell per trial summed over trials.
Those people need not be withdrawal events, so that count is not a
share of events and must not be divided by 4,731 or 5,521.) Scope:
"accounted" here means accounted by a refined adverse AE count;
outcome-measure titles and outcome-as-reason flow entries are not
counted as accounted, and since the live-birth AE term is 0, no normal
outcome is accounted in the AE tables either (linkage caveats in
qualifier 3).

Hand validation (`results/table15_hand_validation_publication.csv`;
per-trial coded sheet `results/hand_validation_n30_codes.csv` with
[HAND_VALIDATION_CODEBOOK.md](HAND_VALIDATION_CODEBOOK.md);
stratified random n=30 from the 1,571-trial frame, seed 20261229, 10 per
event-count stratum — S1 1 event (N=899), S2 2–4 (N=474), S3 ≥5 (N=198),
large-event trials deliberately oversampled and weighted back;
**single AI coder, no human second adjudicator** (blind AI replication:
30/30 agreement on event counts/verdicts and AE-term codes,
denominator-label κ=0.56 — see the PENDING banner) — see the codebook for exactly
what was hand-coded, the sampling draw, and the reproducibility limits): event count exact in 24/30 (inverse-probability
weighted 90.7%, weighted back from the same 30-trial sample); adverse
fetal outcome in AE tables 13/30; live birth as an
AE term 0/30; all 7 "congenital" hits were boilerplate. Net event error in
sample was small (classifier 146 vs hand-true 150) because wish/contamination
overcounts offset sequential-period undercounts — errors concentrate in
large/long-extension trials; the cohort-wide period-logic fix is now
applied to the headline rate (below), and the fixed algorithm reproduces
hand-coded true counts in 30/30 stratified trials (150 vs 150).

Publication spot-check (table15; same sample, excluding 1 IVF contamination trial):
primary/longest-follow-up publication found for 24/29 (82.8%); reports a
pregnancy count 9/24 on material searched as of 2026-12-29 (of the 5 first coded, 4
undercount the registry hand total and CHORDS reports 10 vs a hand
total of 7, relinked 2026-12-29; of the 2 found in full-text CONSORT
profiles, REPLACE reports 1 in its main text, matching its registry hand total (REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding), and
STRATEGY-PI reports 3 vs a registry hand total of 1; +1 found only in
the FUTURE 5 supplementary CONSORT, 1 placebo-arm pregnancy
discontinuation, supplement searched 2026-12-29; +1 found only in
the SUPREME supplement, 1 pregnancy discontinuation (CORE, after
Week 4, PASI90 fast responders, Fig S2), no outcome stated,
supplement searched 2026-12-29); reports any fetal
outcome 0/24 on material searched as of 2026-12-29 (the sole earlier partial
statement was CASTING, miscoded for the parallel CHORDS row and
relinked 2026-12-29; CHORDS reports a pregnancy count of 10 only);
live-birth
count 0/24 on material searched as of 2026-12-29; no pregnancy
count, or exclusion/contraception-mention only, on material searched
as of 2026-12-29 in 15/24.
Where the registry SAE table contained an adverse fetal outcome, the
publication reported no fetal outcome in 12/12 cases. Scope: these are
the 24 sampled located publications only, on material searched as
of 2026-12-29.
Caveat: 11/24 checks were first abstract-only; main texts of 4 of those
11 have since been searched, but supplements/CONSORT appendices remain
largely unchecked (supplements rechecked 2026-12-29: only 1/11
priority supplements retrieved and searched — STRATEGY-PI
webappendix, no pregnancy matches; 3 confirmed to exist but still
unretrieved — REPLACE, AURORA 2, SLE-BRAVE-I (REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding); no supplement found
for 7 abstract-only rows, including ASSURE (recheck attempted
2026-12-29, still abstract-only, supplement existence not
established); supplements for the other 13 full-text rows
inventoried 13/13 but 9/13 supplement rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read) (4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved; unsearched supplements are not
counted as silent)), 7/24 are still abstract-level including one
abstract-level relinked row (ASSURE, not AIM) and one further
full-text row was relinked (CHORDS, not CASTING/ENSEMBLE), the
sample oversampled large-event trials, and coding was single-coder — so
this cannot exclude fetal or live-birth outcomes reported in unsampled
publications, supplements, or other venues, and it is not a verdict on
publications in general.

Blocked or paywalled material (lawful attempts on 2026-12-29; no
bypass attempted): the REPLACE appendix (riociguat in pulmonary
arterial hypertension; Hoeper et al. 2021,
doi:10.1016/S2213-2600(20)30532-4; NCT02891850; PMID 33773120) was
not retrieved or searched because the publisher page presented a
bot-wall as of 2026-12-29, so it is not assessable and contributes
no silence or zero-hit finding; the AURORA 2 supplement
(doi:10.1002/art.42657) was not retrieved or searched because the
publisher page presented a bot-wall, so it contributes no zero-hit
or silence finding; ASSURE (doi:10.1002/art.22070) remained
abstract-only because the full text was paywalled, and whether a
supplement exists was not established, so its unsearched full text
and any supplement likewise contribute no zero-hit finding; and the
SLE-BRAVE-I appendix (doi:10.1016/S0140-6736(22)02607-1) was not
retrieved or searched because it was paywalled, so it also
contributes no zero-hit or silence finding. The
priority-supplement tally therefore remained 1/11 retrieved and
searched on material searched as of 2026-12-29, and the sampled
counts above are scoped to that searched material only.

### Contamination audit (`results/table7_contamination_audit_variants.csv`, `table8_reason_classes_max_period.csv`)

Events are concentrated — the top 50 event trials hold 2,243/5,521
maximum-period events (40.6%; top 51 with the tie at 15 events hold
2,258) — so trial-level contamination rates understate event-weighted
contamination. We hand-audited the top 51 trials in full (title,
condition, intervention, eligibility, every pregnan* flow reason by
period) and screened all 1,571 trials by title, eligibility-inclusion
text, conditions, interventions, and flow-group titles. Three errors in
the unadjusted, superseded 6.86/1,000 roughly cancel; correcting all three gives
the audited **7.20/1,000 (cohort-mix average)**:

- **Definite contamination: 22 trials, 790/5,521 maximum-period events
  (14.3%), 110,515/764,095 women (14.5% of the denominator).** Pregnancy
  was the enrolled population or the goal (pregnant / seeking pregnancy /
  ART / pregnancy-outcome cohort at enrollment, + 1 IUD contraceptive
  trial). In the top 50: 8/50 trials, 738/2,243 events (32.9%) —
  IVF/controlled ovarian stimulation (304 events, reason "pregnant prior
  to treat cycle"), preterm-birth prevention in women anticipating
  pregnancy (156), pregnant-cohort low-birth-weight trial (131),
  pregnant-cohort cord-care trial whose reason is "false pregnancies"
  (42), pregnant-women surveillance/diabetes/PrEP cohorts, and a
  postpartum cohort whose reason is re-enrollment in a second pregnancy;
  14 more below the top 50 (yoga/birth, smoking in pregnancy,
  pelvic-floor in pregnancy, cesarean closure, Boostrix in pregnancy,
  ovulation induction, preeclampsia, IUD, …). The earlier 13-trial
  screen (762 events) is a subset of these 22. Removing them *raises*
  the rate, because they carry a disproportionate denominator (two large
  pregnant-cohort trials alone contribute ~89,000 women). Applied to
  visibility: the 22 carried 10 refined-adverse trials, 10
  unrefined-adverse trials, 0 live-birth trials, and 285 of the AE
  affected cell sum, so refined visibility moves 419/1,571 = 26.7% →
  **409/1,549 = 26.4%**, unrefined 424/1,571 = 27.0% →
  414/1,549 = 26.7%, live birth stays 0, and the accounted-outcome
  upper bound moves ≤921/5,521 (≤16.7%) → **≤726/4,731 (≤15.35%)**
  (no adverse outcome in AE tables ≥83.3% → **≥84.65%**). A further 11
  probable-contamination trials (95 maximum-period events;
  postpartum/lactating/mothers-of-infants, recent-GDM,
  contraceptive-for-dysmenorrhea, menstrual-regularization) are kept in
  the primary and removed in sensitivity (7.07/1,000), and 1 duplicate
  record (a tuberculosis pharmacokinetic substudy sharing its parent
  trial's 17 events and 673 women) is removed from the primary.
- **Period logic:** participant-flow periods are usually sequential
  phases, so maximum-period counting undercounts (largest trial: 348 in
  its longest period, 505 summed across five sequential periods).
  Summing sequential periods, except an overall/total period covering
  the others and cumulative baseline-through-window periods, adds
  **+454 events** (5,521 → 5,975 all pregnan* reasons; count changes in
  140/1,571 trials).
- **Reason-type filter:** of 5,975 period-fixed pregnan* events, only
  5,314 are true pregnancies; excluded are pre-existing/enrolled-pregnant
  (356), negative/unconfirmed (130), wish/planning (79, including
  ambiguous "planned pregnancy" 32, in the upper bound), composite-
  ambiguous bundles (92, in the upper bound), and partner/mother (4):
  **−661 events**. (Maximum-period reason classes are in
  `results/table8_reason_classes_max_period.csv`, unadjusted base: core
  pregnancy 4,577/5,521 = 82.9%, outcome-as-reason 276, wish/planning
  76, negation/false/unconfirmed 129, composite 85, partner 5,
  suspected 5.)
- **Audited rate and sensitivities** (`results/table7_contamination_audit_variants.csv`,
  `results/table2_rate_variants.csv`): primary **7.20/1,000
  (4,700/652,907; 95% CI 6.99–7.41; cohort-mix average)**; minus probable contamination
  7.07; realistic lower 7.04; upper (+composite +planned) 7.38 — quote
  **sensitivity 7.0–7.4/1,000**. Hard lower bound with maximum-period
  counting 6.40. The unadjusted 6.86/1,000 and the earlier
  13-trial/clean-reason variants (6.85/6.56/6.54) are superseded and
  retained only as labelled sensitivities; do not quote 6.86 or 6.9 as
  the headline. The accounted-outcome upper bound is ≤15.35% adjusted
  vs ≤16.7% unadjusted (maximum-period event bases; see table 7
  notes), so at least 84.65% / 83.3% of events respectively have no
  adverse outcome accounted for in the AE tables.
- Gynaecology-adjacent is not contamination: cervical-cancer vaccine trials,
  a Pap-test diagnostic study (88 events), endometriosis and vaginal-ring
  HIV-prevention trials in the top 50 excluded pregnancy at entry and their
  pregnancy exits are legitimate in-trial events. Keyword exclusions that
  remove them (an earlier sensitivity gave 6.48–6.56/1,000) are overbroad
  and are not used as the headline.

### Contraception requirements in eligibility text (v2-validated for required/tier; dual/male descriptive; different base, read the caveats first)

**What this panel is, in plain terms.** This panel describes what a
transparent, rule-based text classifier (v2, shipped as
`code/10_contraception_classifier.py`) finds in the *posted eligibility
text* of trials — for example, whether the text says participants must
use contraception. It is a measure of what the public eligibility text
says, not of what a trial's full protocol or consent form required:
absence of a requirement in the posted text does not prove there was
none. For the two headline measures of this panel —
"contraception required" and the strictness tier — the classifier has
now been validated on fresh data (statement below), so those rates may
be quoted as eligibility-text rates with the validation error rates
attached. Two sub-measures did not validate as well and stay
descriptive/cautioned (dual-method and male-partner; see below). This
panel does not show that contraception requirements fail, or that they
work, and it does not establish whether requirements are more or less
common in event than in non-event trials (sign of the difference not
established; see below).

**Validation statement (v2, the validation of record).** The v2
classifier was scored **once** on a fresh held-out sample of **n=199**
trials (96 event / 103 non-event), drawn stratified by tier × cohort
and **disjoint from the earlier n=100 sample** the v2 rules were tuned
on (intersection 0). The protocol and pass thresholds were
**pre-registered before scoring**: contraception-required sensitivity
≥0.90 and specificity ≥0.95 in each cohort, and population-weighted
exact tier agreement ≥0.90. (Sensitivity here means: of trials the
coder judged to require contraception, the share the classifier also
flagged. Specificity means: of trials the coder judged not to require
it, the share the classifier also left unflagged.) The hand labels
come from a **single AI coder, blinded** to classifier output, cohort,
and tier — **not a human coder, and no second coder**; a human second
coder is still owed (see PENDING banner), so this validation narrows
but does not close that gate. The coder had read the earlier error
analysis, and coding was excerpt-based; both are stated limits.
**Result: v2 passed all pre-registered thresholds** —
contraception-required sensitivity **0.988 event / 0.999 non-event**,
specificity **0.999 event / 0.977 non-event** (population-weighted);
weighted exact tier agreement **0.973 pooled** (unweighted exact
191/199 = 0.960), quadratic
weighted κ **0.990**. No tuning was done after scoring, and **this
held-out set is now burned**: it cannot be used to tune any future
version, which would need a new fresh sample. Component caveats from
the same sample: **dual-method sensitivity was 0.716 pooled and
male-partner sensitivity 0.778 pooled**, so those two sub-panels stay
**descriptive/cautioned** — their rates below likely undercount and
must not be quoted as validated prevalences. Other component rows
scored high in this sample, but no pass thresholds were pre-registered
for them, so they are reported as descriptive text rates with this
statement attached, not as separately validated measures.

**History (superseded — do not quote as current).** The previous v1
keyword classifier **failed** validation twice: on a blinded
stratified n=100 sample (2026-12-29) its contraception-required
sensitivity was 0.64 event / 0.74 non-event at specificity 1.00 in
sample (exact tier agreement 67/100), and on the fresh n=199 sample
above it failed again (sensitivity 0.707 event / 0.783 non-event).
Its shipped rates (34.5% vs 35.8%) were keyword-hit rates that
materially understated requirement prevalence and are **superseded by
the v2 rates below**; they are retained here only as labelled history.
v2 was rebuilt to fix the diagnosed v1 failure modes (for example
"birth control" wording the v1 anchor missed, verb inflections,
exclusion/fragment phrasing, and prohibition phrasing cancelling a
requirement stated elsewhere). v2's perfect score on the n=100 tuning
sample is training-set performance, not validation; the n=199 result
above is the validation.

**Base.** This panel uses the narrower worked-analysis base, not the
audited headline bases (1,548 rate / 1,549 visibility): component and
tier rates compare **1,332 drug/biological event trials** (sex
ALL/FEMALE) with a **random sample of 2,500 non-event trials** (same
drug/biological and sex filters, drawn with seed 20261229 from 49,737
eligible trials with no recorded pregnancy event; unmatched on phase,
era, size, or area), while any rate-by-tier column uses all **1,471
worked-analysis event trials**. Rates by tier are computed *within
trials that already recorded at least one pregnancy event*, so they
cannot be read as the risk of pregnancy under each strictness level:
conditioning on ≥1 recorded event selects for larger, longer,
better-reporting trials, the denominator is all women enrolled (not
women of childbearing potential or woman-time), and tiers sit in
different kinds of trials (for example, longer eligibility text is
more likely to state a requirement explicitly).

In plain terms: about 63% of trials mention pregnancy in their
eligibility text. The v2 classifier finds a contraception requirement
in **42.5% (566/1,332) of event trials vs 43.9% (1,098/2,500) of the
non-event sample** — a difference of −1.4 percentage points whose
**sign is not established**: do not quote this as requirements being
less (or more) common in event trials. A "highly effective" phrase is
found in 8.6% vs 6.4%. The dual/two-method (8.3% vs 8.3%) and
male-partner (12.8% vs 17.0%) rows are descriptive/cautioned only
(sensitivities 0.716 and 0.778 pooled in validation, so both likely
undercount, possibly unevenly). Post-treatment duration wording is
found in 17.9% vs 18.1% (`results/table10_contraception_strictness.csv`;
95% Wilson intervals in the table describe sampling variation of the
text rate only, not classifier error — for classifier error use the
validation statement above):

On a phone, this table may scroll sideways. Each row reads,
left to right: eligibility-text component; event trials;
non-event sample.

| Eligibility-text component (v2 classifier; required validated, dual/male descriptive/cautioned) | Event trials (n=1,332) | Non-event sample (n=2,500) |
|---|---|---|
| Pregnancy mentioned | 837 (62.8%) | 1,583 (63.3%) |
| Contraception required (v2-validated: sensitivity 0.988 event / 0.999 non-event, specificity 0.999 / 0.977 on fresh n=199, single AI coder; sign of difference not established) | 566 (42.5%) | 1,098 (43.9%) |
| "Highly effective" phrase found (descriptive text rate) | 115 (8.6%) | 161 (6.4%) |
| Dual / two-method requirement found (descriptive/cautioned — sensitivity 0.716 pooled, likely undercounts) | 111 (8.3%) | 208 (8.3%) |
| Pregnancy test / hCG mentioned | 299 (22.4%) | 682 (27.3%) |
| Women of childbearing potential mentioned | 475 (35.7%) | 905 (36.2%) |
| Male-partner requirement found (descriptive/cautioned — sensitivity 0.778 pooled, likely undercounts) | 170 (12.8%) | 424 (17.0%) |
| Post-treatment duration specified (descriptive text rate) | 238 (17.9%) | 453 (18.1%) |

Grouping trials into **tiers** (tier 4 = requirement plus a "highly
effective" phrase and/or a named method or dual phrase — so tier 4 is
much broader than the 8.6% "highly effective" rate alone) gives the
v2 tier distributions below (weighted exact tier agreement 0.973;
unweighted exact 191/199 = 0.960, in validation). Tier shares may be quoted as eligibility-text
distributions with the validation statement attached; they are not
evidence that stricter requirements prevent or fail to prevent
pregnancies, and no event-vs-non-event tier comparison establishes a
difference in strictness (`results/table11_tier_distribution_and_rates.csv`):

On a phone, this table may scroll sideways. Each row reads,
left to right: tier; event trials; non-event sample;
pregnancy-withdrawal rate within event trials only.

| Tier (v2-validated tier assignment) | Event trials, drug/biological (n=1,332) | Non-event sample (n=2,500) | Rate per 1,000 women, within event trials only (1,471 base) |
|---|---|---|---|
| 0 — no pregnancy/contraception mention found | 441 (33.1%) | 836 (33.4%) | 6.56 (465 trials; 1,252 events / 190,929 women) |
| 1 — pregnancy/test mention only | 311 (23.3%) | 548 (21.9%) | 4.34 (403 trials; 1,081 / 249,116) |
| 2 — contraception mentioned, no requirement found | 14 (1.1%) | 18 (0.7%) | 2.28 (18 trials; 50 / 21,906 — tiny stratum, do not rank) |
| 3 — requirement found, generic wording | 296 (22.2%) | 576 (23.0%) | 10.00 (312 trials; 1,122 / 112,188) |
| 4 — requirement found, specified/highly-effective wording | 270 (20.3%) | 522 (20.9%) | 9.56 (273 trials; 663 / 69,324) |

The defensible reading is narrow: in posted eligibility text, a
contraception requirement is stated in about four in ten trials in
both groups (42.5% event vs 43.9% non-event, sign of the difference
not established), measured by a classifier whose required/tier error
rates on fresh data are given in the validation statement above
(single AI coder; human second coder still owed). These data cannot
estimate what full protocols required, any event-vs-non-event
difference, or whether requirements prevent pregnancies. Earlier
v1-based tier rates and adjusted odds ratios are superseded and are
not re-quoted here. The v2 rate-by-tier figures above are from the
regenerated table 11; because they condition on trials that already
recorded a pregnancy event and use all women enrolled as the
denominator, the higher rates in tiers 3–4 than tiers 0–2 must not be
read as requirements causing, or failing to prevent, pregnancies.

#### Contraception figure, in words and numbers

![Figure 3. Eligibility text: event trials (n=1,332) vs non-event sample (n=2,500), %: pregnancy mentioned 62.8 vs 63.3; contraception required 42.5 vs 43.9; highly-effective phrase 8.6 vs 6.4; dual method 8.3 vs 8.3; pregnancy test 22.4 vs 27.3; childbearing potential 35.7 vs 36.2; male-partner requirement 12.8 vs 17.0; post-treatment duration 17.9 vs 18.1. Withdrawal rate/1,000 by tier, event trials only: 6.56, 4.34, 2.28, 10.00, 9.56 (tiers 0-4). Dual/male descriptive only; details below.](figures/fig3_contraception_strictness.png)

**Figure in words and numbers:** Figure 3. Two panels, v2 classifier eligibility-text rates: left, percentage of trials where the v2 classifier finds each component in eligibility text, event trials (n=1,332) versus non-event sample (n=2,500) — pregnancy mentioned 62.8 versus 63.3 percent, contraception required 42.5 versus 43.9 (v2-validated on fresh held-out n=199, single AI coder not human: sensitivity 0.988 event / 0.999 non-event, specificity 0.999 / 0.977; sign of difference not established), highly effective phrase 8.6 versus 6.4, dual method 8.3 versus 8.3 (descriptive/cautioned, sensitivity 0.716 pooled), pregnancy test mentioned 22.4 versus 27.3, women of childbearing potential mentioned 35.7 versus 36.2, male-partner requirement 12.8 versus 17.0 (descriptive/cautioned, sensitivity 0.778 pooled), post-treatment duration 17.9 versus 18.1; right, pregnancy-withdrawal rate per 1,000 women by v2 tier within event trials only (1,471 base) — tier 0 no mention 6.56, tier 1 pregnancy/test only 4.34, tier 2 mentioned no requirement 2.28 based on only 18 trials (do not rank), tier 3 requirement generic 10.00, tier 4 requirement specified 9.56; tier shares event versus non-event: tier 0 33.1 versus 33.4 percent, tier 1 23.3 versus 21.9, tier 2 1.1 versus 0.7, tier 3 22.2 versus 23.0, tier 4 20.3 versus 20.9 (weighted exact tier agreement 0.973; unweighted exact 191 of 199 = 0.960, in validation) — rates by tier condition on trials that already recorded a pregnancy event, use all women enrolled as denominator, and are not evidence requirements fail or succeed.

*Figure 3: contraception requirements in eligibility text (v2
classifier). Left, component text rates, event vs non-event trials —
contraception-required and tier are v2-validated (fresh held-out
n=199, single AI coder, not human; sensitivity 0.988/0.999,
specificity 0.999/0.977, weighted tier agreement 0.973; sign of the
42.5% vs 43.9% difference not established); dual-method and
male-partner rows are descriptive/cautioned (sensitivities 0.716 and
0.778 pooled). Right, rate by v2 tier within event trials only
(1,471 worked-analysis base: tier 0 6.56, tier 1 4.34, tier 2 2.28 on
18 trials — do not rank, tier 3 10.00, tier 4 9.56 per 1,000 women) —
conditioned on ≥1 recorded event with an all-women denominator, so
not a strictness effect; see caveats above before quoting. Generated
by `code/04_contraception_panel.py` from
`results/table10_contraception_strictness.csv` and
`results/table11_tier_distribution_and_rates.csv`; figure, tables,
and this caption/alt text must be sync-checked at freeze.*

### Which base each number uses (do not mix bases)

Two different cohort definitions exist in the working files. They answer
different questions and their numbers must not be combined:

- **PRIMARY audited rate cohort (headline rate, cohort-mix average)**
  - Trials: 1,548
  - Events: 4,979 true-pregnancy, sequential-period
  - Rate /1,000 women: **7.20 (4,700/652,907 women, 1,511 denom. trials; CI 6.99–7.41; sensitivity 7.0–7.4; cohort-mix average — stratum rates 1.97–23.29/1,000 by phase, 2.86–10.50/1,000 by era)**
  - Visibility numbers: Adverse (refined) 409/1,548 = 26.4%; live-birth AE term 0/1,548
- **Definite-contamination-removed visibility base (headline visibility)**
  - Trials: 1,549
  - Events: 4,731 maximum-period
  - Rate /1,000 women: 6.81 maximum-period/all-reason arithmetic only — not the headline rate
  - Visibility numbers: **Adverse (refined) 409/1,549 = 26.4%; live-birth AE term 0/1,549; accounted in AE tables ≤726/4,731 (≤15.35%) (upper bound); no adverse outcome in AE tables ≥4,005/4,731 (≥84.65%)**
- **Unadjusted kept cohort (superseded; labelled sensitivity only)**
  - Trials: 1,571
  - Events: 5,521 maximum-period
  - Rate /1,000 women: 6.86 (5,244/764,095 women, 1,534 denom. trials) — do not quote as headline
  - Visibility numbers: Adverse (refined) 419/1,571 = 26.7%; live-birth AE term 0/1,571; accounted in AE tables ≤921/5,521 (≤16.7%) (upper bound); no adverse outcome in AE tables ≥4,600/5,521 (≥83.3%)
- **Primary minus probable contamination (sensitivity)**
  - Trials: 1,537
  - Events: 4,875 true-pregnancy
  - Rate /1,000 women: 7.07
  - Visibility numbers: Not recomputed on this base
- **Worked-analysis sensitivity (not headline)**
  - Trials: 1,471
  - Events: 4,325 maximum-period
  - Rate /1,000 women: 6.48 (4,168/643,463 women, 1,440 denom. trials)
  - Visibility numbers: Not recomputed on this base — do not pair with 26.4%/26.7% or 0/1,549

The 1,471-trial sensitivity (`results/table14_worked_analysis_1471_sensitivity.csv`,
derived by `code/05_b3_source_tables.py` from the classified trial-level
file) comes from a parallel worked analysis that
additionally dropped trials whose only pregnancy reasons were
wish/planning/negation-type (30 trials) and trials matching extra
gynaecology/fertility keywords in condition/intervention text (75 trials;
5 trials matched both, net −100 trials / −1,196 events from the
unadjusted 1,571 base). That keyword screen was judged overbroad on
audit — it removes legitimate in-trial pregnancy exits (e.g.
cervical-cancer vaccine, Pap-test diagnostic, endometriosis trials that
excluded pregnancy at entry) — so its ~6.5/1,000 rate is reported here
only as a sensitivity, and the adverse-vs-live-birth AE-term visibility
claim is stated on the definite-contamination-removed 1,549 base (with
the unadjusted 1,571 base alongside), never on 1,471. The contraception
panel above is computed on this base (1,332 drug/biological subset for
component rates; all 1,471 for tier rates): required/tier are
v2-validated eligibility-text rates (validation statement in the
panel), dual/male rows descriptive/cautioned, and no
event-vs-non-event difference sign is established. Phase/era/intervention-type stratification is reported under
"Stratification" above; drug-class stratification remains an open
gate (validated ATC/class mapping needed; see PENDING banner).

Two further variants in `results/table2_rate_variants.csv` (from
`code/02_robustness.py`) are also not headline numbers and must not be
mixed with the bases above. (i) Excluding wish/planning-only and
negation-only trials gives 7.17/1,000 (1,548 trials; rate
5,162/720,073 women; labelled sensitivity only). This is a pre-audit,
maximum-period variant — its 1,548 trial count matches the audited
primary cohort by coincidence only (different trials, different
definition) — and
7.17 is an arithmetic consequence of a trial-level-only exclusion,
not a higher estimate of the same quantity: it removes only the 23
trials whose
*every* positive pregnan* reason matches wish/planning or negation
patterns (83 events; class counts in
`results/table4_reason_contamination.csv`), but those trials carry 44,022 women of
denominator at a very low recorded rate (82 denominator-subset events
/ 44,022 women = 1.86/1,000), so removing denominator-heavy,
low-event trials mechanically raises the pooled rate. It does not
strip wish/negation events inside retained mixed-reason trials, does
not remove pregnancy-target/contamination trials, and uses
maximum-period counting — unlike the audited variants, so 7.17 must
not be compared with or substituted for them. (ii) Adding
`code/02`'s extra gynaecology/fertility
condition/intervention keywords gives a **1,479-trial** base
(4,395 events; 4,238/646,094 women = 6.56/1,000): 70 trials match
the extra keywords, 69 of them incremental after the 23
wish/negation-only exclusions, net −92 trials / −1,126 events from
the 1,571 unadjusted kept cohort. This is **not** the 1,471-trial
worked-analysis base and the 8-trial difference is not a typo: the
parallel worked analysis used broader screens (30
wish/planning/negation-type trials and 75 extra-keyword trials,
5 overlapping, net −100 trials / −1,196 events; 6.48/1,000). The
extra 8 trials / 70 events / 2,631 women removed on the 1,471 base
had a high recorded rate, which is why its rate (6.48) sits below
the 1,479 variant's (6.56) despite removing more trials. Quote
neither 7.17 nor 1,479 as the headline; they are retained in table 2
as labelled sensitivities with these definitions in the table notes.

## Methods

- **Data.** ClinicalTrials.gov API v2, snapshot 2026-12-29. Stage 1:
  `filter.overallStatus=COMPLETED,TERMINATED` with
  `AREA[ResultsFirstPostDate]RANGE[2008-01-01,MAX]`, fields-limited
  (NCTId, OverallStatus, Condition, InterventionName/Type,
  ParticipantFlowModule), pageSize 1000, 81 pages. Stage 2: full records for
  the 1,571 kept trials in `filter.ids` batches of 100.
- **Event definition.** A participant-flow drop/withdraw reason type matching
  `pregnan` (case-insensitive) with >0 subjects in at least one period.
  Unadjusted events per trial = maximum single-period subject count
  (5,521 total; retained as the visibility/accounted-share denominator
  and labelled sensitivity). Audited events = true-pregnancy reasons
  only, summed over sequential periods except an overall/total period
  covering the others or cumulative baseline-through-window periods
  (4,979 total in the 1,548-trial primary cohort), with total/overall
  flow-group duplication removed. Exact type "Pregnancy" accounted for
  1,519 of the 1,650 pre-exclusion trials; the long tail of variants is
  in `results/table6_top_reason_types_pre_exclusion.csv`.
- **Exclusions.** Trials whose condition/intervention text contains any of
  23 pregnancy/contraception keywords (pregnan, contracept, abortion,
  obstetric, postpartum, perinatal, prenatal, antenatal, lactation,
  breastfeeding, infertility, fertility, embryo, fetal/foetal, childbirth,
  birth control, miscarriage, stillbirth, puerperal, gestational, placenta)
  — 79 trials. This screen misses pregnancy-target trials whose condition
  field names another disease (diabetes, hypertension, RSV, sepsis); the
  contamination audit catches those by title/eligibility/reason:
  22 definite-contamination trials (790 maximum-period events) removed
  for the adjusted visibility base and, with 1 duplicate record, for the
  audited rate cohort; 11 probable-contamination trials retained in the
  primary and removed in sensitivity. The 22 are listed with rationale
  in `code/03_contamination_and_adverse_scan.py` (`DEFINITE_CONTAMINATION`;
  the earlier 13-trial `PREGNANCY_TARGET` subset is retained there for
  provenance) and in `code/07_audited_rate.py`, which also lists the 11
  probable-contamination trials and the duplicate record with rationale
  (`PROBABLE`, `DUPLICATE`).
- **Denominator.** Baseline-characteristics sex measure, female category,
  preferring the "Total" group, otherwise summing groups. Available for
  1,534/1,571 kept trials (97.6%; 764,095 women unadjusted) and for
  1,511/1,548 audited-primary trials (652,907 women). No age restriction
  and no woman-time adjustment.
- **Outcome visibility.** Expanded MedDRA adverse-event term pattern
  (abortion|ectopic|miscarriage|stillbirth|live birth|fetal/foetal
  death/demise|neonatal death|birth defect|congenital anomaly|termination
  of pregnancy) with ≥1 affected participant, plus outcome-measure titles
  matching the same pattern (script 03 writes tables 12–13: per-term
  distinct-trial counts with AE row hits, and title-hit aggregates).
  The live-birth count is the same search restricted to AE terms
  containing “live birth” in the serious/other adverse-event tables
  with ≥1 affected participant (code/03); it is not a full-record
  text search, and no other registry field was searched cohort-wide
  for live-birth or other normal-outcome counts. The adverse-vs-live-birth
  comparison is therefore search-asymmetric by construction: a broad
  multi-alternative adverse pattern versus the exact phrase "live birth"
  only. Other normal-outcome AE wording (for example "normal delivery",
  "healthy baby", "full-term birth") was not searched, and the adverse
  pattern can both miss adverse terms and include occasional false
  positives, so "adverse-only" throughout this record means
  adverse-only under these two searches, not under every possible
  normal-outcome term.
  An earlier strict substring search over serialized JSON was superseded
  by this MedDRA scan; its table was removed and its fields scrubbed from
  `results/summary.json` / `results/summary_addendum.json` (labelled
  artifact warning only; see CHANGELOG.md). Hand
  validation and publication coding were single-coder (AI agent; no human
  second adjudicator — a blind AI replication of the n=30 registry
  coding agreed on all substantive fields, κ=1.00, with
  denominator-label κ=0.56; publication coding remains single-coder);
  what was hand-coded, the
  stratified sampling (seed 20261229; the seed alone does not redraw the
  sample from a fresh pull — the shipped NCT IDs are the sample record),
  field definitions, and limits are in
  [HAND_VALIDATION_CODEBOOK.md](HAND_VALIDATION_CODEBOOK.md), the per-trial
  codes in `results/hand_validation_n30_codes.csv`, and aggregate counts in
  `results/table15_hand_validation_publication.csv` (verified against the
  coded sheet by `code/06_verify_hand_codes.py`).
- **Contamination / period / reason audit.** Top-51 event trials (top 50
  plus tie) hand-audited in full; all 1,571 trials screened by title,
  eligibility-inclusion text, conditions, interventions, and flow-group
  titles for definite (22) and probable (11) contamination, plus 1
  duplicate record. Reason taxonomy (true pregnancy vs
  pre-existing/enrolled, negative/unconfirmed, wish/planning,
  composite-ambiguous, partner/mother) and sequential-period logic as
  described above; the fixed algorithm reproduces hand-coded true counts
  in 30/30 stratified trials (150 vs 150). Single coder for contamination
  calls. Visibility adjustment subtracts the 22 definite trials' AE-term
  flags and AE affected cell sum (10 refined/unrefined adverse trials,
  285 of the cell sum, 0 live-birth) from the unadjusted scan totals;
  the accounted-outcome bound is then Σᵢ min(eventsᵢ, cell-sumᵢ) on
  each base (see "Accounted-outcome bound" above).
- **Duplicate-registration search.** All 1,571 event trials searched
  systematically (2026-12-29; `code/08_duplicate_search.py`, aggregate
  record `results/table17_duplicate_search.csv`, no NCT ids): exact-key
  groups for NCT id, normalized brief/official title, org study id
  (with sponsor, and alone), acronym+sponsor, shared secondary ids,
  numeric fingerprints (enrollment + women + maximum-period/audited
  events; women + events + participant-flow arm-split signature), and
  sponsor + enrollment + start month; NCT cross-references in titles
  and descriptions; and scored near-duplicate candidate pairs
  (blocking on sponsor, enrollment, and rare title tokens; scoring on
  shared org/secondary id, cross-reference, acronym, title-token
  Jaccard, identical enrollment/women/events, sponsor and start date).
  Registry metadata (org/secondary ids, titles, acronym, lead sponsor,
  dates, enrollment, descriptions, RESULT-reference PMIDs) is fetched
  in `filter.ids` batches of 100 and cached in scratch. Result:
  exactly 1 exact-fingerprint pair — the known substudy pair, one
  member already removed as the duplicate record — 0 org-study-id
  duplicate groups, and 117 near-duplicate candidate pairs, all
  adjudicated (single coder) as twin/replicate or otherwise disjoint
  trials (exact-title groups carry sequential protocol numbers; the
  one shared-protocol pair, a global trial and its regional cohort, is
  explicitly disjoint in both records). Worst-case removal bounds are
  in table 17: treating every candidate pair as a true duplicate
  (92 records removed, greedy disjoint) moves the rate to 7.29/1,000
  and visibility to 375/1,457 = 25.7%, inside the stated sensitivity
  band, with the live-birth AE term still 0; 27 maximally skewed
  undetected duplicates would be needed to push the rate below
  7.0/1,000. Candidate-pair and cross-reference lists are trial-level
  audit files written to scratch only. Extension/long-term trials
  (182) re-enroll parent-cohort participants, so women are counted
  per trial enrollment, not as unique women.
- **Contraception panel (panel above; v2-validated for required/tier).**
  Transparent rule-based classifier (`code/10_contraception_classifier.py`)
  over posted eligibility text from the worked analysis: the anchor
  concept is `contracept*` or "birth control", read in clause/segment
  context (method lists, exclusion/fragment phrasing, prohibition
  phrasing that does not cancel a requirement stated elsewhere);
  "highly effective" and dual by phrase; tier 4 additionally counts
  named methods in a requirement clause. **Validation of record:**
  scored once on a fresh held-out sample (n=199, 96 event / 103
  non-event, stratified by tier × cohort, disjoint from the n=100
  tuning sample) against pre-registered thresholds (required
  sensitivity ≥0.90, specificity ≥0.95 per cohort, weighted tier
  agreement ≥0.90), with hand labels from a **single blinded AI coder
  (not human, no second coder — human second coder still owed)**:
  required sensitivity 0.988 event / 0.999 non-event, specificity
  0.999 / 0.977, weighted exact tier agreement 0.973 (unweighted exact
  191/199 = 0.960),
  κ_w 0.990 — all thresholds passed; that set is now burned for
  tuning. Dual-method (sensitivity 0.716 pooled) and male-partner
  (0.778 pooled) sub-panels stay descriptive/cautioned. Full-cohort
  v2 required rates: 42.5% (566/1,332) event vs 43.9% (1,098/2,500)
  non-event; sign of the difference not established. History: the v1
  keyword classifier failed blinded validation (n=100: sensitivity
  0.64 / 0.74, tier agreement 67/100; fresh n=199: 0.707 / 0.783) and
  its 34.5% vs 35.8% keyword-hit rates are superseded, retained only
  as labelled history. Longer eligibility text mechanically raises
  the chance a requirement is stated explicitly. Non-event
  comparison: random sample (seed 20261229) of 2,500 from 49,737
  drug/biological, sex ALL/FEMALE, post-exclusion trials with no
  recorded pregnancy event; unmatched. Any adjusted model must be
  re-estimated on v2 tiers; v1-based odds ratios are superseded and
  not quoted.

## Limitations

- **Optional-field capture.** Participant-flow reasons-not-completed are
  optional/conditionally required in results reporting (Reason Not
  Completed Type is conditionally required in ClinicalTrials.gov results
  reporting; "Pregnancy" is a standard type), so the numerator has
  unknown, differential sensitivity. Only trials with posted results can
  appear at all; results posting is itself incomplete.
- **Denominator.** Baseline women include postmenopausal and otherwise
  not-at-risk participants (and, in vaccine trials, girls); women of
  childbearing potential and exposure time are unobserved. The
  contraception panel above inherits this denominator flaw,
  which is one reason rates by tier cannot be read as strictness
  effects; age-restricted
  stratifications remain unreported.
- **Pooled rate is a cohort-mix average.** Stratum rates range
  1.97–23.29/1,000 by phase and 2.86–10.50/1,000 by start era (see
  "Stratification"); 7.20/1,000 (cohort-mix average) reflects this cohort's mix (Phase 3
  supplies 66% of denominator women) and is not a per-trial
  expectation. Drug-class stratification is still owed — intervention
  type is only a proxy, and no validated ATC/class mapping exists yet.
- **Period logic.** The audited rate sums sequential periods with
  overall/cumulative exceptions (above); residual ambiguity remains for
  safety-follow-up periods (bounded in the realistic-lower sensitivity,
  7.04/1,000) and for composite/planned reasons (upper bound 7.38).
  Maximum-period counts are retained only as the labelled unadjusted
  visibility/accounted-share denominator.
- **Residual contamination.** Definite/probable calls are single-coder and
  eligibility-text based; residual contamination below the
  title/eligibility/condition/intervention/flow-group screen cannot be
  excluded, though every trial with ≥15 events was hand-read. Duplicate
  registrations were searched systematically on 2026-12-29 (exact
  org/secondary-id, title, acronym+sponsor, enrollment/women/events
  fingerprint, and scored near-duplicate pairs over titles, sponsors,
  and NCT cross-references in descriptions, all 1,571 event trials;
  `code/08_duplicate_search.py`, `results/table17_duplicate_search.csv`):
  the only exact fingerprint match is the substudy pair already removed,
  there are 0 org-study-id duplicates, exact-title groups are
  twin/replicate trials with sequential protocol numbers, and the one
  shared-protocol pair (global vs regional cohort) is explicitly
  disjoint. Treating every near-duplicate candidate as a duplicate
  (92 records removed) moves the rate to 7.29/1,000 and visibility to
  375/1,457 = 25.7%, inside the stated sensitivity band; the live-birth
  AE term 0 is unaffected. Adjudication of candidate pairs was
  single-coder, and a duplicate with altered counts, dissimilar title,
  sponsor-name variant, and no shared id or cross-reference cannot be
  excluded in principle — bounded by the worst-case removals in
  table 17. Extension/long-term trials (182) re-enroll parent-cohort
  participants: women are counted per trial enrollment, not as unique
  women. Partner pregnancies are present in small numbers.
- **Live-birth zero is AE-term-scoped.** 0/1,549 adjusted (0/1,571
  unadjusted) means no serious/other
  AE term containing “live birth” with ≥1 affected participant in the
  event trials. Live-birth or other normal outcomes could still be
  mentioned in other registry fields (outcome measures, descriptions,
  flow reasons); those fields were not searched cohort-wide for
  normal-outcome counts, so no registry-wide absence claim is made.
- **Outcomes may live elsewhere.** CSRs, FDA/EMA reviews, and
  pharmacovigilance/pregnancy registries may hold outcomes the registry
  lacks. The publication check covers only 24 sampled located
  publications (pregnancy count 9/24, fetal outcome 0/24, live-birth
  count 0/24 on material searched as of 2026-12-29, no fetal outcome
  reported in 12/12 where the registry SAE
  table had an adverse fetal outcome), was first abstract-only for
  11/24 (main texts of 4 of those 11 since searched; 7/24 still
  abstract-level incl. 1 abstract-level relinked row; 1 further full-text row relinked), and checked only 1/11
  priority supplements (supplements rechecked 2026-12-29:
  STRATEGY-PI webappendix retrieved and searched, no pregnancy
  matches; 3 confirmed to exist but still unretrieved (REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding); no supplement
  found for 7 abstract-only rows, including ASSURE (recheck
  attempted 2026-12-29, still abstract-only — full text not
  legitimately retrieved, supplement existence not established);
  supplements for the other 13 full-text rows inventoried 13/13 but
  9/13 supplement rows checked (8 text-searched: 6 via PMC OA files and ITCA 650 via publisher supplement, no pregnancy matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read) (4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved; unsearched supplements are not
  counted as silent)) — it cannot
  exclude outcomes in unsampled publications or other venues. Hand
  validation has a blind AI replication (κ=1.00 on substantive
  registry fields) but no human second adjudicator; publication
  coding is single-coder.
- **Contraception classifier error.** The v2 classifier passed its
  pre-registered fresh held-out validation for contraception-required
  and tier (n=199, disjoint from the n=100 tuning sample; sensitivity
  0.988 event / 0.999 non-event, specificity 0.999 / 0.977, weighted
  tier agreement 0.973; unweighted exact 191/199 = 0.960), but the
  hand labels are from a
  **single AI coder, not a human, with no second coder** (human
  second coder still owed), coding was excerpt-based, and the coder
  had read the earlier error analysis — so the error rates themselves
  carry that limit, and the held-out set is now burned for tuning.
  Panel required rates are 42.5% vs 43.9% with the **sign of the
  difference not established**; dual-method (sensitivity 0.716
  pooled) and male-partner (0.778 pooled) rows are
  descriptive/cautioned and likely undercount. Eligibility text is
  not the full protocol: absence in posted text does not prove no
  requirement existed. History: v1 failed validation (n=100
  sensitivity 0.64 / 0.74; fresh n=199, 0.707 / 0.783) and its
  keyword-hit rates are superseded.
- **Live registry.** ClinicalTrials.gov changes daily; re-running the
  scripts will not reproduce the 2026-12-29 counts exactly. Committed
  `results/` files are the snapshot aggregates.

## Prior work

Prior literature mostly studies pregnancy *exclusion* from trials and
contraception requirements in eligibility criteria, rather than occurrence
and outcome visibility in the registry record — excluded at the door,
invisible at the exit. Bilinski A, Emanuel N. Fewer than 1% of United
States clinical drug trials enroll pregnant participants. *Am J Obstet
Gynecol* 2025;232(4):e136–e139 (April; research letter).
[doi:10.1016/j.ajog.2024.12.028](https://doi.org/10.1016/j.ajog.2024.12.028),
PMID 39761826 — of 90,860 drug RCTs posted 2008–2023, 44,160 (49%) met
their sample criteria (included females, included ages 18–45, status not
withdrawn/unknown, and US location, US-government funding, or industry
funding); of those 44,160, 362 (0.8%) included pregnant participants in
their eligibility criteria, 33,249 (75%) excluded them, and 10,549 (24%)
did not specify. Bilinski measures exclusion/permission at entry (who was
allowed in), not actual enrollment of pregnant participants, in-trial
pregnancy occurrence, withdrawal, or outcome visibility in the registry
record. Closest outcome work found: Schoenmakers S, Bakker C,
Ganev A, Butlen-Ducuing F, de Vries CS. Unintended pregnancies and
breastfeeding studies during central nervous system drug development:
how are they handled, is there room for improvement?: Maintaining the
Gap: Pregnancy and Breastfeeding in CNS Clinical Trials. *Clin
Pharmacol Ther* 2026 (online ahead of print 2026-10-22). [doi:10.1002/cpt.70529](https://doi.org/10.1002/cpt.70529),
PMID 42910662 — EMA marketing-authorisation dossiers for CNS products
(2012–2022, 35 applications, 26 with at least one pregnancy; 451
pregnancies, 343 exposed to the investigational product, 108 of those in
pivotal phase 3 trials — 39 live births, 23 elective terminations, 17
spontaneous losses, 29 unknown/ongoing, i.e. 27% of those 108 with
unknown/ongoing outcome at assessment — and none of the final SmPCs
quantifying or summarising unintended trial pregnancies or their
outcomes) — non-public EMA dossiers (the SmPCs themselves are public) in one
therapeutic area (CNS), not the ClinicalTrials.gov participant-flow/AE
record audited here, and proof that follow-up partially exists
internally, which is why this record claims only registry AE-term
visibility (plus the scoped 24-sampled-publication check above), not
no follow-up and not silence in publications generally. A pocket of the
adverse-only pattern was already documented in emergency vaccine trials:
Minchin J, Harris GH, Baumann S, Smith ER. Exclusion of pregnant people
from emergency vaccine clinical trials: a systematic review of clinical
trial protocols and reporting from 2009 to 2019. *Vaccine*
2023;41(35):5159–5181.
[doi:10.1016/j.vaccine.2023.06.073](https://doi.org/10.1016/j.vaccine.2023.06.073),
[PMID 37442686](https://pubmed.ncbi.nlm.nih.gov/37442686/) — Phase II/III
trials initiated during the H1N1, MERS-CoV, Zika, and Ebola outbreaks
(no eligible MERS-CoV or Zika trials), protocols from ClinicalTrials.gov,
PACTR, and ICTRP registries plus published results. Of 84 protocols
analysed, 10 studies reported pregnancy serious adverse events without
mentioning total incidental pregnancies, while 2 studies did report
incidental pregnancies and outcomes; 411 recorded pregnancy outcomes were
reported in total (293 from the 3 completed pregnancy-eligible studies
with published results), so outcomes were not wholly absent — the
asymmetry is in what gets reported without a pregnancy-eligible design.
The novelty here is therefore the registry-wide flow + AE-term visibility
audit, not first observation of adverse-only reporting. Disease-network
studies report person-time pregnancy incidence instead — e.g.
Omoz-Oarhe AE, et al. Incidence and predictors of pregnancy in women
enrolled in large multi-national HIV treatment trials of the AIDS
Clinical Trials Group. *J Acquir Immune Defic Syndr* 2023;94(5):461–467.
[doi:10.1097/QAI.0000000000003299](https://doi.org/10.1097/QAI.0000000000003299), PMID 37820116 (2.2 pregnancies/100 person-years) —
rates that are not comparable to the audited per-1,000-enrolled rate here (7.20/1,000, cohort-mix average; sensitivity 7.0–7.4).
The NIH Intramural Research Program's Pregnancy Registry Protocol for
Subjects and Their Partners ([ClinicalTrials.gov NCT04977466](https://clinicaltrials.gov/study/NCT04977466); NIH
protocol 000268-CC) exists because, in its own wording, offspring
outcomes after in-trial pregnancy were "not systematically or routinely
collected and evaluated in the intramural program at the NIH." ICH E21,
[*Guideline on inclusion of pregnant and breastfeeding individuals in
clinical trials*](https://www.ema.europa.eu/en/documents/other/ich-e21-guideline-inclusion-pregnant-breastfeeding-individuals-clinical-trials_en.pdf)
(draft; endorsed by the ICH Assembly at Step 2 on 2025-05-14, adopted by
EMA CHMP at Step 2b on 2025-05-22; EMA public consultation closed
2025-09-15; not a final guideline at this writing), recommends planning
for inclusion/retention and pregnancy-data collection, but does not
itself propose a structured pregnancy-outcome field in registry results
reporting. A structured ClinicalTrials.gov field for pregnant/lactating
inclusion and enrollment has been proposed separately (Bilinski,
Sullivan & Lee, STAT, 2026-09-21); a structured aggregate
pregnancy-outcome field in results reporting is this record's own
proposal, and this record is measurement infrastructure for that
discussion. Near-neighbour work not audited here includes a drug-class
review of unplanned-pregnancy outcomes in FDA/EMA regulatory documents
for GLP-1 receptor agonists (Parker et al., "Glucagon-like peptide 1
(GLP-1) receptor agonists' use during pregnancy: Safety data from
regulatory clinical trials", *Diabetes Obes Metab* 2025;27:4102–4108,
doi:10.1111/dom.16437) and an inclusion review of late-stage vaccine
trial records 2018–2023 (Salloum et al., "The inclusion of pregnant
women in vaccine clinical trials: An overview of late-stage clinical
trials' records between 2018 and 2023", *Vaccine* 2023;41:7076–7083,
doi:10.1016/j.vaccine.2023.10.057); neither audits participant-flow
pregnancy withdrawals or AE-term visibility registry-wide. Prior-work
citations above were checked 2026-12-29 against
publisher/PubMed/registry sources, with bibliographic details
re-verified 2026-12-29; the underlying searches were web-only,
English-only, dated 2026-12-29.

## Reproduction

**In short:** run `./reproduce.sh` (one command, below). Exit **0**
means FULL only — every scripted pipeline step ran and succeeded in
that run, including the duplicate-registration search (table 17) and
contraception-table regeneration (tables 10–11). Exit **3** means
PARTIAL; exit **1** is a hard failure. **A default run from this
package alone is PARTIAL (exit 3), not FULL:** tables 10–11's four
stored inputs are not shipped and there is no live-fetch path for
them in this freeze, so FULL is unattainable until all four stored
inputs are staged in `OPENBIOLOGY_SCRATCH` (and the duplicate search
succeeds in the same run). Committed tables for any skipped step
remain the stale 2026-12-29 snapshot and must not be cited as
reproduced by that run. The full exit-status contract is stated
below.

No raw registry dump or verbatim registry/publication text is
redistributed in this package; the scripts fetch public records from the
ClinicalTrials.gov API and write trial-level CSVs into scratch
outside this package (never the in-package `data/` directory, which
holds only a provenance note). Committed `results/` files are aggregates from the
2026-12-29 snapshot, plus one derived exception:
`results/hand_validation_n30_codes.csv` ships the 30 hand-coded validation
rows (coder judgements + public NCT/PMID identifiers only, defined in
[HAND_VALIDATION_CODEBOOK.md](HAND_VALIDATION_CODEBOOK.md)) so the
single-coder hand coding can be audited trial by trial. Hand-validation and
publication aggregates are in table 15 (constants in
`code/05_b3_source_tables.py`; `code/06_verify_hand_codes.py` recomputes
them from the coded sheet) and the coding itself cannot be regenerated by
script alone — `reproduce.sh` does not redo it. Tables 12–13 are written by script 03;
table 14 by script 05 from script 02's classified file.

One command (uses your `python3` as-is if it already has the exact
pinned versions in `requirements.txt`, otherwise installs the pins
into a `.venv` in scratch — a bare `pip install` fails on PEP 668
externally-managed Pythons such as Debian/Ubuntu system `python3`;
fetches the live registry, reruns the audits, regenerates all three
figures):

```bash
./reproduce.sh
```

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

Equivalent steps, if you prefer to run them individually. This
mirrors what `reproduce.sh` does: it uses your `python3` as-is only
if that Python already has the exact pinned versions listed in
`requirements.txt` — being able to import the packages is not
enough, because other versions are not the pinned ones. If the
exact pins are not already present, `reproduce.sh` installs them
into a `.venv` in scratch outside this package folder, so PEP 668
externally-managed Pythons do not refuse the install. To do the
same by hand, skip the first two lines only if your `python3`
already has the exact pinned versions; otherwise run them to
create and activate a virtual environment outside this package
folder, then install the pins into it:

```bash
python3 -m venv ../pregnancy-registry-silence-venv && . ../pregnancy-registry-silence-venv/bin/activate
pip install -r requirements.txt
python3 code/01_fetch_and_primary.py            # screen 80k trials; results/summary_primary.json + <scratch>/event_trials.csv
python3 code/02_robustness.py                   # wish/negation-only variants; results/summary_addendum.json
python3 code/03_contamination_and_adverse_scan.py  # reason audit + expanded MedDRA scan + definite-contamination (22) visibility variant; trial-level audit CSV
python3 code/07_audited_rate.py                    # audited rate: sequential-period sum + true-reason filter + definite/probable/duplicate lists; <scratch>/audited_rate_*.csv + snapshot-drift report
python3 code/08_duplicate_search.py                # duplicate-registration search: exact-key/fingerprint groups + near-duplicate pairs + worst-case bounds; results/table17 aggregate (no NCT ids), candidate lists in scratch; must succeed for FULL in reproduce.sh (only fetch unavailability, exit 2/75, degrades to PARTIAL; other failures are hard exit 1)
python3 code/make_figures.py                    # fig1+fig2 from results/ tables only
python3 code/04_contraception_panel.py          # fig3 from results/table10+table11 only
python3 code/05_b3_source_tables.py             # table14 (1,471 sensitivity) + table15 (hand/pub aggregates)
python3 code/06_verify_hand_codes.py            # verify table15 aggregates vs shipped n=30 coded sheet (offline)
python3 code/11_regenerate_contraception_tables.py  # tables 10-11 from staged stored inputs only (must succeed for FULL in reproduce.sh; absent inputs = PARTIAL exit 3, partial/failed inputs = hard exit 1; code/10 is its classifier library, not standalone)
```

**Exit-status contract (strict FULL):** `reproduce.sh` exits **0
only for FULL** — every must-succeed step (environment/pins gates,
code/01, 02, 03, 07, `make_figures`, code/04, 05, 06) and every
must-succeed-for-FULL step (`code/08_duplicate_search.py`,
`code/11_regenerate_contraception_tables.py`) ran and succeeded in
that run; the final banner ends `REPRODUCE_STATUS=FULL`. FULL does
not mean every shipped number was regenerated or the 2026-12-29
snapshot numbers were matched: live-registry drift is reported, not
treated as failure, committed snapshot tables are not overwritten on
drift, and the FULL banner names what this script never regenerates
— hand-validation/publication coding (table 15 constants verified
against the shipped coded sheet only) and assembled snapshot
aggregates (tables 1, 2, 4, 5, 6, 8, 9, 16, `summary.json`,
`summary_reframed.json`); fig1/fig2 plot committed tables 7/9. If
code/08 cannot fetch registry metadata (exit 2/75 only — any other
code/08 failure is a deterministic hard exit 1, so a bug cannot hide
as an optional skip) and/or code/11's four stored inputs are absent,
the remaining must-succeed steps still run, then the script prints
a `PARTIAL` banner naming each stale committed table, with
`REPRODUCE_STATUS=PARTIAL reason=<tokens>` (stable tokens
`duplicate_search_not_run`,
`contraception_tables_not_regenerated`; comma-joined, in step
order), and **exits 3** — table 17 was not rechecked and/or tables
10–11 were not regenerated, and the committed copies on disk are
the stale 2026-12-29 snapshot, so exit 0 would overclaim. Because
tables 10–11's stored inputs are not shipped and no live-fetch path
for them exists in this freeze, **the default run is documented
PARTIAL-by-default (exit 3)**; staging 1–3 of 4 inputs, or code/11
failing on present inputs, is a hard exit 1 with no FULL/PARTIAL
status line, as is any must-succeed step failure.
`OPENBIOLOGY_ALLOW_PARTIAL=1` is a named, documented exception to
literal exit-0=FULL-only: it keeps the PARTIAL banner/status line
(and prints `OPENBIOLOGY_ALLOW_PARTIAL=1 set: exiting 0 despite
PARTIAL status. This is not a FULL reproduction.`) but exits 0, for
callers who knowingly accept the skipped step(s) and read the
status line, not just the exit code. **Exit 0 under this flag is
not FULL.**

To regenerate only the figures from the committed aggregate tables
(no network needed): `python3 code/make_figures.py` and
`python3 code/04_contraception_panel.py`. Tables 10–11 are snapshot
aggregates from the worked analysis described in the contraception
panel (v2 rule-based eligibility-text classifier, shipped as
`code/10_contraception_classifier.py`; non-event sample seed
20261229); trial-level labels are not shipped. Their
contraception-required percentages are v2-validated eligibility-text
rates (42.5% event vs 43.9% non-event, sign of difference not
established; fresh held-out n=199, single AI coder — sensitivity
0.988 / 0.999, specificity 0.999 / 0.977, weighted tier agreement
0.973), with dual/male rows descriptive/cautioned. Tables, figure 3,
and the panel text must be sync-checked against each other at freeze;
superseded v1 keyword-hit values must not be quoted.

`results/table7_contamination_audit_variants.csv` (audited-rate rows),
`results/table8_reason_classes_max_period.csv`,
`results/table9_adverse_only_visibility.csv`, and
`results/summary_reframed.json` are snapshot aggregates assembled from
the contamination/period/reason audit plus script 03's trial-level audit
output and the hand-coded validation and publication counts. The
audited-rate algorithm itself now ships as `code/07_audited_rate.py`
(sequential-period sum with overall/cumulative exceptions, true-reason
taxonomy, total/overall flow-group dedup, and the definite-22 /
probable-11 / duplicate trial lists with rationale, adapted from the
original audit scripts with provenance in its header): run after
script 01, it refetches participant-flow records for the kept cohort
(cached in scratch `flow_details.json.gz`, outside the package),
recomputes the
PRIMARY audited rate and its sensitivities (minus-probable, realistic
lower, hard lower, upper, superseded unadjusted), writes
`<scratch>/audited_rate_scenarios.csv` and
`<scratch>/audited_rate_trial_level.csv`, and reports MATCH/DRIFT against
the committed snapshot aggregates without overwriting them. On frozen
2026-12-29 inputs (cohort file + flow cache, via `--event-trials` /
`--flow-cache`) it reproduces the headline aggregate exactly
(4,700/652,907 = 7.20/1,000, cohort-mix average); on a live re-pull
the counts will drift
with the registry, so the headline remains a **Preliminary,
snapshot-dependent** aggregate whose algorithm is rerunnable but whose
exact 2026-12-29 value is the committed snapshot record. Script 03
reproduces the definite-contamination visibility variant; it does not
itself write the audited-rate rows (script 07 does, to scratch). Raw machine outputs
`summary.json` / `summary_primary.json` / `summary_addendum.json` carry
an `_audited_headline_supersedes_rate_fields_in_this_file` block: any
6.86/1,000 value in them is superseded provenance, not a headline. Stage 1 is a
polite paginated pull (81 pages, 0.3 s between requests) and
took ~6 minutes in the original run. Because the registry is live, counts
from a re-run will drift from the snapshot; the committed tables and
`results/summary_reframed.json` are the record of the 2026-12-29 pull.

## Data provenance and redistribution

Source: ClinicalTrials.gov (U.S. National Library of Medicine), API v2,
[ClinicalTrials.gov API v2 studies endpoint](https://clinicaltrials.gov/api/v2/studies) — public registry records, no
participant-level data. **No raw registry dump and no verbatim
registry/publication text are redistributed here** — only aggregate counts,
rates, and percentages, fetch/analysis code, and public identifiers needed
to reproduce the audits: the NCT identifiers of the 22
definite-contamination trials (audit exclusion, in code/03 and code/07),
the 11 probable-contamination trials and 1 duplicate record (code/07;
2 postpartum-adjacent retained trials are also named in code/03), and of
the 30 hand-validation
sample trials plus checked-publication PMIDs, with the derived per-trial
coder judgements in `results/hand_validation_n30_codes.csv` (see
[HAND_VALIDATION_CODEBOOK.md](HAND_VALIDATION_CODEBOOK.md)). Anyone
can regenerate the trial-level files, or re-fetch any sampled record by NCT
ID, with the scripts above under ClinicalTrials.gov's terms. The aggregate
results tables (`results/table*.csv`, `results/summary*.json`) contain no
NCT identifiers; the hand-validation coded sheet is the only per-trial
results file, and it carries no participant-level data.

## AI-use disclosure

This analysis — hypothesis screening, adversarial prior-art/feasibility review,
code, statistical checks, hand-validation coding, figure, this write-up, and
packaging this record — was produced with substantial AI assistance (Muse agents
directed by Tanmay Patil, December 29, 2026), including review passes designed
to kill the finding before it was kept; one such pass caught and corrected the
superseded headline artifact described in CHANGELOG.md. All numbers above are
outputs of the committed scripts or the documented hand coding on the cited
public data. This record is Preliminary and has not been peer-reviewed;
independent checking is welcomed and should precede any citation or policy use.
Responsibility for the work is Tanmay Patil's.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and derived
results authored for this package (aggregate tables and the per-trial
hand-validation coder judgements): CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). ClinicalTrials.gov records
(including the public NCT/PMID identifiers) remain under the
[ClinicalTrials.gov Terms and Conditions](https://clinicaltrials.gov/about-site/terms-conditions) and are not
relicensed here. This package is a frozen 2026-12-29 snapshot and is not
kept current; check ClinicalTrials.gov for current records.

## Repository layout

```
README.md                  this file
HAND_VALIDATION_CODEBOOK.md  n=30 hand-coding disclosure: sampling, coder/AI, field definitions, limits
CHANGELOG.md               correction history
.gitignore                 defense-in-depth ignore rules (screen is authority)
reproduce.sh               one-command reproduction (fetch + audits + figures + hand-code verification; strict FULL incl. code/08+11, PARTIAL-by-default exit 3, see Reproduction)
requirements.txt
LICENSE-MIT / LICENSE-CC-BY-4.0
code/
  01_fetch_and_primary.py            screen registry, exclusions, denominator (strict-term fields labelled DO_NOT_QUOTE)
  02_robustness.py                   wish/negation-only variants, extra exclusions
  03_contamination_and_adverse_scan.py  reason audit, definite-contamination (22) exclusion, MedDRA scan
  make_figures.py                    fig1+fig2 from results/ tables only
  04_contraception_panel.py          fig3 from results/table10+table11 only
  05_b3_source_tables.py             table14 (1,471 sensitivity) + table15 (hand/pub aggregates)
  06_verify_hand_codes.py            verify table15 vs shipped hand_validation_n30_codes.csv (offline)
  07_audited_rate.py                 audited rate (sequential periods, true reasons, contamination lists) -> <scratch>/audited_rate_*.csv
  08_duplicate_search.py             duplicate-registration search (exact-key/fingerprint groups, near-duplicate pairs, worst-case bounds) -> results/table17 aggregate; candidate lists in scratch
  10_contraception_classifier.py     classifier v2 (required/tier validated, dual/male cautioned); library imported by 11, not run standalone
  11_regenerate_contraception_tables.py  table10+table11 from four stored snapshot inputs in scratch (event/nonevent details + cohort CSVs); must succeed for FULL in reproduce.sh - code/01 live fetch does not produce those inputs, absent inputs = PARTIAL exit 3 (committed tables remain snapshot), partial/mismatched inputs = hard failure
figures/                   fig1 + fig2 (make_figures.py), fig3 (04_contraception_panel.py)
results/                   table1,2,4-17 CSVs + summary*.json (aggregates; table3 removed, see CHANGELOG)
                           + hand_validation_n30_codes.csv (derived per-trial hand codes + NCT/PMID IDs only)
data/README.txt            provenance note only; trial-level CSVs go to scratch outside the package
```

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. Pregnancy is recorded as a reason for leaving trials, but a live-birth adverse-event term appears in 0 of 1,549 contamination-adjusted trials' safety tables (adverse-event-term search only). Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: ClinicalTrials.gov public registry data (API v2).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## Related record

The companion record, [The retired phrase "Pregnancy Category" still appears in recently revised US prescription labels](../pllr-pregnancy-letter-persistence/README.md), looks at the other end of the same communication chain: what US prescription labels tell clinicians and patients about pregnancy risk. It found that 492 of 3,481 generic names (14.1% rounded, a conservative phrase-based floor) with a marketed prescription product still had at least one label revised in 2024 or later carrying the retired phrase "Pregnancy Category" in its pregnancy section (a phrase-based count, not a count of labels with a letter the parser could read). Read together, the two records describe two separate visibility gaps — this record's public trial registry shows adverse fetal-outcome adverse-event terms in 409 of 1,549 contamination-adjusted trials recording a pregnancy withdrawal (26.4%; unadjusted 419/1,571 = 26.7%) but a live-birth AE term in 0 of 1,549 adjusted (unadjusted 0/1,571; adverse-event-term search only — other registry fields were not searched cohort-wide for normal outcomes, so normal outcomes recorded elsewhere would not appear), with an audited pregnancy-withdrawal rate of 7.20 per 1,000 women enrolled (4,700/652,907; sensitivity 7.0–7.4; cohort-mix average — stratum rates 1.97–23.29/1,000 by phase, 2.86–10.50/1,000 by start era), while the companion record shows the retired "Pregnancy Category" phrase persisting in current labels. They use different denominators and populations (trials and women enrolled versus marketed generic names and their labels), so their numbers must not be combined into a single rate, and neither record by itself proves the other, causation, label noncompliance, or that no pregnancy follow-up happened outside the public record.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
