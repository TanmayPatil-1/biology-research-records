#!/usr/bin/env python3
"""Download public-use NHANES files for this record into scratch
outside this package tree (never ../data/; $OPENBIOLOGY_SCRATCH or a
temp-dir folder, see DATA below).

Raw NHANES data are NOT redistributed here. Files:
  Cohort A 2011-18 (G,H,I,J): DEMO, FASTQX, BMX, GHB, BIOPRO, CBC, DPQ
  (DPQ = PHQ-9 items for code/03_phq_calcium.py; calcium/albumin are in BIOPRO)
  Cohort B 2007-12 (E,F,G):   DEMO, FASTQX, BMX, THYROD
(G files serve both cohorts; downloaded once.)
Source: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/
"""
import os
import tempfile
import urllib.request
from pathlib import Path

# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "session-falsification-nulls-scratch")
DATA.mkdir(parents=True, exist_ok=True)
PLAN = {  # suffix: (start year, file stems)
    "E": (2007, ["DEMO", "FASTQX", "BMX", "THYROD"]),
    "F": (2009, ["DEMO", "FASTQX", "BMX", "THYROD"]),
    "G": (2011, ["DEMO", "FASTQX", "BMX", "THYROD", "GHB", "BIOPRO", "CBC", "DPQ"]),
    "H": (2013, ["DEMO", "FASTQX", "BMX", "GHB", "BIOPRO", "CBC", "DPQ"]),
    "I": (2015, ["DEMO", "FASTQX", "BMX", "GHB", "BIOPRO", "CBC", "DPQ"]),
    "J": (2017, ["DEMO", "FASTQX", "BMX", "GHB", "BIOPRO", "CBC", "DPQ"]),
}
URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"


def main():
    for suffix, (year, stems) in PLAN.items():
        for stem in stems:
            name = f"{stem}_{suffix}"
            dest = DATA / f"{name}.xpt"
            if dest.exists() and dest.stat().st_size > 0:
                print(f"skip (exists) {dest.name}")
                continue
            url = URL.format(year=year, name=name)
            print(f"download {url}")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=180) as resp, open(dest, "wb") as fh:
                fh.write(resp.read())
            if dest.stat().st_size == 0:
                raise RuntimeError(f"empty download: {url}")
    print("done:", len(list(DATA.glob("*.xpt"))), "xpt files in", DATA)


if __name__ == "__main__":
    main()
