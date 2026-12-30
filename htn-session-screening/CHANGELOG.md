# Changelog — hypertension screening prevalence by attended exam session package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `htn-session-screening`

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
and **no promotion is logged**. Dates are 2026-12-29 unless stated.

Two qualifiers apply to every entry below. "Independent" means a
separate team within the same AI-assisted programme re-ran and
checked the work; it does not mean external peer review. A future
"Settled" label, if one were ever applied to this record, would
likewise not mean peer review or clinical guidance. This record
remains **Preliminary**: recording the checking below is not a
promotion, and promotion would be a separate logged event that has
not happened. The outcome throughout is single-visit **screening
prevalence** (measured blood pressure ≥130/80 mmHg at one exam
visit) — never a clinical diagnosis claim.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Excess-figure axis label now says "attended"

- Wording only; no number, result, or status changed. The axis
  label inside the adjusted-excess figure now says the evening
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
  inside both figures now say the evening exams were the ones
  people attended, not sessions assigned to them, matching the
  wording already used in this record's text and figure
  descriptions. One title was re-wrapped across its two lines so
  the added word fits without clipping. The figures were
  regenerated from the same results, and the change is confined
  to the title lines. Status remains **Preliminary**; no
  promotion is logged.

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

## 2026-12-29 — Independent rerun and claims audit recorded in-package (audits Team X7 and Team R9, recording Team R10)

- **Independent reimplementation completed 2026-12-29 (Team X7, a
  separate team within the same AI-assisted programme — not external
  peer review).** The checking team wrote its own code (no shipped
  code was run), downloaded 36 fresh NHANES `.xpt` files from
  CDC/NCHS, and reproduced **51/51 result rows exactly**: crude
  prevalences and sample sizes matched with difference 0.0, and
  adjusted estimates, confidence intervals, and p-values matched to
  a maximum difference of 1.4×10⁻¹⁰. Headline values reproduced:
  untreated adults (not taking blood-pressure medication),
  2011–2018, mercury device, measured BP ≥130/80 prevalence
  29.4201% / 32.2760% / 33.8355% morning/afternoon/evening,
  adjusted evening excess **+6.49 pp** [4.01, 8.97],
  p = 2.9×10⁻⁷ (model n = 14,564); oscillometric-device evening
  excess +6.77 pp (p = .023); held-out 2007–2010 all-adult evening
  excess **+12.95 pp**; diagnosed-hypertension falsification
  −2.39 pp; 2021–23 untreated non-morning contrast +1.44 pp, not
  significant.
- **Independent as-written rerun completed 2026-12-29 (Team R9, same
  independence qualifier).** On a scratch copy outside the package
  tree, `bash reproduce.sh` was run as written with the scratch
  directory in workspace storage: the pinned virtual-environment
  install was exercised (Python 3.12.3; numpy 1.26.4, pandas 2.1.4,
  scipy 1.11.4, matplotlib 3.8.4), 36 fresh CDC/NCHS `.xpt` files
  were downloaded, `analysis/01_htn_session.py`,
  `analysis/02_make_figures.py`, and
  `analysis/03_heldout_falsification.py` all ran, the headline
  self-check printed MATCH (afternoon +2.87 pp / evening +6.49 pp
  untreated; held-out +12.95 pp; 2021–23 all-adult +3.19 pp), and
  the run **exited 0**. The regenerated 77-row
  `results/htn_session_results.csv` matched the committed copy
  **numeric-exactly, not byte-identically** (maximum numeric
  difference 1.4×10⁻¹¹, float representation only);
  `results/meta.json` was byte-identical, and
  `results/htn_heldout_falsification.csv` matched at reported
  precision. Both figures were regenerated under the pinned
  matplotlib 3.8.4 at the same 1600×960 dimensions as the shipped
  figures (which were committed under matplotlib 3.6.3, as
  `requirements.txt` discloses; regenerated file sizes differed by
  +10 and +178 bytes). No headline number changed.
- **Claims audit completed 2026-12-29 (Team R9, same independence
  qualifier).** Every headline and supporting number in the README
  was traced to `results/htn_session_results.csv`,
  `results/htn_heldout_falsification.csv`, and `results/meta.json`
  and matched at stated rounding, including: untreated prevalence
  29.42% / 32.28% / 33.84% with adjusted afternoon +2.87 pp and
  evening +6.49 pp [4.01, 8.97]; per-cycle evening excesses
  +9.03 / +3.99 / +9.80 / +3.27 pp (positive in 4/4 cycles);
  all-adult evening +6.67 pp; treated-adult +10.03 pp (correctly
  not headlined); oscillometric 30.72% / 33.48% / 37.71% with
  evening +6.77 pp [0.93, 12.62] and device×session interaction
  +4.36 pp (not significant); harmonization sensitivities
  +6.43 / +8.24 pp; 2021–23 untreated attenuation +1.44 pp (not
  significant) with systolic +1.12 mmHg and the pooled-coding
  benchmark +4.05 pp; held-out 2007–2010 evening +12.95 pp
  [9.65, 16.24] and 2021–23 all-adult non-morning +3.19 pp; and
  the falsification rows (diagnosed hypertension −2.39 pp
  [−4.81, 0.03], medication use −2.70 pp, height −0.14 cm, not
  significant). Figure alt text and captions were checked against
  the same values.
- **Claim discipline verified in the same audit.** Screening
  prevalence is never framed as diagnosis anywhere in the package;
  the prior-work ceiling is stated (Thomas et al. 2008 already
  showed time-of-day blood-pressure variation in primary-care
  records, so no discovery or priority claim is made for that);
  the 2021–23 attenuation is disclosed alongside the headline;
  "selection excluded" is not claimed (the supported wording is
  "no material selection detected in-cohort"); and the pre-stated
  untreated/device gate is recorded as passed in the README. The
  package was also checked for accessibility basics (plain-language
  summary, glossary, value-bearing figure alt text with the same
  numbers in tables, no broken relative links) and contains no raw
  participant-level data.
- With this entry, the independent rerun and the claims audit are
  recorded in-package. **Status remains Preliminary**; no promotion
  is logged, and the README caveats and AI-assistance disclosure
  are retained. External independent checking is still welcomed and
  should precede any citation or clinical use.

## 2026-12-29 — Earlier internal rerun (producing team)

- Before the independent checking above, the package was re-run
  end-to-end in a fresh directory from a fresh CDC download by the
  producing team, and the resulting `htn_session_results.csv`
  matched the original gate-analysis outputs exactly (77 rows,
  maximum numeric difference 0.0), as the README "Reproduction"
  section records. That rerun was internal; it is superseded as the
  verification basis by the independent reimplementation and
  as-written rerun recorded above, and on its own it was not a
  basis for any status change.
