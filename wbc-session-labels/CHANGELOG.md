# Changelog — WBC session-labels package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `wbc-session-labels`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — digital research record / working analysis,
not peer-reviewed, not clinical guidance. **Panel record, not a
standalone claim:** the panel framing and the textbook-ceiling
qualifier (diurnal WBC rise is long-established physiology; this
record quantifies label burden at both tails by attended exam
session, with low stakes — a borderline label usually triggers a
repeat count, not treatment) are inseparable from every number
here and from any status label this record may later carry.
Entries below record reproduction evidence and claims-audit
evidence only; no entry here changes the status label, and **no
promotion is logged**. For the avoidance of doubt, a future
Settled label (if ever logged) would mean only that this
programme's internal checks were passed — Settled is not peer
review and not clinical guidance. Likewise, "independent" below
means a separate team within the same AI-assisted programme,
not an external reviewer and not peer review. Dates are
2026-12-29 unless stated.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

`requirements.txt` now records the evidenced fresh-environment Python 3.12.3 reproduction scope. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Reproduction headline check now fails loudly on mismatch

- `reproduce.sh` previously only printed the pooled adjusted
  evening values at the end of a run. It now checks the headline
  adjusted attended-evening contrasts against the values printed
  in the README — pooled 2011–18 leukocytosis +5.35 pp and
  leukopenia −2.45 pp, held-out 2017–18 +5.59 / −3.07 pp, and the
  descriptive non-Hispanic Black pooled leukopenia contrast
  −6.13 pp with its analyzer-era caution — prints MATCH when they
  agree at the printed precision, and exits nonzero on any
  mismatch. No number, result, wording, or status changed; no
  pooled raw prevalence is printed by the check, for the
  analyzer-era reason given in the README. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Forest-figure axis labels now say "attended"

- Wording only; no number, result, or status changed. The axis
  labels inside the per-cycle forest figure now say the evening
  session was the one a person attended, not a session assigned
  to them, matching the figure title and caption; the words for
  percentage points are shortened there so the label stays
  inside the figure, and the caption still spells the unit out.
  The short morning, afternoon, and evening category labels
  inside the prevalence figure are unchanged; they sit under a
  title that already says the session was attended. Status
  remains **Preliminary**; no promotion is logged.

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

## 2026-12-29 — Figure titles now say "attended"

- Wording only; no number, result, or status changed. The titles
  inside both figures now say the session was the one a person
  attended, not a session assigned to them, matching the wording
  already used in this record's text and figure descriptions.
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
  availability, not a verified-version claim.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Independent rerun + claims audit recorded in-package (Team R9 audit, Team R10 recording)

- **Independent rerun PASS, as written (2026-12-29, Team R9, a
  separate team within the same AI-assisted programme — not
  external peer review).** The package was copied to scratch
  outside the package tree, all committed `results/*` and
  `figures/*` in the copy were deleted, and `bash reproduce.sh`
  was run unmodified. Environment: Python 3.12.3; the script's
  install gate created a fresh `.venv` in scratch (system
  matplotlib 3.6.3 ≠ pin) and pip-installed the pinned
  `requirements.txt` — verified in-venv: numpy 1.26.4,
  pandas 2.1.4, scipy 1.11.4, matplotlib 3.8.4 (direct pins only;
  transitive dependencies float). Sixteen fresh NHANES `.xpt`
  files (plus codebooks) were downloaded from CDC/NCHS into
  scratch outside the package; `analysis/01_wbc_session_analysis.py`
  and `analysis/02_figures.py` ran to exit 0. Headline check:
  analytic n = 20,422; adjusted models n = 20,158; pooled
  adjusted evening leukocytosis **+5.35 pp**, leukopenia
  **−2.45 pp**.
- **Numeric-exact, not byte-identical.** Every cell of the
  regenerated outputs was compared with the committed outputs:
  max absolute difference `per_cycle.csv` 3.7×10⁻¹³,
  `pooled_sensitivities.csv` 4.6×10⁻¹³, `interactions.csv`
  2.6×10⁻¹¹, `nhblack_by_cycle.csv` 4.9×10⁻¹³, `results.json`
  **6.09×10⁻¹¹** (the README's "within 6.1×10⁻¹¹"). Counts and
  raw prevalences matched exactly; adjusted estimates, intervals,
  and p-values differed only in floating-point last digits, so
  the result files are not byte-identical. Figures regenerated
  at identical dimensions (1800×720 both); their bytes differ
  because the pinned matplotlib 3.8.4 is newer than the 3.6.3
  that drew the committed figures. Raw downloads and the venv
  were deleted after the run; no raw data entered the package.
  This as-written rerun, together with an earlier own-code
  recomputation of the prevalences by a separate team (exact),
  is the reproduction evidence for this record; neither is
  external peer review.
- **Claims audit PASS on substance (2026-12-29, Team R9, same
  independence scope as above).** Every headline and supporting
  number in the README was traced to the committed
  `results/` outputs and matched at stated rounding: pooled
  adjusted evening leukocytosis +5.35 pp [3.71, 7.00],
  p = 1.9×10⁻¹⁰; leukopenia −2.45 pp [−3.16, −1.73],
  p = 2.1×10⁻¹¹; WBC +1.23 k [1.09, 1.37]; afternoon
  +2.15 / −1.76 / +0.73; held-out 2017–18 evening
  +5.59 / −3.07; excluding 2013–14 +5.68 / −2.52; the full
  per-cycle table (n, era-split raw percentages, adjusted
  effects, WBC means); same sign 4/4 cycles for both labels;
  heterogeneity I² = 0% for all three outcomes; cycle × session
  joint p = 0.46 / 0.23 / 0.61; analyzer-era level shifts
  (adjusted morning WBC +0.46 k in 2013–14 vs 2011–12,
  +0.34 / +0.32 k later; morning leukocytosis +3.14 pp) with
  gradients era-invariant; and the weighted evening share
  15.3–15.9%. Claim discipline was also audited: panel-not-
  standalone framing up front, textbook-peak and low-stakes
  concessions retained, no first/discovery/priority claim,
  attended (not assigned) session, fasting bundle, no clock
  time, cross-sectional single measurement, "no material
  selection was detected in-cohort … but selection is not
  excluded," and no causal, diagnostic, treatment, harm, or
  individual-testing recommendation anywhere. Accessibility
  basics passed (plain-language section before results,
  glossary, value-bearing figure alt text, units in table
  headers, data dictionary).
- **Pooled-prevalence rule, inseparable qualifier.** Because
  the CBC analyzer change after 2011–12 shifted absolute
  levels, **no pooled raw (unadjusted) prevalence for the whole
  sample is quoted in this record, and none must be quoted from
  it** — whole-sample raw percentages are era-split (per-cycle)
  only, and every pooled whole-sample number is a cycle-adjusted
  contrast. The sole exception, inseparable from its caution,
  is the descriptive non-Hispanic Black subgroup note: pooled
  survey-weighted leukopenia 8.23% morning / 4.61% afternoon /
  2.06% evening, shown only because per-cycle evening cells
  have 1–6 events, mixing analyzer eras and readable only as a
  within-subgroup session ordering; the reportable subgroup
  estimate is the cycle-adjusted evening contrast
  **−6.13 pp [−7.62, −4.65]**, and the subgroup finding is
  hypothesis-generating, not confirmatory.
- The R9 verdict was CONDITIONAL only on recording: this
  changelog (with the README pointers added alongside it)
  supplies the in-package rerun + claims-audit recording.
  Cross-record wording outside this package (the synthesis
  bundle's pooled-sentence scoping and the root index's
  verification-status grouping) is not edited here and remains
  for a coordinated edit by its owner. **Status remains
  Preliminary; no promotion is logged**, and the README
  caveats, panel/textbook-ceiling qualifiers, and
  AI-assistance disclosure are retained unchanged in substance.
  Independent checking is still welcomed and should precede
  any citation or clinical use.

## 2026-12-29 — Recording fixes alongside this changelog (Team R10)

- This `CHANGELOG.md` added (previously missing).
- README AI-use disclosure now points here for the recorded
  independent rerun and claims-audit pass, stating the label
  remains Preliminary and no promotion is logged.
- README Reproduction now discloses that
  `results/DATA-DICTIONARY.md` is hand-maintained, not written
  by the analysis scripts (which write the four CSVs,
  `results.json`, and the figures); the repository layout now
  lists this changelog and the data dictionary. No headline
  number changed; status remains **Preliminary**.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary panel research record (see
  README for claim, methods, limitations, and reproduction).
