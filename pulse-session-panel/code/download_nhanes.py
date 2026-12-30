#!/usr/bin/env python3
"""Download the public-use NHANES 2011-2018 files used by this analysis.

Raw NHANES data are NOT redistributed in this repository. This script fetches
the SAS transport (.xpt) files and their codebooks (.htm) directly from the
CDC/NCHS public-use site into scratch outside this package tree
(never ../data/; $OPENBIOLOGY_SCRATCH or a temp-dir folder, see DATA).

Files per cycle (G=2011-12, H=2013-14, I=2015-16, J=2017-18):
  DEMO   demographics, MEC weights, strata/PSU
  BPX    blood pressure / pulse (BPXPLS, palpated pulse, bpm)
  BMX    body measures (anthropometry null panel)
  FASTQX fasting questionnaire + examination session (PHDSESN)

Source URL pattern (CDC/NCHS):
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{start_year}/DataFiles/{FILE}_{suffix}.xpt
Codebooks use the same pattern with .htm, e.g.
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/FASTQX_J.htm
"""
import os
import tempfile
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "pulse-session-panel-scratch")
DATA.mkdir(parents=True, exist_ok=True)

CYCLES = [("G", 2011), ("H", 2013), ("I", 2015), ("J", 2017)]
FILES = ["DEMO", "BPX", "BMX", "FASTQX"]
URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.{ext}"


def fetch(url: str, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"skip (exists) {dest.name}")
        return
    print(f"download {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp, open(dest, "wb") as fh:
        fh.write(resp.read())
    if dest.stat().st_size == 0:
        raise RuntimeError(f"empty download: {url}")


def main() -> None:
    for suffix, year in CYCLES:
        for stem in FILES:
            name = f"{stem}_{suffix}"
            fetch(URL.format(year=year, name=name, ext="xpt"), DATA / f"{name}.xpt")
            fetch(URL.format(year=year, name=name, ext="htm"), DATA / f"{name}.htm")
    print("done:", len(list(DATA.glob("*.xpt"))), "xpt files in", DATA)


if __name__ == "__main__":
    main()
