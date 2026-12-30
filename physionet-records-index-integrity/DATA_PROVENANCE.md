# Data provenance

- Frame: PhysioNet published-projects API
  (https://physionet.org/api/v1/project/published/), checked
  2026-12-30. Open (no data-use agreement) latest-version projects:
  324, of which 149 ship a top-level `RECORDS` file.
- Per project: the top-level `RECORDS` index and the project's own
  `SHA256SUMS.txt` shipped-file list under
  https://physionet.org/files/ (project slug and version in
  `aggregates.csv`). Index files only; no signal or participant
  data were downloaded or are redistributed here.
- Independent rerun 2026-12-30 (fresh implementation, streamed
  checksum lists): duplicate and raw-unresolved counts matched the
  earlier census exactly; one clean project (`cdb`, 168 entries)
  was added to the denominator and 196 leading-slash entries were
  reclassified prefix-soft. Reconciliation in `results.json`.
- Residual unverifiable: `cves` 546 unresolved entries (checksum
  list has only 3 files) and `nifeadb` 26 entries (no
  `SHA256SUMS.txt`); both excluded from the hard total, disclosed
  in the README. Four patient-directory projects' very large
  checksum files (149-639 MB) were not streamed; excluded as
  directory-class by entry format.
- Snapshot warning: indexes can be fixed in place, erasing the
  evidence. A publish-date re-pull is required before quoting
  these counts as current; drift on rerun is expected after fixes.
- Source index files remain under their projects' terms and are
  not relicensed here. Code MIT; text/figure/aggregates CC BY 4.0
  (see LICENSE files).
