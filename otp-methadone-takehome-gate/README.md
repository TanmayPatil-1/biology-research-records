# Methadone take-home gate: US receipt was a minority of person-days in 2020–2024 cohorts, US policy-era studies detected no mortality/retention increase, and Canadian per-patient cohorts associate clinician-selected take-homes with lower discontinuation

> **Status: Preliminary. Not peer reviewed.**
> AI-assisted synthesis of published and public sources (see
> [AI disclosure](#ai-disclosure)). Internal quality score: Preliminary,
> conditional 20/30, synthesis-capped — every component is already
> published (see [Score and ownership](#score-and-ownership)).
> Not medical or policy advice for any individual patient.

## In plain language

- In the US, methadone for opioid use disorder is dispensed through
  opioid treatment programs (OTPs). Patients have historically had to
  attend daily for observed dosing, earning take-home doses slowly.
- Federal rules relaxed in March 2020 and were made permanent in
  42 CFR Part 8 (effective 2024-04-02; compliance 2024-10-02: up to
  7 days' supply beyond closed-clinic days in the first 14 days,
  14 days on days 15–30, 28 days from day 31, where an OTP
  practitioner documents that benefits outweigh risks against the
  §8.12(i)(2) criteria — including absence of active substance use or
  conditions raising harm risk, attendance regularity, no known recent
  diversion, and safe transport/storage). Take-homes for closed-clinic
  days (weekends/holidays) are a separate tier. States may be stricter,
  and clinics decide who actually receives take-homes.
- **Receipt was limited in the measured US cohorts (2020; 2023–24).**
  Flexibility take-homes were a minority of person-days, days' supply
  was usually short, and receipt varied by state policy and clinic
  site. No post-2024 US per-patient receipt denominator is in hand, so
  this record makes no present-tense claim about late-2026 receipt.
- **US policy-era studies detected no increase in mortality or
  dropout — absence of detected harm, not demonstrated benefit or
  proven equivalence.** They compare time periods or states, not
  individual patients who did or did not receive take-homes, and
  measured opioid use was higher in one cohort.
- **The studies that follow individual patients are Canadian, not
  US.** They associate actually receiving take-homes with staying in
  treatment longer — but clinicians chose who received take-homes, so
  those patients may have been more stable to begin with. Transport to
  US OTPs is analogy only.

Each number below is inseparable from its qualifier (who was studied,
where, when, and what was actually compared). Do not quote a number
without its qualifier; see the [never-quote list](#never-quote-list).

## Key results at a glance

| What was measured | Result | Who / where / when |
|---|---|---|
| Flexibility take-home share of person-days, first 6 months | 3.5% before → 13.8% after Mar 2020 relaxation; total unsupervised (incl. closed-day) 11.2% → 18.6% | 9 US OTPs; new intakes n=328 pre vs n=376 post, 2020 |
| Received any take-home | 65% | VOICES nonprobability telephone survey, 428 people receiving methadone, WI/MI/NM/NJ, 2023–24 |
| Received ≥3 days' supply | 54 people = 19% of take-home recipients = 12.6% of all 428 | Same VOICES survey |
| First-week take-homes adopted / implemented | 37/46 state authorities (80%) adopted; 61% of 241 OTPs implemented | SAMHSA baseline survey, Dec 2024–Feb 2025; OTP respondents 241 of ~600 AATOD-frame surveyed (>2,000 OTPs nationally), respondent-only |
| Jurisdictions stricter than federal rules | 12/52 (23%, incl. DC and Puerto Rico) | Drug Policy Alliance advocacy legal-text analysis, Nov 2026; local laws/enforcement not measured |
| 6-month retention, post-reform vs year-ago | 60.0% vs 60.1% (Δ −0.1pp); opioid use 64.8% vs 51.1% in the same breath | 821 new intakes, same 9 US OTPs as dispensing leg; policy era, not per-patient receipt |
| Methadone-involved deaths after Mar 2020 | Slope/share: no detected post-Mar-2020 slope increase beyond a pandemic level step seen in permitting and non-permitting states alike; no pooled overall estimate in Harris et al. | 14,529 deaths, Jan 2018–Jun 2022, US national; counts incl. non-OTP methadone |
| Overdose / discontinuation / interruption after starting take-homes | HR 0.73 / 0.80 / 0.80 (see detail for CIs) | Ontario, Canada; daily-dispensed methadone subset n=5,852 of 21,297 OAT recipients; clinician selection |
| 78-week mortality, take-homes started 0–4 / 5–12 / 13–24 / 25–52 weeks after completing induction | −0.87 / −0.98 / −0.82 / −0.31pp vs no take-home dosing (last crosses zero) | British Columbia, Canada; prevalent-new-user analysis n=31,658, 2010–2022; clinician selection |

![Horizontal bar chart of take-home receipt. In 9 US opioid treatment programs, flexibility take-homes were 3.5 percent of person-days before the March 2020 relaxation and 13.8 percent after, among new intakes in their first 6 months in 2020. In the VOICES nonprobability telephone survey of 428 people receiving methadone in four states in 2023 to 2024, 65 percent received any take-home and 12.6 percent of all 428 received at least 3 days' supply. In the SAMHSA baseline survey of February 2025, 80 percent of 46 responding state authorities had adopted first-week take-homes, while 61 percent of 241 responding programs had implemented them; program respondents were 241 of about 600 surveyed from an association frame, out of more than 2,000 programs nationally. Denominators differ between groups, so bars are not directly comparable across groups.](figures/figure-receipt.png)

*Figure: How much take-home receipt actually occurred, by source.
Denominators differ between groups (person-days, survey participants,
responding authorities/programs), so compare within a group, not across
groups. The table above gives the same values in text. Data:
[aggregates.csv](aggregates.csv).*

## Words used here

- **OTP** — opioid treatment program: a US clinic licensed to dispense
  methadone for opioid use disorder.
- **Take-home dose** — a methadone dose the patient takes away and uses
  unsupervised, instead of taking it at the clinic under observation.
  *Flexibility* take-homes are those granted under the relaxed rules;
  *closed-day* take-homes cover days the clinic is closed.
- **Person-day** — one person in treatment for one day.
- **Retention** — still being in treatment at a stated time point
  (here, usually 6 months).
- **pp** — percentage points: the arithmetic difference between two
  percentages (60.0% vs 60.1% is a difference of −0.1pp).
- **HR (hazard ratio)** — compares event rates between two groups over
  time. HR 0.73 means the rate was about 27% lower in the first group;
  HR 1.0 means no difference.
- **95% CI (confidence interval)** — the range of values reasonably
  compatible with the data. If a CI for a difference includes 0 (or for
  an HR includes 1), the result is compatible with no effect.
- **AME (average marginal effect)** — the average difference in
  probability associated with a factor, in percentage-point terms
  (AME 0.52 ≈ +52 percentage points). It is not an odds ratio.
- **OAT** — opioid agonist treatment (methadone or similar medicines).
- **SOTA** — state opioid treatment authority: the state body overseeing
  OTPs.
- **Propensity-weighted** — a statistical adjustment that reweights
  patients so the compared groups look more similar on measured
  characteristics. It cannot adjust for unmeasured differences, such as
  a clinician's judgment that a patient is stable.
- **Target-trial emulation** — an analysis of observational data
  designed to mimic a hypothetical randomized trial. It still cannot
  remove selection by clinician judgment.
- **Policy-era / natural experiment** — a comparison by time period or
  by state policy, rather than by what an individual patient received.
- **Denominated** — reported with its denominator (how many people,
  days, or programs the percentage is out of), so the size of the
  effect can be judged.

## What the evidence shows

### 1. US receipt was limited in the measured cohorts and varied by state policy and clinic site (denominated receipt, not outcomes; no post-2024 US per-patient receipt denominator is in hand)

- Bórquez et al., *Addiction* 2025: in 9 US OTPs, flexibility
  take-home doses rose from 3.5% to 13.8% of person-days in the first
  6 months after the March 2020 relaxation (new intakes: n=328 pre vs
  n=376 post; complete-case 704/828). Encounter states are mutually
  exclusive: post-relaxation, in-clinic 67.2%, closed-day
  (weekend/holiday) take-home 4.8%, flexibility take-home 13.8%,
  missed 14.2% — so total unsupervised days were 18.6% post vs 11.2%
  pre, and 86.2% were not *flexibility* take-home days (not "86%
  denied" and not "86% observed"). These were new intakes in their
  first 6 months of care in 2020, the lowest-receipt window. 43.1%
  (162/376) never received any flexibility take-home in 6 months post;
  only 4.5% (17/376) ever received >7 consecutive days. Clinic site
  was the largest single source of dispensing variation
  (pseudo-R² 9.5% post — largest, not dominant). This 9-OTP network
  overlaps the retention cohort in claim 2; the legs are not
  independent. The primary table's mean day-counts are internally
  inconsistent; proportions only are quoted here.
- Sugarman et al., *Journal of Substance Use and Addiction Treatment*
  2026 (VOICES): in a nonprobability telephone survey (Jan 2023–Aug
  2024) of people who use drugs in Wisconsin, Michigan, New Mexico,
  and New Jersey, 428 respondents reported receiving methadone in the
  prior 30 days (285/428 in flexibility-adoption states NJ/NM,
  143/428 in WI/MI — a 2-vs-2 state-cluster design); 65% received any
  take-home and only 54 people — 19% of take-home recipients, 12.6%
  of all 428 — received ≥3 days' supply; flexibility-state residence
  was associated with higher any-receipt (AME 0.52, p<0.0001 as
  published; CI not quoted here), while a state association with
  ≥3 days was not detected (p=0.374, 54 recipients). State policy is
  near-collinear with state/recruitment differences in a 4-state
  design; the AME is associational, and its p-value treats
  individuals as independent for a 4-cluster exposure. The survey was
  fielded under COVID-concurrence policy, before 42 CFR Part 8
  compliance. A mean days'-supply figure is not quoted because its
  denominator (all 428 vs recipients only) is ambiguous in the
  primary abstract.
- SAMHSA baseline (PEP25-02-025): as of February 2025, 37/46
  responding state authorities (80%; 88% SOTA response) had adopted
  first-week take-homes and 76% had adopted updated take-home
  criteria, while 61% of 241 responding OTPs had implemented
  first-week take-homes and 199/241 (83%) had updated criteria
  (survey Dec 2024–Feb 2025). OTP respondents were 241 complete
  responses from an AATOD survey frame of ~600 OTPs across 39
  states/territories — roughly 12% of >2,000 US OTPs, self-selected —
  so OTP rates are respondent-only and plausibly ceiling-biased;
  SAMHSA warns they may not reflect all OTPs. Adoption/implementation
  are self-reported policy alignment, not patient receipt. Only 17/46
  SOTAs adopted all 13 elements and 6/241 OTPs implemented all 13.
- A November 2026 Drug Policy Alliance advocacy legal-text analysis
  (not an independent census; local laws and enforcement not
  measured) coded 12/52 jurisdictions (23%, denominator includes DC
  and Puerto Rico) as imposing stricter take-home eligibility than
  federal rules on the books (most restrictive example: Alabama, none
  in first 90 days, maximum 13-day supply after two years, per that
  analysis). Jurisdictions are unweighted by patients.

### 2. US policy-era natural experiments detected no increase in mortality or dropout — absence of detected harm, not demonstrated benefit or proven equivalence

In all three studies, the exposure is policy era or state — not
per-patient doses received.

- Williams et al., *Lancet Regional Health – Americas* 2023: six-month
  retention was 60.0% post-reform vs 60.1% in year-ago controls
  (n=821 new intakes, same 9 OTPs as the dispensing leg — not an
  independent design; Δ −0.1pp; discontinuation HR 1.02, 95% CI
  0.81–1.27, which cannot exclude a 27% higher hazard), with
  month-level opioid use higher post-reform (64.8% vs 51.1%). The
  authors report retention as non-inferior; no equivalence margin is
  quoted here, and the opioid-use increase travels with the retention
  number wherever either is quoted.
- Harris et al., *JAMA Health Forum* 2023: in a national interrupted
  time series of methadone-involved deaths (14,529 deaths, Jan
  2018–Jun 2022; counts, including non-OTP methadone), slope changes
  after March 2020 were negative for Black men (−0.55/month, 95% CI
  −0.95 to −0.15) and Hispanic men (−0.42, −0.68 to −0.17) and null
  for Black women, Hispanic women, White men, and White women, whose
  intervals include increases; the study reports no pooled overall
  estimate. In level terms, methadone deaths stepped up in April 2020
  in both permitting (+50.8%) and non-permitting (+50.6%) states
  (Harris et al. 2024, difference-in-differences slope null), Jones
  et al. 2022 found +94 methadone deaths in March 2020 then a flat
  trend with share of overdose deaths falling 4.5%→3.2%, and
  Kleinman & Sanches 2023 estimated a step of +105.4 methadone
  deaths/month from April 2020 vs prior trend. Non-harm therefore
  survives only as: no post-March-2020 slope/share increase
  attributable to the policy beyond the pandemic level step seen in
  both state groups — never "no overall increase" in deaths.
- Roy et al., *Journal of Substance Use and Addiction Treatment*
  2025: states that opted out of expanded take-homes (3) vs
  continuing states (16; 19 of 37 adopting states retained) showed no
  detected mortality association for opting out (adjusted ATET
  −0.01/100k/quarter, 95% CI −0.13 to 0.11, p=0.89; unadjusted
  0.02, 95% CI −0.03 to 0.47 as published — asymmetric interval,
  likely a primary-source typo, flagged not symmetrized; Apr
  2020–Dec 2022; suppressed death counts imputed). Equivalence is
  not established.

### 3. Per-patient receipt cohorts — both Canadian, not US OTPs — associate clinician-selected receipt with lower discontinuation

Clinicians granted take-homes by judgment, so selection of more
stable patients cannot be removed by weighting or emulation.
Transport to US OTPs is analogy only.

**Ontario** (Gomes et al., *JAMA* 2022; 21,297 OAT recipients).
Ontario's daily-dispensed methadone subset (n=5,852 of 21,297 OAT
recipients across four subsets; authors' overall conclusion was lower
interruption/discontinuation in most subsets and no significant
overdose increase): starting take-homes in the first pandemic month
vs no change was associated, over 6 months, with lower rates of:

- opioid overdose: 6.9 vs 9.5 %/person-year; weighted HR 0.73
  (95% CI 0.56–0.96);
- discontinuation: 51.0 vs 63.6 %/person-year; HR 0.80 (0.72–0.90);
- interruption: 19.0 vs 23.9 %/person-year; HR 0.80 (0.67–0.95).

Propensity-weighted; residual confounding explicitly possible.
%/person-year is never a percent of patients.

**British Columbia** (Hossain et al., *JAMA Internal Medicine* 2026)
target-trial emulation (prevalent-new-user analysis n=31,658;
incident users n=9,788 are an overlapping subset, never summed with
31,658; 2010–2022; completed induction; pregnancy, incarceration,
and cancer/palliative care excluded; discontinuation = ≥5-day gap in
prescribed doses, which mechanically favours patients holding
supply). Vs no take-home dosing, 78-week mortality adjusted risk
differences were −0.87pp (95% CI −1.51 to −0.23) for initiation
0–4 weeks after completing induction, −0.98pp (−1.62 to −0.33) at
5–12 weeks, −0.82pp (−1.59 to −0.06) at 13–24 weeks, and −0.31pp
(−1.05 to 0.44, crossing zero) at 25–52 weeks; discontinuation ARDs
were −2.04, −5.29, −5.97, and −4.39pp respectively. Incident-user
estimates are not quoted in this record.

## What this does not prove

- It does **not** prove that giving any specific US OTP patient more
  take-homes would improve their retention or survival. There is no
  US per-patient take-home-receipt cohort linked to
  retention/mortality cited in this record; the per-patient outcome
  evidence is from Canadian pharmacy/witnessed-dosing systems,
  transported to US OTPs only as analogy.
- It does **not** prove the federal/state gate *caused* a denominated
  number of deaths or dropouts in the US. The gate-attributable
  denominated consequence in hand is receipt itself (person-days,
  days' supply, adoption/implementation gaps), not lives. Low receipt
  also does not measure wanted-but-denied receipt; some patients
  prefer daily structure.
- It does **not** show diversion is zero. Diversion measurement is
  weak:
  - Figgatt et al. 2021: 4/87 take-home recipients (4.6%)
    self-reported *selling* doses (3 North Carolina clinics, n=104
    surveyed, 2020; giving away/helping others is not in the 4/87) —
    small-sample self-report, not a diversion rate;
  - Saulle et al., Cochrane 2017 (evidence to Apr 2016; 6 studies,
    7,999 participants incl. buprenorphine, low/very-low quality):
    no retention difference between supervised and unsupervised
    dosing (RR 0.99, 95% CI 0.88–1.12, 716 participants, 4 trials);
    diversion in one trial (n=293) was 5% vs 2%, direction favouring
    supervised dosing.
  - Expert/DEA-report commentary that diversion has not risen is not a
    denominated diversion rate and is not scored here.
- Subgroups may fare worse or receive less. Headline or index use of
  any average above must carry the relevant subgroup qualifier in the
  same sentence (see never-quote list):
  - post-reform opioid use was higher in the US retention cohort
    (64.8% vs 51.1%);
  - in the 9-OTP dispensing cohort, people experiencing houselessness
    had more missed doses and shorter stays, females more missed
    doses post-reform (17.2% vs 11.9%), and methamphetamine co-use
    had higher discontinuation despite larger take-home increases
    (some subgroup cells differ between the primary abstract and text;
    quoted here qualitatively for that reason);
  - in VOICES, unemployment and past-30-day drug use were each
    associated with a −23pp average marginal effect on ≥3 days'
    supply (AME −0.23; denominator as published — associational, not
    odds).
- Industry/association survey claims (for example, +17% 3-month
  retention among 241 responding clinics, ~10% of OTPs, reported via
  STAT) are excluded from the score and headline. Note the SAMHSA
  OTP leg above uses a SAMHSA-contracted baseline with published
  methods on an AATOD survey frame — a different instrument from that
  excluded retention claim, and labelled respondent-only throughout.

## Never-quote list

1. Never "receipt stays/is rationed," "86% denied/observed," or 13.8%
   without "flexibility take-homes, new intakes, first 6 months,
   9 OTPs, 2020" (total unsupervised incl. closed-day was 18.6%).
2. Never 65%/12.6%/AME 0.52 without "VOICES nonprobability telephone
   survey, 4 states (WI/MI/NM/NJ, 2-vs-2 clusters), 2023–24, n=428";
   never AME as causal.
3. Never 61%/83%/80%/76% without "responding OTPs/SOTAs, SAMHSA
   baseline Feb 2025, OTP n=241 of ~600 AATOD-frame surveyed
   (>2,000 OTPs nationally)"; never as national rates or patient
   receipt.
4. Never 12/52 without "Drug Policy Alliance advocacy legal-text
   analysis, Nov 2026, incl. DC+PR, local laws/enforcement not
   measured"; never Alabama as typical.
5. Never "non-harm proven / no difference / safe" for US legs; only
   "no detected increase" with intervals and the opioid-use
   worsening. Never retention Δ −0.1pp without opioid use 64.8 vs
   51.1 in the same breath.
6. Never Harris subgroup decreases without the four null groups;
   never "overall mortality fell/did not rise" as a Harris estimate;
   never level-term non-harm (April 2020 level step occurred in both
   state groups).
7. Never Roy ATET without the adjusted estimate leading, 3-vs-16
   states, and the imputation note in methods-bearing surfaces.
8. Never Ontario HR 0.73 without "Ontario, daily-dispensed methadone
   subset (n=5,852 of 21,297 OAT), propensity-weighted, residual
   confounding, clinician selection"; never %/person-year as % of
   patients.
9. Never BC ARDs without "British Columbia, prevalent-new-user
   analysis (n=31,658), clinician-selected, vs no take-home" and the
   full window set including 0–4 and 25–52 weeks; never sum
   9,788 + 31,658; never convert to lives saved.
10. Never Canada→US benefit transport ("expanding US take-homes would
    cut deaths/dropout by…"); analogy language only.
11. Never diversion "has not risen / is 4.6%" as a rate; never the
    AATOD +17% retention claim.
12. Never "first/novel/new finding" for any leg or the synthesis;
    never 20/30 without "Preliminary, conditional,
    synthesis-capped."

## How to check this record

Files in this package:

- `README.md` — this file.
- `aggregates.csv` — one row per study: design, denominator, exposure,
  outcome, effect with its qualifier, and source URL. Rows are not
  quotable standalone; qualifiers in the effect column and the
  never-quote list govern. Published aggregates only; no
  individual-level data.
- `DATA_PROVENANCE.md` — primary/public sources, grouped by claim,
  with notes on excluded sources.
- `reproduce.py` — recomputes the derived percentages listed in its
  docstring from published numerators/denominators (it does not check
  effect estimates, which must be read in the primaries).
- `figures/figure-receipt.png`, `figures/figure-receipt_alt-text.txt`,
  and `code/make_figure.py` — the receipt figure, its alt text, and
  the script that draws it.
- `ACCESSIBILITY.md`, `CHANGELOG.md`, `LICENSE-MIT`,
  `LICENSE-CC-BY-4.0`, `requirements.txt`, `reproduce.sh`.

To reproduce the derived numbers (one command, Python 3 standard
library only, nothing to install):

```bash
python3 reproduce.py
```

Expected output: one `MATCH` line per check. If any number disagrees,
the script prints `MISMATCH` and exits with an error.

To redraw the figure (optional; requires the `matplotlib` package):

```bash
python3 code/make_figure.py
```

## Score and ownership

Preliminary, conditional 20/30, synthesis-capped: every component is
already published (Gomes et al., *JAMA* 2022, Ontario; Hossain et al.,
*JAMA Internal Medicine* 2026, BC; Bórquez et al., *Addiction* 2025,
US dispensing; Sugarman et al., *Journal of Substance Use and
Addiction Treatment* 2026, VOICES; Roy et al., *Journal of Substance
Use and Addiction Treatment* 2025, state opt-out; Williams et al.,
*Lancet Regional Health – Americas* 2023, retention; Harris et al.,
*JAMA Health Forum* 2023, mortality ITS; SAMHSA baseline
PEP25-02-025; Drug Policy Alliance advocacy analysis, Nov 2026). The
only contribution is editorial — the receipt-vs-outcome partition and
cross-design juxtaposition, which SAMHSA, DPA, and review literature
have also narrated; no leg or synthesis claim here is a new finding.
The documents≠lives cap (receipt and policy documents are not lives
saved) and the synthesis cap both bind at 20.

What would unlock 21–22: a US per-patient receipt denominator
(unsupervised doses / eligible patients, by state stringency
post-2024) linked to retention/mortality, or a post-2024
state-stringency difference-in-differences analysis with a retention
denominator. Promised repairs score 0.

Partition: this record covers the federal/state site-of-dispensing
and unsupervised-dose rule — distinct from payer step-therapy /
prior-authorization records (e.g. `step-therapy-exception-denials`);
do not double-count it with those.

## AI disclosure

This record was produced with AI assistance: an AI system searched and
synthesized the published and public sources listed in
[DATA_PROVENANCE.md](DATA_PROVENANCE.md), extracted the aggregate
numbers in [aggregates.csv](aggregates.csv), and drafted this
summary. No new data were collected and no individual-level data were
used. AI synthesis can misread sources, so every number should be
checked against its source before reuse; `reproduce.py` verifies only
the arithmetic of derived percentages, not the accuracy of the
extraction. This record is **Preliminary and not peer reviewed**, and
is not medical or policy advice for any individual patient.

Licenses: code MIT (`LICENSE-MIT`); text, figure, and derived
aggregates CC BY 4.0 (`LICENSE-CC-BY-4.0`). Third-party sources remain
under their own terms.
