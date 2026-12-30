# Changelog — spirometry age-11 cliff package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `spirometry-age11-cliff`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — research record / working analysis, not
peer-reviewed, not clinical guidance. No asthma-control claim is
made — that claim is prohibited for this record (see README
Limitations). Entries below record fixes, reproduction evidence,
and claims-audit evidence only; no entry here changes the status
label, and no promotion is logged. Dates are 2026-12-29 unless stated.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 11 transitive dependencies of this record's direct pins (numpy, pandas, scipy, matplotlib and openpyxl) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. This record was also rerun end to end from a fresh environment with an empty package cache, installing only the pinned set: installation checks passed, the installed set matched the pins exactly, reproduction exited 0, and the headlines matched at printed precision (FET jump +1.3707, ratio jump -0.0108, low-80 jump +0.0620).

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Python-version gate on fresh install (separate internal team; no status change)

- `reproduce.sh` fresh-install branch (exact pins not already
  present) now gates on Python 3.9–3.12 before creating the
  scratch `.venv` — wheel availability for the pins, not a
  verified-version claim (clean install verified on Python
  3.12.3 only); 3.13+ fails plainly instead of attempting source
  builds. Install remains scratch-`.venv`-only (no bare/system
  pip), the venv hint is now the uniform shared wording, and the
  pip cache stays in scratch (`PIP_CACHE_DIR`). README
  reproduction text updated to match. The GLI rspiro
  SHA-verified fetch, `GLI_REQUIRED=1`, scratch realpath
  canonicalization, and the degraded exit-3 / `REPRODUCE_STATUS`
  contract are unchanged.
- Tests: `bash -n` OK; mocked Python 3.13.0 with pins missing
  exits 1 at the gate with no venv created and no download. No
  number or status label changed; status remains **Preliminary**.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X14)

- Wording only; no number, status, or gate logic changed. The
  clean install evidenced in this record is Python **3.12.3
  only** (see `requirements.txt` and the rerun record below);
  other Python versions are untested for this record.
  `reproduce.sh` comments and error messages now say so and
  direct users to Python 3.12.3. This script has no
  Python-version gate, so no gate range is claimed either.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — PEP 668-safe reproduce.sh (Team S9; no status change)

- `reproduce.sh` no longer bare-pips into the system Python when
  dependencies are missing (which PEP 668 systems such as
  Debian/Ubuntu refuse). It now checks the pinned versions in
  `requirements.txt`; if they are not all installed, it installs
  them into a `.venv` in scratch and runs every step (GLI fetch,
  NHANES download, scripts 01–03) with that interpreter, with an
  `apt install python3-venv` hint if venv creation fails. README
  reproduction text updated to match (manual chain now runs inside
  a venv). The GLI rspiro runtime fetch and its graceful degraded
  fallback (`GLI_REQUIRED=1` to hard-fail) are unchanged.
- Cold run on a scratch copy outside the package tree, venv branch
  exercised (system matplotlib 3.6.3 ≠ 3.8.4 pin), `GLI_REQUIRED=1`:
  exit 0, "Done (full, incl. GLI rows)"; rspiro 0.5 SHA-256 verified
  at fetch. Headlines unchanged: FET +1.3707 s, FEV1/FVC −0.0108
  (n = 2,015). Regenerated results match the committed files to
  float noise only (max abs diff 4.7e-11, from wheel vs distro
  builds; `binned_3mo*.csv`, `supplement_output.txt`, and
  provenance-only `table1_primary_rd.csv` byte-identical); figure
  bytes differ under matplotlib 3.8.4, as `requirements.txt`
  already documents. No asthma claim; status remains Preliminary.

## 2026-12-29 — Claims-audit pass + full spot rerun recorded (Team R6 recording of R3/R4/R5 evidence; no status change)

- **Claims audit: PASS, with the stated qualifiers load-bearing.**
  The independent claims/accessibility audit (Team R3; a separate
  audit team within the same AI-assisted programme, not external
  peer review) spot-checked every README number against the
  shipped results and found the claims correctly hedged: the
  ≤0.80 share jump is always quoted as +6.2 percentage points
  with p = 0.097 and a CI including 0 under the primary uniform
  kernel, with the triangular-kernel +9.4 pp (p = 0.027) named
  as kernel-dependent (no cherry-pick); bandwidth sensitivity,
  the qAB bandwidth-24 null, no-persistence, search-bounded
  novelty, and GLI-provenance limits are disclosed in
  Limitations, not buried; and the asthma-claim prohibition was
  enforced everywhere it matters (status line, plain summary,
  prohibited-claim box, table guard, figure captions, guarded
  subgroup section, limitations, how-to-cite, and the
  `asthma_current_bw36_NOT_A_CLAIM` results key). No
  asthma-control claim is made — that claim remains prohibited
  for this record. The R3 verdict was CONDITIONAL only on two
  packaging items (a missing `.gitignore` and an overstated
  regeneration claim), with no scientific or numerical blocker.
- **R3 conditions closed in Team R4.** `.gitignore` now covers
  raw NHANES/GLI/analytic files (verified in a scratch git repo:
  no raw file can be staged by `git add .`, and no shipped
  aggregate is wrongly ignored); summary/supplement regeneration
  was wired into the packaged scripts, with
  `results/table1_primary_rd.csv` named as the one
  provenance-only results file no script regenerates; and the
  `naepp_uncontrolled` rows are defined as a general-population
  classification line, not an asthma finding. Numbers unchanged.
- **Full spot rerun: PASS (Team R5); rerun condition
  met.** A full `reproduce.sh` run on a SHA-verified copy in
  scratch outside the package tree, with `GLI_REQUIRED=1`,
  exited 0 ("Done (full, incl. GLI rows)"; all analysis/figure
  code reran; the first launch was killed by an exec timeout
  during a figure-PDF write and relaunched detached from a fresh
  copy, reusing the already-downloaded scratch inputs).
  Headlines exact: exhalation-time (FET) jump +1.3707 s
  [0.933, 1.808], p = 7.3e-07, n = 2,015; FEV1/FVC −0.01077,
  p = 0.0477; share at or below 0.80 +6.2 pp, CI [−0.9, +13.3]
  including 0, p = 0.0968; GLI ratio z −0.1853, p = 0.0376.
  26/28 files byte-identical, including every file in `results/`
  (regenerated `summary.json` and `supplement_output.txt`
  included) and both figure PNGs; the two figure PDFs differ
  only in `/CreationDate` bytes. Environment Python 3.12.3 with
  pins matched except matplotlib 3.6.3 vs the 3.8.4 pin
  (documented in `requirements.txt`; figures only, no number
  affected). The live package was re-hashed unchanged and raw
  data deleted after the run.
- No headline number changed. Status remains **Preliminary**
  — not peer-reviewed, not clinical guidance; no promotion is
  logged here. Caveats, the asthma prohibition, and the README
  AI-use disclosure are retained unchanged in substance.

## 2026-12-29 — Dependency pins + changelog added (Team R4)

- `requirements.txt` pinned to exact versions: `numpy==1.26.4`,
  `pandas==2.1.4`, `scipy==1.11.4`, `matplotlib==3.8.4`,
  `openpyxl==3.1.2` (Python 3.12.3). numpy/pandas/scipy/openpyxl
  match the versions that produced the committed results;
  matplotlib 3.8.4 replaces the figure-making 3.6.3, which has no
  Python 3.12 wheel (figures only; no number in `results/` is
  affected). openpyxl reads the GLI lookup workbook (fetched
  automatically by `code/fetch_gli.py`, not redistributed). No other
  third-party packages are imported by `code/`.
- This `CHANGELOG.md` added (previously missing).
- Presentation/packaging/accessibility fixes identified by the
  independent audit (Team R3) were applied in Team R4 (see the
  claims-audit entry above); this entry does not claim any
  headline number changed. Status remains
  **Preliminary**.

## 2026-12-29 — Independent rerun: byte-identical (Team R3 audit)

- An independent fresh CDC/NCHS rerun reproduced all 9 `results/`
  files and both figure PNGs byte-identically (figure PDFs differed
  only in embedded metadata), with 173/173 regression-discontinuity
  rows exact. Headline values confirmed as recorded: exhalation-time
  jump +1.3707 s at age 11, FEV1/FVC −0.0108 (p = 0.048), share at
  or below 0.80 +6.2 percentage points (p = 0.097, disclosed as
  uncertain), and the asthma-claim prohibition enforced. Disclosed
  limits stand: GLI lookup provenance (rspiro/manual workbook) and
  bandwidth fragility. The audit verdict was CONDITIONAL
  (presentation fixes owed), not a status change; the record stays
  Preliminary.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README for
  claim, methods, limitations, and reproduction).
