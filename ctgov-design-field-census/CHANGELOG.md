# Changelog — ctgov design field census

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `ctgov-design-field-census`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

**Status: Settled** — research record / working analysis, not
peer-reviewed, not clinical guidance. Entries record checking,
reproduction, and documentation fixes; a promotion, if logged, is a
dated entry below and changes the status label above.


## 2026-12-30 — Checking evidence logged; status remains Preliminary at logging

Logged by Tanmay Patil (owner authorization, 2026-12-30: "Send everything brotha publish everything u find worth publishing").
This package now records both Settled checks: an independent re-run
(separate team within the same AI-assisted programme, Team A7,
2026-12-29, reproducing every headline count exactly on a live
re-pull) and a claims-audit pass recorded in the programme audit.
Independent here means a separate team within the same AI-assisted
programme, not external peer review; this record is not
peer-reviewed and is not clinical guidance.

Corrections recorded at logging: the Methods later-start exclusion
count is 57 records, not 56; the registry-total difference is
442 records with no start date, 57 starting after 2027, and 31
starting before 1990. 98.0% disposition: dropped from README in
this logging commit. The 980/1,000 figure was verified in the
re-run data but appears in no shipped aggregate, so every
remaining README number is reproducible from shipped results
(97.3% exactly-one-arm = 973/1,000 in `results/summary.json`
is retained).

Pending-gate disposition: scoped extensions (Option A) — the
follow-up gates listed in the README remain open and disclosed
and do not block promotion. None is claimed done. At logging no promotion
was yet logged, so the record stayed Preliminary at that step;
passing both checks alone does not make a record Settled.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2). This record has no direct numpy pin, so numpy is pinned transitively at 2.6.0 (the version matplotlib resolves in a fresh install), not the 1.26.4 pinned directly in other records. This record was also rerun end to end from a fresh environment with an empty package cache, installing only the pinned set: installation checks passed, the installed set matched the pins exactly, reproduction exited 0 against the live registry, and the headlines matched the snapshot exactly (randomized single-group 8,281; multi-arm 75.34%).

A stale comment claiming no clean install was verified was corrected in `requirements.txt` and `reproduce.sh`: a clean install and full reproduction run on Python 3.12.3 are now evidenced. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.
