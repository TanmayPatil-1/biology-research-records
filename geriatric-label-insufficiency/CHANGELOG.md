# Changelog — geriatric label insufficiency package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `geriatric-label-insufficiency`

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

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 14 transitive dependencies of this record's direct pins (requests and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves in a fresh install; they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2). This record has no direct numpy pin, so numpy is pinned transitively at 2.6.0 (the version matplotlib resolves in a fresh install), not the 1.26.4 pinned directly in other records. This record's exact pinned set passed a clean install-and-import check in a fresh Python 3.12.3 environment (install succeeded, package check clean, all 16 packages import at the pinned versions).

A false comment in `requirements.txt` claiming numpy, pandas and scipy were pinned was removed; requests is now described by its role (the HTTP fetches) and only requests and matplotlib are direct pins. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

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
  Team L7–L8 checking evidence summarised below, which until now
  existed only in internal reports. No number, code, or README
  claim changed in this logging step. Status remains
  **Preliminary**.

## 2026-12-29 — Wording fixes from audit nits (Team L8)

- `PRESTATE.md`: shorthand "no improvement" replaced with "no
  detected improvement" (the era-difference interval includes no
  change and a small improvement, so the shorter phrase
  overclaimed).
- README Reproduce section: added a packaging note documenting
  the `work/` → `results/` formatting-only transforms (per-drug
  flag cells blanked on the 81 no-geriatric-section rows;
  `table4` exclusions; `table6` blank fields for the 11
  unretrieved initial-label PDFs), so a re-runner knows why
  regenerated files are not byte-identical to the committed
  `results/` copies. No headline number changed.
- Not fixed: the fetch helpers in `code/01`/`code/06` do not retry
  connection exceptions (a transient network drop can stop the
  chain; retrying worked). That is a code change needing its own
  check, recorded here so it is not folded in silently later.

## 2026-12-29 — Independent rerun and claims audit (Team L7)

- A separate team copied the package to scratch and re-ran the
  full shipped chain `code/01`–`code/08` against live openFDA
  (Drugs@FDA + Structured Product Labels) and Drugs@FDA
  initial-label PDFs. Every headline reproduced exactly:
  216/535 = 40.4% of labels with a geriatric-use section carry an
  insufficiency statement (Wilson 95% CI 36.3–44.6);
  2021–2025 rate 90/210 = 42.9% versus 2012–2019 106/277 =
  38.3%, difference +4.6 percentage points (95% CI −4.2 to
  +13.4) — no detected improvement, since the interval includes
  no change and up to about a 4.2 pp improvement; geriatric-
  relevant subset 198/511 = 38.7%; labels mentioning age 85 at
  all 13/535 = 2.4%; classifier accuracy on the fresh blinded
  holdout 141/150 = 94.0% (Wilson 95% CI 89.0–96.8 — a point
  estimate above 90%, not ≥90% with 95% confidence, since the
  interval's lower bound is below 90%); at-approval sampled
  rates 26/69 = 37.7% (2016–2019) → 36/70 = 51.4%
  (2021–2025), difference interval including no change. The
  regenerated figure was byte-identical to the shipped figure.
- Claims audit: every headline was traced to a shipped table or
  `results/summary.json` cell and recomputed from row-level
  data. The era contrast is framed throughout as "no detected
  improvement"; an insufficiency statement is stated not to mean
  a drug is unsafe in older adults. A few narrative-only context
  figures in the README (development-sample checks) were noted
  as disclosed context, not independently re-derived.
- Caveats retained in full (see README "Limits — read before
  citing"): current-label snapshot grouped by approval year;
  at-approval check is a sample (139/150 PDFs retrieved);
  81/616 approvals have no geriatric section (bounds
  35.1–48.2%); single adjudicator for holdout coding;
  relevance strata are exploratory keyword rules; scope is new
  molecular entities only. Status remains **Preliminary**; no
  promotion is logged.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README
  for claim, methods, limitations, and reproduction).
