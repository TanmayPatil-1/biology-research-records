# Changelog — pulse session panel / NHANES package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `pulse-session-panel`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — methods-panel research record, not
peer-reviewed, not clinical guidance, and not a standalone diagnosis
claim: this panel quantifies how much attended examination session
shifts measured pulse and round-number threshold crossings, so
pulse/tachycardia analyses can adjust or stratify by session. That
panel qualifier is inseparable from the record and from any status
label it may carry in future; it does not settle a diagnosis or a
standalone headline claim, and status does not transfer or inherit
through citation, grouping, or linking (including through the
session bundle, which this panel is omitted from by scope). Entries
below record reproduction evidence and claims-audit evidence only;
no entry here changes the status label, and **no promotion is
logged**. "Independent" below means a separate team within the same
AI-assisted programme — not an external reviewer and not peer
review — running the packaged code as written, not an own-code
reimplementation. For the avoidance of doubt, a future "Settled"
label, if ever promoted and logged, would still not mean peer
review or clinical guidance. Dates are 2026-12-29 unless stated.

## 2026-12-29 — Transitive dependencies pinned; reproduction now checks its own headline numbers; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

`reproduce.sh` now checks the regenerated headline values against this record before reporting success, and fails (exit 1, no success status) if they differ: afternoon/evening vs morning pulse +1.88 bpm [95% CI +1.46, +2.30] and pulse >=90 bpm +2.76 percentage points [+1.79, +3.73] (n=20,592). The check reads the contrast table the script just regenerated. It was tested against intact and deliberately perturbed values (perturbed values fail as intended); a fresh-download run with this gate in place passed end to end (exit 0, headline values matched). No results changed.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Summary and caption wording now says "attended"

- Wording only; no number, result, or status changed. In the
  plain-language summary, headline wording, and figure captions,
  session contrasts now say the session was the one a person
  attended (for example, an adjusted attended-evening contrast),
  not a session assigned to them, matching the wording already
  used in this record's title and figure descriptions. Repeated
  shorthand later in the record still relies on that definition,
  stated where the record defines its terms. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X13)

- **Wording-only fix resolving the scope note in the R9 entry
  below.** `reproduce.sh` previously said the pins were "verified
  on 3.11–3.12" and its error messages directed users to install
  Python 3.11–3.12, but the evidenced clean install is Python
  **3.12.3 only**; Python 3.11 (and every other version) is
  untested for this record. The script's comments and error
  messages, and the README reproduction paragraph, now say so
  explicitly. The fresh-install gate itself is unchanged: it
  still accepts Python 3.9–3.12, where the pins have wheels, and
  refuses 3.13+ for a fresh install — that range is wheel
  availability, not a verified-version claim.
- No logic, pin, code, result, figure, or number changed;
  headline adjusted PM−AM pulse remains **+1.875 bpm**
  (README +1.88). Because the covered `reproduce.sh` bytes
  changed (wording only), the audit-time `reproduce.sh` hash
  recorded below (`bb57579d…`) is superseded, and a final
  as-written re-assertion on the frozen bytes is still owed
  before any promotion, per the note below. **Status remains
  Preliminary; no promotion is logged.**

## 2026-12-29 — Independent rerun + claims audit recorded in-package (Team R9 audit, recorded Team R10)

- **Independent rerun completed 2026-12-29 (Team R9, a separate
  audit team within the same AI-assisted programme — not external
  peer review; as-written packaged code, not own-code
  reimplementation).** The package was copied to scratch outside
  the package tree and `OPENBIOLOGY_SCRATCH=<scratch> bash
  reproduce.sh` was run unmodified. System Python 3.12.3 carried
  matplotlib 3.6.3 ≠ pin 3.8.4, so the script's version gate failed
  as designed and it created a fresh `.venv` in scratch and
  pip-installed the pins — exercising the clean-install branch.
  Installed cleanly from wheels, no source builds: numpy 1.26.4,
  pandas 2.1.4, scipy 1.11.4, matplotlib 3.8.4. Transitive
  dependencies are unpinned; the versions resolved in that run
  were contourpy 1.3.3, cycler 0.12.1, fonttools 4.69.1,
  kiwisolver 1.5.1, packaging 26.4, pillow 13.0.0, pyparsing
  3.3.4, python-dateutil 4.0.0, pytz 2026.6, tzdata 2026.6. 16
  NHANES `.xpt` files (+ codebooks) were downloaded fresh from
  CDC/NCHS into scratch (0 `.xpt` in the package copy) and the
  analysis exited 0. Raw data, venv, and the package copy were
  deleted afterwards; no raw participant data is in this package.
- **Headlines reproduced exactly at stated rounding
  (numeric-exact, not byte-identical — see byte-stability note
  below):** cohort n=21,399 (morning 10,329 / afternoon 7,952 /
  evening 3,118), pulse n=20,592; adjusted PM−AM pulse
  **+1.875 bpm [+1.455, +2.296], p=1.06e-12** (README: +1.88
  [+1.46, +2.30]); pulse ≥90 bpm **+2.760 pp [+1.794, +3.726]**
  (README: +2.76 pp); ≥100 bpm +0.860 pp; per-cycle adjusted
  PM−AM +1.522 / +1.328 / +1.141 / +3.529 bpm (positive every
  cycle); ≥8 h fasters +2.285 bpm; anthropometry nulls unchanged.
- **Byte-stability choice recorded: committed outputs are shipped
  as-is, unchanged; they are not claimed byte-identical to a
  rerun.** Rerun CSVs differed from the committed CSVs only in
  full-precision p-value trailing digits (31 cells; max abs diff
  3.7e-12, in table 4; table 1 max 4.9e-17); `summary.json` had
  the same keys with trailing-digit float differences; the figure
  re-rendered at 74,950 bytes vs the committed 75,208 bytes
  (matplotlib 3.8.4 vs the 3.6.3 that drew the committed figure,
  same values and labels). Every number agrees at the rounding
  stated in the README, so the honest claim is numeric-exact at
  stated rounding within those trailing-digit tolerances — not
  byte-identical reproduction. The committed results/figure were
  retained rather than replaced with rerun outputs.
- **Clean-install claim verified true.** The README and
  `requirements.txt` statements that a clean install was verified
  in a fresh virtual environment on Python 3.12.3 (2026-12-29),
  with the matplotlib 3.8.4-vs-3.6.3 exception and its reason
  disclosed, were independently re-verified by the R9 run above,
  including the `.venv`-in-scratch install branch. Pins are exact
  (`==`) for all four direct dependencies; numpy/pandas/scipy
  match the versions that produced the committed results, and the
  matplotlib exception is figure-only and number-irrelevant. One
  scope note: the comment in `reproduce.sh` saying the pins were
  "verified on 3.11–3.12" is evidenced here only for Python
  3.12.3; Python 3.11 is asserted, not evidenced by this rerun.
- **Claims audit completed 2026-12-29 (Team R9, same
  independence qualifier as above).** Every README number was
  traced to `results/*.csv` at stated rounding: +1.88
  [1.46, 2.30] bpm, ≥90 +2.76 pp, ≥100 +0.86 pp, afternoon
  +1.77 / evening +2.12 bpm, per-cycle estimates and pooled
  2011–16 +1.32 bpm, ≥8 h fasters +2.29 bpm, men +2.69 /
  women +1.12 bpm, anthropometry nulls (weight +0.01 kg,
  BMI +0.08, waist +0.07 cm, obesity +1.00 pp, height −0.24 cm,
  p=0.050), and session means/shares 71.3 / 73.0 / 73.9 bpm and
  7.0 / 9.4 / 10.9% (≥90), 1.6 / 2.4 / 2.6% (≥100) in text,
  table, figure alt text, and caption. Pre-stated kill floors
  (≥1.0 bpm, ≥0.5 pp, no split-half sign flip) are met and the
  `PRESTATED_CRITERIA.md` outcome section agrees. No overclaim
  was found: known-physiology ceiling, no first/discovery claim,
  threshold-label-not-diagnosis, selection-not-excluded, and the
  `DO_NOT_CLAIM` fasting-adjusted bad-control warning are all
  present; attended ≠ assigned and the 2017–18 heterogeneity are
  disclosed.
- Covered file hashes at audit time (SHA-256 prefixes):
  `reproduce.sh` `bb57579d…`, `requirements.txt` `ecbeb638…`,
  `code/analysis.py` `42508810…`, `code/download_nhanes.py`
  `4d30062f…`, results table1 `52e793d0…`, table2 `46ca68a7…`,
  table3 `6ff49d3a…`, table4 `b51b03ec…`, `summary.json`
  `b9b96bec…`, figure `7b39e363…`. Any later edit to
  `reproduce.sh`, `code/`, or the pins voids this rerun coverage
  and needs a new as-written run on the changed bytes.
- **Status remains Preliminary.** Recording these two checks
  does not promote the record: no promotion is logged, the
  methods-panel qualifier above remains inseparable, and the
  README caveats and AI-assistance disclosure are retained.

## 2026-12-29 — Changelog added (Team R10)

- This `CHANGELOG.md` added (previously missing), recording the
  Team R9 independent rerun and claims audit above. No number,
  code, pin, result, or figure changed; status remains
  **Preliminary** and no promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary methods-panel research record
  (see README for claim, methods, limitations, and reproduction).
