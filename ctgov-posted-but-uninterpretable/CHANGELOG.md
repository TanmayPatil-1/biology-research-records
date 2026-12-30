# Changelog — ClinicalTrials.gov posted-but-uninterpretable package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `ctgov-posted-but-uninterpretable`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — research record / working analysis, not
peer-reviewed, not clinical guidance. Registry-visibility audit
only: every number is about visibility in the public record, never
noncompliance. Entries below record fixes, reproduction evidence,
and claims-audit evidence only; no entry here changes the status
label, and no promotion is logged. Freeze mechanics
(concurrent-edit freeze, root-index sync, manifest regeneration
last) are still owed. Dates are 2026-12-29 unless stated.

"Independently rerun / audited" below means checked by a separate
team within the same AI-assisted programme that produced the record
— not external peer review.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2). This record has no direct numpy pin, so numpy is pinned transitively at 2.6.0 (the version matplotlib resolves in a fresh install), not the 1.26.4 pinned directly in other records. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

A false comment in `requirements.txt` claiming numpy, pandas, scipy and requests were pinned was removed; only matplotlib is pinned and imported. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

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

## 2026-12-29 — Rerun and audit evidence logged in-package (Team L11)

- This `CHANGELOG.md` added (previously missing) to record the
  Team L7–L10 checking evidence summarised below, which until
  now existed only in internal reports and a draft. No number,
  code, or README claim changed in this logging step. Status
  remains **Preliminary**.
- Denominator wording, corrected in the README and verified at
  logging time: hand-checking the subgroup-proxy hits found true
  demographic breakouts in **2 of the 5 validation proxy hits**
  (2/600 = 0.3% **of the validation sample**) and 2 of 3
  original-sample hits; pooled, 4 of 8 proxy hits
  (4/1,200 = 0.3% of sampled trials). Earlier wording described
  2/600 as a share "among proxy hits", which mislabelled the
  denominator. The proxy can also miss breakouts carried in
  outcome-measure titles, so the hand-checked count is not a
  census true rate; the full true rate is somewhat higher and
  unmeasured.

## 2026-12-29 (evening ET; 2026-12-30 UTC) — Clean rerun PASS (Team L10)

- A separate team re-executed the shipped code end-to-end in a
  scratch copy outside the package tree against the live
  ClinicalTrials.gov API v2: `bash reproduce.sh` exit 0 with
  self-check MATCH (532 s), then
  `python3 code/02_handcheck_trace.py` exit 0 (hand-check
  30/30, drift assertions passed).
- All headlines reproduced exactly: eligible 9,734; pooled
  Phase 3 randomised trials with zero primary statistical
  analyses 99/349 = 28.37%; Limitations & Caveats empty
  1,075/1,200 = 89.58%; subgroup proxy 8/1,200 = 0.67% with
  hand-checked true breakouts 2 of 5 validation proxy hits and
  2 of 3 original hits (denominators as corrected above);
  attrition nonstandard share 38.08% pooled.
- `results/summary.json` and four CSVs (`handcheck_trace.csv`,
  `subgroup_proxy_adjudication.csv`, `harmonization_top50.csv`,
  `reason_strings_validation.csv`) regenerated byte-identical.
  Two cosmetic byte differences, neither affecting any number:
  `table1_composite_legs.csv` regenerates with CRLF line
  endings (shipped copy is LF; content identical), and the
  figure regenerates under the pinned matplotlib 3.8.4 versus
  the shipped 3.6.3 render.
- Known minor notes recorded, not fixed in that pass: the
  sponsor split (industry 36/133 versus OTHER-class 19/37 in
  the validation leg) omits the 10 FED/NETWORK/NIH trials
  because the code only emits sponsor classes with n ≥ 10, so
  "OTHER" is the specific lead-sponsor class, not all
  non-industry; and the `reproduce.sh` header comment about
  where trial-level CSVs go is stale relative to the script's
  scratch-outside-tree handling.

## 2026-12-29 — Independent re-audit of fixes (Team L9)

- A separate team re-audited the Team L8 fixes below without
  trusting them: headlines recomputed from
  `results/summary.json` (99/349 = 28.37%, 1,075/1,200 =
  89.58%, proxy 8/1,200 = 0.67%); figure alt text checked
  value-by-value against the figure; the prior-work figure
  verified at its primary source; hand-check trace CSV checked
  row by row (30 rows, machine = adjudicated 30/30); subgroup
  adjudication wording checked (subject to the denominator
  correction logged above, found later by Team L10's attacker
  pass). Shipped code was not executed in that pass; the clean
  scratch rerun it called for is the Team L10 entry above.

## 2026-12-29 — Alt-text, prior-work, and hand-check trace fixes (Team L8)

- Figure alt text rewritten to describe the actual dot plot
  with Wilson confidence intervals, including all nine
  original/validation/pooled values; the unplotted baseline leg
  is now stated as table-only.
- Prior-work adverse-event figure corrected to the primary
  source (Xie et al., JAMA Ophthalmology 2024: sex/gender-based
  adverse-event analysis in 9.4% of 85 trials, with the
  5.9%/3.5% split explained), replacing a partial figure quoted
  from an editorial.
- Hand-check provenance shipped: new
  `code/02_handcheck_trace.py` (fully specified seeded draw,
  fails loudly on registry drift), `results/handcheck_trace.csv`
  (30/30 classifications correct on field-by-field inspection),
  and `results/subgroup_proxy_adjudication.csv` (all 8 proxy
  positives adjudicated). Untraceable screening figures were
  removed rather than left citable. Headlines unchanged:
  99/349 = 28.4%, limitations empty 1,075/1,200 = 89.6%.

## 2026-12-29 — Independent rerun and claims audit (Team L7)

- A separate team re-ran the shipped analysis against the live
  registry in a scratch copy: eligible total re-derived as
  9,734 exactly, samples disjoint (600+600), and
  `results/summary.json`, two CSVs, and the figure regenerated
  byte-identical (`table1` content-identical, line endings
  only). Headlines reproduced exactly: 99/349 = 28.4% zero
  primary analyses, limitations empty 1,075/1,200 = 89.6%,
  baseline sex/race present 1,200/1,200 each, subgroup proxy
  8/1,200 = 0.7%.
- Claims audit: supporting numbers traced and recomputed;
  proxy versus hand-checked true breakouts distinguished (with
  the denominator wording later corrected as logged above).
  The three defects found — inaccurate alt text, the
  prior-work figure, and untraceable hand-check/screening
  claims — were fixed by Team L8 and re-audited by Team L9.
- Caveats retained in full (see README "Pending gates" and
  limits): statistical-analysis entry is only conditionally
  required and the Limitations field is optional, so this
  measures public-record visibility, not compliance; pending
  enhancements (full-cohort census, publication matching,
  subgroup schema audit beyond group titles, attrition
  harmonisation beyond the top 50 with a second mapper) remain
  open. Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README
  for claim, methods, limitations, and reproduction).
