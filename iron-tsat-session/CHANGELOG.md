# Changelog — iron TSAT / attended exam session package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `iron-tsat-session`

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

In this package, "independent" means a separate team within the same
AI-assisted programme, not external peer review. Any future settled
label would likewise not mean peer review or clinical guidance. This
record remains Preliminary, no promotion is logged, and there is no
scoped or partial settled label for it.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Adjusted-difference axis label now says "attended"

- Wording only; no number, result, or status changed. The axis
  label inside the adjusted-difference figure now says the
  evening session was the one a person attended, not a session
  assigned to them, matching the figure title and caption. The
  short morning, afternoon, and evening legend labels inside
  the prevalence figure are unchanged; they sit under a title
  that already says the session was attended. Status remains
  **Preliminary**; no promotion is logged.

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

## 2026-12-29 — Second figure title now says "attended"

- Wording only; no number, result, or status changed. The title
  inside the second figure now says the evening excess is for
  the session people attended, not a session assigned to them,
  matching the first figure and the wording already used in
  this record's text and figure descriptions. The figures were
  regenerated from the same results; the first figure is
  unchanged and the change to the second is confined to its
  title line. Status remains **Preliminary**; no promotion is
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

## 2026-12-29 — Independent rerun and claims audit recorded in-package (Team R9, recording Team R10)

- **Independent rerun completed 2026-12-29 (Team R9, a separate team
  within the same AI-assisted programme — not external peer review).**
  The package was copied to scratch outside the package tree and
  `bash reproduce.sh` was run as written, with scratch directed
  outside the package. Environment: Linux x86_64, Python 3.12.3. The
  system matplotlib (3.6.3) differed from the pin (3.8.4), so the
  fresh-venv install gate genuinely ran and installed the pinned
  `matplotlib==3.8.4`, `numpy==1.26.4`, `pandas==2.1.4`, and
  `scipy==1.11.4` from `requirements.txt`. Forty-five fresh NHANES
  `.xpt` files were downloaded from CDC/NCHS into scratch, the full
  chain (download, primary analysis, modern-era analysis, scientific
  checks, figures) exited 0, and the headline check printed
  TSAT <20% morning/afternoon/evening = 28.9/32.4/50.2%, adjusted
  evening +21.73 percentage points (SE 1.48). Raw downloads, the
  virtual environment, and the package copy were deleted afterwards;
  no raw participant data are in this package.
- **Match wording: numeric-exact, not byte-identical overall.** The
  fasting-bin and quantile CSVs were byte-identical; the per-cycle
  CSV differed by at most 6.1e-12, the sensitivity CSVs by at most
  6.1e-12, the strata CSV by at most 2.7e-11, and the substantive
  cells of `session_contrasts.csv` by at most 2.7e-11.
  `scientific_checks.txt` and `meta.json` were byte-identical;
  `modern_results.txt` differed only in the last digits of one
  p-value. Two disclosed exceptions: (1) the degenerate
  fasting-adjusted-for-fasting p-values — the `fastadj_eve_p` cell
  on each of the three `fast_hrs` rows of `session_contrasts.csv`
  (one per domain; coefficients near zero), of which the
  `B_women20_49_1999_2006` cell was 0.525 as shipped and 1.6e-47 on
  rerun (values shown here only as instability evidence). **Do not
  quote any of these cells** (or the sibling `fastadj_*_p` values on
  those rows): they are numerical noise, not stable across reruns,
  as `results/README.md` warns, and no quotable sentence in the
  README, bundle, or root index uses them;
  (2) both figures regenerated at the same dimensions
  (1800×919 and 1800×760) but with different PNG bytes, because
  matplotlib 3.8.4 rendered them instead of the committed figures'
  3.6.3 (which has no Python 3.12 wheel; figures only, no number in
  `results/` is affected). This corroborates the fresh-venv run
  already claimed in the `requirements.txt` header (substantive
  values exact to ≤4.2e-10, with the same three-degenerate-cell
  (`fastadj_eve_p`, one per domain) and figure-byte exceptions),
  and that pin claim is truthful as written.
- **Claims audit completed 2026-12-29 (Team R9, same independence
  qualifier as above).** Headline and supporting numbers were traced
  to the shipped outputs and matched at stated rounding, including:
  TSAT <20% 28.9/32.4/50.2% with adjusted evening +21.73 pp
  (SE 1.48); ferritin +1.36 pp (not significant), iron-deficiency
  label +19.46 pp, discordant +18.34 pp, and iron-deficiency anemia
  +1.12 pp (p = .067); the modern 2017–March 2020 replication
  (20.2/22.1/39.8%, adjusted +19.14 pp, SE 2.52; ferritin −0.99 pp
  and iron-deficiency anemia +0.75 pp, both not significant); the
  per-cycle ferritin masking disclosure for women 20–49
  (2003–04 −9.214 pp, SE 4.110, p = .025; 2005–06 +9.957 pp,
  SE 4.187, p = .017); the four named checks (reweighting +19.35 pp,
  +19.58 pp with socioeconomic variables, largest imbalance
  0.245 → 0.013, or 0.021 with socioeconomic variables; low-CRP
  +19.13/+18.39/+18.05 pp; era difference −2.58 pp, p = .38); the
  population label-burden arithmetic (180.3M × 21.73/19.46/18.34%
  = 39.2/35.1/33.1M as printed); and the women 20–49 confirmatory
  domain (42.7/39.8/61.0%, adjusted +18.69 pp). The framing —
  iron-deficiency *label* instability by attended session, not
  iron-deficiency anemia, sessions attended not assigned — was
  intact throughout, with no first, discovery, or priority claim.
- **One rounding correction from the audit, applied with this
  recording (Team R10):** the README's mirror-image line for
  TSAT ≥45% read "adjusted −4.71 pp"; the shipped
  `results/session_contrasts.csv` value is −4.7047 pp, which rounds
  to **−4.70 pp**, and the README now says so. No other headline
  number changed.
- With this entry, the independent rerun and the claims audit are
  now recorded in-package, and the README line that said this
  recording was still outstanding has been updated to point here.
  **Status
  remains Preliminary**; no promotion is logged, and the README
  caveats (attended, not assigned; selection not excluded; fasting
  differs by session), plain-language summary, and AI-assistance
  disclosure are retained unchanged in substance.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README for
  claim, methods, limitations, and reproduction). The four named
  checks (modern balance/reweighting, low-CRP subsets, era-difference
  test, conference-abstract search) were run on 2026-12-29 and are
  documented in the README.

## 2026-12-30 — Banner consolidation; status unchanged

Banner heading restored to a single Preliminary heading so the status banner parses exactly once; no number changed. Not peer-reviewed, not clinical guidance.
