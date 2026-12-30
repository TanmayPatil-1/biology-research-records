#!/usr/bin/env python3
"""Independent rerun (H8) of PhysioNet RECORDS index-integrity census.

Frame: PhysioNet published-projects API, no DUA, latest version only,
projects shipping a top-level RECORDS file. Each RECORDS entry is
reconciled against the project's own SHA256SUMS.txt file list (streamed,
so arbitrarily large checksum files are assessed without storing them):
an entry resolves if `entry`, `entry.hea`, or `entry.edf` is shipped.
Read-only GETs of index files only; no signal/participant data.
Polite: 4 workers, descriptive UA. HTTP 429 -> hard stop (raise).

Usage: python3 reproduce.py [output.json]   (live re-download; minutes,
substantial bandwidth) or python3 reproduce.py --self-test (offline).
REPRODUCE_STATUS: PARTIAL -- prints headline totals and exits non-zero
with DRIFT if they differ from the 2026-12-30 record; does not rebuild
aggregates.csv/results.json byte-for-byte. Exclusions below are applied
by named-project classification, not re-derived from file contents.
"""
import collections, concurrent.futures, json, os, sys, urllib.request, urllib.error

API = "https://physionet.org/api/v1/project/published/"
UA = {"User-Agent": "openbiology-records-audit/1.0 (index files only)"}
SHA_CAP = 600_000_000  # bytes; abort a single SHA stream beyond this

def get_bytes(url, cap):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(cap + 1)

def check(p):
    slug, ver = p["slug"], p["version"]
    base = f"https://physionet.org/files/{slug}/{ver}/"
    try:
        rec = get_bytes(base + "RECORDS", 10_000_000)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None  # no top-level RECORDS
        raise  # 429 and any other error: hard stop, never silently drop
    text = rec.decode("utf-8", errors="replace")
    entries = [l.strip() for l in text.splitlines() if l.strip()]
    entryset = set(entries)
    needed = {}
    for e in entryset:
        for cand in (e, e + ".hea", e + ".edf"):
            needed.setdefault(cand, e)
    found_entries, hea_total, omitted_hea, sha_files, sha_bytes = set(), 0, 0, 0, 0
    try:
        req = urllib.request.Request(base + "SHA256SUMS.txt", headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            for raw_line in r:
                sha_bytes += len(raw_line)
                if sha_bytes > SHA_CAP:
                    return dict(slug=slug, version=ver, entries=len(entries),
                                unique=len(entryset), sha_too_big=True)
                parts = raw_line.decode("utf-8", "replace").split(None, 1)
                if len(parts) != 2:
                    continue
                fname = parts[1].strip().lstrip("*")
                sha_files += 1
                if fname in needed:
                    found_entries.add(needed[fname])
                if fname.endswith(".hea"):
                    hea_total += 1
                    if fname[:-4] not in entryset:
                        omitted_hea += 1
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise
        return dict(slug=slug, version=ver, entries=len(entries),
                    unique=len(entryset), sha_error=e.code)
    unresolved = sorted(entryset - found_entries)
    return dict(slug=slug, version=ver, entries=len(entries),
                unique=len(entryset),
                dup_extra=len(entries) - len(entryset),
                dup_groups=sum(1 for v in collections.Counter(entries).values() if v > 1),
                sha_files=sha_files, sha_bytes=sha_bytes, hea_files=hea_total,
                unresolved_unique=len(unresolved),
                unresolved_sample=unresolved[:5],
                omitted_hea=omitted_hea, bom=text.startswith("\ufeff"))

# Named-project classification of raw unresolved entries (see README).
# Hard total excludes: directory entries, cves (archive/unchecksummed),
# cded (./ prefix), wearable-exercise-frailty (prefix-soft, separate),
# and the credited PTB-XL fused line.
EXCLUDED_UNRESOLVED = {
    "mimicdb": 72, "mimic4wdb": 198, "challenge-2020": 46,
    "challenge-2021": 92, "ecg-arrhythmia": 452, "cves": 546,
    "cded": 157, "wearable-exercise-frailty": 196, "ptb-xl": 1,
}
EXPECTED = {"projects_with_records": 149, "entries": 339086,
            "unique": 323665, "dup_extra": 15421,
            "hard_unresolved": 6489, "prefix_soft": 196}

def classify(results):
    hard = prefix_soft = 0
    for r in results:
        n = r.get("unresolved_unique", 0)
        if r["slug"] == "wearable-exercise-frailty":
            prefix_soft += n
        elif r["slug"] in EXCLUDED_UNRESOLVED:
            pass
        else:
            hard += n
    return hard, prefix_soft

def self_test():
    fake = [{"slug": s, "unresolved_unique": n}
            for s, n in [("noise-holter-database", 6255), ("auricle", 107),
                         ("tremordb", 101), ("cpsc2021", 11), ("but-pdb", 9),
                         ("taichidb", 3), ("eeg-eye-gaze-for-fls-tasks", 2),
                         ("semg", 1), ("wearable-exercise-frailty", 196),
                         ("ptb-xl", 1), ("cves", 546), ("cded", 157),
                         ("mimicdb", 72), ("clean-project", 0)]]
    hard, soft = classify(fake)
    assert (hard, soft) == (6489, 196), (hard, soft)
    print("self-test OK: hard=6489 prefix_soft=196 (offline, no network)")

def main(out="census.json"):
    projects = json.loads(get_bytes(API, 20_000_000))
    latest = [p for p in projects if not p.get("dua") and p.get("is_latest_version")]
    print(f"API projects={len(projects)} no-DUA latest={len(latest)}", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for fut in concurrent.futures.as_completed([ex.submit(check, p) for p in latest]):
            r = fut.result()  # 429 propagates = hard stop
            if r:
                results.append(r)
    results.sort(key=lambda r: r["slug"])
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w") as fh:
        json.dump(results, fh, indent=1)
    print("projects_with_records", len(results))
    print("entries", sum(r["entries"] for r in results),
          "unique", sum(r["unique"] for r in results))
    print("dup_projects", sum(1 for r in results if r.get("dup_extra")),
          "dup_extra", sum(r.get("dup_extra", 0) for r in results))
    print("unresolved_projects", sum(1 for r in results if r.get("unresolved_unique")),
          "unresolved_unique", sum(r.get("unresolved_unique", 0) for r in results))
    print("sha_too_big", [r["slug"] for r in results if r.get("sha_too_big")],
          "sha_error", [(r["slug"], r["sha_error"]) for r in results if r.get("sha_error")])
    print("bom", [r["slug"] for r in results if r.get("bom")])
    hard, soft = classify(results)
    got = {"projects_with_records": len(results),
           "entries": sum(r["entries"] for r in results),
           "unique": sum(r["unique"] for r in results),
           "dup_extra": sum(r.get("dup_extra", 0) for r in results),
           "hard_unresolved": hard, "prefix_soft": soft}
    print("classified", got)
    print("REPRODUCE_STATUS: PARTIAL (see module docstring)")
    if got != EXPECTED:
        print(f"DRIFT: expected {EXPECTED}, got {got} -- an index may "
              "have been fixed in place; update the record, do not "
              "quote the old counts as current", file=sys.stderr)
        sys.exit(2)

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif sys.argv[1:] in (["-h"], ["--help"]):
        print(__doc__)
    else:
        main(*sys.argv[1:])
