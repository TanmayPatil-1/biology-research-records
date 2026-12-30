# Analysis plan, written before the census ran (2026-12-30)

Public ClinicalTrials.gov API v2 only; aggregates only; no
participant-level data; no history or internal endpoints. An earlier,
simpler measurement (the broad proxy cohort) gave 47.49% first posted
with major QC comments overall and 66.60% among FDA-regulated trials
with a U.S. site, versus 1.29% among non-FDA-regulated trials, with a
median of 47 days from major-comment posting to QC-concluded posting.

## Definitions to test

- First major-comment posting: the registry field
  `derivedSection.miscInfoModule.submissionTracking.firstMcpInfo.postDateStruct.date`
  (API field `FirstMCPPostDate`) is present — the date results were
  first posted with major QC comments.
- Broad proxy cohort: interventional, has results, first posted
  2018–2024, first results submitted 2020–2024, trial start on or after
  2017-01-18. Expect replication of 7,373/15,527 = 47.49%.
- Extended cohort (defined by submission date, to avoid truncation by
  posting date): interventional, first results submitted 2017–2025,
  start on or after 2017-01-18 as the primary rule, with sensitivities
  for the applicable-trial initiation rule (start or primary completion
  on or after 2017-01-18) and for submission windows 2020–2023
  (mature), 2024, and 2025 (right-censored, flagged).
- Pending submissions: first major-comment posting present in the
  release marker but no QC-concluded posting date yet at the snapshot.
  These fall outside the broad proxy denominator; quantify them rather
  than silently dropping them.
- ACT-like reconstruction, in tiers: broad proxy; then FDA-regulated
  drug or device with a U.S. site; then additionally phase not
  exclusively early Phase 1 / Phase 1 (multi-phase counted once by
  highest phase, missing phase kept separate) — this tier is the
  headline ACT-like cohort; then additionally intervention type
  drug/biologic/device. IND/IDE status is not a public field and must
  be disclosed as unobservable. FDA flags and site countries are
  current-record values, not values at submission.

## Stop and weakening criteria (pre-stated)

1. Replication: broad proxy share differs from 47.49% by more than
   1 percentage point without explanation → weaken; snapshot drift
   must be itemised, not hand-waved.
2. Denominator: ACT-like share under 25% → abandon the headline
   magnitude; 25–50% → weaken and reframe; 50% or more survives as a
   majority claim.
3. Gating check: non-FDA-regulated share at or above 10%, or the
   FDA-plus-U.S. share minus the non-FDA share under 20 points → the
   field does not behave as gated to applicable trials → abandon the
   interpretation.
4. Censoring: adding pending submissions and post-2024 postings moves
   the mature-cohort (submitted 2020–2023) share by more than
   5 points versus the truncated version → report the corrected
   figure only.
5. Hand-validation: under 90% of a bounded sample concordant between
   single-record API responses and list extraction, with sane date
   order (submit ≤ major-comment posting ≤ QC-concluded posting, or
   explained) → stop pending an extraction fix.
6. Timing: median major-comment-posting to QC-concluded posting under
   14 days in the mature cohort → drop the duration claim (the share
   may survive alone).
7. Prior work: a registry-wide census of the major-comment share
   already published → drop any novelty claim (the measurement may
   still be note-grade).

Framing rule regardless of outcome: never a verdict on trial quality
or legal compliance; only "first posted with major QC comments".

## Outputs

Aggregate tables (JSON/CSV), analysis code, and a hand-check sample.
Fetched counts and unique trial identifiers are asserted per slice.
