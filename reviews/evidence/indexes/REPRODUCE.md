# Methods and replay

## Run locally

Use an isolated Python 3.11+ environment. Tests used CPython 3.12.14 on Linux. Keep each output directory disposable. No login is needed.

```sh
python -m unittest -v test_indexes
python -m pip install 'wfdb[cloud]==7.2.0' 'physionet==0.11.0'
python fixture.py
python consumer.py --only-cded
```

The unit tests and fixture are offline. The consumer reads public metadata and a small header sample. To repeat the targeted multi-project checks, run the following from this directory.

```sh
python audit_indexes.py
python consumer.py
```

Each script verifies the [release pins](releases.csv) against `https://physionet.org/files/{slug}/{version}/{filename}` using `RECORDS` and `SHA256SUMS.txt`. The manifest must itself list the exact index hash. Release drift stops the replay. With an existing copy of both files at `DIR/slug/version/`, append `--local DIR` to avoid retrieving them again. Consumer API checks remain live. [Sources](sources.csv) include further URLs and digests. Project HTML may change without a release change.

To check a local submission, run `python check_index.py DIRECTORY`. The script compares expanded ASCII index names with the relative paths of local `.hea` files. It reads only reachable `RECORDS` files. It does not check header contents or require every header to be indexed. A directory entry ending in `/` needs its own index. Use on ordinary WFDB projects only. Mixed formats, archive members and non-WFDB catalogs need separate review. Exit 0 means no finding, 1 means inspect the aggregate counts, and 2 means unsupported or unreadable input. A `dot_names` finding is a compatibility warning. Missing paths never trigger automatic rewriting.

## Compare the patch

Use a disposable checkout of [WFDB 7.2.0](https://github.com/MIT-LCP/wfdb-python/tree/f26cfac28f81ff767bf4ca12dd945c6b1cdae258). Set `TREE` to its absolute path and `KIT` to this directory. This affects only the disposable local copy.

```sh
cd "$TREE"
git apply --check "$KIT/wfdb-relative-records.patch"
git apply "$KIT/wfdb-relative-records.patch"
export PYTHONPATH="$TREE/src"
python -m pytest -q -m 'not network' tests/test_check.py
python -m pytest -q -m 'not network' tests/test_physionet_uri.py \
  -k 'download_records or list_records or download_and_list_records or dl_database or get_version or other_servers'
cd "$KIT"
python fixture.py --patched
python consumer.py --only-cded --patched
```

The two pytest commands additionally require pytest. In our isolated replay we used only the needed source and tests and replaced the four sample headers used by the demo fixture with generated equivalents. Each single-segment header used one dummy channel at 360 Hz and ten frames. The two-segment master listed two ten-frame segments. No real samples were needed. A full checkout provides the upstream files. [Upstream tests](upstream_tests.txt) include 56 checker tests, 22 selected WFDB URI/listing and download tests including three new cases, and nine [PhysioNet integration tests](https://github.com/MIT-LCP/physionet/blob/9fdb2632eeb17f3ca7d12c76a76bffc187a61045/tests/validate/test_wfdb.py). Nine [additional local tests](unit_tests.txt) check the offline helper and simulation. The full project suites were not run.

We followed [DEVELOPING.md](https://github.com/MIT-LCP/wfdb-python/blob/f26cfac28f81ff767bf4ca12dd945c6b1cdae258/DEVELOPING.md) with Ruff 0.17.6, Towncrier 26.9.0 and a Sphinx 9.0.4 HTML build with warnings treated as errors. Runtime versions included fsspec 2026.9.0, NumPy 2.6.0, pandas 2.2.3, SciPy 1.17.0, soundfile 0.14.0, requests 2.34.2 and pytest 9.2.0. We verified all 56 WFDB and 42 PhysioNet Python modules against the respective PyPI wheels. The accompanying upstream code excerpts retain the [WFDB MIT notice](WFDB_LICENSE.txt).

## What was actually exercised

- [Reference](consumer_reference.txt) and [patched](consumer_patched.txt) consumer logs use the public APIs. `list_records` was compared with untrimmed physical index lines via ASCII `splitlines()`. Only the first header and a candidate were probed in each of four projects, plus repeated reads by the real APIs. Direct HTTP bytes were checked against the manifest. `download_records` used the default record selection on the three first-header failures and an explicit one-record selection on CDED. The script counts header calls, intercepts the handoff to `physionet.download` to force `dry_run=True` on the public HTTP source, and blocks the transfer functions. The separate 157-header plan goes directly to the backend, so its listed form still fails after patching the WFDB caller.
- [Offline reference](fixture_reference.txt) and [patched fixture](fixture_patched.txt) use synthetic headers, four-byte signals, mocked project availability, an in-memory version/manifest response and a temporary local cache. Real WFDB CLI checks and the default PhysioNet preflight CLI ran on each single-record case. Dry-run selection also exercised a different version with two folders sharing a basename and a two-segment master. Its three indexed names required five headers and nine unique files. No real signal was fetched.
- [Manifest recheck](audit_output.txt) uses the original version pins from Muse plus Brugada-HUCA 1.0.0. Brugada-HUCA 2.0.0 equals v1’s order-preserving distinct names. TaiChiDB 1.0.2 has 398 nonblank rows, two extra occurrences, three distinct nonblank paths without listed headers and an empty 399th row retained by WFDB. The EEG eye-gaze project ships CSV/EDF files without ordinary headers. Its index starts with a UTF-8 byte order mark and WFDB raises UnicodeDecodeError. This is a scope control, excluded from WFDB defect counts.
- For GRABMyo we used Python `Random(0).shuffle`, then cut after 24,561 of 30,702 rows. For paired names the fixed-size random-split expectation is `k(N-k)/(N-1)` or 4,912.84 shared names. A different split policy gives different results. Nothing here measures actual leakage in previous research.

## Scope and prior work

The [checking guide](https://github.com/MIT-LCP/wfdb-python/blob/f26cfac28f81ff767bf4ca12dd945c6b1cdae258/docs/io-guide.rst#L664-L684) describes record structure checks. The [download guide](https://github.com/MIT-LCP/wfdb-python/blob/f26cfac28f81ff767bf4ca12dd945c6b1cdae258/docs/io-guide.rst#L973-L992) describes index-driven selection. [WFDB issue 466](https://github.com/MIT-LCP/wfdb-python/issues/466) separates missing data from client defects. [PhysioNet build issue 619](https://github.com/MIT-LCP/physionet-build/issues/619) already called for index validation. [Issue 2957](https://github.com/MIT-LCP/physionet-build/issues/2957) records a separate PTB-XL fused line and its reproduction. We did not refile it. A bounded issue search found no direct CDED prefix fix. The proposed code concerns the modern downloader only. AI-assisted work, independently unreviewed, with no submissions or remote changes.
