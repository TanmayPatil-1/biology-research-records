# Changelog — PTB-XL label-source audit package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `ptbxl-label-source-audit`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — research record / working analysis, not
peer-reviewed, not clinical guidance. Metadata audit only — no
waveforms, no model trained. Entries below record fixes,
reproduction evidence, and claims-audit evidence only; no entry here
changes the status label, and no promotion is logged. Dates are
2026-12-29 unless stated.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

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

## 2026-12-29 — Download retry/resume fix; figure byte-identity claim corrected (Team S10)

- A stranger-machine cold run (Team S9) found `code/download_ptbxl.py`
  failing as-is: a single whole-body read died with
  `http.client.IncompleteRead` twice fetching the PhysioNet CSV, with
  no retry or resume. The downloader now streams in chunks to a
  `.part` file, retries transient failures (dropped/short reads,
  timeouts, HTTP 429/5xx) with backoff for as long as attempts keep
  gaining bytes (the connection used for the S10 cold run dropped
  every ~0.5–1.2 MB and sometimes returned zero bytes on resume,
  exhausting even a 12-attempt budget at 6.42 of 6.59 MB, and the
  9.7 KB `scp_statements.csv` drew 10 consecutive zero-byte
  responses; downloads now proceed in bounded 1 MiB Range segments
  and give up only after five minutes without gaining a byte or 200
  attempts total; failed attempts alternate between the canonical
  PhysioNet URL and the same object via the path-style URL of
  PhysioNet's public S3 bucket, which the stalling proxy served
  intact in seconds — SHA-256 verification makes the sources
  interchangeable), resumes the partial file via
  HTTP Range when the server honours it (restarting cleanly when it
  does not), verifies size and the SHA-256 from PhysioNet's
  `SHA256SUMS.txt` for v1.0.3 before renaming into place, re-downloads
  an existing file that fails verification instead of skipping it, and
  exits nonzero after the final attempt with only the `.part` file
  left — a partial download can no longer masquerade as complete. No
  analysis code or number changed.
- Corrected a stale README claim: the R3 rerun's byte-identity covers
  the result CSVs and `summary.json`, **not** the figure PNGs. The
  committed figures were drawn with matplotlib 3.6.3; under the pinned
  3.8.4 a rerun regenerates the same figures with different PNG bytes
  (confirmed again in the S10 cold run: results byte-identical,
  figures not). The R3 entry below describes the pre-pin environment
  and should not be read as promising figure byte-identity under the
  pinned requirements.
- Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Claims-audit pass recorded in-package (audit Team R3, fixes Team R4)

- **Claims audit completed 2026-12-29 (Team R3, a separate audit team
  within the same AI-assisted programme — not external peer review).**
  Headline values were independently recomputed (26.3% of records not
  certainly human-validated; 32.97% in training folds 1–8 versus 0%
  in validation/test folds; device/site concentration and composition
  gaps), counting-rule and within-site/device tables were reproduced,
  and a patient-cluster bootstrap (an audit addition) did not move
  the conclusions. Qualifiers were checked and held: never flat
  "machine-only" in the package's own voice ("potentially
  machine-only" / "not certainly human-validated"), domain shift is
  not label error and no model/performance claim is made, folds 9–10
  are by design, prior work is credited in order (Wagner et al.,
  de Vos et al., Chatterjee et al.), the novelty claim is
  search-bounded, and the PatchECG paraphrase was verified by direct
  read of PMC13066006 on 2026-12-29. Accessibility (plain-language
  opener, glossary, do-not-quote box, aggregate CSVs, dual licenses,
  AI-assistance disclosure, preliminary citation block) was audited
  alongside the claims.
- The R3 verdict was CONDITIONAL on named fixes, all applied and
  verified 2026-12-29 (Team R4): the duplicate fig1 embed with wrong
  alt text was removed and all figure alt text made value-complete
  (image/alt/README rounding aligned, e.g. STTC 26.3, CS100 train
  34.6); "any flag" is now defined everywhere as any of 4 of the 6
  signal-quality flags (30.0% vs 20.5%), with the all-six contrast
  (41.5% vs 26.3%) stated so it is not quoted as any-of-six; table3
  missing-site row corrected (n = 17, 0.11%) and table6 vocabulary
  counts given an explicit unit column; the stale PatchECG
  re-verification boxes were removed after the direct read; and
  annotations were added (Gustafsson older-release denominator,
  shifted recording years, age 300 = age ≥90 treated as missing,
  prestated-criteria outcome wording, SCP/Cramér's V glossary).
  R4 verification: fresh `reproduce.sh` with a fresh PhysioNet
  download exited 0 with headline self-check MATCH and no headline
  number changed; tables 1/3/4/5/6 and figures fig1/fig3 were
  regenerated with only the intended changes above, while
  `summary.json`, table2, table7, and fig2 stayed byte-identical —
  so the R3 byte-identical entry below describes the pre-R4
  committed copies for the regenerated files.
- With those fixes landed, the claims-audit pass is recorded here.
  **Status remains Preliminary**; no promotion is logged, and the
  README caveats (metadata audit only, site/device confounding,
  "not certainly human-validated" language rule) and AI-assistance
  disclosure are retained unchanged in substance.

## 2026-12-29 — Dependency pins + changelog added (Team R4)

- `requirements.txt` pinned to exact versions: `numpy==1.26.4`,
  `pandas==2.1.4`, `scipy==1.11.4`, `matplotlib==3.8.4`
  (Python 3.12.3). numpy/pandas/scipy match the versions that
  produced the committed results; matplotlib 3.8.4 replaces the
  figure-making 3.6.3, which has no Python 3.12 wheel (figures only;
  no number in `results/` is affected). No other third-party
  packages are imported by `code/`.
- This `CHANGELOG.md` added (previously missing).
- Presentation/packaging/accessibility fixes identified by the
  independent audit (Team R3) applied (Team R4): duplicate fig1
  embed removed, value-complete figure alt text, "any flag" defined
  as any of 4/6 flags, table3/6 schema fixes, annotations; fresh
  rerun headline self-check MATCH, no headline number changed.
  Language rule
  unchanged: "potentially machine-only" / "not certainly
  human-validated", never flat "machine-only". Status remains
  **Preliminary**.

## 2026-12-29 — Independent rerun: byte-identical (Team R3 audit)

- An independent fresh download from PhysioNet and rerun reproduced
  all result CSVs, `summary.json`, and all 3 figure PNGs
  byte-identically to the committed copies. Headline values
  confirmed as recorded: 26.3% of records not certainly
  human-validated, concentrated in training folds 1–8 (32.97%)
  versus 0% in validation/test folds, with the device/site gaps and
  cluster bootstrap matching. The audit verdict was CONDITIONAL
  (presentation fixes owed), not a status change; the record stays
  Preliminary.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README for
  claim, methods, limitations, and reproduction).
