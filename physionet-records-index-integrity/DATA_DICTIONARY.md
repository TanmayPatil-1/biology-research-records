# Data dictionary — aggregates.csv

One row per project (149 rows), sorted by project slug.
**Warning:** `unresolved_unique` is the raw count before exclusions
(directory entries, cves archive/unchecksummed, cded ./ prefix,
wearable prefix-soft, credited PTB-XL line). It sums to 8,249, not
the 6,489 hard-unresolved headline. Use `results/key_numbers.csv`
for headline counts.

| Column | Meaning |
|---|---|
| slug | PhysioNet project identifier (URL name) |
| version | Latest open version checked, 2026-12-30 |
| entries | Rows in the project's RECORDS file |
| unique_entries | Distinct rows |
| dup_extra | entries minus unique_entries (duplicate extra rows) |
| sha_files | Files listed in SHA256SUMS.txt; empty = not streamed (see note) |
| hea_files | Shipped .hea files; empty = not streamed (see note) |
| unresolved_unique | Unique entries with no shipped file at entry, entry.hea, or entry.edf, BEFORE exclusions |
| omitted_hea | Shipped .hea files with no index entry; not claimed as a defect; empty = not streamed |
| note | Empty for 144 projects; directory_entries_unstreamed_sha (4 patient-directory projects, checksum file 149-639 MB not streamed); sha_404_unassessed (nifeadb, no SHA256SUMS.txt) |
| bom | True only for eeg-eye-gaze-for-fls-tasks: UTF-8 byte-order mark fused to first entry; False otherwise |
