#!/usr/bin/env python3
"""Download the 5 public NHANES XPT files used here into a scratch dir
(outside the package). No participant-level data is stored in the package."""
import argparse, os, urllib.request

FILES = {
    "PFAS_J.xpt": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/PFAS_J.xpt",
    "DEMO_J.xpt": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.xpt",
    "PFAS_L.xpt": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/PFAS_L.xpt",
    "DEMO_L.xpt": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.xpt",
    "TCHOL_L.xpt": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/TCHOL_L.xpt",
}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    for name, url in FILES.items():
        dest = os.path.join(args.data_dir, name)
        print("downloading", url)
        urllib.request.urlretrieve(url, dest)
        print(" ", dest, os.path.getsize(dest), "bytes")
