# Changelog — session falsification nulls package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `session-falsification-nulls`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — digital research record, not peer-reviewed,
not clinical guidance. Entries below record reproduction evidence and
claims-audit evidence only; no entry here changes the status label,
and no promotion is logged. This record is the honesty anchor for the
sibling attended exam-session records: it reports the controls that
were supposed to stay flat, including the one cell that failed its
pre-stated bound, printed in full in the README. Dates are 2026-12-29
unless stated.

"Independent" below means a separate team within the same
AI-assisted programme — not external peer review. A future "Settled"
label, if ever applied at a coordinated freeze, would likewise not
mean peer review or clinical guidance. This record remains
**Preliminary**.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

The matplotlib comment in `requirements.txt` now refers to the single committed figure. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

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

## 2026-12-29 — Frozen-tree re-assertion rerun (Team R11)

- **Re-assertion PASS (Team R11, a separate team within the same
  AI-assisted programme — not external peer review).** This closes
  the "still owed" re-assertion item in the Team R9 entry below:
  a cold, as-written `bash reproduce.sh` was run on a copy of the
  current package tree outside the package, with `results/*` and
  `figures/*` deleted in the copy and raw downloads directed to
  scratch outside the copy (`OPENBIOLOGY_SCRATCH`). The script
  created a fresh venv (Python 3.12.3; numpy 1.26.4, pandas 2.1.4,
  scipy 1.11.4, matplotlib 3.8.4), downloaded 37 CDC/NCHS
  public-use `.xpt` files anew, ran `01`–`04` plus the figure
  script, exited 0, and the headline self-check printed MATCH
  (anti-TPO adj eve −2.28 pp, p = .040, exceeds ±2.0 pp bound;
  decomposition −0.44 / −10.04 / +0.21 pp). Raw `.xpt` files, the
  venv, and the copy were deleted afterwards; no raw participant
  data are in this package.
- **Reproduction wording, scoped (unchanged).** Fresh-environment
  rerun **numeric-exact, not byte-identical**: 4 of 7 outputs
  (`balance.csv`, `meta.json`, `nulls_panel.csv`,
  `tpo_decomposition.csv`) byte-identical to the committed files;
  `falsification.csv` and `phq_calcium.csv` differed only at
  float-representation level (max abs difference 1.2×10⁻¹¹ and
  9.7×10⁻¹² respectively); every headline value identical at
  printed precision, verdicts unchanged (HbA1c / sodium / MCV /
  log10-TPO / Na > 145 PASS; HbA1c ≥ 6.5% / Na < 135 / height
  inconclusive-or-behaves; anti-TPO MATERIAL; PHQ-9 clean null;
  corrected calcium evening +0.003, p = .66).
- **Figure/`make_figure.py` pair verified on the current tree.**
  Under the pinned matplotlib 3.8.4 the regenerated figure
  (2200×1040) differs in bytes/pixels from the committed figure
  only by renderer version (committed figure: matplotlib 3.6.3,
  per its PNG metadata and `requirements.txt`); data, labels,
  and annotations are visually identical, including panel B
  (−0.44 / −10.04 / +0.21 pp, pooled −2.28, p = .040). Run
  figure-only from the committed CSVs under matplotlib 3.6.3,
  the current `code/make_figure.py` regenerates the committed
  `figures/fig1_falsification_nulls.png` **byte-identical**
  (SHA-256 `40be57b7…`), so the shipped figure is exactly what
  the shipped script produces from the shipped tables in its
  rendering environment.
- The failing cell and language rule stand verbatim as in the
  R9 entry below (**"no material selection detected in-cohort"**
  — never "selection excluded"; anti-TPO −2.28 pp vs ±2.0 pp
  bound, decomposed not erased). No number, verdict, bound, or
  reading changed. **Still owed before any status change:** only
  the coordinated promotion log at a freeze. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Independent rerun + claims audit recorded in-package (Team R9)

- **Independent rerun PASS (Team R9, a separate team within the same
  AI-assisted programme — not external peer review).** A cold,
  as-written `bash reproduce.sh` was run on a copy of this package
  outside the package tree, with `results/*` and `figures/*` deleted
  in the copy and raw downloads directed to scratch outside the copy
  (`OPENBIOLOGY_SCRATCH`). System Python 3.12.3 carried matplotlib
  3.6.3 ≠ pin, so the script created a fresh venv in scratch and
  installed the pins: numpy 1.26.4, pandas 2.1.4, scipy 1.11.4,
  matplotlib 3.8.4. It downloaded 37 CDC/NCHS public-use `.xpt`
  files anew, ran `01`–`04` plus the figure script, exited 0, and
  the headline self-check printed MATCH. Raw `.xpt` files, the venv,
  and the copy were deleted afterwards; no raw participant data are
  in this package.
- **Reproduction wording, scoped.** The fresh-environment rerun was
  **numeric-exact, not byte-identical**: 4 of 7 outputs
  (`balance.csv`, `meta.json`, `nulls_panel.csv`,
  `tpo_decomposition.csv`) were byte-identical to the committed
  files; `falsification.csv` and `phq_calcium.csv` differed only at
  float-representation level (max abs difference 1.2×10⁻¹¹ and
  9.7×10⁻¹² respectively); the figure differed under matplotlib
  3.8.4 vs the committed-figure rendering era. Every headline value
  was identical at printed precision. The README's earlier
  "byte-identical" statements describe the internal clean-copy rerun
  in its original environment and are now scoped as such there; they
  are not a fresh-environment claim.
- **Claims audit PASS (Team R9).** README claims were traced to the
  shipped `results/` files (23/24 scripted checks; the one failure
  was the then-missing in-package recording, i.e. this changelog).
  In particular:
  - The failing cell stands verbatim, breach printed not hidden:
    > **Anti-TPO > 9 IU/mL: adj eve −2.28 pp, p = .040, exceeds
    > ±2.0 pp bound; decomposition 2007–08 −0.44, 2009–10
    > −10.04 pp (20 eve events), 2011–12 +0.21; direction opposite
    > TSH rebound.**
    The decomposition is disclosed alongside the breach; it does not
    erase the strict failure. CSV values: −2.2752 pp, p = .03986,
    verdict MATERIAL; decomposition −0.44 / −10.04 (20 evening
    events) / +0.21 pp.
  - Language rule held: the licensed wording is **"no material
    selection detected in-cohort"** — never "selection excluded";
    every occurrence of the latter in this package is in negated /
    not-licensed context.
  - PHQ-9 clean null traced to `results/phq_calcium.csv`:
    PHQ-9 ≥ 10 adjusted afternoon +0.36 pp (p = .48), evening
    +0.12 pp [−1.37, 1.62] (p = .88), adjusted n = 18,570
    (age ≥ 18; education / income-to-poverty adjustment spec
    disclosed in the README; the package-standard spec is also
    null, +0.43 / −0.34 pp).
  - Calcium traced to `results/phq_calcium.csv`:
    albumin-corrected evening contrast +0.0034 mg/dL (p = .657;
    README +0.003, p = .66), with the afternoon residual
    +0.050 mg/dL (p < .001) and label +0.16 pp (p = .040)
    disclosed. "Clean falsification" is evening-scoped only.
  - Battery verdicts trace: HbA1c / sodium / MCV PASS,
    HbA1c ≥ 6.5% and Na < 135 inconclusive, height behaves,
    evening age SMD −0.27, afternoon |SMD| ≤ 0.045;
    `meta.json` overall verdict MATERIAL-FAILURE is consistent.
  - Record gates: pre-stated bounds in [`PRESTATE.md`](PRESTATE.md);
    failing-cell-printing rule satisfied; post-hoc decomposition
    and sensitivities labeled as such; MEC-vs-subsample weights and
    the skipped Lp(a) control disclosed.
- **Still owed before any status change:** a re-assertion rerun on
  the frozen tree at a coordinated freeze (the R9 rerun snapshot
  predated concurrent wording/figure edits later that day; no number
  changed, but the current figure/`make_figure.py` pair was not
  rerun-verified by R9), plus the coordinated promotion log. Until
  then this record stays **Preliminary**, and its standing limits —
  label-level equivalence unproven, attended session ≠ assigned
  session, anti-TPO strict failure decomposed not erased — travel
  with any citation.

## 2026-12-29 — Changelog added; byte-identical wording scoped (Team R10)

- This `CHANGELOG.md` added (previously missing; the README banner
  previously noted corrections in the README only, and now points
  here). The R9 independent rerun and claims audit above are
  recorded in-package for the first time; the underlying evidence
  was produced by Team R9 earlier on 2026-12-29.
- README reproduction notes: the two unscoped "byte-identical"
  statements are now explicitly scoped to the internal clean-copy
  rerun in its original environment, with a pointer to the scoped
  fresh-environment (numeric-exact) wording above. No number,
  verdict, bound, or reading changed; the anti-TPO cell and the
  language rule are unchanged verbatim. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README for
  claim, methods, limitations, and reproduction), including the
  internal clean-copy rerun, the `03` PHQ-9/calcium reproduction
  with its two logged transcription corrections, and the `04`
  script-generated summary panel with its three logged last-digit
  rounding corrections, all detailed in the README reproduction
  notes.
