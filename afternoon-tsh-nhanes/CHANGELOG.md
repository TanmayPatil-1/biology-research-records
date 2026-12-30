# Changelog — afternoon TSH / NHANES package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `afternoon-tsh-nhanes`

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
changes the status label, and no promotion is logged. Dates are
2026-12-29 unless stated.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

Comment lines in `requirements.txt` were rewrapped and their claims scoped to the evidenced Python 3.12.3 environment. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Forest-figure axis label now says "attended"

- Wording only; no number, result, or status changed. The axis
  label inside the forest figure now says the afternoon session
  was the one a person attended, not a session assigned to them,
  matching the figure title and caption. The short morning,
  afternoon, and evening category labels inside the other
  figures are unchanged; they sit under titles that already say
  the session was attended. Status remains **Preliminary**; no
  promotion is logged.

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

## 2026-12-29 — Figure titles now say "attended session"

- Wording only; no number, result, or status changed. The titles
  inside all three figures now say the session was the one a
  person attended, not a session assigned to them, matching the
  wording already used in this record's text and figure
  descriptions. Two titles were shortened slightly so the added
  word fits without clipping; no value or qualifier was removed.
  The figures were regenerated from the same results, and the
  change is confined to the title lines. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X14)

- Wording only; no number, status, or gate logic changed. The
  clean install evidenced in this record is Python **3.12.3
  only** (see `requirements.txt` and the rerun record below);
  other Python versions are untested for this record.
  `reproduce.sh` comments and error messages now say so and
  direct users to Python 3.12.3. Its fresh-install gate still
  accepts Python 3.9–3.12 and refuses 3.13+ — that range is wheel
  availability, not a verified-version claim. README and
  `requirements.txt` wording scoped the same way; earlier entries
  below describing the old guard are dated history, superseded
  by this entry.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Byte-identical wording scoped (Team X12)

- Wording only, no number changed. README no longer states the
  Team R3 byte-identical rerun unscoped: byte-identity is scoped to
  that rerun's environment, and the pinned-environment expectation
  (Team S9 cold run) is stated as numeric-exact at printed precision
  — 3 result CSVs byte-identical, 3 JSONs float noise only (max
  relative difference 1.1e-9), figure bytes differing under
  matplotlib 3.8.4 vs. the committed 3.6.3 rendering. The headline
  check tolerance (SCH to two decimals; ORs within 0.001) and the
  three-decimal precision of the headline ORs are now stated
  explicitly. Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — PEP 668 venv fallback aligned to sibling pattern (Team S9)

- `reproduce.sh`: the pinned-dependency install now goes into a `.venv`
  in the scratch directory (outside the package; previously a `.venv/`
  inside the package folder), the pin check uses package metadata
  (distro suffixes such as `2.1.4+dfsg` accepted), a Python-version
  guard states the pins need Python 3.11–3.12 (no 3.13+ wheels), a
  failed venv creation prints the Debian/Ubuntu `python3-venv`
  (ensurepip) hint, and the headline check now exits nonzero on
  mismatch. No bare `pip install` is attempted (PEP 668). One command
  unchanged: `bash reproduce.sh`.
- `requirements.txt`: pins unchanged; header now states Python
  3.11–3.12 and venv-only install. README "Reproduction" updated to
  match (step-by-step chain uses the scratch venv, not bare `pip`).
- Cold run 2026-12-29 (Team S9): fresh scratch venv (system matplotlib
  3.6.3 ≠ pin, so the venv branch ran), 27 NHANES `.xpt` files
  downloaded anew, exit 0, headline MATCH — SCH 4.15 / 2.07 / 4.21%,
  adjusted ORs 0.496 / 2.104 / 1.824. All 3 result CSVs byte-identical;
  the 3 JSONs differed only in float noise (max relative difference
  1.1e-9) and figure bytes differed under matplotlib 3.8.4 vs the
  committed 3.6.3 rendering, so the committed JSONs/figures were
  restored unchanged. Match scope under the pinned environment:
  numeric-exact at printed precision, not byte-identical overall.
  No headline number changed; status remains **Preliminary**.

## 2026-12-29 — Claims-audit pass recorded in-package (audit Team R3, fixes Team R4)

- **Claims audit completed 2026-12-29 (Team R3, a separate audit team
  within the same AI-assisted programme — not external peer review).**
  Every headline and supporting number in the README was checked
  against the shipped JSON/CSV outputs and matched at stated rounding,
  including the session SCH rates and adjusted ORs recorded in the
  rerun entry below, sample flow, fasting, free-T4 falsification,
  quantiles/exceedance, anti-TPO and other subgroups, the mirror
  outcome, balance, and burden arithmetic. Claim discipline and
  accessibility were also audited: no first/priority claim (search-
  bounded wording only), predecessors cited, attended session not
  assigned session, fasting/single-measurement/cross-sectional limits
  and evening-arm imprecision stated, plain-language summary,
  glossary, value-bearing figure alt text, tables, one-command
  reproduction, dual licenses, and AI-assistance disclosure present.
- The R3 verdict was CONDITIONAL on three README fixes, all applied
  and verified 2026-12-29 (Team R4): the previously unreported
  `all_fast` model (demographic + SES/health + fasting hours,
  n = 7,216; afternoon OR 0.694, evening OR 1.819, CI includes 1,
  near-collinearity caveat) is now reported wherever the SES/health
  model is, and "fullest"/"full model" wording was removed
  package-wide so every evening estimate is labeled by its exact
  adjustment set (2.104 demographic-adjusted; 1.824 demographic +
  SES/health, CI includes 1); the structured-summary word count was
  corrected 281 → 290; and the evening−morning difference was
  corrected +0.06 pp → +0.05 pp. R4 verification: stale-wording grep
  clean, all three `results/*.json` SHA-256 identical before/after,
  no headline number changed.
- With those fixes landed, the claims-audit pass is recorded here.
  **Status remains Preliminary**; no promotion is logged, and the
  README caveats and AI-assistance disclosure are retained unchanged
  in substance.

## 2026-12-29 — Dependency pins + changelog added (Team R4)

- `requirements.txt` pinned to exact versions: `numpy==1.26.4`,
  `pandas==2.1.4`, `scipy==1.11.4`, `matplotlib==3.8.4`
  (Python 3.12.3). numpy/pandas/scipy match the versions that
  produced the committed results; matplotlib 3.8.4 replaces the
  figure-making 3.6.3, which has no Python 3.12 wheel (figures only;
  no number in `results/` is affected). No other third-party
  packages are imported by the analysis code.
- This `CHANGELOG.md` added (previously missing).
- Presentation/packaging/accessibility fixes identified by the
  independent audit (Team R3) were applied and verified (Team R4;
  see the claims-audit entry above): `all_fast` reported,
  "fullest"/"full model" wording removed, summary word count
  281 → 290, evening−morning difference +0.06 pp → +0.05 pp. No
  headline number changed. Status remains **Preliminary**.

## 2026-12-29 — Independent rerun: byte-identical in that rerun's environment (Team R3 audit)

- An independent fresh run of `reproduce.sh` (54 CDC/NCHS files
  downloaded anew) reproduced all 6 result files and all 3 figures
  SHA-256 byte-identically to the committed copies, in that rerun's
  (pre-pin) environment. Byte-identity is scoped to that environment
  and is not claimed under the later pinned environment: the Team S9
  cold run above was numeric-exact at printed precision, with the
  3 result CSVs byte-identical, the 3 JSONs differing only in float
  noise (max relative difference 1.1e-9), and figure bytes differing
  under matplotlib 3.8.4 vs. the committed 3.6.3 rendering. Headline values
  confirmed as recorded: SCH 4.15 / 2.07 / 4.21% by session,
  afternoon-vs-morning adjusted OR 0.496, evening-vs-afternoon
  2.104 demographic-adjusted and 1.824 with SES/health adjustment
  (CI includes 1). The audit verdict was CONDITIONAL (presentation
  fixes owed), not a status change; the record stays Preliminary.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README for
  claim, methods, limitations, and reproduction).
