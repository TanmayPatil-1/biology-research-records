# Reader paths: where to start

[Back to Biology Research Records — index of all 163 records (16 Settled, 147 Preliminary)](README.md)

Version v0.111.0 · Released 2026-12-30 · https://github.com/TanmayPatil-1/biology-research-records · No DOI assigned — cite the repository URL, version, and the commit you read.


163 records by Tanmay Patil (16 Settled, 147 Preliminary; Settled is not peer review), made with
substantial AI assistance directed by Tanmay Patil.
Responsibility for the work is Tanmay Patil's.
No record here is peer-reviewed, and none is clinical guidance.
No first, discovery, or priority claim is made for any record.
Numbers may change as checking continues.

**Status does not transfer.** Records named in these paths carry their own status (16 Settled, 147 Preliminary), none is peer-reviewed or clinical guidance, and each was
produced with substantial AI assistance directed by Tanmay Patil; no
first, discovery, or priority claim is made for any of them. Being
grouped, linked, cited, or summarized here does not promote a record,
and no record inherits another record's checking or status. The
`draw-time-labels` synthesis bundle neither inherits its component
records' status or checking nor confers its own on them: cite the
component record for any number, and if these paths and a component
record disagree, the component record wins. Seven of the eight session-family
members are Settled; the `draw-time-labels` bundle remains Preliminary
(7 Settled + 1 Preliminary of 8). `afternoon-tsh-nhanes` is Settled on
its own promotion; that lends no status to the bundle or any other record. Session results are by attended session, not assigned session
(fasting is bundled with session; blood-pressure and pulse results
are by exam time, not blood-draw time).

**Contents:** [Pick a path](#pick-a-path-in-30-seconds) ·
[How the reading times work](#how-the-reading-times-work) ·
[Patient or curious reader](#path-1--patient-or-curious-reader) ·
[Clinician](#path-2--clinician) ·
[Med student or pre-med](#path-3--med-student-or-pre-med) ·
[Data or methods reader](#path-4--data-or-methods-reader) ·
[Researcher or reproducer](#path-5--researcher-or-reproducer) ·
[Every record, and where it appears](#every-record-and-where-it-appears) ·
[Before you quote anything](#before-you-quote-anything)

Most records ask one plain question: how do the labels people
and trials end up with differ across measurement and reporting choices?

Pick the path that sounds like you. You do not need to read
all 80, and you do not need to finish a path in one sitting.

## Pick a path in 30 seconds

- **Patient or curious reader:** "Do labels differ by the time of a test, or
  by how a trial form was filled in?"
  Start with Path 1.
- **Clinician:** "Which near-cutoff labels look least stable,
  and what are the limits before I quote any of this?"
  Start with Path 2. These records do not tell you to change
  ordering, timing, or treatment.
- **Med student or pre-med:** "How do cutoffs and missing
  outcomes shape what I am taught to see?"
  Start with Path 3.
- **Data or methods reader:** "How were these claims stress-
  tested, and where do the designs break?"
  Start with Path 4.
- **Researcher or reproducer:** "What can I actually see in
  trial registries and drug labels, and what is missing?"
  Start with Path 5.

## How the reading times work

Each record starts with a plain-language summary, then an
exact claim and its limits.

- **Guided time** means the summary, exact claim, limits,
  and headline table or figure only.
- **Full time** means the whole record README at a normal
  reading pace. Code and results files are extra.

On a first pass, guided time is enough. Read the limits
before quoting any number: a number without its qualifiers
is not the finding.

Three words used everywhere:

- **Preliminary** — not yet through all the checks and gates
  needed to be called Settled. Treat every number as
  provisional.
- **Settled** — passed this programme's independent re-run,
  claims audit, and record-specific gates, with a promotion
  logged. Settled is not peer review.
- **Session** — the exam session a person actually attended
  (morning, afternoon, or evening), not one they were
  assigned to. People could switch, so session is not
  randomly assigned.
- **pp** — percentage points, the plain difference between
  two percentages. A rise from 3.5% to 6.9% is about
  +3.4 pp, not +3.4%.

---

## Path 1 — Patient or curious reader

**Question:** do labels attached to a person or a drug differ
by when a test happens, or by how a form is filled in?

**Time:** about 28 minutes guided, about 95 minutes for the
full READMEs. Five records.

**Words to know first:**

- **Cutoff** — a line drawn on a measurement. Just above
  and just below the line can mean different labels for
  very similar people.
- **Screening** — a first check that flags people for a
  closer look. A screening result is not a diagnosis.
- **NHANES** — a large, nationally representative U.S.
  health survey. Several records use its exam sessions.
- **Prespecified** — planned in advance, before results
  were known.

**Read in this order:**

1. [draw-time-labels](./draw-time-labels/) — the plain-
   language map of the whole time-of-day family: several
   common labels are more or less common by attended exam
   session, while comparison markers stay flat. It is a
   Preliminary synthesis bundle, not a substitute for the
   component records: cite a component for any number, and
   the bundle neither inherits nor confers status.
2. [afternoon-tsh-nhanes](./afternoon-tsh-nhanes/) — one
   concrete example: subclinical hypothyroidism prevalence
   was 4.15% in morning attended sessions, 2.07% in
   afternoon attended sessions, and 4.21% in evening
   attended sessions — an afternoon dip with an evening
   rebound back to the morning level (attended session is
   not assigned session). Settled (promotion logged 2026-12-30;
   Settled is not peer review).
3. [htn-session-screening](./htn-session-screening/) —
   more people screen positive for high blood pressure in
   evening attended exams than morning ones; a screening
   number, not a diagnosis.
4. [pllr-pregnancy-letter-persistence](./pllr-pregnancy-letter-persistence/)
   — the retired words "Pregnancy Category" still appear in
   some recently revised drug labels, years after they were
   due to be removed.
5. [glp1-function-gap](./glp1-function-gap/) — in 56
   large, long weight-loss drug trials, no named strength
   or walking test was planned in advance, so a
   basic question — can people do more, not just weigh
   less? — is hard to answer from the registry.

6. [certain-agreements](./certain-agreements/) — sponsor restrictions on
   investigator publication rights are common and mostly filed
   as "Other": 53.0% of interventional trials with results first
   posted 2018–2024 and non-employee PIs reported a restrictive
   sponsor agreement, and 67.3% of those restrictions were
   classified only as "OTHER" (snapshot 2026-12-30;
   industry 79.7% vs OTHER class 7.4%). Preliminary; quote the
   pair together, never as suppression or proof a publication
   was delayed — many restrictions are standard bounded
   review/embargo clauses and the registry summary is not the
   contract.

**What to skip on a first pass:** every code folder,
results table, and sensitivity analysis. Skip the exact
percentages until you have read each record's limits.

**What not to do with this path:** do not reschedule a
test, change a medicine, or judge your own result from
these records. They describe patterns in large public
datasets, not what any one person's result means.

---

## Path 2 — Clinician

**Question:** which near-threshold labels differ by
attended exam session or by cutoff choice, and how far can each
claim actually go?

**Time:** about 32 minutes guided, about 130 minutes for
the full READMEs. Six records. If you already read
`draw-time-labels` in Path 1, start at step 2.

**Words to know first:**

- **TSAT** — transferrin saturation, an iron measure.
  **Ferritin** — a stored-iron marker; in this record it
  stays flat while TSAT moves.
- **Hypokalemia label** — a single potassium value below
  3.5. A label, not by itself a diagnosis.
- **5th centile** — the value below which 5% of a
  healthy-reference group falls. It is not automatically
  a clinical cutoff.
- **FIB-4** — a score built from age and routine labs,
  used to sort liver-fibrosis risk.

**Read in this order:**

1. [draw-time-labels](./draw-time-labels/) — the synthesis
   and its nulls panel: which labels differ by attended
   session, which comparison markers do not, and why no
   single pooled number is claimed.
2. [htn-session-screening](./htn-session-screening/) —
   single-visit blood-pressure screening prevalence is
   higher in evening attended exams; screening only, never
   a diagnosis claim.
3. [iron-tsat-session](./iron-tsat-session/) — far more
   evening attendees fall below one iron cutoff in two
   eras about 18 years apart, while ferritin stays flat:
   the iron-deficiency label differs by attended session,
   which is not a claim about iron-deficiency anemia.
4. [evening-hypokalemia-session](./evening-hypokalemia-session/)
   — a low-potassium label (K < 3.5 mmol/L) was 3.49% in
   morning attended exams and 6.90% in evening attended
   exams in 2011–2018 (attended session is not assigned
   session), with the same pattern in held-out earlier
   years.
5. [anaemia-cutoff-over65](./anaemia-cutoff-over65/) — the
   standard anaemia cutoff was only evidenced up to age
   65; past the mid-70s the healthy-reference low end sits
   below the carried-over cutoff in men, while the
   women's result does not exclude the cutoff.
6. [fib4-prediabetes](./fib4-prediabetes/) — in people
   with prediabetes, FIB-4's intermediate band had about
   the same rate of elevated liver stiffness (LSM ≥ 8 kPa,
   an elastography surrogate outcome, not biopsy) as its
   reassuring low band, so the score barely sorts risk
   there. Quote LSM ≥ 8 kPa only as that surrogate, never
   as biopsy-proven fibrosis.

**What to skip on a first pass:** code, full sensitivity
tables, and any number you cannot attach its qualifier to.
Do not skip the limits sections — attended session is not
assigned session, and fasting is bundled with session.

**What not to do with this path:** do not change test
timing, repeat-testing, referral, or treatment decisions
on the basis of these records (Settled or Preliminary; none peer-reviewed). At most, they
are a prompt to notice how close a value sits to a cutoff.

---

## Path 3 — Med student or pre-med

**Question:** how do cutoffs, test rules, and missing
outcomes shape the picture medicine works from, across a
whole lifespan?

**Time:** about 30 minutes guided, about 115 minutes for
the full READMEs. Six records.

**Words to know first:**

- **Leukocytosis / leukopenia** — white-blood-cell counts
  above / below the usual range. Labels, not diagnoses.
- **FEV1/FVC** — air blown out in the first second divided
  by total air blown out, in a lung-function test.
- **Reference range** — values seen in a defined healthy
  group. Who counts as "healthy" changes the range.
- **Objective performance test** — a measured task such
  as grip strength or walking speed, as opposed to asking
  people how they feel they function.

**Read in this order:**

1. [afternoon-tsh-nhanes](./afternoon-tsh-nhanes/) —
   subclinical hypothyroidism prevalence was 4.15% in
   morning attended sessions, 2.07% in afternoon attended
   sessions, and 4.21% in evening attended sessions (an
   evening rebound to the morning level; attended session
   is not assigned session) while a comparison hormone
   stays flat: a clean first example of label instability.
   Settled (promotion logged 2026-12-30; not peer review) are
   recorded for this record; no status transfers to the
   other session records.
2. [wbc-session-labels](./wbc-session-labels/) — "too
   high" white-cell labels rise and "too low" labels fall
   from morning to evening attended sessions in every cycle
   studied, with an analyzer change you must not pool across.
3. [spirometry-age11-cliff](./spirometry-age11-cliff/) —
   at age 11 the lung test suddenly requires blowing out
   twice as long, and one ratio dips just after that
   birthday in most windows but not all: a protocol rule
   can look like a body change.
4. [anaemia-cutoff-over65](./anaemia-cutoff-over65/) — a
   cutoff evidenced only to age 65 is carried into older
   ages where the healthy-reference range has moved;
   the men's and women's results differ, and both are
   conditional on exclusion choices.
5. [geriatric-label-insufficiency](./geriatric-label-insufficiency/)
   — about 4 in 10 recent drug labels say studies did not
   include enough patients aged 65+ to tell whether they
   respond differently.
6. [glp1-function-gap](./glp1-function-gap/) — large,
   long weight-loss trials rarely prespecified strength
   or walking outcomes, and the share aged 65+ could not
   be worked out from the registry in any trial with
   posted results.

**What to skip on a first pass:** code and appendices.
In the spirometry record, do not skip the bandwidth
warning — the size of the dip depends on the age window,
and one quality-filtered estimate is near zero.

**What not to do with this path:** do not carry these
numbers into teaching, presentations, or patient
conversations as settled facts. Cite them, if at all, as
records with their own status (Settled is not peer review) and qualifiers attached.

---

## Path 4 — Data or methods reader

**Question:** how do you tell a real measurement pattern
from selection, confounding, or a rule change — and how
did these records try?

**Time:** about 35 minutes guided, about 115 minutes for
the full READMEs. Seven records.

**Words to know first:**

- **Combined grip strength (`MGDCGSZ`)** — NHANES variable that
  sums the best squeeze from each hand; roughly double a
  one-hand value, so a one-hand cutoff applied to it flags
  almost nobody.
- **Falsification control** — something that should not
  move if your story is right. If it moves anyway, your
  story is in trouble.
- **Equivalence bound** — a pre-stated "close enough to
  zero" range. Passing it is stronger than merely failing
  to find a difference.
- **Confounded** — two things travel together so closely
  that the data cannot separate their effects.
- **Census vs sample** — a census counts every record in a
  defined group; a sample counts some and may not
  represent the rest.

**Read in this order:**

1. [pulse-session-panel](./pulse-session-panel/) — the
   simplest panel first: pulse runs higher in afternoon
   and evening attended sessions than in morning attended
   sessions (attended session is not assigned session; by
   exam time) while weight and BMI do not detectably
   differ, showing the session-comparison setup in
   miniature.
2. [session-falsification-nulls](./session-falsification-nulls/)
   — the controls battery behind the whole session
   family: most trait-like markers pass pre-stated
   bounds, two labels are inconclusive, and one cell
   exceeds its bound and is printed, not hidden.
3. [single-reading-abi](./single-reading-abi/) — judging
   leg circulation from one reading instead of the
   average of two flags extra people, mostly because the
   first arm reading runs high: averaging is a design
   choice with label consequences. Quote the pair together:
   42.9% of single-reading PAD/borderline flags change any
   category (reclassify) under the mean, while 32.2% of
   flagged exit PAD/borderline entirely — never quote 42.9% alone
   as false positives or as not PAD/borderline.
4. [spirometry-age11-cliff](./spirometry-age11-cliff/) —
   a birthday discontinuity created by a protocol rule,
   where the estimate is bandwidth-sensitive and the
   headline share change is not statistically
   significant: a lesson in quoting ranges, not points.
5. [ptbxl-label-source-audit](./ptbxl-label-source-audit/)
   — in a popular ECG dataset, records not certainly
   human-validated come from essentially one site and
   device and sit in training data but not in validation
   or test data: label source and domain shift are the
   same variable here.
6. [ctgov-design-field-census](./ctgov-design-field-census/)
   — three quarters of trials coded both "randomized"
   and "single group" list two or more arms, an exact
   census; the wider one-in-ten figure is only a
   non-random sample and must not be quoted as a
   registry-wide rate.

7. [grip-combined-cutoff](./grip-combined-cutoff/) — a
   variable–cutoff mismatch: EWGSOP2 single-hand low-strength
   cutoffs (<27 kg men, <16 kg women) applied to NHANES
   combined grip strength `MGDCGSZ` (the two-hand sum) label
   0.14% of adults aged ≥60 as low strength, versus 5.61% for
   the same cutoffs on the maximum single-hand trial
   (NHANES 2011–2014, survey-weighted) — roughly 40-fold
   suppression from pairing a cutoff with the wrong variable.
   Preliminary; quote the pair together, never as a sarcopenia
   prevalence estimate or a claim about which cutoff is
   clinically correct.

**What to skip on a first pass:** raw result files until
you have read each claim and its non-claims. In the ECG
record, skip any model-performance reading — none is
claimed, and none can be read off label source alone.

**What not to do with this path:** do not upgrade
"no material selection detected" to "selection excluded,"
and do not treat a sample figure as a census figure.
Those two upgrades are exactly what these records warn
against.

---

## Path 5 — Researcher or reproducer

**Question:** what does the public trial and label record
actually let an outsider see — on time, interpretable,
and complete — and what stays invisible?

**Time:** about 33 minutes guided, about 115 minutes for
the full READMEs. Six records. The pregnancy record is
the longest; give it its own sitting.

**Words to know first:**

- **Registry** — here, ClinicalTrials.gov, where trials
  post designs and results. What is absent from the
  registry may still exist elsewhere.
- **Adverse-event term** — the standardized wording used
  in a trial's safety table. Searching terms finds
  wording, not everything that happened.
- **Limitations field** — the registry box where trialists
  can state caveats. Empty does not mean none exist.
- **Snapshot** — a count taken on one day from a source
  that keeps changing. Re-running later will move it.

**Read in this order:**

1. [deadline-bunching-on-time-invisible](./deadline-bunching-on-time-invisible/)
   — industry results bunch at the 12-month reporting
   deadline, and many legally on-time submissions are
   not yet publicly posted at one year: submitted is not
   the same as visible.
2. [ctgov-posted-but-uninterpretable](./ctgov-posted-but-uninterpretable/)
   — posted results often cannot be interpreted from the
   registry alone: missing statistical analyses, empty
   limitations fields, and almost no demographic
   breakouts found by the search used.
3. [pregnancy-registry-silence](./pregnancy-registry-silence/)
   — pregnancy is recorded as a reason for leaving
   trials at an audited rate, yet a live-birth
   adverse-event term appears in 0/1,549 adjusted trials'
   safety tables (0/1,571 unadjusted;
   adverse-event-term search only — other registry fields
   were not searched cohort-wide for normal outcomes, so
   normal outcomes recorded elsewhere would not appear)
   while adverse
   fetal-outcome adverse-event terms appear in
   409/1,549 = 26.4% in that same adverse-event-term
   search. In the 24 sampled located publications, 9/24
   report a pregnancy count on material searched as of
   2026-12-29, with supplement rows checked 9/13 for the
   other full-text rows (unsearched supplements are not
   counted as silent). At most ≤726/4,731 (≤15.35%) of
   maximum-period pregnancy-withdrawal events are accounted for in the
   adverse-event tables — an accounted upper bound, not
   an estimate. A visibility finding, not proof about
   follow-up outside the registry.
4. [pllr-pregnancy-letter-persistence](./pllr-pregnancy-letter-persistence/)
   — labels revised in 2024 or later still carry the retired
   words "Pregnancy Category" for 492/3,481 marketed
   generic names (14.1%, a phrase-based floor — a
   phrase-based count, not a count of labels with a letter), years after
   their removal deadlines.
5. [geriatric-label-insufficiency](./geriatric-label-insufficiency/)
   — about 4 in 10 labels for drugs approved in
   2012–2025 say studies lacked enough patients aged 65+
   to tell if they respond differently, with no detected
   improvement over time.
6. [glp1-function-gap](./glp1-function-gap/) — named
   strength and walking outcomes were prespecified in
   none of 56 large, long weight-loss trials, and the
   older-adult share was not extractable from any posted
   result: a prespecification and reporting gap, not
   proof function was never measured.

**What to skip on a first pass:** frozen extracts and
code until you have read each record's reproduction
notes. Two records cannot be fully re-run offline from
what ships: the pregnancy record's hand coding is
verified, not redone, by its script, and the GLP-1
record's trial selection cannot be re-run from its
shipped tables. A live re-pull of any registry or label
snapshot will differ as the source changes.

**What not to do with this path:** do not read registry
silence as noncompliance, intent, or proof something
never happened. Every record here claims visibility in
the public record, and only that.

---

## Every record, and where it appears

Records are indexed by path below (16 Settled, 147 Preliminary; Settled is not peer review). None is peer-reviewed
or clinical guidance, and each was produced with substantial AI assistance
directed by Tanmay Patil; appearing in a path together
transfers no status between records. None is
specialist-only, though Path 4 and Path 5 assume the most
background.

- [draw-time-labels](./draw-time-labels/) — Paths 1, 2 — Preliminary
- [afternoon-tsh-nhanes](./afternoon-tsh-nhanes/) — Paths 1, 3 — Settled
- [iron-tsat-session](./iron-tsat-session/) — Path 2 — Settled
- [wbc-session-labels](./wbc-session-labels/) — Path 3 — Settled
- [htn-session-screening](./htn-session-screening/) — Paths 1, 2 — Settled
- [evening-hypokalemia-session](./evening-hypokalemia-session/) — Path 2 — Settled
- [pulse-session-panel](./pulse-session-panel/) — Path 4 — Settled
- [session-falsification-nulls](./session-falsification-nulls/) — Path 4 — Settled
- [anaemia-cutoff-over65](./anaemia-cutoff-over65/) — Paths 2, 3 — Preliminary
- [fib4-prediabetes](./fib4-prediabetes/) — Path 2 — Preliminary
- [single-reading-abi](./single-reading-abi/) — Path 4 — Settled (core); exploratory appendix Preliminary
- [spirometry-age11-cliff](./spirometry-age11-cliff/) — Paths 3, 4 — Settled
- [ptbxl-label-source-audit](./ptbxl-label-source-audit/) — Path 4 — Settled
- [pregnancy-registry-silence](./pregnancy-registry-silence/) — Path 5 — Preliminary
- [deadline-bunching-on-time-invisible](./deadline-bunching-on-time-invisible/) — Path 5 — Settled
- [ctgov-posted-but-uninterpretable](./ctgov-posted-but-uninterpretable/) — Path 5 — Settled
- [ctgov-design-field-census](./ctgov-design-field-census/) — Path 4 — Settled
- [pllr-pregnancy-letter-persistence](./pllr-pregnancy-letter-persistence/) — Paths 1, 5 — Settled
- [geriatric-label-insufficiency](./geriatric-label-insufficiency/) — Paths 3, 5 — Settled
- [glp1-function-gap](./glp1-function-gap/) — Paths 1, 3, 5 — Settled
- [grip-combined-cutoff](./grip-combined-cutoff/) — Path 4 — Preliminary
- [ckd-screening-frontier](./ckd-screening-frontier/) — Preliminary
- [certain-agreements](./certain-agreements/) — Path 5 — Preliminary

- [smartwatch-ecg](./smartwatch-ecg/) — Path 4 — Preliminary

- [tianeptine-faers](./tianeptine-faers/) — Path 5 — Preliminary

- [beers-2019-2023-reclassification](./beers-2019-2023-reclassification/) — Path 4 — Preliminary

- [sex-steroid-label-instability](./sex-steroid-label-instability/) — Path 4 — Preliminary

- [fibroscan-wand-mix](./fibroscan-wand-mix/) — Path 4 — Preliminary

- [bariatric-payer-discordance](./bariatric-payer-discordance/) — Preliminary

- [hev-igm-audit](./hev-igm-audit/) — Path 4 — Preliminary

- [cms-star-label-transport](./cms-star-label-transport/) — Path 4 — Preliminary

- [benchmark-prior](./benchmark-prior/) — Path 4 — Preliminary

- [long-covid-harmonization](./long-covid-harmonization/) — Path 4 — Preliminary

- [rural-gap](./rural-gap/) — Path 4 — Preliminary

- [gwas-ancestry-multiplicity](./gwas-ancestry-multiplicity/) — Path 4 — Preliminary

- [lactation-evidence-ladder](./lactation-evidence-ladder/) — Path 5 — Preliminary

- [finasteride-query-artifact](./finasteride-query-artifact/) — Path 5 — Preliminary

- [cgm-identity-fragmentation](./cgm-identity-fragmentation/) — Path 5 — Preliminary

- [dietary-respondent-rd](./dietary-respondent-rd/) — Path 4 — Preliminary

- [sexual-identity-spanish-break](./sexual-identity-spanish-break/) — Path 4 — Preliminary

- [lasa-tall-man-pdp](./lasa-tall-man-pdp/) — Path 4 — Preliminary

- [ctgov-removed-countries](./ctgov-removed-countries/) — Path 5 — Preliminary

- [copd-prompt-ladder](./copd-prompt-ladder/) — Path 4 — Preliminary

- [falls-increased-risk-pool](./falls-increased-risk-pool/) — Path 2 — Preliminary

- [nwss-wval](./nwss-wval/) — Path 4 — Preliminary

- [lsss-monitor-first-band](./lsss-monitor-first-band/) — Path 4 — Preliminary

- [brfss-fmd-threshold](./brfss-fmd-threshold/) — Path 4 — Preliminary

- [diet-activity-documented-measured](./diet-activity-documented-measured/) — Path 4 — Preliminary

- [agq030-hay-fever-splice-uptake](./agq030-hay-fever-splice-uptake/) — Path 4 — Preliminary

- [ira-did-fragility](./ira-did-fragility/) — Path 4 — Preliminary

- [aqi-breakpoint-restatement](./aqi-breakpoint-restatement/) — Path 4 — Preliminary

- [medrxiv-linkage-decay](./medrxiv-linkage-decay/) — Path 4 — Preliminary

- [places-access2-county-crude](places-access2-county-crude/) (Preliminary) — one-release county crude anomaly in CDC PLACES uninsured estimates; cause not established, unweighted county means.

- [svi-zero-tie-percentile-floor](svi-zero-tie-percentile-floor/) (Preliminary) — sensitivity of SVI tract rankings to the documented zero-tie rule; counterfactual, not a correction.

8. [noaa-storm-events-join-deletion](noaa-storm-events-join-deletion/) — NOAA Storm Events three-file join: inner join to locations retains 21.4% of recorded deaths pooled over 13 sampled years 2007–2025; use-gate, not NOAA miscounting.

- [fertility-preservation-mandate-reach](./fertility-preservation-mandate-reach/) — Path 4 — Preliminary

- [ctgov-cluster-stepped-wedge-nofield](./ctgov-cluster-stepped-wedge-nofield/) — Path 4 — Preliminary

- [brfss-scd-wording-break](./brfss-scd-wording-break/) — Path 4 — Preliminary

## Before you quote anything

16 records are Settled and 147 are Preliminary, not peer-reviewed, and not
clinical guidance, and was produced with substantial AI
assistance directed by Tanmay Patil. Quote a number only
with its qualifiers (for session records, that includes
attended session, not assigned), cite the component record
rather than the synthesis bundle for any single-test
number — the bundle neither inherits nor confers status —
and carry the record's limits into the citation. Independent checking is welcomed and
should come before any citation or clinical use. Nothing
here is a basis to change test timing or ordering,
repeat-testing, referral, prescribing, or treatment, to
reschedule or skip a test, or to judge an individual
result: these are research records (16 Settled, 147 Preliminary; none peer-reviewed) of patterns in
public datasets and registries, not clinical guidance.

- [curcumin-meta-unit-audit](curcumin-meta-unit-audit/) — **Preliminary** unit-of-analysis audit for meta-analysis readers; fragility span, no efficacy verdict.


- [youth-acr-confirmation](youth-acr-confirmation/) — Preliminary. Among youth 6-19 with both samples, random-positive ACR>=30 was 13.33%, both-positive 1.98%, confirmation 14.88% vs 48.93% at age 50+ (chosen contrast). Not KDIGO persistence or CKD; qualitative phenomenon prior art, observed quantification is the claim.


- [urine-creatinine-correction-uptake](urine-creatinine-correction-uptake/) — Preliminary. 1/33 full primary + 1/33 partial stated urine correction; 2005-06 albuminuria 9.62% raw to 10.08% corrected (+0.457pp SE 0.126). Trend difference is not statistically significant; stated is not done.


- [nhanes-weight-identifiability](nhanes-weight-identifiability/) — Preliminary. Only 9/52 (17.3%) identifiably stated the correct weight; 25/52 generic, 11/52 none. Reporting audit only; generic/unstated does not prove wrong, and most papers predate Jan 2026 guidance.

- **Preliminary** [`qt-torsade-monitoring-language`](qt-torsade-monitoring-language/) — label-language census; read limits before quoting. Documents, not drugs.

- [cotinine-pool-composition](cotinine-pool-composition/) — Preliminary. Current cigarette smokers fell from 75.5% to 57.1% of the cotinine ≥10 ng/mL pool while nonsmokers rose 20.2% → 42.4% (unclassified 4.3% → 0.5%); source of most nonsmoker membership not identified. SMDANY derivation changed 2021–23 despite stale codebook text.

- [proxy-self-general-health](./proxy-self-general-health/) — Preliminary. Proxy vs self general-health discordance; neither respondent is a gold standard.

- [ige-panel-size-cliff](./ige-panel-size-cliff/) — Preliminary. IgE panel-size inflation; sensitization is not allergic disease.

- [`nonsystematic-ae`](nonsystematic-ae/) (Preliminary): registry harms-reporting structure — typed-denominator prevalence, descriptive contrast only.

- [pfas-nasem-tiers](pfas-nasem-tiers/) — Preliminary. NASEM summed-PFAS tiers, adults ≥20: ≥20 ng/mL 9.3%→2.6%, <2 2.1%→9.2%, middle ~88% both cycles; median 8.67→5.57 ng/mL. Fill-dependent low tier; no causal claim.

- [rdw-cutoff-transport](rdw-cutoff-transport/) — Preliminary. Claimed RDW>12.7% AUC 0.86 fails: origin AUC 0.633 sens 56.4% spec 64.7%; modern AUC 0.600 sens 91.8% spec 12.8% flagged 87.8%.

- [ada-2027-sglt2-at-risk](./ada-2027-sglt2-at-risk/) — Paths 2, 4 — Preliminary

- [`ipd-unresolved`](ipd-unresolved/) (Preliminary): registry IPD-sharing statements after results — ABSENT/UNDECIDED split, field-presence completeness with URL sensitivity.

- [`dmc-field-validity`](dmc-field-validity/) (Preliminary): why the registry DMC yes/no field cannot be read at face value — account conventions + selective non-entry.

- [`boxed-warning-discordance-decomposition`](boxed-warning-discordance-decomposition/) (Preliminary): when two labels for the same ingredient+route+form disagree about a boxed warning, most disagreement is document artifacts (stub labels, old-format field placement), with 8 real of 68 hand-validated. Documents and units, not drugs; discordance is not proof of noncompliance — read the decomposition before quoting raw 121/758.

- [`total-arsenic-reflex-speciation`](total-arsenic-reflex-speciation/) (Preliminary): NHANES adults n=4,765: reflex ≥10 triggers 31.34%, 97.7% toxic <35; total ≥35 n=508, 91.7% toxic <35 but 23.4% ≥20. No abstinence; analytic stratum not lab flag.

- [`stic-breakpoint-tables-retained`](stic-breakpoint-tables-retained/) (Preliminary): 179/2,664 (6.7%) marker-defined labels retain zone-diameter text; any-field sensitivity 184/2,810=6.5%. Not population noncompliance.

- [`chapman-shaoxing-qtc-bazett-provenance`](chapman-shaoxing-qtc-bazett-provenance/) (Preliminary): Bazett within 2ms 100%; adults prolonged 21.7% vs 8.7% Fridericia, restricted 12.7% vs 6.0%. Cohort prevalence not generalisable.

- [`whtr-vs-waist-measure-choice`](whtr-vs-waist-measure-choice/) (Preliminary): Preliminary. Band WHtR+ 94.2% vs waist+ 55.5%; flip shares hypothetical single-measure implementation; intermediate metabolic burden, no equivalence claim.

- [`ckm-gates`](ckm-gates/) (Preliminary): Preliminary. Both-halves threshold table, corrected cohort, ADA-2027 narrowing with diagnosed count; biomarker sorting is not incident-HF validation.

- [`ra-dmard-concordance`](ra-dmard-concordance/) (Preliminary): RA label 4.13%, DMARD concordance 10.31% vs OA 1.12%, concordant core 0.43%; concordant ≠ confirmed, non-use ≠ false RA; 2011 code-flip trap quantified.

- [`pir-missingness-drift`](pir-missingness-drift/) (Preliminary): PIR missing 12.40%→3.93% trough→17.87% (MEC 13.78%), selected; IPW modest MAR-conditional, worst-case gradient bounds 41.1pp not sign-identified; public decomposition lost in P_DEMO/DEMO_L.

- [`brugada-label-revision`](brugada-label-revision/) (Preliminary): 86/287 (30.0%) records labelled control in v1 are labelled case in v2 on waveform/header files independently verified byte-identical across versions (726/726 hashes; 363 records, 359 unique waveforms, deduplicated 85/284 = 29.9%); 93/363 codes changed. Label revision, not diagnostic error or accuracy; "verified" is the depositors' description of v2; joined quantification is the search-bounded addition. Preliminary, not peer reviewed, no priority claim.

- [`nhsn-reporting-regimes`](nhsn-reporting-regimes/) (Preliminary): Headline rate divides reporting-hospitals-only admissions by full jurisdiction population: USA COVID-19 voluntary-period median reporting 34.3% (median rescale uplift +191.6%, a sensitivity scenario) vs 92.8%/90.7% mandated; Nov 2024 boundary (4-week medians) headline 0.77 → 2.35 per 100,000 while admissions/reporting hospital fell 1.64 → 1.48. Quantifies a CDC-flagged caveat, not a discovery; rescale is not a corrected rate. Preliminary, not peer reviewed, no priority claim.

- [`aldosteronism-screening-discordance`](aldosteronism-screening-discordance/) (Preliminary): Preliminary. Diagnosed-only range 13.3% [10.4-16.1] to 51.1% [48.6-53.5] after OSA symptom proxy; 71.6% outside Class 1 alone; upper bounds (adrenal/family-history unobservable); gate flag is not a screening recommendation.

- [`lung-screening-heaping`](lung-screening-heaping/) (Preliminary): Preliminary. Exactly 20/day 28.0% NHANES 2013-18 / 29.8% BRFSS vs ~0% neighbours; exact-15 quitters 5.8% of eligible; fragile band 18.8%/21.9%/17.3% pooled (bar failure disclosed); flips are perturbation sensitivity; ACS count already published.

- [`mandated-excipient-warnings`](mandated-excipient-warnings/) (Preliminary): mandated excipient warnings — tartrazine SPL-genuine absence 17/110 (15.5%) vs sulfite route-present 6/245 (2.4%), phenylalanine placement contrast 2/171 absent anywhere. Documents, not drugs; SPL absence is not proof of regulatory error.

- [`supplement-assigned-labels`](supplement-assigned-labels/) (Preliminary): Preliminary. Supplement-only denominator; reasonable/default 28.9% of users, no-match 4.1%; nutrient shares and UL dependence with qualifiers; report share replicates NCHS whitepaper.

- [`hrsa-presence-capacity`](hrsa-presence-capacity/) (Preliminary): Preliminary. Full-tier definition used for both site share and 135 thin CHR counties; UDS 2024 volume disclosed with UDS 2025 now public; no disparity claim.

- [`isp-ecg-renumbering`](isp-ecg-renumbering/) (Preliminary): 432/475 (90.9%) renumbered under same split+file_name, 475/475 exact v1 match; undocumented in version descriptions, latest-version currency unresolved; CC BY-ND aggregates only.

- [`birthing-friendly-descriptive`](birthing-friendly-descriptive/) (Preliminary): 97.7% Yes (2,242/53); designated Bottom share 26.3% vs 25.3% base; descriptive only, no safety claim either direction; Bonheur 2025 credited.

- [`retracted-rct-citation-coding`](retracted-rct-citation-coding/) (Preliminary): Preliminary. Second-coded pooled set; knowability split 13 after / 14 before / 2 unknown among 29 pooled; bounds 11.4-53.5% over 114 pairs; no corrected estimates or intent claim.

- [`ctgov-denominator-exceeds-started`](ctgov-denominator-exceeds-started/) (Preliminary): Preliminary. Census 38,080 eligible; 801 (2.10%) after overlap-title exclusion; taxonomy n=80 second-coded; excess is not error or non-compliance.

- [`monofilament-one-site-share`](monofilament-one-site-share/) (Preliminary): NHANES 1999–2004 age ≥40: ≥1-site insensate 13.15% vs ≥2 sites 6.20% (2.12×); exactly-1-site is 52.89% (SE 1.80; 95% CI 49.4–56.4%, includes 50%) of positives — about half, not a proven majority. Census: 30/34 plain stated ≥1 primary (32/34 incl. bilateral/implied), ≥2 sensitivity 1/34, one coder, second coder owed. No gold standard; exactly-1 is intermediate, not noise.

- [`ogtt-draw-timing`](ogtt-draw-timing/) (Preliminary): NHANES 2007–2016: mean draw 111.38 min, 88.49% before 120 min (n=9,331); adjusted slope −3.30 mg/dL per +10 min (SE 0.59, n=9,265), adjustment-dependent (unadjusted −1.41); model-standardised ≥140 ≈18.8–19.7% / ≥200 ≈4.7–5.0%, ranges not single points. Observational, not re-measurement, not clinical guidance.

- [taste-order-label](taste-order-label/) — Preliminary. Weak-salt failure 19.7% last vs 3.5% first (+16.2 pp); any-of-3 label 33.5% vs 21.8%, quinine-only label invariant. Completers, single cycle.

- [`ctgov-actual-start-date-heaping`](ctgov-actual-start-date-heaping/) (Preliminary): Full ClinicalTrials.gov census (618,020 records, snapshot 2026-12-30): 21.14% of interventional ACTUAL day-precision start dates fall on day 1 (55,099/260,630), 6.43x the month-length-adjusted uniform benchmark (3.29%); excess is baseline-dependent (14.1-18.5pp) and is not a placeholder count. Month-only ACTUAL entry collapses for start years >=2018 coincident with the day-required rule (timing only, no causal claim). Crude sponsor-class rates differ (OTHER 25.64%, INDUSTRY 7.01%, NIH 4.12%; era-standardized similar) with phase/status standardization pending - no sponsor ranking. Flip-risk zone 2.01% (first-posted clock) is a zone of possible ordering flips, not observed misclassification. Heaping is a property of the recorded distribution; no individual date is called erroneous.

- [`sexual-identity-spanish-break`](sexual-identity-spanish-break/) (Preliminary): NHANES age 18-59 identity respondents: Spanish-ACASI nonspecific 6.19% (pooled 2009-14, n=1,255) to 30.39% (2015-16, n=441), +24.20pp, driven by I-dont-know-the-answer; English-ACASI flat 1.62% to 2.14%; Asian-language uncertain also jumped. Pattern consistent with would-be-straight respondents not mapping onto revised wording (bundle change, mechanism not identified; qualitative problem credited to Miller & Ryan 2011, Michaels 2017, NORC 2016, NSFG experiment). Pooling census: 2/8 substantive acknowledgement, 0/8 language handling (codable sample). Preliminary, AI-assisted, not peer-reviewed.

- [recumbent-standing-gap](recumbent-standing-gap/) — Preliminary. Paired gap ~0.9 cm through 2013–14, ~1.35 cm 2015–18, 1.64 cm 2021–23 (n=197) vs WHO 0.7 cm; BMI label sensitivity era-dependent. Mechanism inseparable.

- [audiometry-retest-capture](audiometry-retest-capture/) — Preliminary. 55.7% of 3,456 reconstructed crossover triggers captured (61.1% complete exams); substitution impact ≤0.14 pp. Completeness, not prevalence error.

- [ctgov-major-qc-first-posting](ctgov-major-qc-first-posting/) — Preliminary. 5,820/7,881 = 73.85% of MCP-procedure-eligible ACT-like results submissions (ACT-like reconstructed from public fields, not an NLM determination; study start on or after 2017-01-18; first results submitted 2020-2023; QC-concluded) were first posted publicly with major QC comments before QC review concluded; 74.87% including still-pending submissions (proxy-based lower bound); median public-with-comments duration 49 days among QC-concluded records. Major comments concern the submitted results record, not trial quality, validity, or legal compliance; sponsor-class shares are descriptive and composition-unadjusted, not a ranking; the submission-year rise (65.85% in 2020 to 78.26% in 2023) is descriptive only, cause unidentified.

- [cervical-hpv-interval](cervical-hpv-interval/) — Preliminary. Self-collected hrHPV repeat interval q3y (ACS 2025, Enduring Consensus 2025, ACOG 2026 conditional) vs q5y (USPSTF Dec 2024 draft, not final; HRSA/WPSI by framework placement, effective plan years 2027, with a not-more-than-once-every-3-years floor so q3y is within covered frequency) implies 1.67x steady-state annual test volume. Hysterectomy-excluded pool women 30-65 = 63.8M (SE 4.3M, NHANES Aug 2021-Aug 2023); 100%-uptake ceiling 12.8M/yr q5y vs 21.3M/yr q3y, difference +8.5M/yr (+67%, ceiling only, not a forecast); realistic-share scenarios +0.6/+1.6/+2.4M/yr at 10/25/37.4% self-collection share (illustrative, mixed denominators stated). Payer criteria found are q5y or silent (documents, not covered lives). Not a safety claim; neither interval recommended here.

- [`colchicine-label-pool`](colchicine-label-pool/) (Preliminary): Preliminary. Potential pools only, not eligible/prescribed/covered/benefit; >=2/101.0M maximum sensitivity only; payer census documents not covered lives.

- [`chemistry-analyzer-splice`](chemistry-analyzer-splice/) (Preliminary): NHANES 2017 chemistry-analyzer splice — stated CDC bridging adjustment 1/20 codable papers, no stated handling 15/20; adult AST>40 sign disagreement unadjusted vs adjusted. Convenience census; not corrected prevalence.

- [dpq-mode-break-uptake](dpq-mode-break-uptake/) — Preliminary. 9/16 codable items naive-unstated (56.3% floor; 9/12 = 75.0% classifiable), 3 acknowledged-only (top outlets bury it in Methods/supplement), 0 harmonised, 4 abstract-only not counted as misuse; PHQ-9 >=10 age 18+ 8.54% (2017-Mar 2020) -> 12.64% (Aug 2021-Aug 2023). Non-identification inseparable: mode, pandemic period, response collapse and eligibility changed together; no causal mode or pandemic effect claimed. Targeted census, not field-wide rate.

- [cephalosporin-10pct-persistence](cephalosporin-10pct-persistence/) — Preliminary. 312/388 US prescription cephalosporin label documents (SPLs effective 2024-01-01 to 2026-12-30, openFDA snapshot 2026-12-30) carry the 'up to 10%' penicillin cross-hypersensitivity sentence, but the split is by ingredient template: 9/19 ingredients at 100% of documents, 2 partial, 8 at 0% with hypersensitivity caution retained and no number; no document states an alternative figure and none is silent. Dissimilar/unique-R1 carriers 119/121 documents (original-packager 54/56); identical-R1 aminocephalosporins 190/190, where the critique is the undifferentiated 'history of' framing, not the number alone. Documents, not drugs, prescriptions, or patients (cephalexin alone 140/388 documents); presence is not proof of regulatory error or noncompliance, absence of the number with caution retained is not a safety gap; zeros are 2024-floor-bound (older cefuroxime/ceftriaxone documents carry the figure). Not clinical guidance.

- [`brfss-missing-state-pooled-trend-artifact`](brfss-missing-state-pooled-trend-artifact/) (Preliminary): Preliminary. Median artifact 0.209 pp, max 2.890 pp, 4/25 sign flips at >0.05 pp both; episodic/California-driven, pooled crude only, state-median insulated; DNPAO match numeric only. Independent rerun exact.

- [`circor-age-group-version-revision`](circor-age-group-version-revision/) (Preliminary): Preliminary. 73/942 age groups changed, Young Adult 7 to 0 in training set, other columns identical; released in Challenge hiatus, age unitemised in notes; not error/concealment. Independent rerun exact.

- [`alzheimer-bbm-gate`](alzheimer-bbm-gate/) (Preliminary): Preliminary dated census quantifying payer-document divergence; documents/families not covered lives, investigational not a denial rate, enrollment-proxy sensitivity only. AI-assisted, not peer reviewed.

- [ht-boxed-warning-lag](ht-boxed-warning-lag/) — Preliminary. 153/179 labels in a defined openFDA frame (85.5%, retrieved 2026-12-30) still contain 'probable dementia' in boxed_warning; vaginal 34/35, original-packager 63/86 (73.3%) vs repackager 90/93 (96.8%), original oral with application 21/21 (frame-selected: frame contains none of FDA's four clean oral named products, no progesterone-alone labels, no oral Premarin — do not quote oral figures as oral HT generally). MenoCost's daily denominator census already publishes the lag (60/82 excl. repackagers, 198/229 incl.); residue here is reproducible code/aggregates, packager/era/application/dedup splits, relocation anatomy, and DailyMed hand-validation. Lag is not noncompliance; labels, not products/prescriptions/patients; not clinical guidance.

- [cms-clia-registry-currency](cms-clia-registry-currency/) — Preliminary. In the CMS Q3 2026 file as published (quarter-end 2026-09-30), 918/299,345 active-coded records (0.31%) had expiration dates before quarter-end, 722 of them <=30 days past (lag-compatible majority; never quote 918 bare). Residue: 134 (0.045%) >90 days past, 47 >365, 22 >730; tail declined slowly 170/150/136/134 across four quarters; Compliance >90-day rate 56/15,237 (0.37%) about 15x Waiver 59/244,230 (0.024%), Registration highest 8/2,023 (0.40%); 16,144 (5.4%) published term >2y+31d (field semantics). QCOR hand-validation n=34 on 2026-12-30: 12 still expired, 8 already renewed, 14 gone — do not describe 134 as currently expired. Currency as published is not evidence of illegal testing or patient harm, and active-coded is not operating; QCOR is authoritative per laboratory.

- [ctgov-p-only-analyses](ctgov-p-only-analyses/) — Preliminary. 50,001/145,564 (34.35%) of p-bearing analysis rows report neither an effect estimate nor a CI in the row (clean-broad 28.25%; 13.81% of trials have at least one such row; rows cluster within trials). P-only is expressly permitted for applicable clinical trials' primary/secondary required analyses under 42 CFR 11.48, in a broader census universe — a completeness/reader-burden gap, not evidence of non-compliance and not a sponsor quality ranking (standardized OTHER 49.21% vs INDUSTRY 23.52%, descriptive only, NA-phase parity). Most missing estimates are approximately reconstructible from arm data; exact rebuilds are a minority.

- [`nwss-wval`](nwss-wval/) (Preliminary): CDC NWSS open site-level file (atcp-73re, 603,133 site-weeks, 2022-2026, vintage 2026-12-29): influenza A / RSV WVAL is exactly 1.0 in 57.2% / 59.1% of pooled site-weeks (2026: 62.5% / 65.3%; not a hard floor), pinning the all-sites weekly median (not CDC's jurisdictional median) at 1.0 in ~2/3 of weeks since 2024, while the tail reaches 2.66e21 (RSV; 1.66e12 in the most recent week), so arithmetic/population-weighted means are unreadable as activity levels in tail weeks (weekly mean/median p90 61.1x flu / 32.4x RSV / 1.8x SARS-CoV-2 since 2024; state-week mean-vs-median category discordance 19.0%/32.6%/34.3%, of which >=2 categories 4.7%/12.3%/2.1% with SARS-CoV-2 as skew control). CDC's own median/category levels are not distorted (thresholds reproduce 603,133/603,133) - downstream re-use hazard only; live dashboards already guard the floor (FluFollower) and one state publishes a weighted average (Rhode Island, no distortion claimed); quantification, not discovery. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: nhsn-reporting-regimes (Preliminary; status does not transfer).

- [`brfss-fmd-threshold`](brfss-fmd-threshold/) (Preliminary): BRFSS pooled 2022-2024 (n=1,286,331 valid MENTHLTH; replication 2011-2024, n=6,127,447; design-weighted, Taylor SEs): frequent mental distress (>=14 mentally unhealthy days/30) is mostly three answers - {15, 20, 30} = 83.10% of survey-weighted FMD (SE 0.19pp), exactly 30 = 43.26% (SE 0.25); the 14-day cutoff sits in a valley (p14 0.81% vs p15 3.78%), so 14-vs-15 stability is largely mechanical (5.2% relative). Disparity headlines swing with threshold, direction flipping by grouping (crude ratios): education 1.37 (>=6d) to 2.48 (=30d), swing 1.80; income 2.50 to 5.53, swing 2.21 [2.03-2.40] conditional on reporting income (~1 in 5 no valid income group); age swing 0.61x opposite; sex 0.95x near-flat; swing partly algebra, sign flip is the finding. Heaping and the >=6 cutoff are prior art, credited; exactly-30 may be a real ceiling, no cutoff is the true one - report >=6/>=14/=30 side by side. Survey indicator, not a diagnosis. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: lung-screening-heaping, long-covid-harmonization (Preliminary; status does not transfer).

- [leipzig-chd-ecg-concentration](leipzig-chd-ecg-concentration/) — Preliminary. In Leipzig Heart Center ECG-Database v1.0.0 (39 patients, 113,924 annotated beats), the top 5 patients — all children — contribute 61.5% of beats and 61.2% of recording time (effective patient count 12.0/39 by beats; top 5 are 72.8% of child beats); child/adult cohort is perfectly confounded with diagnosis family (SVT vs TOF), 9 of 13 beat labels with >=500 beats are child-only, and 95.3% of child beats sit in child-only labels (80.5% of all beats; 17 of 25 labels). In a structured census of early citing/using works (9 listed, 2 split-codable, no prevalence claim), the one codable classification study split by 2-second window and now states explicitly this was not subject-independent and may be optimistic (Chen et al. v1 already warned qualitatively about category concentration); one preprint split by patient in its cross-patient arm. Header durations total 1,107.02 min vs 1,075.85 claimed; child channel counts 18/19/20, not uniformly 19. Concentration/confounding is not dataset-invalid and nothing here is clinical guidance; unstated split is not misuse.

- [maude-jan1-event-date-heap](maude-jan1-event-date-heap/) — Preliminary. In openFDA device/event (MAUDE, snapshot last_updated 2026-12-09), date_of_event heaps on Jan 1 every year 2015-2025: 0.80-1.69% of dated records, 2.56-5.63x the median day (pooled 189,661/17,378,935 = 1.09%); only date_of_event heaps on Jan 1 (received/report/manufacturer fields 0.01-0.60x). The Jan-1 slice is disproportionately death-coded (1.732% vs 0.595% pooled) and long-lag (median lag 259d vs 28d for Jun 15), but product-code standardization shows the death-coded enrichment is compositional at the Jan-1 mix (expected 3,280 vs 3,284 observed, ratio 1.00; MH OR 1.03) — within product code Jan-1 records are not generally more death-coded, and this is not a device/manufacturer safety ranking. Heap is not fabrication; MAUDE cannot support incidence or causality. Full-text census: 0/3 stated event-date users in a convenience census mention heap handling.

- [single-dose-vial-discard-statement](single-dose-vial-discard-statement/) — Preliminary. 191/1,923 (9.9%) Rx original-packager label documents eff. 2024-2026 presenting a single-dose vial carry no discard/single-use instruction in core fields, MedGuide, or PDP transcription (whole-label floor 9.0%; SDV-only 9.1%). Discordance with FDA Oct 2018 nonbinding guidance only, not noncompliance. Documents, not drugs/vials/patients; carton-image spot-check owed. Not clinical guidance.

- [sulfonamide-cross-allergy-discordance](sulfonamide-cross-allergy-discordance/) — Preliminary. Deduped census eff. 2024-2026, original-packager stratum: loop diuretics furosemide 24/33 and bumetanide 22/23 warn while torsemide 0/5 is silent; celecoxib 31/31 and acetazolamide 33/33 contraindication-grade vs sumatriptan 0/29 silent. Updates Ghimire 2013, not a discovery claim. Documents, not drugs/patients; thin denominators flagged; SCAR carve-out, allergist adjudication owed. Not clinical guidance, no rechallenge advice.

- [ctgov-multicenter-title-locations](ctgov-multicenter-title-locations/) — Preliminary. 1,289/4,511 (28.57%) of completed interventional trials starting 2020-2025 with a multicenter title (four captured spellings) list ≤1 location at the 2026-12-30 snapshot; multicenter-titled trials are 6.05% of the completed population and the flagged 1,289 are 1.73% of it, so the conditional denominator must travel with the headline. Discordance between two record fields only — it does not show which field is wrong (title overclaim vs location-list under-listing unresolved; two independent hand codings n=150 each found explicit multiple-site text in 15.07% weighted / 16.00% of sampled flagged records, a floor not a bound). Concentrated without posted results (37.29% vs 6.94% with results; association, confounded). Never false multicenter claims, non-compliance, or sponsor misconduct. Independent rerun exact; attacker 20.5/30.

- [lactose-galactose-warning](lactose-galactose-warning/) — Preliminary. Among 2,864 modern (effective 2024-2026) original-packager US prescription oral label documents whose description lists lactose (lactulose-active excluded; documents, not drugs or patients), 38 (1.3%) mention galactose in warnings/contraindications/precautions and 18 (0.6%, hand-adjudicated) state a lactose amount. For the rare hereditary conditions the EU annex names at zero threshold (galactose intolerance, total lactase deficiency, glucose-galactose malabsorption; not common lactose intolerance), US labeling usually neither warns nor states the dose. No US mandate found (search-bounded; >5 g/day antacid milk-allergy statement excepted), so absence is not noncompliance. No metabolic adjudication has been done; clinical significance at real doses is unjudged.

- [`aqi-breakpoint-restatement`](aqi-breakpoint-restatement/) (Preliminary): 15.08% of 177,542 monitored PM2.5 county-days in 2019 (15.97% of 200,832 in 2023) change AQI category under EPA's documented 2024 breakpoints applied to history; 18.66%/18.74% of population-weighted person-days. Documented mechanism, labels not concentrations, orange USG boundary unmoved, monitored counties only; four-pollutant variant 12.79%/13.39% on PM county-days. Not an EPA-error or air-quality-trend claim.

- [polysorbate-vaccine-own-naming](polysorbate-vaccine-own-naming/) — Preliminary. In a DailyMed name-search frame of 57 original-packager US vaccine label documents (54 brands; documents, not doses or patients), the 25 polysorbate-containing documents never name polysorbate in Contraindications/Warnings/Precautions (0/25) - but 22/25 carry generic any-component allergy language in those sections and 22/25 state the polysorbate amount elsewhere, while yeast (5/25) and neomycin (4/25) are own-named in the same sections. Against EU zero-threshold parenteral policy text (2024 annex entry, phased implementation) this is a naming-placement asymmetry only: no US own-naming mandate found (search-bounded; 21 CFR 610.61 can be met via the enclosed circular), so it is not noncompliance. No allergist adjudication has been done.

- [`epa-sdwis-join-multiplicity`](epa-sdwis-join-multiplicity/) (Preliminary): Preliminary. 15,550,611 rows vs 5,417,898 unique violations, naive 2.87x; blank-ID enforcement-only rows 1,005,694; state factors 1.18-5.25x. Join artifact, not EPA miscounting. Independent rerun exact.

- [`wuenic-mcv-dropout`](wuenic-mcv-dropout/) (Preliminary): Preliminary. MCV2>MCV1 in 212/1,771 country-years (12.0%, 6.0% of births), 27.6% where MCV2 scheduled age 6+. Artifact, not coverage error; Peck/Yilmaz own mechanism. Independent rerun exact.

- [paq-domain-format-splice](paq-domain-format-splice/) — Preliminary. NHANES adult activity changed construct Aug 2021–Aug 2023 (GPAQ work+transport+leisure, typical week, ≥10-min bouts → leisure-only NHIS-style frequency×minutes, no bout rule). Meeting ≥150 moderate-equivalent min/week, adults ≥18, interview-weighted: all-domain 2017–18 67.39% (n=5,804) → leisure-only new-format 2021–23 54.75% (n=8,031) is a naive −12.64pp splice, while leisure-restricted both eras 38.11% (n=5,846) → 54.75% is +16.64pp and format-inconsistent; neither contrast estimates true behaviour change — the trend sign is construct-chosen. Search-derived census of papers pooling across the break: 21 codable, 16 classifiable, naive 7/16 = 43.8% of classifiable (33.3% of codable), harmonised 7, acknowledged-only 2, unstated 5 (unstated ≠ misuse); original 16 second-coded 15/16 agreement. Independent fresh-CDC rerun exact pre-2021, headline under missing-excluded handling; reproduce FULL. Attacker 20/30 conditional. No first/priority claim; Whitfield/NHIS/Kaggle prior art credited.

- [arthritis-type-code-swap](arthritis-type-code-swap/) — Preliminary. NHANES arthritis type reversed codes in 2011 (pre-2011 1=RA/2=OA; 2011+ 1=OA/2=RA, order flip and longer OA label bundled). Naive code-1 adult share 3.85% (2009–10) → 11.34% (2011–12) is manufactured; harmonised RA flat 3.85% → 3.62%; harmonised OA age-adjusted 9.26% → 12.03% as don't-know falls 8.40% → 5.90%, so OA change is bounded +0.27 to +2.77pp, not a point trend. Census of 32 codable papers pooling across 2011: stated definitions naive 15, harmonised 1, acknowledged-only 2, unstated 14 — 15/16 classifiable (93.8%) naive as stated in a variable-naming-enriched frame, not misuse prevalence, unstated ≠ misuse. Signature audit of the 15 naive-stated papers: 1 proven implemented swap (exact count match), 5 lean swap including one 3-paper duplicate cohort, 5 strong correct, 2 lean correct, 2 indeterminate — implemented range 1–6/15 papers, correct majority, harm minority but real. Dual-coding 32/32 (blind imperfect, disclosed); fresh-download rerun MATCH headline cells. Attacker 22/30 with evidenced flips. No discovery claim; CDC footnote/Foster/Fu prior art credited.

- [ctgov-outcome-tier-not-posted](ctgov-outcome-tier-not-posted/) — Preliminary. Headline is the stale secondary leg: 3,984 NOT_POSTED secondary outcomes (0.90% of 441,049 secondary outcomes, 34.5% of secondary shells, 1,078 trials = 1.40%) in completed trials with results first posted pre-2024 and no anticipated posting date. Tier shell rates: primary 341/174,881 = 0.20%, secondary 11,541/441,049 = 2.62%, other pre-specified 7,763/28,954 = 26.81% (optional reporting, context only). Legs A+C+D+D2 = 52.4% are prestated-rule exclusions. Hand-coding of the 4,405 completed/pre-2024 stale pool (including dated shells, not leg E alone): unexplained 146/160 = 91.3%, second-coder replication 110/120 = 91.7%. NOT_POSTED does not show suppression, non-compliance, switching, or never-collected; applicability not determined, no compliance rate follows. Independent fresh-download rerun MATCH exact headline cells; attacker 20/30 headline-conditional. No first/priority claim; PRS operational use credited.

- [statin-pregnancy-contraindication-persistence](statin-pregnancy-contraindication-persistence/) — Preliminary. 195/747 single-ingredient statin label documents (openFDA snapshot 2026-12-29; 195/743 content-bearing) still list pregnancy in Contraindications ~5.5 years after FDA *requested* removal (2021-07-20, no deadline stated in the Drug Safety Communication; FDA still advises most pregnant patients to stop) — label-text persistence, never noncompliance: 184/195 are structurally repackager/relabeler documents (11 original-packager; 37 normalized whole-Contraindications texts; 35 ANDA numbers), and lovastatin tablets (55/55 documents, 70/70 NDC-listed product rows) and fluvastatin capsules (7/7, 9/9) have no updated immediate-release document in the census, while extended-release counterparts updated (Altoprev ER marketing ended 2025-11-30). "Listed" = NDC-Directory-listed 2026-12-30, not dispensing volume.

- [step-therapy-exception-denials](step-therapy-exception-denials/) — Preliminary. Virginia HD10 2026 executive summary (2023-2025 pooled, exact denominator not stated, >100,000 requests): 33,722 denied, about 31% across surveyed specialties; 1,473 appealed (4.37% of denied), 750 reversed (50.9% of appeals). Massachusetts DRAFT Oct 2026 (accepted as final Oct 9 but still labeled DRAFT; 14 carriers, non-uniform definition): 2024 22,240/64,972 not authorized (34.2%), appeals 5.7%; 2025 39,586/111,148 (35.6%), appeals 11.0%, 42.8% medical/surgical authorized on appeal as reported. Combined count only with period decomposition (VA 2023-2025 + MA 2024 + MA 2025 = 95,548 denied/not-authorized requests); no pooled rate, requests not patients, state-regulated fully-insured only (Virginia scope inference), replication directional only. Coded 21-state subset (11 template families; California may-include, Connecticut boundary, some codings unresolved): annual exception reporting coded yes only Kentucky and Massachusetts; Virginia was a one-off data call; no third denominated state aggregate found 2026-12-30. Aggregates cannot prove statutory non-compliance (no denial-reason/timeliness coding). Independent rerun MATCH; attacker 20/30 conditional at documents-not-lives cap. Audit/synthesis, no discovery claim; regulators and Aimed Alliance credited.

- [vaccine-syncope-observation](vaccine-syncope-observation/) — Preliminary. Three-document divergence, Preliminary, US only, 2026-12-30 snapshot: marketed-sensitivity label documents named syncope 55/72 (47 warnings-template, 8 postmarketing-only) but timed 15-minute observation instruction 1/72 (Gardasil 9, FDA-requested Merck text 2009); 54/55 named without timed, most carrying untimed 'procedures should be in place' template (10 labeler names — template effective-n, not independent omissions). Adolescent platform 9/9 named, 1/9 timed; broad youth sensitivity 27/29, 1/29. Current VISs 28/34 faint-named, 0/34 timed (present through 2018 editions, absent 2019 onward checked). Immunize.org standing-order templates checked 8/8 carry timed sentence verbatim. ACIP 'should consider' external standard, CDC guidance quoted separately, no generally applicable FDA mandate found; absence is not noncompliance or harm; documents are not practice. Independent rerun MATCH; attacker 20/30 after evidenced flip conditions (documents-only ceiling). No first/discovery claim; 2009 only-HPV-label prior art credited.

- [ctgov-lead-sponsor-name-fragmentation](ctgov-lead-sponsor-name-fragmentation/) — Preliminary. All-time raw-name grouping splits the Novartis corporate group ("Novartis Pharmaceuticals" 2,735 + "Novartis" 714 = 3,449 named-fragment subtotal, largest fragment 79.3% of that subtotal and at most 75.0% of the 3,646 search universe) because ClinicalTrials.gov has no public registry/AACT sponsor entity identifier (name + agency class only; canonical IDs are proprietary downstream) — historical scope inseparable: fragment share 51.8% of dated starts before 2010, 2.1% in 2024, 0% in 2025–26, within-2024 control flat (8,562 raw vs about 8,552–8,556 normalized distinct names, industry top-12 identical), known/vendor-solved problem, subsidiary/historical rollups are labelled analyst choices in a sensitivity table (never same-legal-entity claims), 53,398 distinct raw names is context (mostly legitimately distinct sponsors), and the live consequence is a disclosed-design blog league table splitting the two Novartis names (ConductScience ranks 5/13 by total trials).

- [alternative-funding-program-erisa-split](alternative-funding-program-erisa-split/) — Preliminary. Preliminary, 2026-12-30, documents and employer counts are not covered lives: enacted alter-terms prohibitions in Indiana (PBM-only, IC 27-1-24.5-27.7(e)), Maryland (terminates 2029-07-01), and New Jersey (self-insured excluded) — none names AFPs, scopes differ — plus Texas AG advisory KP-0555 (non-ERISA, assumed facts) constrain AFP-style coverage alteration only in state-regulated insurance/PBM conduct, not self-funded ERISA plan design (67% of covered workers in self-funded plans, worker share not lives). Vanderbilt receipt, two unreconciled variants never averaged or ranged: cohort 260/500 access 83% vs 95%, median 32 vs 8 days (trade-press); poster 299/547 access 86% vs 97%, median 33 vs 9 days; association not causation, no adjusted estimates, not peer-reviewed full text. AFP exposure in lives unknown; 8-14M figures are illustrative scenarios, not bounds. Attacker 20/30 conditional (documents/respondents-not-lives cap); claims fixes applied in publish lane including Indiana/Maryland enacted-text correction. No first/discovery claim; mechanism, receipt, and state census prior art credited.

- [physionet-records-index-integrity](physionet-records-index-integrity/) — Preliminary. 149 of 324 API dua=false latest-version projects ship top-level RECORDS (339,086 entries, 2026-12-30): 15,421 duplicate-extra entries in 3 projects (grabmyo lists all 15,351 records twice) and 6,489 hard-unresolved entries in 8 projects excluding the credited PTB-XL fused line (6,490/9 incl.); most hard entries have a shipped counterpart under a different path, at least 140 have none. Index integrity only — not data invalidity, no priority claim.

- [esc-2024-bp-labels-us-nhanes](esc-2024-bp-labels-us-nhanes/) — Preliminary. NHANES 2021-2023 adults 20+, single-visit BP: ESC 2024 elevated 57.24%, US-normal-but-ESC-elevated slice 20.59pp, drug-consideration single-visit scenario range 2.30-15.65pp (before confirmation/lifestyle) - a label census, not treatment need or hypertension prevalence.

- [cdc-cdi-snapshot-splice](cdc-cdi-snapshot-splice/) — Preliminary. Snapshot splice, Preliminary, 2026-12-30 retrieval: CDC CDI table hksd-2xuw (398,793 rows, 108 questions/19 topics in-table; CDC descriptions conflict at 115 indicators and 113 measures/21 topics, unresolved) contains a different indicator set each year — 2015-2017 only 7 cancer questions/1 topic, 2019 85 questions/18 topics, 2023 48 questions/14 topics with no NVSS-source rows (also absent 2015-2018); missing values (null DataValue) 16.4% to 35.1%; OVERALL stratum only 9.6% of rows. All-rows year averages/state rankings are confounded by which indicators were loaded, in unknown proportion (no decomposition run) — not a health-change estimate. Not a CDC error claim: source cycles explain the splice and CDC 2024 refresh paper warns to exercise caution comparing same-indicator estimates over time, but no per-year universe table is published. Uptake census 9 codable public re-uses (convenience sample, older extracts/vintages): naive pooling 3/9, restrict 6/9 (one restrict item no recorded URL; dropping it 3/8); unstated uncodable, not misuse. Independent fresh rerun MATCH exact; attacker 21/30 conditional. No priority claim.

- [heart-stroke-atlas-county-rate-availability](heart-stroke-atlas-county-rate-availability/) — Preliminary. CDC Atlas 2022-24, adults 35+, 3,142 counties (50+DC): heart county rate exists for 99.4% of counties (White) vs 3.1% (NHPI), but all-age population coverage (matched 50+DC counties, territories excluded) is >=97% for Black/Hispanic/Asian vs 61.1% NHPI / 75.2% AIAN - an availability census, not a mortality disparity.

- [benzoyl-peroxide-otc-hypersensitivity](benzoyl-peroxide-otc-hypersensitivity/) — Preliminary. Monograph-text lag, not manufacturer noncompliance: OTC benzoyl peroxide documents (eff. 2024-2026, original packager, 2026-12-30) allergic 6/174 (only 2 serious-symptom), hypersensitivity 0/174, optional FDA-encouraged sensitivity-test 31/174; salicylic companion same pattern (15/612, 0/612, 86/612); DailyMed relocation rescue 0/40; trigger ingredient undetermined; documents not patients.

- [hctz-nmsc-label-lag](hctz-nmsc-label-lag/) — Preliminary. NMSC language absent 6/119 (5.0%) content-bearing original-packager Rx oral HCTZ documents (eff. 2024-2026, 2026-12-30): metoprolol tartrate/HCTZ 4/4 absent (one template family, 4 manufacturers/ANDAs), losartan/HCTZ 1/14, single-agent 1/16, bisoprolol/HCTZ 0/8; DailyMed rescue 0/6; absence not proof of noncompliance (per-ANDA records not retrievable); documents not patients.

- [levothyroxine-biotin-lag](levothyroxine-biotin-lag/) — Preliminary. Preliminary: biotin stop-before-thyroid-testing instruction (Synthroid NDA-021402 SUPPL-38, 2024-02-20) present in 6/17 oral levothyroxine label documents — ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral brands in frame 0/5 (0/3 sponsors), Synthroid 1/1; 5/13 distinct applications. DailyMed full-SPL rescue 0/11 absent; all listed/finished, listed is not dispensing. Sensitivities: Levo-T SUPPL-28 approved 2026-05-04 reclassification 7/17; discontinued-ANDA exclusion 5/16. Documents are not products, prescriptions, or patients; absence is not noncompliance — no FDA class-wide deadline retrieved, other brands hold own NDAs. EMA 2022 class action predates Synthroid supplement. Independent rerun MATCH exact; claims fixes applied; attacker 16/30 as packaged, evidenced flips (dedup reframe, DailyMed 0/11, marketed join, RLD/deadline freeze) to 20/30. AI-assisted, not peer reviewed, not clinical guidance; 2-day figure is the label's, not validated.

- [ctgov-arm-title-join-cost](ctgov-arm-title-join-cost/) — Preliminary. In 80,410 ClinicalTrials.gov trials with posted results and both protocol arms and participant-flow groups (2026-12-30 snapshot), arm title sets matched flow title sets exactly in 36.5% as written and 60.5% after case/punctuation/spacing normalization; normalized-exact or same-count fuzzy (word-overlap ≥0.5) still left 25,607 (31.8%) unjoined by that procedure, including all 10,904 different-count trials where regrouping may be legitimate — failure of the stated procedure, not proof arms cannot be joined, and join-cost/missing-identifier only, never sponsor error or non-compliance. Set-exact-but-reordered trials (2,097; 4.3% of 48,672 set-exact same-count) would be misassigned by a positional join; modeled positional-join exposure ~7,826 (9.7%) using pooled AI-coded MATERIAL share 55/200 same-count mismatches (AI-vs-rule, same-count kappa 0.655, human second coder owed, MATERIAL includes title-indeterminable). No peer-reviewed wrong published number demonstrated; title inconsistency previously documented (Shi & Du 2024; Yazdani et al. 2025), census quantification search-bounded.

- [benzodiazepine-boxed-harmonization-lag](benzodiazepine-boxed-harmonization-lag/) — Preliminary. Harmonized-2020 boxed text in 414/496 label documents for 11 core benzodiazepine generics (clobazam outside frame); residue 82/496 concentrated in repackager documents (77/370) vs original packagers (5/126), top-4 repackagers 62/82; dependence language elsewhere 81/82; documents not patients, absence not by itself named-holder noncompliance.

- [methyl-salicylate-burn-warning](methyl-salicylate-burn-warning/) — Preliminary. 122/332 OTC topical methyl salicylate label documents carry neither serious-burn language nor a heat prohibition; hand-adjudicated serious-burn naming 13/332, 12/251 in the high-concentration stratum; monograph M017 requires neither, so absence is not noncompliance; documents not users.

- [encode-preferred-default-per-analysis](encode-preferred-default-per-analysis/) — Preliminary. Histone ChIP-seq 5,527 preferred files / 3,071 datasets (1.800x, 79.7% multi-file), TF 1.565x (mostly threshold-variant mixing), DNase 1.482x, GM DNase 2.000x, ATAC/eCLIP exactly 1.000x; per-analysis semantics, not an ENCODE miscount; bulk file-level filtering hazard only, no journal wrong number found.

- [ctgov-masking-label-who-masked](ctgov-masking-label-who-masked/) — Preliminary. SINGLE participant-masked 38.6% (27,919/72,248; outcomes assessor modal 47.6%); DOUBLE explicit no-participant 13.1% plus empty who list 9.7% (modern explicit 17.9% in 2024-2026). Legitimate count-of-roles semantics, not sponsor error; label-only uptake is one clean family plus two weakened, no explicit participant-blinded percentage receipt, projections cohort-checked; human second coder owed.

- [salicylic-wart-diabetes-warning](salicylic-wart-diabetes-warning/) — Preliminary. 34/217 documents (15.7%) have no diabetes/circulation language anywhere in the openFDA document, 33/217 (15.2%) after DailyMed full-text rescue of 1/34; monograph eligibility not yet frozen per document, cartons unchecked, documents are not products/patients, absence is not proof of noncompliance.

- [auq191-tinnitus-age-band-flip](auq191-tinnitus-age-band-flip/) — Preliminary. AUQ191 asked ages 20-69 in 2015-16 (15.95%) and 16-19 & 70+ in 2017-18 (70+ 23.06%); naive cross-flip pooling splices disjoint bands (hypothetical fake trend +7.11pp), expanded second-coded census naive 17/18 retrieved classifiable, while the equal two-cycle pooled level 16.93% is barely biased by cancellation — trends/subgroups broken, pooled level not shown wrong.

- [medqa-answer-key-imbalance](medqa-answer-key-imbalance/) — Preliminary. USMLE 4-option key: test A27.7/B24.3/C27.2/D20.8 (n=1,273), train D23.4, dev D21.5, pooled D23.0 — a whole-dataset last-position deficit, worst in test (heterogeneity p=0.050); 5-option pooled E17.7, released files show order-preserving deletion contrary to Jin et al.'s stated shuffle (unresolved provenance discrepancy); canonical release verified 2026-12-30; no model evaluated and no published score shown wrong, frontier impact small and sign-dependent.

- [cdc-art-diagnosis-cell-sparsity](cdc-art-diagnosis-cell-sparsity/) — Preliminary. 2023 own-eggs intended-retrieval headline question: no-diagnosis-filter age cells 76.9% plain percentages vs diagnosis-filtered cells 18.8% plain of 14,784 (461 clinics + National; 24.5% of reported; uterine 6.0% raw/9.2% reported vs male factor 40.5%/45.7%); 57.9% fraction-form denominator-under-20, by-design CDC suppression quantified not concealment; 2023 encoding splice (no-cycle 0.0 to N/A/blank, cycle_count dropped, data_value_num zero-share 76.3% to 0.6%) makes naive pooled parseable mean jump +10.1pp; no splice victim or misranking traced.

- [tka-bmi40-cutoff-turned-away](tka-bmi40-cutoff-turned-away/) — Preliminary. Wilson 2022 (pre-guideline, single centre): 136/256 (53.1% of complete follow-up; 47.2% of 288 enrolled) neither underwent TKA nor became eligible within 2 years — not permanent denial — while 64/256 (25.0%) received TKA above BMI 40 anyway (variable enforcement); Springer 2019 hip+knee pooled corroborates low conversion (58/289, 20.1% operated) and is not pooled; survey/policy percentages count respondents/documents, not patients; waiting harm inferred, not measured.

- [branded-formulary-rejections](branded-formulary-rejections/) — Preliminary. Preliminary synthesis of Levy et al., JAMA 2026 (no new data): among 2,000,347 initial fill attempts for single-source branded drugs that were paid or formulary-rejected (Jan 2018-Sep 2024, IQVIA Formulary Impact Analyzer 10% person sample; other rejection reasons excluded from denominator), 32.0% were rejected at the pharmacy counter — 14.8% formulary exclusion and 17.2% utilization management, where prior authorization and step therapy are inseparable and a UM rejection usually reflects attempt-before-approval, not a refused authorization request. Within 90 days 48.4% of rejected attempts had no observed same-class (USC5) fill recorded (51.6% after exclusion; 45.7% after UM), and 15.5% of all 2,000,347 analytic attempts had no observed same-class fill within 90 days. No health outcomes were measured, and no observed same-class fill does not establish no treatment (different-class, cash/coupon/compounded, samples, out-of-database, and later fills unseen). Never quote as denied care or a PA-only/step-only rate; never pool with vendor 70% figure.

- [otp-methadone-takehome-gate](otp-methadone-takehome-gate/) — Preliminary. US flexibility take-homes were 13.8% of person-days (total unsupervised 18.6%) among new intakes in 9 OTPs in 2020 and 12.6% of VOICES respondents received >=3 days' supply in 2023-24; US policy-era studies detected no mortality/retention increase (opioid use higher, 64.8% vs 51.1%); Canadian clinician-selected per-patient cohorts associate receipt with lower discontinuation — transport is analogy, no US benefit or lives claim.

- [ada-diabetes-state-sheets](ada-diabetes-state-sheets/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: ADA June 2026 state fact sheets (51 jurisdictions, extraction independently verified 51/51) sum to the printed national $412.9B within rounding ($413.25B total / $306.98B direct / $106.47B indirect), but printed indirect cost per diagnosed adult ranges $163 in New York (1.6% share) to $68,750 in Vermont (86.8%) versus about $3,200 nationally (25.7% share); 5 jurisdictions print under 10% indirect share, 9 over 40%, and 18 of 51 sit outside 0.5-2x the national rate, while the sorted indirect column matches sorted national-rate expectations within 0.80-1.51x — consistent with a mis-joined indirect-cost column, exact mechanism/permutation not claimed and intent not established. Same values persisted February 2025 to June 2026; traced use is North Dakota legislative testimony citing its sheet verbatim, with no fiscal calculation using a state total as an arithmetic input and no decision consequence shown. National total is not impugned; state indirect figures and affected state totals should not be quoted state by state until ADA explains or corrects them.

- [cchd-mandate-reporting-gate](cchd-mandate-reporting-gate/) — Preliminary. Preliminary, AI-assisted synthesis, not peer reviewed: early infant CCHD deaths fell 33.4% (95% CI 10.6-50.3) in 8 states with implemented mandatory screening by 2013 (Abouk JAMA 2017, policy form not per-newborn receipt); ~120/yr is a 2011-13-era extrapolation only (roughly 37-191/yr with CI), never present-tense and never mixed with the unverified ~152/yr absolute framing. Across five non-harmonised state reports documented receipt ranged 63.6% recomputed in Virginia 2022 (same-births hearing 97.7%, bloodspot 98.59%; true screened only bounded [63.6,95.8]%) to 97.1% in Pennsylvania 2023 — reporting gaps, not unscreened rates, and no national screened rate. No post-2013 deaths DiD replication was found in searches run 2026-12-30, and the national quality-indicator denominator was discontinued from April 2023 (NewSTEPs), so no present-day lives figure is supported.

- [medically-tailored-meals-model-arithmetic-audit](medically-tailored-meals-model-arithmetic-audit/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: audit-only incoherence set in Hager et al. 2022 MTM national model (6,309,998 eligible; $38.7B saved, $24.8B cost, $13.6B net printed, $185.1B/10yr) — expenditure pool k=4, 0 RCT, printed SE 6.5 unattainable under IV-RE from supplement cells (recomputed -19.61%, SE 3.27; wider printed SE is conservative), two costing regimes ~419 vs ~315 implied meals/person vs stated 320 dose, five internal 1-year net values {$13.6B,$13.8B,$13.9B,$14.0B,$14.07B}, simulation widths matching independent per-stratum draws not a common effect draw, savings-only discounting pattern, and Deng 2025 identical 47%/19.7% points with supplement/erratum unverified. Triple conservatism may understate net and >97% cost-saving may hold at correct SE; this does not show MTMs do not work, inconsistency is not fraud, and no literal Medicaid §1115 formula reliance was traced in targeted searches (search-grade null; framing/advocacy plus same-team reuse only).

- [cetirizine-levocetirizine-pruritus-warning-propagation](cetirizine-levocetirizine-pruritus-warning-propagation/) — Preliminary. In single-substance SPL documents frozen 2026-12-30 effective on/after 2026-09-01, exact warning present in 33/88 cetirizine OTC documents (applications any-present 12/23, all-present 8/23) and 1/17 levocetirizine OTC documents (applications any-present 1/5, 11/17 one application); levocetirizine Rx eff>=2026-01-01 12/17 (different date floor); documents, not cartons, patients, or sales; absence is not noncompliance (no dated OTC deadline identified, ANDA timing unverified).

- [sepsis-gates-sep1-rory](sepsis-gates-sep1-rory/) — Preliminary. NY crude -1.4pp AND adjusted -3.2pp at Q10 only (Kahn, adults only, pediatric primary null); SEP-1 compliance 50% (2017) to 64% (2024) with ecological population mortality 52.5 to 52.4/100k and no lives estimand, no pooled effect (AIM 2025); Townsend 5.67->4.06pp stringent, shock null, never bare; headline windows zero patient overlap (2015-09-30 / 2015-10-01), deaths never summed; derived VBP swing 0.2875% of base DRG ($28,750/$10M, derived not observed, HAC zero). Preliminary, not peer reviewed.

- [minoxidil-spl-citation-mismatch](minoxidil-spl-citation-mismatch/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: among 231 OTC minoxidil SPL documents effective 2024-2026 (openFDA vintage 2026-12-29), 38 lack the entire cardiac stop-use cluster (0/38 on every phrase, DailyMed rescue 0/38); headline intersection is 15 active-listed documents citing a monograph/505G(a)(3) basis that does not cover minoxidil (M016 9 + 505G(a)(3) 6 + M032 0, of 42 active monograph/505G-cited), plus 7 ANDA-cited and 4 no-application-number active residue documents. Documents not products/cartons/patients, cartons unchecked, listed does not mean shipped, absence is not noncompliance, no per-product unapproved assertion; never quote 142/149 vs 28/55 bare (indication-mix manufacture).

- [michigan-prenatal-syphilis-repeat-screen](michigan-prenatal-syphilis-repeat-screen/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: in Michigan Medicaid deliveries, early-third-window (93-30 days pre-delivery, proxy not statutory concordance) syphilis screening rose 37.1% (2017) to 53.7% (2023) and both-window screening 30.1% to 45.0%, about the size of the US commercial multiple-test rise 28.8% to 43.9% (2017-2021, different definitions/payer, do not pool); about 5.1k more 2023 deliveries had an early-third screen than at 2017 rates (descriptive, deliveries not tests, not law-attributable), 46.3% still had none, gains smallest in Wayne County, early/ever screening fell, and statewide congenital syphilis showed no consistent reduction vs synthetic control 2020-2023 (+1.3% main model p=0.64; augmented log +19.2% p=0.02). Medicaid-only process joined ecologically to statewide outcome; treatment unmeasured; no CS cases averted shown.

- [fluoroquinolone-aortic-warning-lag](fluoroquinolone-aortic-warning-lag/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: eight years after FDA's 2018-12-20 Drug Safety Communication requiring an aortic aneurysm/dissection warning for systemic (oral/intravenous) fluoroquinolones, 215/252 systemic SPL documents carry it in warning fields (effective-2026 documents 114/120; any-section companion 217/252 and 115/120), and 39/41 applications (any-listed) have at least one document carrying it — the 2 all-absent applications are ANDA208682 moxifloxacin tablets (3/3 documents absent) and ANDA076126 ciprofloxacin tablets (15/15 absent; combined 18/18, DailyMed full-text rescue 0/18 for the pair), both with active finished-product listings (listed is not shipped). Documents are not cartons/prescriptions/patients, absence is not proven per-holder noncompliance, all 6 effective-2026 absent documents are not flagged original-packager; never quote the all-routes pooled count bare (ophthalmic/otic excluded by design) or the exact-phrase alias trap.

- [croatia-cmm-budget-impact](croatia-cmm-budget-impact/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: in Mucalo et al. Healthcare 2022 (Croatia CMM model), Results-text savings €7,787,765.60 (abstract: €7,787,765) exceed the paper's own tables (€7,757,094) by €30,671.60, and Table 11 contains two reference-type substitutions (consistent with locked spreadsheet references; workbook not seen) — correcting only those, assuming Tables 5/6 inputs were intended, flips the modelled 3-year net from +€92,869 (+€0.67 per patient-year) to −€786,632 (−€5.69 per patient-year) over 138,308 patient-years (not unique patients), dominant in-model versus the discussion's 'not necessarily dominant… modest cost'. This is a model correction, not observed savings; affordability is unchanged either way, amounts are small, inconsistency is not fraud, no budget appropriation on the printed figure was traced, and authors/journal were not contacted.

- [ketoconazole-monograph-citation-mismatch](ketoconazole-monograph-citation-mismatch/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: of 25 OTC ketoconazole SPL documents effective 2024-2026 in openFDA (the entire OTC corpus), 19 documents (76.0% of documents) cite M005 (8), M032 (8), or 505G(a)(3) (3), none of which lists ketoconazole; M005+M032 alone are 16/25 documents. Comparator NDA020310 5 documents/1 labeler, no-application 1, ANDA 0. Documents, not products, cartons, patients, shipments, or sales; listed is not shipped; no individual product is asserted unapproved or noncompliant; no labeler contacted.

- [dpd-boxed-warning-propagation](dpd-boxed-warning-propagation/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: in the 2026-12-29 snapshot, about 15 months after the 2025-10-03 Xeloda supplement added boxed DPD/DPYD-testing language, 3 of 9 capecitabine ANDA applications with Prescription status, a listed SPL, and an active NDC listing list only pre-duty SPLs without the phrase — read as 2 plus Accord mechanism-unresolved (six supplements approved 2026-06-09 content unverified; ASHP reported Accord temporarily discontinued 2026-12-16), with MSN the one marketed-verified stale case and Teyro marketing unverified; 6 are applicant-hit (2 mixed). In the separate IV fluorouracil stratum under dated 505(o)(4) letters, 0 of 14 applications are all-miss. Strata never pooled; documents are not patients; listed is not shipped; absence is not noncompliance (no dated capecitabine deadline found); DailyMed rescue 0 of 18.

- [nhanes-audiometry-age-band-flip](nhanes-audiometry-age-band-flip/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: Mo et al. (2024) pooled 19.1% hearing-loss headline (n=15,498) mixes five NHANES cycles examining ages 20-69 (14.2-15.6%) with three examining ages 70+ (64.5-79.9%); no cycle examined all adults 20+, so 19.1% is a disjoint-band mixture, not an adult prevalence, and pooled severity/subgroup increases do not estimate change in a fixed adult population. Mo disclosed the alternating bands; band-restricted cells are quotable (20-69: 15.6% to 14.9% crude endpoints, no clear change established; 70+: 79.9% to 64.5% across the 2017 instrument change). Sensitivity illustration only, not a corrected prevalence; no correction/critique found in sources searched 2026-12-30.

- [gwas-catalog-plural-parameter-consumer-receipt](gwas-catalog-plural-parameter-consumer-receipt/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: EBI GWAS Catalog prose teaches plural show_child_traits while OpenAPI declares singular show_child_trait; in tested endpoints/traits the plural is silently ignored (release 2026-12-08, verified 2026-12-30 ET). A pinned downstream script in openai/plugins (map_locus_to_gene.py, commit e9ae26d8) sends the plural by default: asthma 914 of 4,150 association records (22.0%) not returned, breast cancer 2,422 of 3,141 association records (77.1%) not returned, asthma 67 of 372 study records (18.0%) not returned — records, never people, and no usage denominator is claimed. At default settings the breast-cancer top-25 anchor set flips (trait-query shape 6 of 25 anchors differ; explicit-efo_id shape 8 of 25); asthma top-25 anchors do not flip. Trap novelty is owned by GWASLab/ToolUniverse; the receipt plus flip is the candidate novel unit, no prior report found in searches 2026-12-30. Distinct from gwas-ancestry-multiplicity. Anchor flip only; end-to-end final-gene flip not proven.

- [va-formulary-decision-lag](va-formulary-decision-lag/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: by October 2026, VA PBM formulary newsletters (21 listed issues, January 2025-October 2026; no September 2025 issue listed, numbering continuous) had published a first disposition for 28 of 46 FDA CDER novel drugs approved in 2025 (60.9%): 24 Not Added, 4 Added with prior authorization, 0 Added without prior authorization (substantially by-design for a novel cohort), and 18 with no decision in the archive as of October 2026 (right-censored, not rejected). Among the 28 decided only, 24/28 (85.7%) were Not Added and median approval-month to newsletter-month lag was 8.5 months (calendar-month index, decided-only, never population rates); among 34 approved by October 2025, 23/34 (67.6%) were decided by October 2026, decided-within-12-months bounded 16/34-26/34. Two blind coders agreed exactly, drug by drug. Formulary status is not dispensing or access: Not Added drugs remain obtainable via VA nonformulary request pathway. Distinct from branded-formulary-rejections and step-therapy-exception-denials; never pool, never a rejection rate. Latest prior systematic look located: GAO-10-776 (2010).

- [eucast-fda-breakpoint-band](eucast-fda-breakpoint-band/) — Preliminary. Preliminary, AI-assisted, not peer reviewed: in collated EUCAST MIC histograms (multiple sources, geographies and decades; not a US clinical sample), the share of observations sitting exactly at the MIC where EUCAST and FDA criteria disagree ranges across five post-hoc illustrative cells from 26/2,679 (0.97%, P. aeruginosa/cefiderocol MIC 2, small numerator) to 1,046/21,147 (4.95%, K. pneumoniae/piperacillin-tazobactam MIC 16/4, EUCAST ATU 16); E. coli/amikacin MIC 8 is 1,134/28,531 (3.97%, EUCAST wild-type/urinary-S vs FDA intermediate), E. coli/gentamicin MIC 4 is 799/78,136 (1.02%), and E. coli/piperacillin-tazobactam MIC 16/4 is 1,224/51,559 (2.37%, ATU 16). No pooled rate and no all-combinations denominator: other discordant combinations exist. The differences are deliberate (including dosing assumptions and FDA's October 2025 aminoglycoside recognition), not FDA lag or error; a category flip is not a treatment change, and these are not resistance rates. Distinct from stic-breakpoint-tables-retained (label-text retention count); never pool.

- [elevidys-age-gate](elevidys-age-gate/) — Preliminary. Preliminary, AI-assisted, not peer reviewed, document-descriptive only: in a 29-document convenience sample of retrieved public payer/PBM/state policies (document counts only, no enrollment weighting, not covered lives, denial rates, access, or harm), partition 7 cap below age 6 + 2 cap below age 8 (2 documents, 1 Evernorth template) + 12 no upper ceiling as written + 1 Excellus split + 7 no-coverage = 29, against the FDA label ambulatory 4 years and older with no ceiling; sensitivity excluding flagged upcoming/stale/undated documents leaves 25 documents with <6 = 3, and 23 documents with <6 = 3 and no-ceiling = 10, so discordance survives but the unqualified 7 does not; silence is not denial, ambulatory definitions are operationalizations of an undefined label term, same-coder double-code 6/29, and nothing here estimates requests, denials, access, or outcomes. Distinct from bariatric-payer-discordance; never pool.
