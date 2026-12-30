#!/usr/bin/env python3
"""Download the public-use NHANES files used by this analysis.

Raw NHANES data are NOT redistributed in this repository. This script fetches
the SAS transport (.xpt) files and their codebooks (.htm) directly from the
CDC/NCHS public-use site into scratch outside this package tree
(never ./data/; $OPENBIOLOGY_SCRATCH or $RECORD_SCRATCH if set, else
a temp-dir folder; reproduce.sh sets it and deletes it on exit).

Provenance: CDC National Center for Health Statistics, NHANES public-use
files, https://wwwn.cdc.gov/nchs/nhanes/ . URL pattern:
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{start_year}/DataFiles/{FILE}.xpt

Eras / files:
  Discovery 2011-2018 (suffixes G,H,I,J): DEMO, FASTQX, BIOPRO, BMX
  Replication 1999-2010:
    1999-2000: DEMO, BMX, LAB18 (biochemistry), PH (phlebotomy/session), RXQ_RX
    2001-2002: DEMO_B, BMX_B, L40_B, PH_B, RXQ_RX_B
    2003-2004: DEMO_C, BMX_C, L40_C, PH_C, RXQ_RX_C
    2005-2010 (D,E,F): DEMO, BMX, BIOPRO, FASTQX, RXQ_RX (suffixed)
  Replication Aug 2021-Aug 2023 (suffix L): DEMO_L, BMX_L, BIOPRO_L,
    FASTQX_L, RXQ_RX_L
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
            or Path(tempfile.gettempdir()) / "evening-hypokalemia-session-scratch")
DATA.mkdir(parents=True, exist_ok=True)

# (start_year, [file stems])
PLAN = [
    (1999, ["DEMO", "BMX", "LAB18", "PH", "RXQ_RX"]),
    (2001, ["DEMO_B", "BMX_B", "L40_B", "PH_B", "RXQ_RX_B"]),
    (2003, ["DEMO_C", "BMX_C", "L40_C", "PH_C", "RXQ_RX_C"]),
    (2005, ["DEMO_D", "BMX_D", "BIOPRO_D", "FASTQX_D", "RXQ_RX_D"]),
    (2007, ["DEMO_E", "BMX_E", "BIOPRO_E", "FASTQX_E", "RXQ_RX_E"]),
    (2009, ["DEMO_F", "BMX_F", "BIOPRO_F", "FASTQX_F", "RXQ_RX_F"]),
    (2011, ["DEMO_G", "FASTQX_G", "BIOPRO_G", "BMX_G"]),
    (2013, ["DEMO_H", "FASTQX_H", "BIOPRO_H", "BMX_H"]),
    (2015, ["DEMO_I", "FASTQX_I", "BIOPRO_I", "BMX_I"]),
    (2017, ["DEMO_J", "FASTQX_J", "BIOPRO_J", "BMX_J"]),
    (2021, ["DEMO_L", "BMX_L", "BIOPRO_L", "FASTQX_L", "RXQ_RX_L"]),
]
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
    for year, stems in PLAN:
        for name in stems:
            fetch(URL.format(year=year, name=name, ext="xpt"), DATA / f"{name}.xpt")
            # Codebooks are documentation; a missing .htm should not block analysis.
            try:
                fetch(URL.format(year=year, name=name, ext="htm"), DATA / f"{name}.htm")
            except Exception as e:  # noqa: BLE001
                print(f"warning: codebook not fetched for {name}: {e}")
    print("done:", len(list(DATA.glob("*.xpt"))), "xpt files in", DATA)


if __name__ == "__main__":
    main()
