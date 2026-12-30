# Changelog — PLLR pregnancy-letter persistence package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `pllr-pregnancy-letter-persistence`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — research record / working analysis, not
peer-reviewed, not clinical guidance. Entries below record fixes,
reproduction evidence, and claims-audit evidence only; no entry here
changes the status label, and no promotion is logged. Freeze
mechanics (concurrent-edit freeze, root-index sync, manifest
regeneration last) are still owed. Dates are 2026-12-29 unless
stated.

"Independently rerun / audited" below means checked by a separate
team within the same AI-assisted programme that produced the record
— not external peer review.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2). This record has no direct numpy pin, so numpy is pinned transitively at 2.6.0 (the version matplotlib resolves in a fresh install), not the 1.26.4 pinned directly in other records. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

A false comment in `requirements.txt` claiming numpy, pandas, scipy and requests were pinned was removed; only matplotlib is pinned and imported. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Figure title now states the headline qualifier

- The figure title now says the headline is a phrase-based
  floor, matching the wording already used in the README text
  and the figure's text alternative, so the qualifier travels
  with the image itself when it is copied or quoted on its own.
  The figure was regenerated from the shipped figure code and
  shipped result files with the same plotting-library version
  that produced the earlier figure, after first checking that
  the earlier figure could be reproduced exactly; only the
  title line changed. No number, result file, or README claim
  changed. Status remains **Preliminary**; no promotion is
  logged.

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
  Team L7–L8 checking evidence summarised below, which until now
  existed only in internal reports. No number, code, or README
  claim changed in this logging step. Status remains
  **Preliminary**.

## 2026-12-29 — Phrase-wording fix (Team L8)

- The headline numerator is **phrase-based**: it counts generic
  drug names with at least one label revised in 2024 or later
  containing the words "Pregnancy Category" in the pregnancy
  section — 492/3,481 = 14.1% (a phrase-based floor). Earlier plain-language wording
  described that numerator as labels with the phrase followed by
  a letter, which is a different (narrower) count than the one
  computed. Five wording edits (README plain language, key
  numbers, related-record paragraph, and the `reproduce.sh`
  headline print) corrected the description to phrase wording
  throughout. Every number is unchanged; the shipped letter
  breakdown already discloses that 13/492 generics carry the
  phrase without a letter the parser could read, and the letter
  distribution is a parser count, not a hand-verified census.
  Status remains **Preliminary**.

## 2026-12-29 — Independent rerun and claims audit (Team L7)

- A separate team re-ran the full shipped chain from a fresh
  openFDA pull in a scratch copy: all 5 results files and the
  figure regenerated **byte-identical** to the shipped copies.
  An offline reconstruction from the shipped results also
  regenerated byte-identically (6/6 files).
- Headlines reproduced and traced exactly, including
  492/3,481 = 14.1% (phrase-based floor, as above). The audit's own
  deterministic spot-check of 20 matched labels found an actual
  letter assignment in 20/20 (including 2 the parser missed);
  the record's original internal 20/20 spot-check is labelled
  non-archived in the README and the headline does not depend
  on it.
- Claims audit: supporting percentages, dedupe tables, and
  pre-stated kill criteria all recomputed and matched; the
  headline was invariant to alternative duplicate-row choices.
  The one blocker found was the phrase-versus-letter wording
  corrected by Team L8 above; no number moved.
- Caveats retained in full (see README "Limits — read before
  citing"): 14.1% is a phrase-based floor (the denominator includes generic
  names whose labels were not revised recently), not the rate
  among recently revised labels; finding the phrase does not by
  itself prove noncompliance (exemptions, pending updates, and
  listing quirks exist); "marketed" means listed as marketed in
  the FDA directory, not proof units were sold. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README
  for claim, methods, limitations, and reproduction).
