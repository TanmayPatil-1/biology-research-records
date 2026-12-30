# Changelog — ctgov design field census

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance. Entries record reproduction and
documentation fixes only; no entry changes the status label.

## 2026-12-29 — Transitive dependencies pinned; requirements comments corrected; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2). This record has no direct numpy pin, so numpy is pinned transitively at 2.6.0 (the version matplotlib resolves in a fresh install), not the 1.26.4 pinned directly in other records. This record was also rerun end to end from a fresh environment with an empty package cache, installing only the pinned set: installation checks passed, the installed set matched the pins exactly, reproduction exited 0 against the live registry, and the headlines matched the snapshot exactly (randomized single-group 8,281; multi-arm 75.34%).

A stale comment claiming no clean install was verified was corrected in `requirements.txt` and `reproduce.sh`: a clean install and full reproduction run on Python 3.12.3 are now evidenced. No pin or number changed by the comment corrections.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.
