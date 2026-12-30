#!/usr/bin/env python3
"""Download public NHANES XPT + NCHS linked-mortality files (no account).

Core SETTLED; exploratory appendix PRELIMINARY - see ../README.md. Raw data are NOT redistributed
here; this fetches them from CDC/NCHS public URLs into scratch
outside this package tree (never data/, data_cycle2/, data_extra/
in-package; those names are subfolders of the scratch directory:
$OPENBIOLOGY_SCRATCH or $RECORD_SCRATCH if set, else a temp-dir
folder). File list in ../DATA_PROVENANCE.md.
Existing non-empty files are skipped (mortality files are re-validated).

XPT URL pattern:
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<year>/DataFiles/<file>.xpt
Cycles: 1999-2000 (year 1999, no suffix / LEXABPI), 2001-02 (_B), 2003-04 (_C).

Linked mortality (2019 public-use LMF, follow-up through 2019-12-31):
  https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/<file>.dat
Public download, no credentials (verified 2026-12-29). Use is under the
NCHS data-use terms (statistical reporting/analysis only; no attempt to
identify participants): https://www.cdc.gov/nchs/policy/data-user-agreement.html
and the LMF description https://www.cdc.gov/nchs/data-linkage/mortality-public.htm
If a mortality download fails or fails validation, this script warns
clearly and prints the manual fallback (download the named .dat file
from the URL above in a browser, place it in <scratch>/data_cycle2/, re-run),
then continues: reproduce.sh will reproduce the non-mortality parts
into _no_mortality outputs and will not regenerate mortality numbers.
Nothing is left half-written (download to .part, validate, then rename).
NHANES XPT download failures still stop the script.
Usage: python3 code/download_nhanes.py
"""
import os, sys, tempfile, urllib.error, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "single-reading-abi-scratch"))
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}"
MORT_BASE = ("https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/"
             "linked_mortality/{name}")
# (year, suffix, abi file)
CYCLES = [("1999", "", "LEXABPI"), ("2001", "_B", "LEXAB_B"), ("2003", "_C", "LEXAB_C")]
PLAN = []  # (subdir, year, filename)
for year, sfx, abi in CYCLES:
    PLAN += [("data", year, abi + ".xpt"), ("data", year, f"DEMO{sfx}.xpt")]
    lab = "LAB18" if not sfx else f"L40{sfx}"
    a1c = "LAB10" if not sfx else f"L10{sfx}"
    PLAN += [("data_cycle2", year, f"DIQ{sfx}.xpt"),
             ("data_cycle2", year, lab + ".xpt"),
             ("data_cycle2", year, a1c + ".xpt")]
    PLAN += [("data_extra", year, f"{c}{sfx}.xpt") for c in ("BMX", "SMQ", "BPQ")]
MORT = [f"NHANES_{y}_MORT_2019_PUBLIC.dat" for y in
        ("1999_2000", "2001_2002", "2003_2004")]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=90).read()

def valid_mortality(data):
    """Fixed-width LMF sanity check: SEQN cols 1-6 numeric, ELIGSTAT
    col 15 in {1,2,3}, MORTSTAT col 16 in {.,0,1}; >=1000 records.
    (Observed 2026-12-29: 9,965 / 11,039 / 10,122 records, widths 46-48.)"""
    try:
        lines = [l for l in data.decode("ascii").splitlines() if l.strip()]
    except UnicodeDecodeError:
        return False
    if len(lines) < 1000:
        return False
    return all(len(l) >= 40 and l[:6].strip().isdigit()
               and l[14] in "123" and l[15] in ".01" for l in lines)

def mortality_fallback(name, why):
    url = MORT_BASE.format(name=name)
    print(
        f"WARNING: linked mortality file {name}: {why}\n"
        f"Manual fallback (public, no account): download\n  {url}\n"
        f"in a browser, place it in {os.path.join(SCRATCH, 'data_cycle2')} as {name}, then re-run.\n"
        "Terms: NCHS data-use agreement (statistical use only, no "
        "identification attempts) - see DATA_PROVENANCE.md.\n"
        "Continuing without it: non-mortality results can still be "
        "reproduced (_no_mortality outputs); mortality numbers will "
        "NOT be regenerated until all three files are present.")

def main():
    for sub, year, name in PLAN:
        d = os.path.join(SCRATCH, sub); os.makedirs(d, exist_ok=True)
        path = os.path.join(d, name)
        if os.path.exists(path) and os.path.getsize(path) > 0:
            print(f"skip (exists) {sub}/{name}"); continue
        url = BASE.format(year=year, name=name)
        print(f"download {url}")
        data = fetch(url)
        if not data: raise SystemExit(f"empty download: {url}")
        open(path, "wb").write(data); print(f"  {len(data)} bytes -> {path}")
    d = os.path.join(SCRATCH, "data_cycle2"); os.makedirs(d, exist_ok=True)
    missing_mort = []
    for name in MORT:
        path = os.path.join(d, name)
        if os.path.exists(path) and os.path.getsize(path) > 0:
            if valid_mortality(open(path, "rb").read()):
                print(f"skip (exists, validated) data_cycle2/{name}"); continue
            print(f"existing data_cycle2/{name} failed validation; re-downloading")
            # Remove the invalid copy first: if the re-download then
            # fails, no non-empty invalid file may remain on disk to
            # make reproduce.sh/analysis scripts (which test
            # existence) mistake this for a present mortality file.
            os.remove(path)
        url = MORT_BASE.format(name=name)
        print(f"download {url}")
        try:
            data = fetch(url)
        except (urllib.error.URLError, OSError) as e:
            mortality_fallback(name, f"download failed ({e})")
            missing_mort.append(name); continue
        if not valid_mortality(data):
            mortality_fallback(name, f"downloaded {len(data)} bytes but "
                                     "content failed fixed-width validation")
            missing_mort.append(name); continue
        part = path + ".part"
        open(part, "wb").write(data); os.replace(part, path)
        print(f"  {len(data)} bytes -> {path} (validated)")
    if missing_mort:
        print("done (partial): mortality files missing: " + ", ".join(missing_mort))
    else:
        print("done.")

if __name__ == "__main__":
    main()
