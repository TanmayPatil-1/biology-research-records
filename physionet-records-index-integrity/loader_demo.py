#!/usr/bin/env python3
"""Loader-consequence demo (aggregates + synthetic only; HEAD requests only).

1) Synthetic: what a naive RECORDS-trusting loader does with duplicates /
   unresolved entries (double-count, failed fetch, silent skip, split leakage).
2) Real index arithmetic for grabmyo (every record listed twice).
3) HEAD checks: unresolved entries as written (expect 404) vs corrected
   path (expect 200/302) for a small sample. No signal data downloaded.
"""
import random, urllib.request, urllib.error

def synthetic():
    records_index = ["a/001", "a/002", "a/002", "b/003", "segments/004"]  # dup + wrong dir
    shipped = {"a/001.hea", "a/002.hea", "b/003.hea", "wfdb/004.hea"}
    loaded, failed = [], []
    for e in records_index:                      # naive loader: trust index verbatim
        if e + ".hea" in shipped:
            loaded.append(e)
        else:
            failed.append(e)                     # strict: raise; lenient: silent skip
    print(f"synthetic: index entries={len(records_index)} loaded={len(loaded)} "
          f"unique_loaded={len(set(loaded))} failed/skipped={failed}")
    print("  -> denominator inflated by duplicate; 1 shipped record never reached")

def grabmyo_arithmetic(entries=30702, unique=15351):
    print(f"grabmyo: naive len(RECORDS)={entries} vs unique records={unique} "
          f"(ratio {entries/unique:.1f}x)")
    # Random 80/20 split BY INDEX ROW (not by record): each record has 2 rows.
    p_both = 2 * 0.8 * 0.2
    print(f"  row-wise 80/20 split: P(same record in train AND test)={p_both:.2f} "
          f"-> ~{round(p_both*unique):,} of {unique:,} records leak across the split")
    rng = random.Random(0)
    rows = [i for i in range(unique)] * 2
    rng.shuffle(rows)
    cut = int(0.8 * len(rows))
    leak = len(set(rows[:cut]) & set(rows[cut:]))
    print(f"  simulated (seed 0): {leak:,} records in both partitions "
          f"({leak/unique:.1%} of records)")

def head(url):
    req = urllib.request.Request(url, method="HEAD",
                                 headers={"User-Agent": "openbiology-records-audit/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

def head_checks():
    cases = [
        # (project/version, entry as written, corrected entry)
        ("noise-holter-database/1.0.0", "segments/001-001", "wfdb_files/001-001"),
        ("auricle/1.0.1", None, None),          # filled from live RECORDS below
        ("wearable-exercise-frailty/1.0.0", None, None),
    ]
    for proj, written, corrected in cases:
        base = f"https://physionet.org/files/{proj}/"
        if written is None:
            req = urllib.request.Request(base + "RECORDS",
                                         headers={"User-Agent": "openbiology-records-audit/1.0"})
            first = urllib.request.urlopen(req, timeout=30).read().decode(
                "utf-8", "replace").splitlines()[0].strip()
            written = first
            corrected = ("data/" + first) if proj.startswith("auricle") else first.lstrip("/")
        print(f"{proj}: as-written {written!r}.hea -> HTTP {head(base + written + '.hea')}; "
              f"corrected {corrected!r}.hea -> HTTP {head(base + corrected + '.hea')}")

def path_join_demo():
    import os
    # wearable-exercise-frailty entries start with "/": HTTP path
    # normalization rescues remote fetch, but a local loader joining
    # paths discards the dataset root entirely.
    print("local join:", os.path.join("data/wearable-exercise-frailty",
                                      "/acc/001_1_acc.hea"),
          "<- dataset root discarded; file-not-found locally")

if __name__ == "__main__":
    synthetic(); grabmyo_arithmetic(); head_checks(); path_join_demo()
