#!/usr/bin/env python3
"""Verify the 8 expected public XPT files exist in scratch and are readable.

Downloads are done by reproduce.sh (curl) into scratch outside the package;
this step fails loudly if a file is missing, empty, or not a SAS XPORT file.
It prints file sizes only -- no participant data.
"""
import argparse
import os
import sys

EXPECTED = [f"{stem}_{suf}.xpt" for suf in "FGHI" for stem in ("DEMO", "SXQ")]

ap = argparse.ArgumentParser()
ap.add_argument("--data", required=True)
args = ap.parse_args()

ok = True
for name in EXPECTED:
    path = os.path.join(args.data, name)
    if not os.path.isfile(path) or os.path.getsize(path) == 0:
        print(f"MISSING/EMPTY: {name}")
        ok = False
        continue
    with open(path, "rb") as fh:
        header = fh.read(80)
    if b"HEADER RECORD" not in header:
        print(f"NOT XPORT: {name}")
        ok = False
        continue
    print(f"OK {name} {os.path.getsize(path)} bytes")
sys.exit(0 if ok else 1)
