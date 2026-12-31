# A PhysioNet header opens, but WFDB cannot plan its download

**31 December 2026 · AI-assisted internal reproduction · Local patch, unsubmitted**

## Recommendation

Take the [three-test patch](wfdb-relative-records.patch) to WFDB-Python maintainers for review. It addresses a specific incompatibility between WFDB 7.2.0 and PhysioNet 0.11.0. Route unrelated missing-file questions to the respective data maintainers.

## Reproducible case

[CDED 1.0.1](https://physionet.org/content/cded/1.0.1/) has 157 `RECORDS` names starting with `./`. The [Muse scan](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/physionet-records-index-integrity) treated them as ordinary relative paths. All 157 match published headers after removing that prefix.

For the **first listed record**, `wfdb.read_header` succeeds either way. `wfdb.download_records` passes filenames to the PhysioNet package, which checks the requested names against the project manifest. We forced its public dry-run option and disabled file transfers.

| First selection | Released, keep folders | Released, flatten | Patched, either |
|---|---|---|---|
| Name from `wfdb.list_records` | ValueError | FileNotFoundError | Two files planned |
| Same name without `./` | Two files planned | Two files planned | Two files planned |

A separate backend-only dry run rejected the 157 prefixed header names as a group and accepted all 157 canonical names. This tests header selection. We did not parse every CDED header or execute a full download.

The [patch](wfdb-relative-records.patch) removes current-directory components from expanded record names before selecting files. It preserves the raw listing and existing backend checks. All three added cases failed before the change and passed afterward. [Test logs](upstream_tests.txt) cover 87 selected upstream and integration cases. Independent review is pending.

## Other findings

- **[Auricle](https://physionet.org/content/auricle/1.0.1/), [BUT PDB](https://physionet.org/content/but-pdb/1.0.0/) and [Noise Holter](https://physionet.org/content/noise-holter-database/1.0.0/)** each stopped with FileNotFoundError at the first header during default record selection. In each case a candidate header opened and matched its published digest. The documented Auricle `data/` folder and BUT PDB two-digit numbering reconcile all 107 and 50 names respectively. Changing the Noise Holter prefix matches 6,130 of 6,255 entries. The remaining 125 need owner review. No path correspondence proves recording identity.
- **[GRABMyo](https://physionet.org/content/grabmyo/1.1.0/)** returns 30,702 names in adjacent pairs. Shuffling actual row order with seed 0 gives 4,911 names shared across an 80/20 cut. Muse’s synthetic two-block order gives 4,935. This is a hypothetical split. WFDB’s modern downloader deduplicates selected names. A synthetic duplicate caused one header lookup.
- **Preflight** passed synthetic trees with a repeated, prefixed or wrong-folder index. Both tools caught a missing synthetic signal. [check_index.py](check_index.py) adds a read-only index check for ordinary WFDB directories.

[Methods, controls and replay instructions](REPRODUCE.md) include the remaining releases. This targeted check revisits nine versions, including one non-WFDB control. No patient-level results, clinical inference or claims of priority.
