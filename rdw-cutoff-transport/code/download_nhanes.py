#!/usr/bin/env python3
"""Download the public NHANES XPT files used by this record.

PRELIMINARY package - see ../README.md. Raw NHANES data are NOT
redistributed in this repository; this script fetches them from CDC/NCHS
public-use files (no account required) into scratch outside this package
tree (never ../data/; $OPENBIOLOGY_SCRATCH, else $RECORD_SCRATCH, else
$NHANES_DATA_DIR, else a temp-dir folder).

Cycles:
  2003-04  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/<FILE>_C.xpt
  2015-16  .../Public/2015/DataFiles/<COMP>_I.xpt
  2017-18  .../Public/2017/DataFiles/<COMP>_J.xpt
  2021-23  .../Public/2021/DataFiles/<COMP>_L.xpt

Usage: python3 code/download_nhanes.py [--data-dir DIR]
Existing non-empty files are skipped. Standard library only.
"""
import argparse
import os
import tempfile
import urllib.request

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}"
FILES = {
    "2003": ["DEMO_C", "L25_C", "L40_C", "L16_C", "BMX_C", "DIQ_C",
             "BPQ_C", "BPX_C"],
    "2015": [c + "_I" for c in
             ["DEMO", "CBC", "BIOPRO", "ALB_CR", "BMX", "DIQ", "GHB",
              "HDL", "BPQ"]],
    "2017": [c + "_J" for c in
             ["DEMO", "CBC", "BIOPRO", "ALB_CR", "BMX", "DIQ", "GHB",
              "HDL", "BPQ"]],
    "2021": [c + "_L" for c in
             ["DEMO", "CBC", "BIOPRO", "ALB_CR", "BMX", "DIQ", "GHB",
              "HDL", "BPQ"]],
}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", default=(
        os.environ.get("OPENBIOLOGY_SCRATCH")
        or os.environ.get("RECORD_SCRATCH")
        or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(),
                        "rdw-cutoff-transport-scratch")),
        help="scratch dir for raw XPTs, outside this package")
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    for year, names in FILES.items():
        for stem in names:
            name = stem + ".xpt"
            path = os.path.join(args.data_dir, name)
            if os.path.exists(path) and os.path.getsize(path) > 0:
                print(f"skip (exists) {name}")
                continue
            url = BASE.format(year=year, name=name)
            print(f"download {url}")
            req = urllib.request.Request(
                url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=120).read()
            if not data:
                raise SystemExit(f"empty download: {url}")
            with open(path, "wb") as f:
                f.write(data)
            print(f"  {len(data)} bytes -> {path}")
    print("done. Next: python3 code/analysis.py")


if __name__ == "__main__":
    main()
