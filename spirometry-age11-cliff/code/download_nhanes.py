#!/usr/bin/env python3
"""Download the public NHANES XPT files used by scripts 01-02.

PRELIMINARY package — see ../README.md. Raw NHANES data are NOT
redistributed in this repository; this script fetches them from CDC/NCHS
public-use files (no account required) into scratch outside this
package tree (never ../data/; see --data-dir / $OPENBIOLOGY_SCRATCH).

Cycles / components (4 files per cycle, 8 total):
  2007-08  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/<COMP>_E.xpt
  2009-10  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/<COMP>_F.xpt
Components: DEMO SPX BMX MCQ

Only 2007-2010 are used: public age-in-months at exam (RIDAGEEX), the RD
running variable, is not available for 2011-12.

The GLI Global lookup workbook (gli_global_lookuptables.xlsx, rspiro /
Bowerman et al. 2023) is not downloaded by this script and is not
redistributed here; code/fetch_gli.py fetches the GLI spline knots from
the pinned rspiro CRAN source into the same scratch directory
(reproduce.sh runs it
first). Without a workbook script 01 warns and runs the core analysis
only (GLI_REQUIRED=1 hard-fails instead). See ../README.md.

Usage: python3 code/download_nhanes.py [--data-dir DIR]  (DIR = scratch
outside the package; default $OPENBIOLOGY_SCRATCH or a temp-dir folder)
Existing non-empty files are skipped. Standard library only.
"""
import argparse
import os
import tempfile
import urllib.request

COMPONENTS = ["DEMO", "SPX", "BMX", "MCQ"]
# (cycle label, URL year, filename suffix)
CYCLES = [
    ("2007-08", "2007", "E"),
    ("2009-10", "2009", "F"),
]
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}"


def main():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description=__doc__)
    # Default: scratch outside this package tree (never ../data/).
    ap.add_argument("--data-dir", default=(os.environ.get("OPENBIOLOGY_SCRATCH")
        or os.environ.get("RECORD_SCRATCH") or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "spirometry-age11-cliff-scratch")),
        help="scratch directory for raw downloads, outside the package "
             "(default: $OPENBIOLOGY_SCRATCH or a temp-dir folder)")
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    for label, year, suffix in CYCLES:
        for comp in COMPONENTS:
            name = f"{comp}_{suffix}.xpt"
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
    gli = os.path.join(args.data_dir, "gli_global_lookuptables.xlsx")
    if not os.path.exists(gli):
        print("NOTE: gli_global_lookuptables.xlsx not in scratch — run "
              "code/fetch_gli.py to fetch the GLI knots from rspiro/CRAN, "
              "or set GLI_WORKBOOK for reproduce.sh; without it the core analysis "
              "runs and GLI z-score rows are skipped with a warning "
              "(see README).")
    print("done. Next: python3 code/01_primary_and_robustness.py")


if __name__ == "__main__":
    main()
