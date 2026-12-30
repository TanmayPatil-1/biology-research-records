#!/usr/bin/env python3
"""Download the public-use NHANES files used here into scratch
outside this package tree (never ./data/; $OPENBIOLOGY_SCRATCH or a
temp-dir folder, see DATA below).

Raw NHANES data are NOT redistributed in this package. Every file is fetched
directly from the CDC/NCHS public-use site. Codebook for any file NAME in
year YYYY: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/YYYY/DataFiles/NAME.htm
Example (verified 2026-12-29):
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_FETIB.htm
NHANES portal: https://wwwn.cdc.gov/nchs/nhanes/
"""
import os
import tempfile
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "iron-tsat-session-scratch")
DATA.mkdir(parents=True, exist_ok=True)

# (start year in CDC URL, [file stems]) -- exactly the files the two
# analysis scripts open; nothing else is downloaded.
FILES = {
    1999: ["DEMO", "PH", "LAB06", "LAB25", "BMX", "LAB11"],
    2001: ["DEMO_B", "PH_B", "L40FE_B", "L06_B", "L25_B", "BMX_B", "L11_B"],
    2003: ["DEMO_C", "PH_C", "L40FE_C", "L06TFR_C", "L25_C", "BMX_C", "L11_C"],
    2005: ["DEMO_D", "FASTQX_D", "FETIB_D", "FERTIN_D", "CBC_D", "BMX_D", "CRP_D"],
    # 2017-18 (_J) and 2017-Mar 2020 pre-pandemic (P_) share the 2017 folder
    2017: ["DEMO_J", "FETIB_J", "FERTIN_J", "FASTQX_J", "BMX_J", "CBC_J",
           "P_DEMO", "P_FETIB", "P_FERTIN", "P_FASTQX", "P_BMX", "P_CBC", "P_HSCRP"],
    2021: ["DEMO_L", "BIOPRO_L", "FERTIN_L", "FASTQX_L", "BMX_L"],
}
URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"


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
    for year, names in FILES.items():
        for name in names:
            fetch(URL.format(year=year, name=name), DATA / f"{name}.xpt")
    print("done:", len(list(DATA.glob("*.xpt"))), "xpt files in", DATA)


if __name__ == "__main__":
    main()
