# PhysioNet RECORDS index integrity: 15,421 duplicate and 6,489 hard-unresolved entries among 339,086 entries in 149 projects — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance.
Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) · [Key numbers](#key-numbers) · [What this does and does not claim](#what-this-does-and-does-not-claim) · [Why it matters](#why-it-matters-loader-consequence) · [Words used](#words-used) · [Method](#method) · [Limits](#limits) · [Prior work](#prior-work) · [Reproduce](#reproduce) · [Files](#files) · [AI disclosure](#ai-disclosure) · [License](#license) · [How to cite](#how-to-cite) · [Sources](#sources)

> **Preliminary — not peer-reviewed, not clinical guidance.**
> This record is about a file index, not about patients or recordings.
> A broken index entry does **not** mean the underlying data are invalid.
> "Preliminary" is a repository checking label; it is not peer review.
> Checked 2026-12-30. Indexes can be fixed in place, so re-pull before
> quoting these counts as current.

## Plain-language summary

PhysioNet hosts public medical-signal datasets. Of 324 open
(no data-use agreement required) latest-version projects, 149 (46%)
ship a top-level text file called `RECORDS`, an index of recording
paths (directory entries in some projects; often a subset). WFDB's
`dl_database` uses it to enumerate records. We checked each `RECORDS` index against the same project's
own shipped file list (`SHA256SUMS.txt`, a list of files with
checksums): **149 projects, 339,086 index entries**.

Most entries resolve under this check, but not everywhere:

- One dataset (`grabmyo`) lists every recording twice, so a tool
  counting index rows sees double the data, and a random train/test
  split made by row puts about a third of its recordings on both
  sides (32.1% in a seeded simulation).
- In a handful of datasets, thousands of index entries point at paths
  that do not exist as written (wrong folder name, missing prefix),
  so a tool following the index fails or silently skips those
  entries. Most have a shipped counterpart under a different path
  (e.g. noise-holter 6,130 of 6,255); at least 140 have no
  same-stem shipped file at all (noise-holter 125, cpsc2021 11,
  taichidb 3, eeg-eye-gaze 1) and are unexplained/absent, not
  wrong-path.

This is about the index only. The shipped recordings themselves were
not assessed, and this is not a clinical claim.

## Key numbers

Every row carries its qualifier; do not quote a number without it.
The same numbers are machine-readable in `results/key_numbers.csv`.

| Measure | Count | Qualifier (inseparable) |
|---|---:|---|
| Projects checked | 149 | Open (no data-use agreement), latest version only, shipping a top-level `RECORDS`; frame was 324 such projects, 149 with `RECORDS` |
| Index entries | 339,086 | Rows across those 149 `RECORDS` files; 323,665 unique entries |
| Duplicate extra entries | 15,421 | In 3 projects: `grabmyo` 15,351 (every record listed exactly twice), `cves` 68, `taichidb` 2 |
| Hard-unresolved entries | 6,489 | Unique entries in 8 projects with no shipped file at the entry, entry + `.hea`, or entry + `.edf`; **excludes** the separately credited PTB-XL fused line below |
| Prefix-soft entries | 196 | `wearable-exercise-frailty`, leading `/`; resolves over HTTP but breaks local path joining; counted separately, not in the hard total |
| PTB-XL fused line | 1 line | 2 shipped records unlisted; reported upstream 2026-12-27 and credited, **not claimed here** |

Hard-unresolved entries by project: `noise-holter-database` 6,255
(`segments/…` in the index vs shipped `wfdb_files/…`);
`auricle` 107 (missing `data/` prefix); `tremordb` 101;
`cpsc2021` 11; `but-pdb` 9; `taichidb` 3;
`eeg-eye-gaze-for-fls-tasks` 2 (including a UTF-8 byte-order mark
fused to the first entry); `semg` 1. These sum to 6,489.

![Bar chart of RECORDS index defects by class. Duplicate extra entries: 15,421 in 3 projects. Hard unresolved entries: 6,489 in 8 projects, excluding the separately credited PTB-XL fused line. Prefix-soft entries: 196 in 1 project, counted separately. Denominator: 149 projects, 339,086 entries. Index defects do not mean the underlying recordings are invalid.](figures/fig1-defects-by-class.svg)

*Figure 1. Defects by class, Preliminary, 2026-12-30. Do not crop the
in-figure qualifiers. Alt text: `figures/fig1-alt.txt`.
Data: `results/figure-data.csv`.*

## What this does and does not claim

Claim: in the frame above, on 2026-12-30, the stated counts of
duplicate, hard-unresolved, and prefix-soft `RECORDS` entries existed
under the definitions in Words used, verified against each project's
`SHA256SUMS.txt`; HTTP HEAD samples cover only the first
noise-holter and auricle entries (as-written 404, corrected 200).
No real loader (wfdb/dl_database) was run. Hard total incl. the
credited PTB-XL entry would be 6,490 in 9 projects.

Non-claims: the recordings are invalid; any clinical conclusion; that
omitted `.hea` files are defects (mostly intentional subsets or
duplicate formats, not claimed); that line-ending (CRLF) differences
alone are defects (not claimed); priority or discovery — the PTB-XL
fused line was reported upstream first and is credited.

Excluded from the hard class, with reasons: directory entries
(`mimicdb` 72, `mimic4wdb` 198, `challenge-2020` 46,
`challenge-2021` 92, `ecg-arrhythmia` 452, plus patient-directory
entries in `mimic3wdb`, `mimic3wdb-matched`, `icentia11k-continuous-ecg`,
`mimic-iv-ecg`); `cves` 546 unresolved entries whose checksum list has
only 3 files (unverifiable from SHA256SUMS; excluded);
`cded` 157 entries with a `./` prefix (resolves as a relative path);
the 196 prefix-soft entries above. Residual unverifiable:
`cves` (546) and `nifeadb` (26 entries, no `SHA256SUMS.txt`).

Note on `aggregates.csv`: its `unresolved_unique` column is the raw
count before the exclusions above, so it sums to 8,249, not 6,489.
See `DATA_DICTIONARY.md`.

## Why it matters: loader consequence

- `grabmyo`: counting index rows gives 30,702 vs 15,351 unique
  records (2.0 times). A row-wise random 80/20 split leaks an expected
  32% of records into both partitions (simulated, seed 0:
  4,935 of 15,351, 32.1%) — train/test leakage if splits are made by
  index row without deduplication.
- `noise-holter-database` and `auricle`: the first entry as written
  returns HTTP 404; the corrected path returns HTTP 200. A strict
  loader raises an error; a lenient loader silently skips all
  6,255 noise-holter entries (6,130 shipped records unreachable
  as written + 125 entries with no shipped counterpart) and all
  107 auricle entries.
- `wearable-exercise-frailty` leading `/`: HTTP 200 as written, but
  joining it to a local folder path discards the folder.

Demo: `python3 loader_demo.py` (synthetic example, arithmetic, and a
few HTTP HEAD requests; no signal data downloaded).

## Words used

- **RECORDS**: a project's top-level text index, one recording path
  per line.
- **SHA256SUMS.txt**: the project's shipped file list with checksums;
  used here only as the list of what was shipped.
- **Entry**: one line of `RECORDS`. **Unique entry**: distinct lines.
- **Duplicate extra entries**: rows beyond the first occurrence.
- **Hard-unresolved**: no shipped file at the entry, entry + `.hea`,
  or entry + `.edf` (`.hea` and `.edf` are recording header/data file
  extensions).
- **Prefix-soft**: entry resolves over HTTP but breaks local path
  joining (leading `/`).
- **Directory entry**: entry naming a folder, not a recording file;
  a convention in some projects, excluded from the hard class.
- **Data-use agreement (DUA)**: terms a user must accept before
  download; this census covers only projects without one.
- **Byte-order mark (BOM)**: an invisible marker at a file's start;
  here fused to the first entry of one project.
- **Omitted `.hea`**: a shipped header file with no index entry;
  not claimed as a defect.

## Method

Published-projects API → no-DUA latest versions (324) → fetch each
top-level `RECORDS` → stream `SHA256SUMS.txt` (no size cap in the
original run; five large checksum files of 8.3–43.2 MB were streamed,
including `ptb-xl-plus`: 42,708 entries, 0 unresolved and 0 omitted
under this index-to-checksum check — not verified loadable)
→ mark an entry resolved if the entry, entry + `.hea`, or
entry + `.edf` is shipped. Read-only index files only; no signal or
participant data. Four workers, descriptive user-agent; HTTP 429
(rate limit) is a hard stop; none was encountered. This was an
independent rerun (2026-12-30) of an earlier census; the two agreed
exactly on duplicate and raw-unresolved counts, and differed only by
one clean project (`cdb`, 168 entries) the earlier run had missed,
plus the prefix-soft reclassification above. Full reconciliation:
`results.json`.

## Limits

Latest versions only, API `dua=false` projects only, top-level
`RECORDS` only (nested/RECORDS.txt variants excluded; entries
whitespace-stripped, blank lines ignored) —
projects without `RECORDS` (175 of 324) were not assessed. Four
projects list patient directories and their very large checksum files
(149–639 MB) were not streamed; they are excluded as directory-class
by entry format, with sampled directory URLs returning HTTP 200.
`cves` and `nifeadb` remain unverifiable (above). Counts are a
2026-12-30 snapshot; in-place fixes erase the evidence, so a
publish-date re-pull is required before quoting as current.

## Prior work

- RECORDS contract: WFDB `dl_database` requires RECORDS listing
  WFDB records (https://wfdb.readthedocs.io/en/latest/legacy.html).
  Prior lint/errata: https://github.com/bemoody/wfdbcheck and
  https://github.com/elricfd/ecg-dataset-errata (label/format, not
  a RECORDS census). Platform-audit precedent, different question:
  https://pubmed.ncbi.nlm.nih.gov/39358064/
- PTB-XL fused line: reported 2026-12-27 in
  [MIT-LCP/physionet-build issue 2957](https://github.com/MIT-LCP/physionet-build/issues/2957);
  credited, not claimed (it also establishes that SHA256SUMS can
  hash a broken index; that mechanism is not claimed as new).
- No platform-wide `RECORDS`-vs-shipped-file census was found in
  search on 2026-12-30. PhysioNet's November 2026 `wfdb check` /
  `physionet preflight` tooling checks new submissions prospectively,
  not the published back-catalogue index
  ([PhysioNet news, 2026](https://physionet.org/news/2026/)).
- This census is disjoint from label-source audits of PTB-XL metadata:
  different claim, different artifact; PTB-XL appears here only as the
  one credited fused line.

## Reproduce

Requirements: Python 3 (verified 3.12.3), standard library only; no
packages to install (see `requirements.txt`).

Offline, one command (classification self-test + figure regeneration
from `results/figure-data.csv` via `code/make_figure.py`):

```text
bash reproduce.sh
```

Live census and loader demo (network; see warnings below):

```text
python3 reproduce.py census.json
python3 loader_demo.py
```

`REPRODUCE_STATUS: PARTIAL` — `reproduce.py` re-downloads the index
files live (expect substantial bandwidth and minutes of runtime:
hundreds of `RECORDS` and checksum files, some tens of MB; one
checksum file exceeds the script's 600 MB per-file cap and is reported
as too big rather than streamed) and prints the frame, entry,
duplicate, and raw-unresolved totals plus the classified hard total,
exiting non-zero with `DRIFT` if they differ from the counts above —
drift is expected if PhysioNet fixes an index. It does not rebuild
`aggregates.csv` or `results.json` byte-for-byte, and the
directory-class, `cves`, and `nifeadb` exclusions are applied by the
named-project classification in the script, not re-derived from file
contents. `python3 reproduce.py --self-test` checks that
classification offline, with no network.

## Files

- `README.md` — this record.
- `aggregates.csv` — one row per project (149 rows); see
  `DATA_DICTIONARY.md` before summing any column.
- `results.json` — headline counts and the rerun reconciliation.
- `results/key_numbers.csv` — key numbers with a qualifier per row.
- `results/figure-data.csv` — Figure 1 data with qualifiers.
- `figures/fig1-defects-by-class.svg` and `figures/fig1-alt.txt`.
- `reproduce.py`, `loader_demo.py`, `reproduce.sh`,
  `requirements.txt`, `code/make_figure.py` — see Reproduce.
- `DATA_PROVENANCE.md`, `data/README.txt` (no raw data shipped).
- `AI_DISCLOSURE.md`, `CHANGELOG.md`, `LICENSE-MIT`,
  `LICENSE-CC-BY-4.0`.

## AI disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): census code, independent rerun, drafting, and
accessibility packaging. Separate AI-agent review within the same
programme is not external peer review. Responsibility is
Tanmay Patil's. No first, discovery, or priority claim. Aggregates
only; no participant-level data. See `AI_DISCLOSURE.md`.

## License

Code: MIT (`LICENSE-MIT`). Text, figure, and aggregate data:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source index files remain under their
projects' terms; no source data are redistributed.

## How to cite

Tanmay Patil (2026). *PhysioNet RECORDS index integrity: 15,421
duplicate and 6,489 hard-unresolved entries among 339,086 entries in
149 open latest-version projects (Preliminary, checked 2026-12-30;
index defects do not imply data invalidity; PTB-XL fused line credited
to MIT-LCP/physionet-build issue 2957).* Preliminary record, not
peer-reviewed.

## Sources

- PhysioNet published-projects API:
  <https://physionet.org/api/v1/project/published/>
- Per-project `RECORDS` and `SHA256SUMS.txt` files under
  <https://physionet.org/files/> (project slug and version in
  `aggregates.csv`).
- [MIT-LCP/physionet-build issue 2957](https://github.com/MIT-LCP/physionet-build/issues/2957)
  (PTB-XL fused line, 2026-12-27, credited).
- [PhysioNet news, 2026](https://physionet.org/news/2026/)
  (`wfdb check` / `physionet preflight` tooling).
