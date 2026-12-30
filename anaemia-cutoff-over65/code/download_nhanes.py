#!/usr/bin/env python3
"""Download the public NHANES XPT files used by scripts 01-13.

PRELIMINARY package — see ../README.md. Raw NHANES data are NOT
redistributed in this repository; this script fetches them from CDC/NCHS
public-use files (no account required) into scratch outside this
package tree (never ../data/; $OPENBIOLOGY_SCRATCH, else $RECORD_SCRATCH,
else $NHANES_DATA_DIR, else a temp-dir folder).

Cycles / components (10 files per cycle, 30 total):
  2015-16        https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/<COMP>_I.xpt
  2017-Mar 2020  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_<COMP>.xpt
  2021-23        https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/<COMP>_L.xpt
Components: DEMO CBC FERTIN HSCRP BIOPRO BMX COT MCQ KIQ_U DIQ

Note: FERTIN in 2015-16 and 2021-23 was measured only in children and
women aged 12-49 (verified in this analysis: 0 ferritin values above age
49 in either cycle); only 2017-Mar 2020 has older-adult ferritin. The
files are downloaded anyway so script 02 can verify that constraint.

Usage: python3 code/download_nhanes.py [--data-dir DIR]
Existing non-empty files are skipped. Standard library only.
"""
import argparse
import os
import tempfile
import urllib.request

COMPONENTS = ["DEMO", "CBC", "FERTIN", "HSCRP", "BIOPRO", "BMX", "COT",
              "MCQ", "KIQ_U", "DIQ"]
# (cycle label, URL year, filename template)
CYCLES = [
    ("2015-16", "2015", "{comp}_I.xpt"),
    ("2017-Mar2020", "2017", "P_{comp}.xpt"),
    ("2021-23", "2021", "{comp}_L.xpt"),
]
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}"


def main():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", default=(
        os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
        or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "anaemia-cutoff-over65-scratch")),
        help="scratch dir for raw XPTs, outside this package "
             "(default: $OPENBIOLOGY_SCRATCH or temp dir)")
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    for label, year, template in CYCLES:
        for comp in COMPONENTS:
            name = template.format(comp=comp)
            path = os.path.join(args.data_dir, name)
            if os.path.exists(path) and os.path.getsize(path) > 0:
                print(f"skip (exists) {label} {name}")
                continue
            url = BASE.format(year=year, name=name)
            print(f"download {url}")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=90).read()
            if not data:
                raise SystemExit(f"empty download: {url}")
            with open(path, "wb") as f:
                f.write(data)
            print(f"  {len(data)} bytes -> {path}")
    print("done. Next: python3 code/01_ferritin_single_cycle_2017_2020.py")


if __name__ == "__main__":
    main()
