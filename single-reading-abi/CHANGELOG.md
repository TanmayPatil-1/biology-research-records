# Changelog — single-reading ABI package

## 2026-12-30 — Promoted from Preliminary to Settled (core); exploratory appendix Preliminary

Record: `single-reading-abi`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled (core); exploratory appendix Preliminary. The label Settled (core); exploratory appendix Preliminary is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; That label does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it. Mortality is wholly in the exploratory appendix under Option A, confirmed by the owner; the only label recorded is Settled (core); exploratory appendix Preliminary, quoted inseparably wherever the record is cited.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled (core); exploratory appendix Preliminary** — not peer
reviewed, not clinical guidance. Entries below record fixes,
reproduction evidence, claims-audit evidence, and the core
promotion logged in the newest entry. The age-60, ≥60 transport,
mortality, subgroup, and robustness appendix remains exploratory. Dates are 2026-12-29 unless stated.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Byte-identity wording scoped (no status change)

- Wording only; no number, code, result file, status, or gate logic
  changed. A later cold run by a separate internal AI-assisted team flagged that
  `results/results_appendix.json` can never be byte-identical
  between runs because `code/analysis_appendix_robustness.py`
  writes a wall-clock `runtime_sec` field into it. The rerun claims
  in this changelog, the package README, and the root index now
  state the exceptions explicitly: regenerated result files and
  figure PNGs were byte-identical in the recorded rerun except
  `results_appendix.json` (only `runtime_sec`),
  `results_variant_cis.json` (only `provenance_sha256` hashes), and
  figure PDFs (embedded creation date). Status remains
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

## 2026-12-29 — Exploratory-appendix tags completed (Team R8; no status change)

- Tagging-only fix: every quotable appendix site now carries an
  exploratory/appendix tag in the same bullet, row, caption, or alt
  text — including the root-index mortality HR bullet and table row,
  the second age-60 figure alt text, robustness-run bullet headings,
  Methods/Limits mentions, and this changelog's earlier HR mentions.
  **No number changed and no label changed:** the record remains
  **Preliminary** throughout; mortality remains wholly exploratory
  appendix pending explicit owner confirmation (Option A not yet
  given — not assumed here).

## 2026-12-29 — Core-vs-appendix scope partition pasted (Team R6)

- Written scope partition added to the README ("Scope partition — core
  vs exploratory appendix"), with matching scope tags in the
  plain-language summary (finding 3 and the age-60 paragraph), the
  Claim block (mortality sentences and transport paragraph), the
  Key-numbers mortality rows, and the Figure 2 caption/alt text.
  Core = the within-person duplicate-reading experiment at ages 40–59
  (n = 2,721); age-60 discontinuity, ≥60 transport, all mortality HRs,
  subgroups, and robustness variants are exploratory appendix;
  unlisted = appendix by default.
- **No number changed and no label changed:** the record remains
  **Preliminary** throughout (core-scoped conditional only). Mortality
  is placed wholly in the appendix pending explicit owner confirmation
  (flagged in the README partition); any future promotion of an
  appendix item needs its own written scope amendment.

## 2026-12-29 — Claims-audit pass recorded (Team R6 recording of R3/R4 evidence; no status change)

- **Claims audit: PASS, core-scoped.** The independent claims audit
  (Team R3; a separate audit team within the same AI-assisted
  programme, not external peer review) traced every audited README
  number to the shipped results with correct weighting and labels:
  42.9% any-category change vs 32.2% PAD/borderline exit kept
  distinct everywhere; PAD 2.42% → 1.59% (excess +0.82 pp,
  p = .009); brachial +1.89 mmHg; 81% weighted / 89% unweighted
  brachial-averaging decomposition never paired with the wrong
  weighting; mortality hazard ratios (exploratory appendix) always
  the labelled range 0.92 base / 1.00 fuller; age-60 discontinuity
  (exploratory appendix, fragile) demoted
  (+9.07 pp, p = 0.064, CI includes 0, do-not-headline); and
  transport to ages ≥60 labelled a scenario, not an estimate.
  The R3 verdict was CONDITIONAL only on presentation items
  (mortality-forest figure clipping, a denominator label, and a
  citation-title/contents-anchor mismatch), with no numeric or
  inferential blocker.
- **R3 conditions closed in Team R4.** The mortality forest figure
  was regenerated unclipped, with the exploratory-appendix
  fuller-adjustment HR 1.00 [0.52, 1.92] readable in-image alongside
  0.92 [0.49, 1.74] (base, exploratory appendix)
  and the quote-the-labelled-range instruction; n = 3,406 is the
  canonical ≥60 denominator with 3,405 labelled as the
  protocol-ABI variant; and the citation title and contents
  anchors were verified. Those presentation fixes did not touch
  `results/` (those files were unchanged — not a rerun claim; a
  rerun rewrites `results_appendix.json` with a new `runtime_sec`).
- **Scope condition (core-scoped only).** This pass covers the
  core within-person duplicate-measurement result at ages 40–59
  (n = 2,721) only. The appendix remains exploratory/Preliminary:
  the age-60 discontinuity, transport to ages ≥60, all
  mortality hazard ratios, subgroups, and robustness variants;
  anything not listed as core is appendix by default. The written
  core-vs-appendix partition is now in the package (README
  "Scope partition" section; see the Team R6 partition entry
  above), with appendix material tagged exploratory wherever it
  appears (summary, claim block, key-numbers table, figure
  captions/alt text) so a future label cannot be read as
  covering it.
- **Judgment call flagged.** Treating mortality as wholly
  appendix (including the base-adjustment HR) follows the R4
  "transport/mortality appendix exploratory-demoted" wording. If
  base-adjustment mortality was intended as core, that call must
  be overridden explicitly before any promotion; it is not
  settled by this entry.
- No headline number changed. Status remains **Preliminary,
  exploratory research record** — not peer reviewed, not
  clinical guidance; no promotion is logged here. Caveats and
  the README AI-use disclosure are retained unchanged in
  substance.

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
  independent audit (Team R3) were applied in Team R4 (see the
  claims-audit entry above); this entry does not claim any
  headline number changed. Status remains
  **Preliminary** (exploratory), with the transport/mortality
  appendix exploratory-demoted.

## 2026-12-29 — Independent rerun: byte-identical except `runtime_sec`, provenance hashes, and PDF dates (Team R3 audit)

- An independent fresh run of `reproduce.sh` exited 0 and reproduced
  the regenerated result CSVs/JSONs and all 3 figure PNGs
  byte-identically to the committed copies, with three non-result
  exceptions (byte-identity is not claimed for these):
  `results_appendix.json` differed only in its `runtime_sec` timing
  field (`code/analysis_appendix_robustness.py` writes
  `time.time()-t0` there, so that file is never byte-identical
  between runs), `results_variant_cis.json` only in its
  `provenance_sha256` hashes, and the figure PDFs differed in
  embedded creation date (PNGs identical). The NCHS linked-mortality downloader is
  automated and validated separately (no manual step in the
  current package; the rerun itself used locally supplied mortality
  files, identical by hash to the shipped provenance). Headline values
  confirmed as recorded (42.9% vs 32.2% category exit; exploratory-
  appendix mortality hazard ratios as labeled in the README). The audit verdict was
  CONDITIONAL (presentation fixes owed), not a status change; the
  record stays Preliminary.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary, exploratory research record
  (see README for claim, methods, limitations, and reproduction;
  see `DATA_PROVENANCE.md` for data sources).
