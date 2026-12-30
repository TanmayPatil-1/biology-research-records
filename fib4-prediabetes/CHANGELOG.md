# Changelog — FIB-4 prediabetes package

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance; nothing here has been
submitted or posted. This record stays **Preliminary**: the
Semmler and Liang supplements have still not been directly
retrieved, and independent clinical/methods review plus the
codebook checklist in `METHODS_NOTE.md` remain open, even though
the independent re-run and claims audit recorded below were
completed. Entries below record fixes, reproduction evidence,
and claims-audit evidence only; no entry here changes the status
label, and no promotion is logged. Dates are 2026-12-29 unless
stated. LSM outcomes quoted below are elastography surrogate
outcomes, not biopsy outcomes.

"Independently rerun / audited" below means checked by a separate
team within the same AI-assisted programme that produced the record
— not external peer review.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. This record was also rerun end to end from a fresh environment with an empty package cache, installing only the pinned set: installation checks passed, the installed set matched the pins exactly, reproduction exited 0, and the headlines matched (FIB-4 AUC 0.522, SAFE 0.655, paired difference +0.137).

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Table rows name the surrogate outcome

- Wording only; no number, result, or status changed. The AUC
  table rows in the README and methods note now name the
  liver-stiffness outcome as a surrogate and not biopsy in the
  row itself, instead of relying on the table heading or
  surrounding text, so a row quoted on its own still carries
  the qualifier. The repository index detail line for this
  record carries the same qualifier in its own sentence.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Figure titles name the surrogate outcome

- Wording only; no number, result, or status changed. Both figure
  titles now say the liver-stiffness outcome is a surrogate and
  not biopsy, matching the captions and alt text. The figures were
  regenerated from the committed results tables with the packaged
  figure code; only the title lines changed.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X14)

- Wording only; no number, status, or gate logic changed. The
  clean install evidenced in this record is Python **3.12.3
  only** (see `requirements.txt` and the rerun record below);
  other Python versions are untested for this record.
  `reproduce.sh` comments and error messages now say so and
  direct users to Python 3.12.3. Its fresh-install gate still
  accepts Python 3.9–3.12 and refuses 3.13+ — that range is wheel
  availability, not a verified-version claim. README wording scoped
  the same way.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Paired-diff seed aligned; re-run status corrected (Team D5)

- **Status unchanged: Preliminary** (banner and gates retained:
  Semmler/Liang supplements not directly retrieved; independent
  clinical/methods review and codebook checklist open). No label
  flip, nothing posted or submitted.
- Paired SAFE−FIB-4 difference (common complete-case n = 1,897;
  SAFE 0.655 vs FIB-4 0.518) is quoted from the packaged code with a
  fresh rng at seed 20261229 (separate from the headline/ADA stream,
  which it does not perturb): **+0.137 (95% CI 0.105–0.167)** (elastography surrogate outcome,
  not biopsy) in
  `results/table9_paired_safe_fib4.csv` and `results/results.json`,
  superseding the earlier +0.133 [0.102–0.162] computed outside the
  packaged code. No other number or claim changed.
- Banner/status/novelty/AI-disclosure wording corrected: the
  independent re-run (fresh CDC download, byte-identical tables) and
  claims audit were completed 2026-12-29; Preliminary now rests on
  the remaining gates above. The Reproduce sentence already scopes
  "every number regenerated" to NHANES-computed numbers (headline
  CIs now quote the packaged run); `reproduce.sh` self-check now
  also checks the paired CI endpoints.

## 2026-12-29 — CI alignment + paired/triglyceride in packaged code + strict JSON (Team R4)

- **Status unchanged: Preliminary.** The gates banner, supplement
  check, Austrian (Semmler et al.) scoop disclosure, and no-"first"
  stance are retained verbatim in substance; no label flip. Stale
  values 0.690 / 0.456 / 0.454 (against the elastography surrogate
  outcome, not biopsy) remain only as do-not-quote corrections.
- **CI alignment:** headline intervals now quote the packaged run
  everywhere (README = tables = Figure 2): FIB-4 AUC 0.522
  (95% CI 0.472–0.579), SAFE capped-BMI AUC 0.655 (0.602–0.711),
  ADA-prioritized AUC 0.520 (0.469–0.573), all against the
  elastography surrogate outcome (not biopsy). These replace validation-run
  intervals that differed in the third decimal. No point estimate
  changed.
- **Paired SAFE − FIB-4 difference now regenerated by the packaged
  code** (`results/table9_paired_safe_fib4.csv`, `results.json`):
  complete cases with both scores (n = 1,897, 193 events), SAFE 0.655
  vs FIB-4 0.518 on the same rows, paired difference +0.137
  (95% CI 0.105–0.167; elastography surrogate outcome, not biopsy;
  paired PSU bootstrap, B = 2000, fresh rng at
  seed 20261229). Supersedes the earlier +0.133 [0.102–0.162] figure,
  computed outside the packaged code on mixed denominators, which the
  packaged code did not regenerate.
- **Triglyceride-CMRF sensitivity now regenerated by the packaged
  code:** `P_TRIGLY` added to the download list (fasting triglycerides,
  sensitivity definition only); `ada_prioritized_incl_triglyceride_sensitivity`
  row added to `results/table7_ada_prioritized.csv` (prioritized
  n = 1,830, 96.5% weighted of the eligible sample, AUC 0.520, bands
  10.2 / 10.2 / 29.8% (elastography surrogate outcome, not biopsy);
  triglycerides measured in 936 of 1,911, MEC
  weights retained). Primary ADA-prioritized definition unchanged.
- **Strict JSON:** undefined quantities (e.g. flag-all NPV — nobody
  unflagged) are now `null` in `results/results.json`, never bare
  `NaN` (enforced with `allow_nan=False`); literal `nan` cells in
  `results/table2_discrimination.csv` CI-method column are now empty.
- **Wording:** 96.0% qualified as the weighted share of the eligible
  (valid-elastography, complete-FIB-4) prediabetes sample; Semmler
  cohort n = 996 distinguished from pathway denominator 984;
  unsourced "roughly a third of US adults" softened; borderline
  DIQ010 (n = 122) and FIB-4-incomplete exclusions (58 of 1,969)
  stated; "every number regenerated" scoped to NHANES-computed
  numbers. Download script now exits nonzero if any file fails.
- Rerun verification: fresh CDC download + packaged code reproduced
  every pre-existing result byte-identically except the intended
  changes above (table2 `nan` cells, new table7 row, new table9,
  `results.json` additions + `NaN` → `null`); both figures
  byte-identical.

## 2026-12-29 — Independent rerun: byte-identical; pins re-verified (Teams R3/R4)

- An independent fresh CDC/NCHS download and rerun (Team R3 audit)
  reproduced all 12 result files and both figures byte-identically
  to the committed copies; an independent AUC recomputation
  confirmed FIB-4 AUC 0.522, SAFE (capped) 0.655, the band yields,
  and the ADA-subgroup AUC 0.520, all against the elastography
  surrogate outcome (not biopsy), as recorded.
- `requirements.txt` pins re-verified unchanged (Team R4):
  `numpy==1.26.4`, `pandas==2.1.4`, `matplotlib==3.8.4`
  (Python 3.12.3; matplotlib 3.8.4 replaces figure-making 3.6.3,
  which has no Python 3.12 wheel — figures only, no number in
  `results/` affected). No other third-party packages are imported
  by `code/`.
- Presentation/packaging fixes identified by the audit were
  applied (Team R4; see the CI-alignment entry above); no headline
  number changed. Gates retained in full: the Semmler et al. scoop
  stands, no "first"/priority claim is made, and the Semmler/Liang
  supplements have still not been directly retrieved, which gates
  any submission-grade/novelty claim. Status remains
  **Preliminary**; no promotion is logged here.

## 2026-12-29 — Pinned requirements + venv reproduction (Team 0I)

- Added `requirements.txt` (previously missing): `numpy==1.26.4`,
  `pandas==2.1.4`, `matplotlib==3.8.4` — the only third-party packages
  `code/` imports. numpy/pandas match the versions that produced the
  committed results; matplotlib 3.8.4 replaces the figure-making 3.6.3,
  which has no Python 3.12 wheel (figures only; no number in `results/`
  is affected). README Reproduce now installs into a local `.venv`
  instead of a bare system-wide `pip install` (which fails with
  "externally-managed-environment" on many current systems);
  `.venv/` added to `.gitignore`. No numbers, claims, or status changed.

## 2026-12-29 — Record-language banner (Team S6)

- (Superseded by the Team D5 entry above: the independent re-run
  and claims audit were completed 2026-12-29, and Preliminary now
  rests on the remaining gates.) Banner and gate wording restated
  in records-only terms:
  **Preliminary** now explicitly means an independent re-run and a
  claims audit have not yet been done (the producing team's own
  re-run does not count); the supplement live-download check
  (Semmler + Liang supplements, not yet directly retrieved) is
  stated as still owed before any submission-grade claim, not as a
  condition for this preliminary record to exist. No numbers, claims,
  or status changed (all against the elastography surrogate outcome,
  not biopsy): FIB-4 AUC 0.522, bands 9.9 / 10.0 / 30.2%,
  ADA-prioritized 96.0% / AUC 0.520, SAFE 0.655 (do not quote stale
  0.690 / 0.456 / 0.454), Austrian scoop disclosed, no "first" claim.
  This supersedes the gate phrasing in the entries below.

## 2026-12-29 — Record-language reword

- Gate wording restated in records-only terms throughout the package
  (superseded by the Team S6 entry above). No numbers, claims, or
  status changed; the Austrian scoop citation and the
  no-"first"-claim stance stand.

## 2026-12-29 — Preliminary banner + accessibility pass (records-only pivot)

- Output is GitHub-records-only; the open checks (supplement
  live-download check; independent re-run + claims audit) are stated
  in a banner at the top of the README
  together with the Semmler et al. scoop (no "first" claim) and the
  corrected SAFE AUC 0.655 (0.602–0.711) (elastography surrogate
  outcome, not biopsy).
- Accessibility: plain-language summary, key-numbers table, contents
  index, two inline figures with alt text (`figures/`, regenerated by
  `code/make_figures.py` from `results/`), one-command reproduction,
  and public links (ADA Standards, Semmler PubMed/DOI, CDC NHANES).
  No numbers changed.

## 2026-12-29 — Validation update (reframe + SAFE correction + ADA subgroup)

- **Novelty reframe (broad first claim dead):** Semmler et al.
  (*Clin Gastroenterol Hepatol* 2026;24:3341–3353), Austrian
  prediabetes cohort n = 996 (FIB-4 ≥ 1.3 sens 37.3%, PPV 8.3%,
  flags 30.8%, misses 62.7%; elastography surrogate outcome,
  not biopsy), already reported the prediabetes pathway
  analysis with near-identical numbers. Package reframed as a US
  nationally representative replication / referral-burden audit; no
  "first" claim. Liang et al. (*Ann Hepatol* Dec 2026, PMID 43143195)
  has no prediabetes analysis (MASLD + diabetes only).
- **Supplement check (honest label):** neither the Semmler nor the Liang
  supplement PDF was directly retrieved (search-index extraction only).
  Direct download + grep of both supplements is still owed before
  any submission-grade claim; status remains **Preliminary** until
  an independent re-run and a claims audit are done.
- **SAFE correction:** published SAFE caps the BMI term at 40
  (`5.99 × min(BMI, 40)`); earlier package code omitted the cap.
  Prediabetes SAFE AUC (elastography surrogate outcomes, not biopsy)
  0.690 → **0.655 (0.602–0.711)**; LSM ≥ 9.7 /
  ≥ 10 / ≥ 12 kPa 0.746 / 0.749 / 0.850 → 0.694 / 0.696 / 0.783
  (≥ 12 now ties NFS 0.777); T2D 0.696 → 0.680; normoglycemia
  0.691 → 0.670. Code, tables, and `results.json` regenerated with the
  cap. Do not quote the uncapped values.
- **Sensitivity AUCs confirmed corrected (elastography surrogate
  outcome, not biopsy):** excl. heavy
  alcohol/hepatitis FIB-4 AUC **0.474**, CAP ≥ 274 **0.483** (stale
  clipped values 0.456 / 0.454 purged from headline text; retained
  only in the correction disclosure as do-not-quote values).
- **ADA-prioritized subgroup added** (`results/table7_ada_prioritized.csv`,
  `table7b_ada_strategy_per1000.csv`): prioritized = 96.0% (weighted)
  of the eligible prediabetes sample, 99.3% of LSM ≥ 8 (surrogate,
  not biopsy) cases (n = 1,827, 193 events);
  AUC 0.520 (0.469–0.573); bands 10.3 / 10.3 / 29.8%; flag ≥ 1.3
  sens 34.8%, PPV 11.6%, misses 65.2%. Per 1,000 prediabetes
  (same surrogate outcome, not biopsy), prioritized-only flags
  309 / catches 36 / misses 68 vs screen-all
  319 / 36 / 67 — prioritization near-vacuous, no burden saving.
  Obesity-only worse (AUC 0.484).
- **Pathway per-1,000 table added**
  (`results/table8_pathway_per1000.csv`, complete-case n = 1,897,
  103.1 cases/1,000, capped SAFE; elastography surrogate outcome,
  not biopsy): FIB-4 ≥ 1.30 flags 319.2 /
  catches 35.7 / PPV 11.2% / NPV 90.1% vs flag-none NPV 89.7%;
  age-adjusted 173.5 / 28.2 / 16.2%; SAFE ≥ 100 112.3 / 27.1 / 24.2%.
- **Code:** `analysis.py` SAFE BMI cap, ADA subgroup + pathway tables,
  LSM ≥ 10 kPa outcome (surrogate, not biopsy) added, bootstrap B = 2000 (multiplicity-weight
  PSU resampling); `download_nhanes.py` adds `P_HDL, P_BPQ, P_MCQ,
  P_BPXO`. Packaged rerun reproduces all point estimates exactly;
  headline CIs were then quoted from the validation run (rerun CIs
  within 0.003) — superseded by the CI-alignment entry above, which
  quotes the packaged intervals throughout.

## 2026-12-29 — Initial package

- NHANES 2017–Mar 2020 prediabetes FIB-4 pathway analysis
  (n = 1,911, 196 LSM ≥ 8 (surrogate, not biopsy) events; FIB-4 AUC 0.522; bands
  9.9 / 10.0 / 30.2%; flag ≥ 1.3 flags 31.9%, sens 35.0%, PPV 11.4%).
- Correction disclosed at packaging: first-version AUC clipping bug
  (scores clipped to [0, 1]; AUCs against the elastography surrogate
  outcome, not biopsy); see `METHODS_NOTE.md`.

## 2026-12-30 — Banner consolidation; status unchanged

Status banner consolidated to exactly one Preliminary banner naming the open gates; record remains Preliminary; no number changed. Not peer-reviewed, not clinical guidance.
