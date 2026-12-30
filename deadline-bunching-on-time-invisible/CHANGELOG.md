# Changelog — deadline-bunching package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `deadline-bunching-on-time-invisible`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — research record / working analysis, not
peer-reviewed. Registry-timing audit only; no claim about any
sponsor's intent or about the content of any trial's results.
Entries below record fixes, reproduction evidence, and
claims-audit evidence only; no entry here changes the status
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
  now existed only in internal reports. No number, code, or
  README claim changed in this logging step. Status remains
  **Preliminary**.

## 2026-12-29 — PRESTATE do-not-quote warning (Team L10)

- `results/PRESTATE.md` now opens with a dated do-not-quote
  warning, and superseded passages in the historical
  pre-statement are struck through in place with their original
  wording preserved for provenance: discovery-cohort
  diabetes/incretin slices that shipped code and
  `results/summary.json` do not reproduce (the shipped slices
  are the pooled 2024+2025H1 descriptive rows), a superseded
  rounded discovery gap, and the "at least two years past
  primary completion" claim (correct figure: at least 728 days
  past primary completion at the 2026-12-29 pull, just under two
  years for the latest possible date, with day-365 outcomes
  still fully determined). An automated check confirmed no
  unqualified stale form remains outside the struck/erratum
  context. README, `results/summary.json`, code, and figure
  hashes were unchanged by this fix. Note: the struck figures
  remain readable text — the warning at the top of the file
  travels with them and they must not be quoted as results.

## 2026-12-29 — Comparator and traceability wording fixes (Team L8)

- Comparator corrected everywhere it is described: the contrast
  is INDUSTRY versus `leadSponsor.class` = OTHER **only**; all
  other sponsor classes (NIH, federal, network, individual,
  other-government, unknown) are excluded. Earlier wording
  named only NIH/federal exclusions, which misdescribed why the
  denominators sum to less than the cohort size. No number
  changed.
- Untraceable discovery-cohort slice figures were removed from
  the README (replaced with a pointer to the shipped pooled
  descriptive rows) and qualified by dated erratum in
  `results/PRESTATE.md`; the "≥2 years past primary completion"
  wording was corrected to at least 728 days (see Team L10
  entry above). `results/summary.json`, code, and figure were
  hash-verified unchanged.

## 2026-12-29 — Independent rerun and claims audit (Team L7)

- A separate team re-ran the shipped code from a fresh live
  ClinicalTrials.gov API v2 pull in a scratch copy:
  `results/summary.json` and the figure regenerated
  **byte-identical** to the shipped copies, and the pre-stated
  verdict printed PASS.
- Held-out (2024) headlines reproduced exactly: H1, first
  submission in the final allowed month, 447/1,101 = 40.6%
  industry versus 253/867 = 29.2% OTHER-class, difference
  **+11.42 percentage points** (95% CI 7.23 to 15.61); H2,
  posted within 365 days among on-time submissions,
  157/627 = 25.0% versus 192/481 = 39.9%, difference
  **−14.88 pp** (95% CI −20.41 to −9.34); on-time submission
  627/1,101 = 56.9% versus 481/867 = 55.5%. The descriptive
  2025H1 attenuation also reproduced: 157/467 = 33.6% versus
  126/389 = 32.4%, difference **+1.23 pp** — whether that
  shrinkage is real convergence or recent-cohort censoring
  cannot be separated here, so the confirmed claim is the
  2018–2024 pattern. (README rounds these to +11.4 / −14.9 /
  +1.2 pp; same cells.)
- Claims audit: every README number traced to
  `results/summary.json` and recomputed from counts; the
  discovery cohort (2018–2023) is labelled post-hoc and the
  held-out cohort is disjoint from it (0 overlapping trials).
  The three wording/trace defects found — comparator
  description, untraceable discovery slices, and the
  two-years wording — were fixed by Teams L8 and L10 above; no
  headline moved. One honest bound: the package alone cannot
  prove the pre-statement preceded the held-out pull (no
  in-package timestamp/hash); that provenance rests on internal
  attestation.
- Caveats retained in full (see README "Limitations"):
  submitting at the deadline is legal — this is about public
  visibility timing, not rule-breaking or sponsor intent; the
  comparator is the OTHER sponsor class only, not a pure
  academic comparator; endpoints use a 365-day
  operationalisation of the 12-month rule. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README
  for claim, methods, limitations, and reproduction).
