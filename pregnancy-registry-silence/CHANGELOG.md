# Changelog

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

[Back to record README](README.md) · [Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance. This record stays
**Preliminary** (not Settled): a human second coder is still owed,
priority supplements are 1/11 retrieved and searched, and the
validated ATC/class-mapping gate remains open. Entries below record
fixes, reproduction evidence, and claims-audit evidence only; no
entry here changes the status label, and no promotion is logged.
Dates are 2026-12-29 unless stated.

"Independently rerun / audited" below means checked by a separate
team within the same AI-assisted programme that produced the record
— not external peer review.

## 2026-12-29 — REPLACE appendix blocked wording dated; no numbers changed

REPLACE is the riociguat in pulmonary arterial hypertension trial
(Hoeper et al. 2021, doi:10.1016/S2213-2600(20)30532-4;
NCT02891850; PMID 33773120). Its main text was searched and reports
1 pregnancy discontinuation, matching its registry hand total. Its
appendix was not retrieved or searched because the publisher page
presented a bot-wall as of 2026-12-29; it is therefore not
assessable and is not counted as silent or as a zero-hit finding.
This dated blocked wording now appears wherever REPLACE or the
three confirmed-but-unretrieved priority supplements are quoted in
the package and the root index. The priority-supplements gate is
unchanged at 1/11 retrieved and searched, and no count, headline
number, or status changed. Record remains **Preliminary**, not
Settled.

## 2026-12-29 — SUPREME supplement retrieved and searched; 13-row tally 8/13 → 9/13 checked; pregnancy-count 8/24 → 9/24

The SUPREME supplement (Costanzo et al. 2021, secukinumab,
DOI 10.2340/00015555-3816, NCT02394561, PMID 33903916; all 7
supplementary files) was retrieved by lawful public retrieval and
searched 2026-12-29. Fig S2 lists 1 pregnancy discontinuation in
CORE after Week 4 among PASI90 fast responders; no pregnancy
outcome is stated, and fetal/foetal, live birth, abortion,
miscarriage, stillbirth, neonatal and congenital terms had no
hits. Unlike the ravulizumab-301 row, this row was not already
counted in the sampled pregnancy-count: its coded sheet row had
zero pregnan* mentions in the main full text and was coded as
reporting no pregnancy count, so the supplement discontinuation
is a newly found pregnancy count (the same basis on which the
FUTURE 5 supplementary CONSORT count was included). Sampled
counts are therefore now pregnancy-count 9/24 (was 8/24),
fetal outcome 0/24, live-birth 0/24 on material searched as of
2026-12-29, and silent/exclusion-only 15/24 (was 16/24). Other-13
tally is now 9/13 checked (8 text-searched: 6 via PMC OA files +
ITCA 650 via publisher supplement, no pregnancy matches, and
SUPREME supplement searched as above; ravulizumab-301 appendix
read in sections via PMC supplement file), 4/13 no supplement in
the retrieved PMC version, 0/13 confirmed but unretrieved.
Priority supplements remain 1/11 retrieved and searched; the
REPLACE appendix (DOI 10.1016/S2213-2600(20)30532-4) remains
blocked by a publisher bot-wall, not assessable, and is not
counted as silent. Headline unchanged: 7.20/1,000 cohort-mix
average (4,700/652,907); 409/1,549 = 26.4% adverse fetal AE
term; live-birth AE term 0/1,549 adjusted and 0/1,571
unadjusted (AE-term search only); accounted upper bound, not an
estimate, at most 726/4,731 (≤15.35% accounted; at least 84.65%
with no adverse outcome in AE tables). Earlier entries keep
then-current 8/13 and 8/24 wording as labelled history. Status
remains **Preliminary**, not Settled.

## 2026-12-29 — ravulizumab-301 supplement retrieved and read in sections; 13-row tally 7/13 → 8/13 checked

The ravulizumab-301 supplemental appendix (Lee et al., Blood 2019,
DOI 10.1182/blood-2018-09-876136, PMID 30510080 / PMC6367644,
NCT02946463; supplement file `blood876136-suppl1.pdf`, 19 pp.) was
retrieved via PMC and read in sections 2026-12-29 (methodology/eligibility and disposition/results sections; not a full extracted-text search). The only pregnancy
hit is eligibility/contraception wording (p. 10); no pregnancy
count and no fetal, live-birth, abortion, miscarriage, stillbirth,
neonatal or congenital outcome statement was found in the sections
read. An eligibility/contraception mention is not a pregnancy
count or outcome, and this row was already counted in the sampled
pregnancy-count 8/24 from its main publications, so sampled counts
are unchanged: pregnancy-count 8/24, fetal outcome 0/24,
live-birth 0/24 on material searched as of 2026-12-29. Other-13
tally is now 8/13 checked (7 text-searched: 6 via PMC OA files +
ITCA 650 via publisher supplement; ravulizumab-301 appendix read
in sections via PMC supplement file), 4/13 no supplement in the retrieved PMC version, 1/13
confirmed but unretrieved (SUPREME). Headline unchanged:
7.20/1,000 cohort-mix average (4,700/652,907); 409/1,549 = 26.4%
adverse fetal AE term; live-birth AE term 0/1,549 adjusted and
0/1,571 unadjusted (AE-term search only); accounted upper bound,
not an estimate, at most 726/4,731 (≤15.35% accounted; at least
84.65% with no adverse outcome in AE tables). Earlier entries keep
then-current 7/13 wording as labelled history. Status remains
**Preliminary**, not Settled.

## 2026-12-29 — Figure-internal titles carry AE-term scope (wording only)

- `figures/fig1_rate_and_visibility.png` suptitle now reads
  "no live-birth AE term (0/1,549 adjusted; AE-term search only;
  snapshot 2026-12-29)" (left panel already carried
  "cohort-mix average" for 7.20/1,000, 4,700/652,907), and
  `figures/fig2_accounted_outcomes.png` title now reads
  "(accounted share is an upper bound, not an estimate —
  AE-term search only; AE counts cannot be linked to
  individual withdrawals)", matching the README alt text and
  captions. Regenerated with `code/make_figures.py` from the
  committed `results/table7` + `results/table9` only; the
  unedited script first reproduced both shipped PNGs
  byte-identically in scratch, and the edit changes title
  strings only. No number changed: 7.20/1,000 cohort-mix
  average; 409/1,549 = 26.4%; live-birth AE term 0/1,549
  adjusted and 0/1,571 unadjusted (AE-term search only);
  accounted upper bound, not an estimate: at most 726/4,731
  (≤15.35% accounted; at least 84.65% with no adverse outcome in
  AE tables).
  Fig3 unchanged. Status remains **Preliminary**, not Settled.

## 2026-12-29 — ITCA 650 supplement retrieved and searched; 13-row tally 6/13 → 7/13

ITCA 650 supplementary data (Tables 1–2, Figure 1) was lawfully
retrieved via the publisher page and text-searched 2026-12-29:
pregnancy/fetal/birth/abortion/miscarriage/stillbirth/neonatal/
congenital terms all 0 hits, no pregnancy count. Other-13 tally is
now 7/13 searched (6 via PMC OA files + ITCA 650 via publisher),
4/13 no supplement in the retrieved PMC version, 2/13 confirmed but
unretrieved (SUPREME, ravulizumab-301 appendix; normal-browser
visit is the remaining lawful route for each). Sampled-publication
counts unchanged: pregnancy-count 8/24, fetal outcome 0/24,
live-birth 0/24 on material searched as of 2026-12-29. AURORA 2
supplement and ASSURE full text remain unretrieved (Wiley bot-wall
in this environment, not bypassed; normal-browser route noted).
Earlier entries keep then-current 6/13 wording as labelled history.

## 2026-12-29 — 13-row supplements searched 6/13 via PMC OA; FUTURE 5 supplement pregnancy count 7/24 → 8/24

Supplements of the other 13 full-text sampled-publication rows were
lawfully retrieved/text-searched for 6/13 rows on 2026-12-29 via the
PMC Open Access files (CHORDS 3 files, EVOLVE-MS-1 interim, FUTURE 5,
belimumab, deferiprone, e-cigarette; 20 files): no fetal-outcome,
live-birth, abortion, miscarriage, stillbirth, neonatal or congenital
statement in any searched supplement, so any fetal outcome **0/24**
and live-birth count **0/24** are unchanged, scoped to material
searched as of 2026-12-29. The FUTURE 5 supplementary CONSORT lists
1 placebo-arm pregnancy discontinuation (main text silent; matches
the registry hand total 1), so pregnancy-count reporting moves
**7/24 → 8/24** and silent/exclusion-only **17/24 → 16/24**; the
coded sheet row flips to reports-count Y, value 1. Remaining 13-row
supplements: 4/13 no supplement in the retrieved PMC version, 3/13
publisher-only supplements confirmed but unretrieved (SUPREME,
ITCA 650, ravulizumab-301 appendix; no bypass). Priority supplements
gate remains open at **1/11** (REPLACE/AURORA 2/SLE-BRAVE-I still
confirmed-but-unretrieved after a fourth lawful pass; AURORA 2 is
hybrid open access blocked by a publisher bot-wall in this
environment). Applied in coded sheet, `code/05` + regenerated
table15, `code/06` (24/24 checks pass), table9, summary JSON,
README, codebook, and root index; earlier entries keep then-current
7/24 / 0-of-13 wording as labelled history. Headline unchanged:
7.20/1,000 cohort-mix average; 409/1,549 = 26.4%; live-birth AE
term 0/1,549 (AE-term search only). Record remains **Preliminary**,
not Settled.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X14)

- Wording only; no number, status, or gate logic changed. The
  clean install evidenced in this record is Python **3.12.3
  only** (see `requirements.txt` and the rerun record below);
  other Python versions are untested for this record.
  `reproduce.sh` comments and error messages now say so and
  direct users to Python 3.12.3. Its fresh-install gate still
  accepts Python 3.9–3.12 and refuses 3.13+ — that range is wheel
  availability, not a verified-version claim.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — CHORDS publication relinked (was CASTING, mislabelled ENSEMBLE); fetal outcome 1/24 → 0/24, headline unchanged

The sampled North-American CHORDS registry row had been coded to the
parallel European CASTING publication (five (0.7%) pregnancies, no
treatment-related complications or abnormalities — the sole partial
fetal-outcome statement) and mislabelled ENSEMBLE, a third
ocrelizumab trial. That was a coding error, not an accepted
parallel-trial relink. Relinked in the coded sheet to the correct
CHORDS primary publication (full text searched 2026-12-29): pregnancy
discontinuation 10 (1.6%) vs registry hand Pregnancy 7 + Attempts 2,
desire-to-become-pregnant 2 listed separately, no fetal outcome or
live-birth count in the main text; its supplement was not searched
(still one of the 13 full-text rows whose supplements were not
searched). Counts on searched material: pregnancy-count reporting
**7/24 unchanged** (value 5 → 10 for this row; of the 5 first coded,
4 undercount the registry hand total and CHORDS reports 10 vs hand
7), any fetal outcome **1/24 → 0/24**, live-birth count **0/24
unchanged**, silent/exclusion-only 17/24 and silent-where-registry-SAE
12/12 unchanged. Applied in the coded sheet, `code/05` constants +
regenerated `results/table15`, `code/06` expected count (24/24 checks
pass), `results/table9`, `results/summary_reframed.json`, README,
codebook, and root index; earlier entries below keep their then-current
1/24 wording as labelled history and must not be quoted as current.
Headline unchanged: 7.20/1,000 (4,700/652,907, cohort-mix average);
adverse fetal AE term 409/1,549 = 26.4%; live-birth AE term 0/1,549 (AE-term search only);
accounted upper bound ≤726/4,731. Record remains **Preliminary**, not Settled;
supplements gate still open at 1/11.

## 2026-12-29 — Contraception panel updated to v2-validated wording (required/tier); headline unchanged

The rebuilt v2 contraception-text classifier
(`code/10_contraception_classifier.py`) passed a fresh held-out
validation: n=199 (96 event / 103 non-event), disjoint from the n=100
tuning sample, pre-registered thresholds (required sensitivity ≥0.90,
specificity ≥0.95 per cohort, weighted tier agreement ≥0.90), scored
once with no tuning after — required sensitivity 0.988 event / 0.999
non-event, specificity 0.999 / 0.977, weighted exact tier agreement
0.973 (unweighted exact 191/199 = 0.960), κ_w 0.990. Hand labels are from a single blinded AI
coder (not human, no second coder; human second coder still owed),
and the held-out set is now burned for tuning. README panel, PENDING
banner, Methods, Limitations, reproduction note, figure 3 alt/caption,
and the codebook note now report v2-validated required/tier
eligibility-text rates (42.5%, 566/1,332 event vs 43.9%, 1,098/2,500
non-event; sign of the difference not established), with dual-method
(sensitivity 0.716 pooled) and male-partner (0.778 pooled) rows
descriptive/cautioned. The v1 keyword classifier's failures (n=100
sensitivity 0.64 / 0.74; fresh n=199, 0.707 / 0.783) and its
34.5% vs 35.8% keyword-hit rates are retained below only as labelled
superseded history and must not be quoted as current. Tables 10–11 and figure 3 were regenerated under v2 and the README
panel/alt/caption numbers sync-checked against them (including v2
rate-by-tier); final freeze re-grep still required. Record remains **Preliminary**, not Settled. Headline
unchanged: 7.20/1,000 (4,700/652,907, cohort-mix average);
adverse fetal AE term 409/1,549 = 26.4%; live-birth AE term 0/1,549 (AE-term search only); accounted upper bound ≤726/4,731.

## 2026-12-29 — Supplements narrowed 0/11 → 1/11 retrieved and searched; gate still open, no numbers changed

One priority supplement was retrieved and searched: the STRATEGY-PI
supplementary webappendix (no pregnancy matches; no pregnancy count,
fetal outcome, or live-birth outcome), so the supplement figure moves
from 0/11 to **1/11 priority supplements retrieved and searched**.
Three further supplements are confirmed to exist but remain
unretrieved (REPLACE, AURORA 2, SLE-BRAVE-I); 7 abstract-only rows
are supplement not-found (existence not established, including
ASSURE, whose full-text/supplement recheck is still owed); and
supplements of the other 13 full-text rows were not searched. The
supplements gate is therefore narrowed, **not closed**. Applied
wherever the current figure is quoted (README plain summary,
headline table, Figure 1 alt/caption, PENDING gate, claim qualifier,
publication spot-check, limitations; HAND_VALIDATION_CODEBOOK;
`results/table15` + `table9`, `results/summary_reframed.json`,
`code/05_b3_source_tables.py` source strings, per-row notes in
`results/hand_validation_n30_codes.csv`; root index quote + pending
line). Earlier entries below keep their then-current 0/11 wording as
history. No counts changed: pregnancy-count reporting 7/24, any
fetal outcome 1/24, live-birth count 0/24, abstract-only 7/24, all
on searched material; headline unchanged (7.20/1,000, 4,700/652,907,
cohort-mix average). Record remains **Preliminary**, not Settled.

## 2026-12-29 — Audited-headline banner now emitted by code/01 and code/02; no numbers changed

`results/summary_primary.json` and `results/summary_addendum.json`
carry an `_audited_headline_supersedes_rate_fields_in_this_file` banner
(7.20/1,000, 4,700/652,907, cohort-mix average; adverse fetal AE term 409/1,549 = 26.4%; live-birth AE term
0/1,549 (AE-term search only); accounted ≤726/4,731, ≤15.35% upper bound) warning that their
rate fields are raw pre-audit machine outputs. Scripts 01 and 02 did
not emit that banner, so a `reproduce.sh` rerun silently dropped it.
Both scripts now emit the identical banner as the first key
(`AUDITED_HEADLINE_BANNER` in each; keep the two copies
byte-identical). Script 01 also now emits the shipped `test` field,
`analysis` field position, artifact-warning suffix, and trailing
newline, so a rerun regenerates `summary_primary.json` byte-identical
except `elapsed_sec` and reason-type counter key order.
`results/summary.json` carries the same banner and is not regenerated
by any script. Verified in a scratch copy: `reproduce.sh` exit 0,
headline snapshot MATCH (4,700/652,907 = 7.20/1,000, cohort-mix average), banner present
and exact in both regenerated summaries, `summary_addendum.json`
byte-identical to shipped. No headline numbers changed; record
remains **Preliminary**.

## 2026-12-29 — PENDING wording audit: item (5) closed, item (2) narrowed; no numbers changed

README PENDING item (5), prior-work citation verification, is closed:
citation details were checked and re-verified 2026-12-29 and the
corrections applied (see the citation-corrections entry below and
README "Prior work"); the web-only, English-only, 2026-12-29 search
scope and the not-audited near-neighbour works remain stated limits,
not a pending verification. PENDING item (2) now states what the
blind AI second-coder replication did and did not close (30/30,
κ=1.00, on substantive n=30 registry fields; denominator-label
κ=0.56, definitional; abstract-level publication check cannot
validate full-text codes) and that a **human** second coder —
including for duplicate-pair adjudication — is still owed; the
hand-validation, Methods, Limitations, and codebook wordings that
said "no second adjudicator / no inter-rater statistic" are corrected
to match. The PENDING banner now also states that the repository's
Settled checks (independent re-run, claims audit, logged promotion)
are not recorded for this record, so the banner list alone is not
the Settled bar. The root index status entry was corrected where it
still listed phase/era stratification as pending and now quantifies
the supplement gate (0/11 retrieved; 7/24 abstract-level); the
package CC BY 4.0 licence scope example now names ClinicalTrials.gov
records instead of NHANES data. Remaining gates unchanged in kind:
drug-class (ATC) stratification; contraception classifier rebuild +
rerun + fresh-sample revalidation; human second coder; supplements
0/11 with 7/24 abstract-level including the ASSURE recheck. The
record remains **Preliminary**, not Settled. Headline unchanged:
7.20/1,000 (4,700/652,907, cohort-mix average); adverse fetal AE term 409/1,549 = 26.4%;
live-birth AE term 0/1,549 (AE-term search only).

## 2026-12-29 — Duplicate-registration search shipped (code/08 + table17); gate closed, headline unchanged

The systematic duplicate-registration search (PENDING item (4)) is
done and now rerunnable from the package: `code/08_duplicate_search.py`
(exact-key groups for NCT id, normalized titles, org study id,
acronym+sponsor, shared secondary ids, enrollment/women/events and
arm-split fingerprints, sponsor+enrollment+start month; NCT
cross-references; scored near-duplicate candidate pairs; shared
RESULT-PMID proxy; worst-case removal bounds) with aggregate record
`results/table17_duplicate_search.csv` (no NCT ids; candidate-pair
and cross-reference audit lists go to scratch outside the package).
Over all 1,571 event trials: exactly 1 exact-fingerprint pair (the
known substudy pair, one member already removed), 0 org-study-id
duplicate groups, 117 near-duplicate candidate pairs adjudicated
(single coder) as twin/replicate or otherwise disjoint trials.
Worst case (one record per candidate pair removed, 92 records):
rate 7.29/1,000, visibility 375/1,457 = 25.7%, live-birth AE term 0 (AE-term search only)
unchanged — inside the stated sensitivity band. README PENDING (4)
marked done; Methods and Limitations updated (including the
extension-trial estimand caveat: women counted per trial enrollment,
not unique women). `reproduce.sh` runs code/08 after code/07 as an
optional, network-dependent step (skipped with a warning if metadata
cannot be fetched; committed table17 remains the snapshot, and a
drifted rerun writes to scratch instead of overwriting it). Verified
on frozen 2026-12-29 inputs: every aggregate reproduces exactly
(SNAPSHOT MATCH). Headline unchanged: 7.20/1,000 (cohort-mix average); adverse fetal AE term 409/1,549 = 26.4%;
live-birth AE term 0/1,549 (AE-term search only).

## 2026-12-29 — Bound inequalities corrected to strict-true precision; no counts changed

The accounted-outcome bound percentages were rounded to the nearest
1 dp inside inequality statements, which made two of them strict-false
at printed precision: 726/4,731 = 15.3456%, so "≤15.3%" was false, and
4,005/4,731 = 84.6544%, so "≥84.7%" was false. Corrected everywhere
quotable (README plain summary, headline table, Figure 2 alt text and
regenerated figure, claim, bound section, contamination audit,
limitations, which-base table; `results/table7` + `table9` bound
percentages; `results/summary_reframed.json` bound fields and the
`visibility_adjusted` strings in `summary.json` / `summary_primary.json`
/ `summary_addendum.json`; output strings in `code/01` + `code/02`):
**≤15.3% → ≤15.35%** and **≥84.7% → ≥84.65%** (adjusted base;
≤726/4,731 accounted, ≥4,005/4,731 with no adverse outcome in AE
tables — counts unchanged). The duplicate-removed variant had the
same defect and is likewise corrected: ≤726/4,714 = 15.4009% prints
as **≤15.41%** (not ≤15.4%) and ≥3,988/4,714 = 84.5991% as
**≥84.59%** (not ≥84.6%). The unadjusted pair was checked and is
strict-true as printed, so it is unchanged: 921/5,521 = 16.6818%
≤16.7% and 4,600/5,521 = 83.3182% ≥83.3%. `code/03` and
`code/make_figures.py` now round bound percentages outward (nearest
1 dp only when already outward, otherwise outward to 2 dp) so a
re-run cannot reintroduce a false inequality. Earlier changelog
entries below that print the old 15.3%/84.7% forms are the dated
record of what was shipped then and are superseded by this entry; do
not quote those forms.

## 2026-12-29 — Pooled rate labelled cohort-mix average; stratification table added; no numbers changed

The pooled 7.20/1,000 (4,700/652,907) is now labelled a
**cohort-mix average — not a per-trial expectation** everywhere it is
quotable (correction banner, plain-language summary and its table,
Figure 1 alt text/caption, claim, qualifier 1, headline results,
contamination audit, which-base table, limitations, related record,
root index one-liner and detail entry, and the PRIMARY row note in
`results/table2_rate_variants.csv`), with the stratum ranges adjacent:
1.97–23.29/1,000 by phase and 2.86–10.50/1,000 by start era. A new
"Stratification" section and aggregate-only
`results/table16_stratification.csv` (phase/era/intervention-type
proxy; no trial-level rows) report the 2026-12-29 stratification:
adverse AE-term visibility era-flat at 23–29% (p=0.49), live-birth AE
term 0 (AE-term search only) in every stratum, no-adverse-accounted lower bound ≥75% in
every phase stratum. PENDING (1) narrowed accordingly: phase/era/
intervention-type stratification is done; **drug-class stratification
remains an open gate** (validated ATC/class mapping needed;
intervention type is a proxy only). Headline numbers unchanged.

## 2026-12-29 — Publication count corrected 5/24 → 7/24; one linkage relinked (ASSURE, not AIM)

Main texts of 4 of the 11 originally abstract-only sampled publications
were searched (0/11 supplements retrieved; 7/24 still abstract-level).
REPLACE and STRATEGY-PI report pregnancy discontinuations in their
full-text CONSORT/trial profiles (1 and 3 respectively), so sampled
publications reporting a pregnancy count moves **5/24 → 7/24**
(29.2%, Wilson 95% 14.9–49.2; S1 2/6, S2 2/8, S3 3/10) and silent or
exclusion/contraception-mention only moves 19/24 → 17/24, on searched
material. The old "all five undercount the registry hand total" note
now applies only to the 5 first coded: REPLACE's 1 matches its hand
total and STRATEGY-PI's 3 exceeds its hand total of 1. No fetal
outcome or live-birth count was found in the newly searched material,
so **any fetal outcome 1/24 and live-birth count 0/24 stand on
searched material** for the 24 sampled located publications (silent
12/12 unchanged); supplements remain unchecked, so absence elsewhere
is not verified. One coded publication linkage was wrong: NCT00048932
is the ASSURE trial, not AIM — the coded sheet now links PMID 16947384
(Weinblatt 2006, ASSURE primary; abstract silent) instead of the AIM
PMIDs, with full-text/supplement recheck still owed. Applied in README
(pending gate, plain summary, headline table, Figure 1 alt/caption,
claim, qualifier, spot-check, limitations), HAND_VALIDATION_CODEBOOK,
`results/table9` + `table15`, `results/summary_reframed.json`,
`results/hand_validation_n30_codes.csv`, `code/05` constants,
`code/06` expected aggregates, and the root index publication line.
Registry headline numbers unchanged.

## 2026-12-29 — Prior-work citation corrections (Team A8 gate edits E1–E9); no numbers changed

Citation audit (18 claim-rows: 8 verified, 9 partial, 1 wrong,
0 unverifiable) applied to README Prior work and two qualifier/
limitation lines. Bilinski & Emanuel 2025 corrected to
*Am J Obstet Gynecol* 2025;232(4):e136–e139 with PMID 39761826, full
90,860 → 44,160 sample flow and exact eligibility criteria, and
"exclusion/permission at entry" (not enrollment). Schoenmakers 2026
parenthetical now gives the 26/35 denominator, the 39/23/17/29 outcome
split, "unintended" pregnancies, and notes SmPCs are public. The
emergency-vaccine study now has a full citation (Minchin et al.,
*Vaccine* 2023;41(35):5159–5181) with outbreak/registry scope. Omoz-Oarhe
gains PMID 37820116. ICH E21 dates un-conflated (Step 2 endorsed
2025-05-14; EMA CHMP Step 2b adopted 2025-05-22; consultation closed
2025-09-15) with a link, and the structured-field proposal is no longer
attributed to E21: the ClinicalTrials.gov inclusion/enrollment field is
Bilinski, Sullivan & Lee (STAT, 2026-09-21), and a structured aggregate
pregnancy-outcome field is this record's own proposal. Two
near-neighbour works acknowledged (GLP-1 regulatory-documents review,
*Diabetes Obes Metab* 2025; late-stage vaccine-trial records inclusion
review, *Vaccine* 2023;41:7076–7083). "Sponsors commonly collect"
softened to "may be collected … reportable to regulators in at least
some settings"; conditionally-required participant-flow reasons now
cite the ClinicalTrials.gov results definition and "incomplete and
patterned" softened to "incomplete". Headline numbers unchanged
(7.20/1,000, cohort-mix average; adverse fetal AE term 409/1,549 = 26.4%; live-birth AE term 0/1,549 (AE-term search only)). Earlier
changelog entries describing Bilinski as measuring
"exclusion/enrollment" and Schoenmakers as measuring "non-public EMA
dossiers/SmPCs" are superseded by this entry.

## 2026-12-29 — Contraception panel relabelled keyword-hit/descriptive-only (validation FAILED); headline unchanged

Hand validation of the contraception-text classifier (blinded
stratified n=100, 2026-12-29) failed: contraception-required
sensitivity **0.64 event / 0.74 non-event**, specificity **1.00** in
sample (26 false negatives, 0 false positives pooled), exact tier
agreement 67/100. The shipped **34.5% vs 35.8% is a keyword-hit
rate, not a requirement prevalence**; Rogan–Gladen bias-corrected
estimates are **≈54% (54.2%, 43.2–68.3%) vs ≈48% (48.4%,
39.7–57.1%)**, corrected difference +5.8pp (95% −9.9 to +21.8) with
**sign not established**. Relabelled throughout (README PENDING
banner, panel heading/caveats/tables/figure alt text and caption,
Methods, Limitations, reproduction note; `results/table10` +
`table11` labels; `code/04` docstring/labels/titles and regenerated
fig3; `HAND_VALIDATION_CODEBOOK.md`; `code/05` table-14 note):
panel is descriptive-only keyword-hit rates, all prevalence,
event-vs-non-event similarity, and strictness-tier comparison claims
removed or qualified as classifier-tier descriptions (tier 2 almost
entirely classifier error, 17/20 sampled hand-code as required;
tier 4 includes methods false positives). Pregnancy-mention,
pregnancy-test, WOCBP, and abstinence rows validated well
(sensitivity ≥0.95 pooled) and stand as text-mention rates. Panel
stays Preliminary/descriptive-only until the classifier is fixed,
rerun, and revalidated on a fresh blinded sample. Headline
unchanged: 7.20/1,000 (cohort-mix average); adverse fetal AE term 409/1,549 = 26.4%; live-birth AE term 0/1,549 (AE-term search only).
The historical "Contraception-strictness descriptive panel added"
entry below is superseded on interpretation by this entry — its
percentages are keyword-hit rates, not prevalences.

## 2026-12-29 — reproduce.sh PEP 668 venv fallback; no numbers changed

`reproduce.sh` now uses your `python3` as-is when every package in
`requirements.txt` is already importable, and only otherwise installs
them into a `.venv` in scratch (with a `python3-venv`/`ensurepip`
hint if venv creation is unavailable) — the same fallback pattern as
the other records, instead of always building a venv. The README's
equivalent-steps chain now runs inside a venv instead of a bare
`pip install`. One-command reproduction is unchanged; headline
numbers are unchanged (7.20/1,000, cohort-mix average; adverse fetal AE term 409/1,549 = 26.4%; live-birth AE
term 0/1,549 (AE-term search only)).

## 2026-12-29 — Audited-rate algorithm shipped (code/07); no numbers changed

The sequential-period / true-reason algorithm behind the headline rate
(7.20/1,000, cohort-mix average; 4,700/652,907) now ships as `code/07_audited_rate.py`,
adapted with provenance from the original audit scripts (reason taxonomy,
overall/cumulative period exceptions, total/overall flow-group dedup,
definite-22 / probable-11 / duplicate lists with rationale, ambiguous
follow-up adjustment, Garwood Poisson CI). It runs from script 01's
cohort file plus a refetched participant-flow cache, writes only
git-ignored `data/audited_rate_*.csv`, and reports MATCH/DRIFT against
the committed snapshot without overwriting `results/`. Verified on frozen
2026-12-29 inputs: PRIMARY and all shipped sensitivities reproduce
exactly (4,700/652,907; 4,598/650,576; 4,579/650,576; 4,164/650,576;
4,820/652,907). The record remains **Preliminary** and the headline
snapshot-dependent: a live re-pull will drift as the registry changes.
`reproduce.sh` now runs script 07 after script 03; `scipy` added to
`requirements.txt`.

## 2026-12-29 — Publication wording scoped to the 24 sampled publications

Wording only, no numbers changed. The claim-block sentence
"Publications are not a hidden reservoir" overclaimed a 24-publication
sample (11/24 abstract-only, supplements unchecked, single coder) and
has been replaced everywhere it could be quoted (README claim, plain
summary, headline table, Figure 1 alt text/caption, qualifier 2,
publication spot-check, limitations; `results/table9` + `table15`
notes, `code/05` table-15 constants, `results/summary_reframed.json`
scope field) with the scoped form: in the 24 sampled located
publications, any fetal outcome 1/24, live-birth count 0/24, and
silent in 12/12 where the registry SAE table had an adverse fetal
outcome; outcomes in unsampled publications, supplements, or other
venues cannot be excluded. Prior-work differentiation made explicit:
Bilinski 2025 measures exclusion/enrollment, Schoenmakers 2026 measures
non-public EMA dossiers/SmPCs (CNS), neither the ClinicalTrials.gov
flow/AE record audited here.

## 2026-12-29 — Hand-validation (n=30) disclosure: coded sheet + codebook shipped

No numbers changed. The single-coder (AI agent) hand validation and
publication spot-check are now fully disclosed in
`HAND_VALIDATION_CODEBOOK.md` (what was hand-coded vs scripted, stratified
sampling S1/S2/S3 = 10/10/10 from N=899/474/198 with seed 20261229 and why
the seed alone cannot redraw the sample, weighting, coder/AI status with no
second adjudicator, publication-check limits incl. 11/24 abstract-only and
supplements unchecked, field definitions, reproducibility limits). The
per-trial derived codes ship as `results/hand_validation_n30_codes.csv`
(30 rows; coder judgements + public NCT/PMID identifiers only — no raw
registry dump, no verbatim text, no participant-level data; same identifier
policy as the 22 definite-contamination NCT IDs), and
`code/06_verify_hand_codes.py` recomputes the table-15 aggregates from that
sheet (24/24 checks pass). The superseded strict-substring field is shipped
only under the name `artifact_strict_substring_DO_NOT_QUOTE`. Headline
unchanged: rate 7.20/1,000 (cohort-mix average); adverse AE term 409/1,549 = 26.4% adjusted
(419/1,571 = 26.7% unadjusted); live-birth AE term 0/1,549 (AE-term search only; 0/1,571).

## 2026-12-29 — Audited rate 7.20/1,000 (cohort-mix average) + contamination-adjusted visibility

Headline rate replaced: **7.20 pregnancy-withdrawal events per 1,000
women enrolled (4,700/652,907; Poisson 95% CI 6.99–7.41; sensitivity
7.0–7.4/1,000, hard bounds 6.4–7.4), a cohort-mix average**, after removing 22
definite-contamination trials (pregnant/seeking-pregnancy/ART/
pregnancy-outcome cohort at enrollment, +1 IUD trial; 790/5,521
maximum-period events, 110,515 women) and 1 duplicate record, counting
true-pregnancy reasons only (−661 non-true reasons), and summing
sequential participant-flow periods with overall/cumulative exceptions
(+454 events). The earlier **6.86/1,000 (rounded 6.9) is superseded and
must not be quoted as the headline**; it and the 6.85/6.56/6.54 variants
are retained only as labelled unadjusted sensitivities (README, tables
2/7/14, summary_reframed.json; raw summary*.json rate fields carry a
supersession block). Visibility is now reported
definite-contamination-adjusted first, unadjusted alongside: refined
adverse AE term **409/1,549 = 26.4%** (unadjusted 419/1,571 = 26.7%),
unrefined 414/1,549 = 26.7% (424/1,571 = 27.0%), live-birth AE term
**0/1,549** (AE-term search only; 0/1,571), accounted upper bound ≤726/4,731 = 15.3% [superseded precision — see bound-correction entry above]
(≤921/5,521, ≤16.7% unadjusted; see B1 entry below). The 22 removed
trials carried 10 refined/unrefined adverse trials and 0 live-birth-AE-term
trials. Figures 1–2, tables 1/2/7/9/12/13, JSONs, README, package
index, and companion cross-reference updated accordingly. Earlier
entries below that headline 6.86/1,571-base numbers are superseded by
this entry.

## 2026-12-29 — Accounted-outcome figure replaced by a valid counting bound (B1)

The earlier same-day "accounted vs no accounted outcome" share summed
per-term maximum affected counts over refined AE terms and read that
total as a lower bound on accounted withdrawal events (and its
complement as events with no outcome). That sum double-counts people
across terms, includes affected participants whose pregnancy never
caused a withdrawal and pregnancy-target cohorts, and cannot be linked
to individual withdrawals — it bounded nothing in either direction and
must not be quoted; the figure has been removed from the README,
tables, JSONs, figure 2, and code/03. Replaced by a person-level
counting bound in the valid direction: accounted events in a trial are
distinct people each contributing at least one to the sum of
`numAffected` over all refined AE term/group cells, so accounted ≤
Σᵢ min(eventsᵢ, cell-sumᵢ), and the complement lower-bounds events with
no adverse outcome in the AE tables. Adjusted
(definite-contamination-removed) base: accounted ≤726/4,731 = 15.3% [superseded precision — see bound-correction entry above],
no adverse outcome in AE tables ≥4,005/4,731 = 84.7% [superseded precision — see bound-correction entry above]. Unadjusted:
≤921/5,521 (≤16.7%), ≥4,600/5,521 (≥83.3%). The accounted share itself is
not identifiable from registry aggregates and could be well below the
upper bound. A distinct-person lower bound (largest single AE cell per
trial summed: 609 adjusted, 737 unadjusted) is reported in table7/9
and summary_reframed.json explicitly as not a share of events.

## 2026-12-29 — Strict-substring artifact scrubbed from JSON outputs

The superseded strict substring-search fields (the term-list artifact
described in the headline-correction entry below; that entry's labelled
warning is the only retained mention of its figure, which must not be
quoted) have been scrubbed from `results/summary.json` and
`results/summary_addendum.json` — all six `fetal_terms_*_LB_misc_SB*` /
`*_congenital_only` fields in each — and replaced by a labelled
`_artifact_warning_strict_substring_DO_NOT_QUOTE` field carrying no
quotable value. `code/02_robustness.py` no longer emits those fields, so
a re-run cannot reintroduce them. The strict fields in
`results/summary_primary.json` (and `code/01_fetch_and_primary.py`) are
renamed `artifact_strict_substring_DO_NOT_QUOTE__*` with the same warning.
Primary/sensitivity labelling synced: on the unadjusted 1,571-trial base
the refined **419/1,571 = 26.7%** is primary and the unrefined
424/1,571 = 27.0% is a labelled sensitivity only — including the README
correction banner (no longer a 26.7–27.0% range headline), this
changelog, the results tables/JSONs (424 always labelled
unrefined/sensitivity), and `code/03_contamination_and_adverse_scan.py`
(keys renamed `*_primary` / `*_unrefined_sensitivity`). No other numbers
changed by this scrub.

## 2026-12-29 — Live-birth zero scoped to AE-term search (B4)

Wording-only scoping, no numbers changed. Live birth 0/1,571 is an
AE-term search result (serious/other AE terms containing "live
birth", ≥1 affected; code/03); other registry fields were not
searched cohort-wide for live-birth or other normal-outcome counts.
The README title, claim, headings, figure titles/captions/alt text,
tables, `results/summary_reframed.json`, and the package index row
now say "live-birth AE term" / "adverse vs live-birth AE-term
visibility" instead of claiming normal outcomes are absent from
the public registry as a whole. Earlier entries below that use the
broader phrasing are superseded on scope by this entry.

## 2026-12-29 — Contraception-strictness descriptive panel added

Added a descriptive panel (README section, `results/table10` +
`results/table11`, `figures/fig3_contraception_strictness.png` via
`code/04_contraception_panel.py`): contraception required in posted
eligibility text in 460/1,332 (34.5%) drug/biological event trials vs
894/2,500 (35.8%) in a random non-event sample; "highly effective"
specified 7.2% vs 5.4%; dual method 3.1% vs 3.1%. Tier rates within
event trials are non-monotone and confounded and are presented with
caveats first; no claim that requirements fail or succeed. Panel uses
the 1,471 worked-analysis base (1,332 subset for prevalence), not the
1,571 headline base. Classifier is rule-based and not hand-validated.
[Superseded on interpretation by the relabel entry at the top of this
changelog: percentages above are keyword-hit rates, not prevalences.]

## 2026-12-29 — Headline refined to W2 claim (419/1,571 = 26.7%)

The headline adverse-visibility figure is now the refined MedDRA scan
(excluding partner/threatened/imminent terms): **419/1,571 = 26.7%**
of event trials, with a live-birth AE term **0/1,571** (AE-term
search only; see B4 entry above) and
**0/24** in located publications, and an accounted-outcome share
figure that has since been withdrawn and replaced by a valid counting
bound (see the B1 entry at the top of this changelog; do not quote
the superseded figure). The unrefined 424/1,571 = 27.0% is retained in the tables
as a sensitivity only. Figure 1 now plots the refined figure and the
0/24 publication count; new Figure 2 shows accounted vs unaccounted
events. Added `reproduce.sh` as the one-command reproduction entry
point. Claim scope unchanged: public-registry visibility silence /
adverse-vs-live-birth AE-term visibility, not absence of follow-up (EMA dossier
work, Schoenmakers et al. 2026, shows internal follow-up exists).

## 2026-12-29 — Headline correction: strict fetal-term figure removed

An earlier same-day version of this record headlined "strict
fetal-outcome terms in only 1.9% of event trials" (30/1,571), from a
substring search for "live birth" / "miscarriage" / "stillbirth" in the
results section. **That figure is a term-list artifact and must not be
quoted.** MedDRA adverse-event terms use different wording — "abortion
spontaneous", "abortion induced", "ectopic pregnancy", "foetal death" —
none of which the strict substring list matched, so the search missed
most adverse outcomes that are in fact visible in the registry.

With an expanded MedDRA term set scanned over all 1,571 kept event
trials, an adverse fetal-outcome term with ≥1 affected participant
appears in 424/1,571 = 27.0% of trials on the unrefined scan — since
refined the same day to the primary **419/1,571 = 26.7%** (excluding
partner/threatened/imminent terms; see the W2 entry above), with
424/1,571 = 27.0% retained as a labelled sensitivity only — while **a
live-birth AE term appears in 0/1,571** (AE-term search only; see B4
entry above). The claim was therefore reframed from "fetal outcomes are
rarely visible" to "**outcome ascertainment is adverse-only: adverse
outcomes leak through safety tables, normal outcomes are structurally
absent**" [scope since narrowed to AE-term visibility — see B4 entry
above] — a stronger and defensible statement about public registry
visibility (not about whether sponsors followed up privately).

Changes made with this correction:

- README rewritten around the adverse-vs-live-birth AE-term claim, with plain-language
  summary, headline table with stated bases, and base reconciliation
  (1,571 headline base vs the 1,471 worked-analysis sensitivity).
- The strict-substring bar removed from
  `figures/fig1_rate_and_visibility.png` (and `code/make_figures.py`).
- `results/table3_fetal_outcome_visibility.csv` (the strict-substring
  table) deleted; the strict-substring row removed from
  `results/table9_adverse_only_visibility.csv`.
- Raw machine outputs `results/summary.json` and
  `results/summary_addendum.json` initially still contained the
  strict-substring counts as bare fields; those fields have since been
  scrubbed and replaced by a labelled artifact warning (see the
  strict-substring scrub entry in this changelog), and script 02 no longer regenerates
  them.

## 2026-12-29 — Initial preliminary record

80,279 trials screened; 1,571 kept pregnancy reason-not-completed
trials; 5,521 maximum-period events; 6.86 events per 1,000 women
enrolled (lower bound; audited range 6.54–6.86 after the contamination
audit). Preliminary, not peer-reviewed, registry-visibility audit only.
