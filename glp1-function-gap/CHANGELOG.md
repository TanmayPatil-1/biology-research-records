# Changelog — GLP-1 / incretin function-gap package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `glp1-function-gap`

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

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; reproduction status now states its scope; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. This record was also rerun end to end from a fresh environment with an empty package cache, installing only the pinned set: installation checks passed, the installed set matched the pins exactly, reproduction exited 0, and the headline counts matched exactly (named objective measures 0/56, any objective performance 5/56, post-hoc subset excluding heart-failure/kidney trials 0/50).

The matplotlib comment in `requirements.txt` now refers to the single committed figure. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

`reproduce.sh` and the README no longer report a bare full-reproduction status. An offline run reports `REPRODUCE_STATUS=FULL scope=offline_frozen_inputs`: it regenerates the headline and summary tables from the shipped inputs and asserts the headlines (named measures 0/56, any objective performance 5/56, post-hoc subset 0/50), but it does not rerun the 891-to-56 trial funnel/selection, and six audit/provenance files are named as not regenerated (`funnel.csv`, `funnel_records.csv`, `funnel_step_survivors.csv`, `funnel_exclusion_counts.csv`, `funnel_exclusion_audit_sample.csv`, `pull_metadata.json`). A live run reports `REPRODUCE_STATUS=FULL scope=live_registry_rerun`: an end-to-end fresh registry pull, with drift from the 2026-12-29 snapshot reported rather than failed. A failed live run exits 1 and never silently falls back to offline. No numbers changed.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 (evening ET; 2026-12-30 UTC) — Figure title and alt text carry the qualifiers

- Figure 1's in-image title now reads "Preliminary —
  prespecified in registry: 56 flagship incretin obesity trials",
  so the preliminary status and the registry-record scope travel
  with the image if it is shared on its own. Title only: before
  the change, regenerating the figure from the shipped results
  reproduced the committed image byte for byte (matplotlib
  3.6.3, the version that produced it), and after the change the
  only differing pixels are in the title band — every bar,
  whisker, label, and number is unchanged (named grip, chair-stand,
  and strength 0/56 each; any objective performance 5/56; lean
  5/56; any body composition 15/56; patient-reported physical
  function 26/56). The post-hoc subset excluding the 6
  heart-failure/kidney trials (0/50) is still not plotted; the
  caption now says so, and notes the 5 objective-performance
  trials are all heart-failure or kidney-disease trials.
- The figure's alt text was rewritten to carry the same
  qualifiers (preliminary; registry gap, not never-measured; all
  5 objective-performance trials heart-failure/kidney) with every
  plotted count and percentage.
- Byte-identity wording scoped at each claim site (README,
  `reproduce.sh`, `TRACEABILITY.md`): tables regenerate
  byte-identically, and the figure does too under matplotlib
  3.6.3; under the pinned matplotlib 3.8.4 it redraws the same
  numbers with different file bytes, as already noted in
  `requirements.txt`. No number, status, or gate logic changed.
  Status remains **Preliminary**; no promotion is logged.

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
  Team L7–L10 checking evidence summarised below, which until
  now existed only in internal reports and a draft. No number,
  code, or README claim changed in this logging step. Status
  remains **Preliminary**.
- The per-record funnel lists built by Team L10 (below) have
  since been applied to this package and were verified present
  at logging time: `results/funnel_records.csv` (891 rows with
  per-record funnel dispositions),
  `results/funnel_step_survivors.csv`,
  `results/funnel_exclusion_counts.csv`,
  `results/funnel_exclusion_audit_sample.csv`, and
  `code/04_funnel_lists.py`, with the boundary wording updated
  in the README and `FUNNEL.md`. The raw registry extracts and
  all-pulled tables remain withheld (hashes in
  `data/README.txt`).

## 2026-12-29 (evening ET; 2026-12-30 UTC) — Funnel lists and sampled exclusion audit (Team L10)

- Per-step NCT lists with exclusion-reason codes were derived
  from the exact frozen source (all four frozen-source hashes
  match the withheld hashes in `data/README.txt`): 891 records
  with last step passed / exclusion step / reason, per-step
  survivor lists (steps 0–8), and per-reason exclusion counts,
  plus regenerator code. Validation: 891 unique NCTs, survivor
  sets nested with sizes matching `results/funnel.csv` exactly,
  final set equal to the included-56 list.
- Sampled exclusion audit: 54 excluded records (stratified by
  funnel step, judgment-heavy steps oversampled) plus 4 included
  adjudication controls were rechecked against the live
  ClinicalTrials.gov API and all 8 step criteria recomputed —
  **54/54 excluded agree** (live first-failed step equals the
  frozen exclusion step) and **4/4 controls** still pass.
  Caveat: this samples, and does not exhaust, the 835
  exclusions, and rechecks hours after the frozen pull may
  drift later; the shipped lists let anyone extend the audit.
  Screen: public NCT IDs, codes, and public registry field
  values only.

## 2026-12-29 (evening ET; 2026-12-30 UTC) — Independent live-source rerun (Team L10)

- A checker who did not build the package ran
  `bash reproduce.sh --live` in fresh scratch outside the
  package tree (public ClinicalTrials.gov API v2; live pull
  2026-12-30T01:39:41Z, about 3 hours after the frozen
  2026-12-29T22:26:45Z pull). Exit 0.
- The 891-record funnel reproduced at every step
  (891→757→722→363→315→153→121→121→56) and the included set was
  identical: 56/56 NCTs, 0 additions, 0 removals; live
  `included.csv` byte-identical to shipped `data/included.csv`;
  0 field differences across the 56, 0 outcome-row differences
  (1,211 rows), all 315 headline/sensitivity rows unchanged.
  Headlines unchanged: named grip/chair-stand/walking-speed/
  strength outcomes prespecified in 0/56, any objective
  performance test 5/56, post-hoc subset excluding
  heart-failure/kidney trials 0/50 (a descriptive subset chosen
  after seeing where the 5 sat — the headline denominator is
  56, not 50), lean/muscle-specific 5/56, patient-reported
  function 26/56, share aged ≥65 extractable 0/20.
- 11/12 results files byte-identical (`pull_metadata.json`
  differs only in pull timestamp); figure bytes differ by
  matplotlib version (pinned 3.8.4 versus committed 3.6.3),
  data identical.
- Caveats retained: identity of the full frozen 891 (versus
  per-step counts plus the included set) rests on the
  documented hashes, since the frozen all-pulled list is
  withheld; the drift window was short (about 3 hours), and a
  future re-pull will differ as the registry changes. This
  proves the shipped code and documented criteria regenerate
  the shipped 56 from source now; it does not by itself prove
  the frozen pull was taken exactly as documented.

## 2026-12-29 — Derived-input rerun independently re-verified (Team L9)

- A separate team ran `bash reproduce.sh` (offline, from shipped
  derived inputs) in a fresh scratch copy: exit 0, 13/13
  headline assertions passed, 13/13 results files and figure
  byte-identical. Funnel aggregates and included-set consistency
  checked; citations spot-checked 3/3. That pass also applied a
  two-sentence plain-language wording fix so the
  selection-replay boundary is stated up front, not only in the
  reproduction section. Its remaining gap — replaying the
  891-to-56 selection from source — is what the Team L10 live
  rerun and funnel lists above address.

## 2026-12-29 — Shipped derived inputs and citation verification (Team L8)

- Derived inputs needed to rerun the extraction now ship in
  `data/` (the 56 trials' 1,211 outcome measure+description
  rows, the 6 BMI-broad sensitivity trials and outcomes, and
  flattened baseline age measures), extracted after re-verifying
  the frozen source hashes. `bash reproduce.sh` now defaults to
  the offline frozen rerun with exact headline assertions;
  `--live` re-pulls and warns about drift. Fresh-scratch test:
  exit 0, all 13 headline assertions passed, every results file
  and the figure byte-identical.
- External context and prior-work citations were verified
  against primary/journal/label pages and a References section
  added; two items rest on secondary reports and are labelled
  as such in-package. Headlines unchanged: named outcomes
  0/56, any objective 5/56, post-hoc 0/50, lean 5/56,
  %≥65 extractable 0/20.

## 2026-12-29 — Independent audit (Team L7)

- A separate team audited the package as then shipped: every
  headline traced to the shipped derived tables and reproduced
  exactly by independent recount (named outcomes 0/56, any
  objective 5/56, post-hoc excl. HF+CKD 0/50, lean 5/56,
  patient-reported function 26/56, %≥65 extractable 0/20,
  funnel 891→…→56 as recorded), downstream summary/figure code
  regenerated byte-identically, and claim framing checked
  (registry prespecification gap; "not never-measured" stated
  with counterexamples).
- Two gaps were recorded at that point: the full pipeline could
  not be rerun from the shipped package (frozen inputs
  withheld), and external-context claims were unverified and
  uncited in-package. Team L8 shipped the derived inputs and
  verified the citations; Teams L9–L10 re-verified the
  derived-input rerun, replayed the selection live, and added
  the per-record funnel lists (entries above).
- Caveats retained in full (see README "Limitations"): this
  shows objective strength/performance outcomes were not
  prespecified in the public registry record — not that
  strength was never measured; older enrollment cannot be
  audited from the registry record in the 20 results-posted
  trials; the 0/50 figure is a post-hoc descriptive subset.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README
  for claim, methods, limitations, and reproduction).
