#!/usr/bin/env python3
"""Download the public-use NHANES files used by this record from CDC/NCHS.

Raw participant-level data are NOT redistributed in this repository.
This script fetches them from the official CDC source into scratch
outside this package tree (never data/; $OPENBIOLOGY_SCRATCH or
$RECORD_SCRATCH if set, else a temp-dir folder). Each file's documentation page is the same URL with
.htm instead of .xpt, e.g.
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/BPX_G.htm
"""
import os
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "htn-session-screening-scratch")
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"

# (cycle start year, file stem) — see README "Data and provenance".
FILES = []
for year, suf in [(2007, "E"), (2009, "F")]:  # held-out cycles (analysis/03)
    for stem in ("DEMO", "FASTQX", "BPX", "BPQ", "BMX"):
        FILES.append((year, f"{stem}_{suf}"))
for year, suf in [(2011, "G"), (2013, "H"), (2015, "I"), (2017, "J")]:
    for stem in ("DEMO", "FASTQX", "BPX", "BPQ", "BMX"):
        FILES.append((year, f"{stem}_{suf}"))
FILES.append((2017, "BPXO_J"))  # 2017-18 oscillometric methodology substudy
for stem in ("DEMO", "FASTQX", "BPXO", "BPQ", "BMX"):
    FILES.append((2021, f"{stem}_L"))  # Aug 2021-Aug 2023, oscillometric era


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    for year, name in FILES:
        dest = DATA / f"{name}.xpt"
        if dest.exists() and dest.stat().st_size > 0:
            print(f"skip {name}.xpt (already present)")
            continue
        url = BASE.format(year=year, name=name)
        print(f"fetch {url}")
        urllib.request.urlretrieve(url, dest)
    print(f"Done: {len(FILES)} files in {DATA}")


if __name__ == "__main__":
    main()
