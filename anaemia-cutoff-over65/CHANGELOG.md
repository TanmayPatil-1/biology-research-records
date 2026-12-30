# Change log — anaemia-cutoff-over65

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance. This record stays
**Preliminary**: the human check of the exclusion definitions
against the Braat supplement (mmc1 codings unverified) remains
open, and no claims audit is recorded yet (the independent rerun
is recorded below). Entries below record fixes, reproduction
evidence, and audit evidence only; no entry here changes the
status label, and no promotion is logged. Dates are 2026-12-29
unless stated.

"Independently rerun" below means checked by a separate team
within the same AI-assisted programme that produced the record
— not external peer review.

> **PRELIMINARY.** This package is an unreviewed research record, not a
> proposed clinical cutoff and not a claim ready for citation as a finding.
> The only claim made is the age-graded one in the README (see below);
> no pooled 66–80 headline is claimed. Pending gates: human check of the
> exclusion definitions against the Braat supplement (mmc1 codings
> unverified).

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; reproduction now checks its own headline numbers; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

The matplotlib comment in `requirements.txt` now refers to the single committed figure. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

`reproduce.sh` now checks the regenerated headline values against this record before reporting success, and fails (exit 1, no success status) if they differ: men aged 76-80 (including top-coded 80+) 5th centile 116.5 g/L, 90% CI 116.0-120.1, 15.3% of healthy men below 130 g/L (n=174); women 5th centile 118.4 g/L, 90% CI 115.0-122.0 (which includes 120), 5.5% of healthy women below 120 g/L (n=194). The check reads the design results the script just regenerated, not the committed table, so it can actually fail. It was tested against intact and deliberately perturbed values (perturbed values fail as intended); a fresh-download run with this gate in place passed end to end (exit 0, headline values matched). No results changed.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Scratch-venv-only install + Python-version gate (separate internal team; no status change)

- `reproduce.sh` no longer has a system-pip branch: the PEP 668
  marker check and the `python3 -m pip install` fallback are
  removed. If `python3` does not already have the exact pinned
  versions, the pins are installed only into a `.venv` in scratch
  (the shared pattern used in afternoon-tsh-nhanes), with the uniform
  `python3-venv` hint. A fresh install now gates on Python
  3.9–3.12 (wheel availability for the pins, not a verified-version
  claim; clean install verified on Python 3.12.3 only) and fails
  plainly on 3.13+ instead of attempting source builds. README
  reproduction text updated to match. Scratch realpath
  canonicalization, `OUTPUTS_DIR` handling, and the preserved
  `outputs/` (incl. `.gitignore` negations) are unchanged.
- Tests: `bash -n` OK; mocked Python 3.13.0 with pins missing
  exits 1 at the gate with no venv created and no download; cold
  run on a scratch copy outside the package tree (venv branch
  exercised, Python 3.12.3) exited 0, scripts 01–13 + figure,
  headline exact (76–80 men p5 116.5, women 118.4), regenerated
  result tables identical to the committed copies (figure bytes
  differ under the pinned matplotlib 3.8.4, as `requirements.txt`
  already records), preserved `outputs/` untouched, live tree
  unchanged. No number or status label changed; status remains
  **Preliminary**.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X14)

- Wording only; no number, status, or gate logic changed. The
  clean install evidenced in this record is Python **3.12.3
  only** (see `requirements.txt` and the rerun record below);
  other Python versions are untested for this record.
  `reproduce.sh` comments and error messages now say so and
  direct users to Python 3.12.3. This script has no
  Python-version gate, so no gate range is claimed either.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Independent rerun: headline and figure exact; dependency pins (Teams R3/R4)

- An independent fresh rerun of scripts 01–13 (Team R3 audit) exited
  0, reproduced the figure hash identically, and matched the
  headline exactly: men 129.2 → 123.7 → 116.5 g/L and women
  124.0 → 124.0 → 118.4 g/L across age bands 66–70 / 71–75 / 76–80,
  with the women 76–80 CI including 120. Byte-identity scope: the
  preserved raw CSVs for scripts 01–02, script 03 stdout, and the
  figure hash were byte-identical; the remaining tables matched
  numerically with no discrepancies found, and are not claimed
  byte-identical file-for-file.
- `requirements.txt` pinned to exact versions (Team R4):
  `numpy==1.26.4`, `pandas==2.1.4`, `scipy==1.11.4`,
  `matplotlib==3.8.4` (Python 3.12.3). numpy/pandas/scipy match the
  versions that produced the committed results; matplotlib 3.8.4
  replaces the figure-making 3.6.3, which has no Python 3.12 wheel
  (figures only; no number in `results/` is affected). No other
  third-party packages are imported by `code/`.
- Presentation/packaging fixes identified by the audit were
  applied (Team R4); no headline number changed. The PRELIMINARY banner, the banned-claims box,
  and the Braat mmc1 wording are retained everywhere: this is an
  unreviewed research record, not a proposed clinical cutoff and
  not a claim ready for citation as a finding; exclusion codings
  remain "Braat-inspired (own pre-stated exclusions, MCV≥80 proxy;
  not a Braat replication), mmc1 codings unverified" pending the
  human check of the exclusion definitions against the Braat
  supplement (mmc1), which is material to the levels. Status
  remains **Preliminary**; no promotion is logged here, and the
  banner is not removed.

## 2026-12-29 — Wording reframe: "Braat-inspired" (no numbers changed)

- Wording: "Braat-like" → **"Braat-inspired (own pre-stated
  exclusions, MCV≥80 proxy; not a Braat replication), mmc1 codings
  unverified"** throughout README + index. Reason: Braat's main-text
  general rules excluded medications, excess alcohol, recent
  illness/hospitalisation, and chronic illness including diabetes,
  all retained in our primary set; Braat's MCV restriction was a
  children/adolescents-only sensitivity analysis; ferritin >65 exists
  only in 2017–Mar 2020, so Braat-exact is infeasible. "Braat-like"
  overstated closeness. No numbers changed; label remains Preliminary
  pending the mmc1 human check. Historical entries below keep their
  original wording.
- Banner, banned-claims box, plain-language term definition, claim
  blockquote, and caveats 8–9 rewritten to match (p5 ≠ clinical
  cutoff counterargument at full strength; women 76–80 118.4
  [115.0–122.0] does not exclude 120). Table 7's CSV retains its
  original row label for the primary set (provenance note added in
  README); scripts, tables, and figure untouched.

## 2026-12-29 — Accessibility fix: duplicate figure alt text (no new science)

- Figure 1 is embedded twice by design (plain-language summary preview
  and Results). Both embeds now carry distinct numeric alt text: the
  preview alt gives the panel-A age gradient (men 129.2/123.7/116.5,
  women 124.0/124.0/118.4 g/L, with 76–80 Rao–Wu 90% CIs) and labels
  itself a preview repeated under Results; the Results alt gives all
  three panels numerically (panel-A CIs, panel-B per-cycle values and
  sex gaps +2.8/−3.2/+10.6 g/L, panel-C definition range) and labels
  itself the repeat. Captions likewise say preview/repeated. No numbers,
  figure, or claims changed.

## 2026-12-29 — Text-hygiene fix (no new science)

- Women 76–80 overclaim removed everywhere: design estimate 118.4 g/L,
  90% CI 115.0–122.0 **includes** 120, does not exclude it.
- Wording everywhere: "Braat-like (MCV≥80 proxy), exclusion codings
  unverified" — never "Braat-exact"/"Braat method" for our estimates.
- Banned-claims box added to README (pooled headline, Braat-exact,
  women below-120, p5≠cutoff). Age-band headline numbers are the
  full-design values (men 129.2/123.7/116.5, 15.3% <130; women
  124.0/124.0/118.4, 5.5% <120); pre-design values below are
  historical/sensitivity only.

## 2026-12-29 — Replication scripts packaged + age-band design CIs (this update)

Two former PRELIMINARY gates closed; the package remains PRELIMINARY
(Braat-supplement exclusion check  still pending;
nothing released yet).

### Added
- `code/04_heterogeneity_per_cycle.py` … `code/13_ageband_design_cis.py`:
  the full replication script set (per-cycle heterogeneity, CDC
  duration pooling + design variance, Woodruff/IF/Rao–Wu quantile
  variance, strata/exclusion sensitivity + decomposition + variants,
  robustness spot checks + follow-ups, independent recomputation, and
  the age-band design-CI audit). Cleaned for
  packaging only: data read from `NHANES_DATA_DIR` (default `data/`,
  fetched by `download_nhanes.py` from CDC/NCHS — no raw NHANES
  redistributed), file outputs to `OUTPUTS_DIR` (default `outputs/`)
  with descriptive names; stale "pending" headers in scripts
  02/03/download updated. Analysis logic,
  definitions, seeds and numbers unchanged.
- `results/table8_age_bands_design_cis.csv` — age-band (66–70/71–75/
  76–80) p5 with full-design CIs (54 strata, 109 PSUs): primary
  duration-pooled + 2021–23 phlebotomy scheme (Woodruff and Rao–Wu
  B = 2000, 90/95%) plus duration-pooled MEC sensitivity (Woodruff).
  Headline cells: men 129.2 [Rao–Wu 90% 126.6–136.0; Woodruff
  114.5–136.0] → 123.7 [113.9–131.3] → 116.5 [116.0–120.1], 15.3%
  below 130 at 76–80; women 124.0 [121.9–126.0] → 124.0
  [121.5–124.2] → 118.4 [115.0–122.0], 5.5% below 120.
- `results/table9_age_band_contrasts_rao_wu.csv` — paired Rao–Wu
  contrasts: decline 76–80 minus 66–70 men −12.7 [−19.0, −7.6],
  women −5.6 [−9.3, −1.5] g/L; 71–75 step inconclusive in men;
  sex gaps by band.

### Changed
- README PRELIMINARY banner, caveat 3, pending-gates paragraph,
  age-band results table, Methods, Reproduce and AI disclosure updated:
  age-band design CIs and script packaging are done; Braat-supplement
  check remains. Age-band headline points now use the
  primary phlebotomy scheme (men 66–70 128.9 → 129.2, 71–75
  123.6 → 123.7; women 76–80 118.3 → 118.4; % below cutoff men 76–80
  15.1% → 15.3%) with MEC values retained as sensitivity — a scheme
  choice, not a data change. Claim wording updated to men 116.5 /
  women 118.4 g/L at 76–80. Both CI methods are reported throughout:
  men 76–80 exclude 130 under both, women 76–80 do not exclude 120,
  and 66–70 men are imprecise (Woodruff lower bound 114.5).
- `results/figure1_p5_by_age_sex.png` regenerated: panel A now shows
  primary-scheme points with Rao–Wu 90% CIs (was points-only,
  "design CIs pending"); `code/make_figure.py` reads table 8.
- `results/table6_age_bands_mcv_variant.csv` notes updated to mark it
  superseded for inference by table 8 (values unchanged).

### Re-run verification
- All ten packaged scripts (04–13) re-run end-to-end from the package
  against the NHANES XPTs (outputs to a scratch directory): all exit 0.
  Every file output is byte-identical to the original replication run
  (05 CSV/JSON, 06 JSON, 07 CSV/JSON, 13 CSV/JSON); stdout is
  byte-identical for 04/08/09/12 and differs only in the sanitised
  labels/output filenames for 05/06/07/10/11/13. No numeric diffs.

## 2026-12-29 — Age-graded reframe (this update)

Source for all new/changed numbers: a same-day replication review
(proper survey weights and design variance, per-cycle heterogeneity,
strata/exclusion sensitivity, novelty check) plus an independent
recomputation. Every results-table row carries a source label, and the
replication scripts are packaged in `code/` (scripts 04–13).

### Claim changes
- **Age-graded claim is the only claim** (stated in full in the README;
  wording superseded by the text-hygiene fix above): haemoglobin 5th centiles
  decline by ages 76–80 in men (116.5 [116.0–120.1] g/L); women
  118.4 [115.0–122.0] g/L does not exclude 120; a single extrapolated
  cutoff with no age term does not describe the healthy older
  distribution in men.
- **The earlier pooled 66–80 estimate is withdrawn as a claim** and is
  retained in the tables only as a sensitivity record: men's pooled p5
  moves 124.0 → 127.2 (raw) / 127.0 (duration-weighted) with a diabetes
  exclusion and → 129.0 under Braat-closest-expanded exclusions
  (131.5 with Tukey); per-cycle sex gaps are +2.8 / −3.2 / +10.6 g/L;
  leave-one-cycle-out deletions flip the pre-stated pooled verdicts.
  It should not be quoted as a finding.
- **PRELIMINARY banner retained** in the README, naming the pending gates
  (Braat-supplement exclusion check). Age-band confidence
  intervals under full survey-design variance are now computed
  (`results/table8_age_bands_design_cis.csv`,
  `results/table9_age_band_contrasts_rao_wu.csv`).
- Novelty narrowed to the Braat-like (MCV≥80 proxy)/modern-NHANES/calibration increment;
  Looker 1997, Beutler & Waalen 2006, and SENIORLAB cited as prior art.
  No "first/discovery" language beyond the bounded literature-search result.

### Number changes (old → new, with reason)
- Pooled 66–80 % below cutoff (sensitivity record only, not a claim):
  men 8.2% → 8.8%, women 3.6% → 3.3%
  (CDC duration-scaled weights; points 124.0/122.0 unchanged).
- Calibration 18–65 men: 135.0 → 136.0 g/L, median 151 → 152, % below
  1.5% → 1.4%; women % below 5.7% → 5.6% (duration weighting).
- Pooled 90% CIs replaced with full-design Woodruff intervals:
  men 121–127 → 117–127; women 121–122 → 120–123; calibration men
  135–136 → 134–137, women 118–119 → 117–120. Original naive-bootstrap
  CIs understated variance.
- Sex gap: 18–65 16.0 (15–18) → 17.0 (90% CI 15.4–18.7);
  66–80 2.0 (−1 to 5.9) → 2.0 (−1.8 to 5.8 IF; −4.0 to 7.0 Rao–Wu),
  now labelled withdrawn/heterogeneous.
- Ferritin 66–80 CIs: men 117–127 → 115.3–127.0 (width 11.7 → inconclusive
  on precision); women 123–125 → 122.3–125.3; 18–65 men 135–138 →
  134.1–138.0 (Woodruff full-design). Subgroup CIs unchanged, relabelled
  as original domain bootstrap.
- Heterogeneity table: MCV-variant per-cycle rows added
  (men 126.0/120.8/128.0; women 123.2/124.0/117.4, with CIs and gaps);
  the previous no-iron-proxy rows retained and relabelled not-headline.
  Previously the README's heterogeneity numbers described the no-MCV
  variant while the headline was the MCV variant — that mismatch is fixed.

### New tables
- `results/table6_age_bands_mcv_variant.csv` — age bands 66–70/71–75/76–80,
  both weighting schemes side by side (duration-weighted points/% from
  independent recompute; raw points/CIs from the strata analysis). The schemes differ most
  at 66–70 men (MEC 128.9 vs raw 131.8; headline superseded by design
  primary 129.2, table 8); both are shown, neither hidden.
- `results/table7_exclusion_sensitivity_66_80.csv` — exclusion-set
  sensitivity (raw scheme; duration-weighted points noted where computed).
- `results/table8_age_bands_design_cis.csv` and
  `results/table9_age_band_contrasts_rao_wu.csv` — age-band estimates and
  contrasts under full survey-design variance (script
  `code/13_ageband_design_cis.py`).

### Renamed / regenerated
- `results/table1_headline_mcv_variant.csv` →
  `results/table1_pooled_mcv_variant.csv` (the pooled estimate is not
  claimed); README/make_figure references updated.
- `results/figure1_p5_by_age_sex.png` regenerated as a 3-panel figure
  (A age-graded, B per-cycle heterogeneity, C exclusion sensitivity).
  The old 2-panel figure presented the pooled 66–80 estimate and the
  superseded naive-bootstrap CIs, so it conflicted with the replication
  results and was replaced, not retained. `code/make_figure.py` rewritten
  to read tables 6/4/7 only.

### Known unresolved inconsistencies (flagged, not papered over)
- 66–70 men's p5 differs by weighting scheme (phlebotomy-primary 129.2
  vs MEC sensitivity 128.9 vs raw-pooled 131.8); the spread crosses 130,
  so all values are reported with scheme labels.
- +Diabetes men's pooled p5: 127.2 (raw) vs 127.0 (independent
  duration-weighted) — scheme difference, both reported.
- Race/ethnicity: only NH White cells adequate (men 127.4); no subgroup
  table added, to avoid implying subgroup claims — reported in caveats only.
