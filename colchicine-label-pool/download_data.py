#!/usr/bin/env python3
"""Download public NHANES XPT files to a scratch directory (never packaged)."""
import os, sys, urllib.request

FILES = ([("2017", f"P_{n}.xpt") for n in
          ["DEMO", "MCQ", "BPQ", "DIQ", "SMQ", "BMX", "HSCRP", "RXQ_RX", "BIOPRO"]] +
         [("2021", f"{n}_L.xpt") for n in
          ["DEMO", "MCQ", "BPQ", "DIQ", "SMQ", "BMX", "HSCRP"]])

def main():
    scratch = sys.argv[1]
    os.makedirs(scratch, exist_ok=True)
    for year, f in FILES:
        url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{f}"
        dest = os.path.join(scratch, f)
        if not os.path.exists(dest):
            print("downloading", url)
            urllib.request.urlretrieve(url, dest)
        print(f, os.path.getsize(dest))

if __name__ == "__main__":
    main()
