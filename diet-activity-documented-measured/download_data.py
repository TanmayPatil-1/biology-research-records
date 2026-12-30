"""Fetch NHANES 2021-23 public files to a scratch dir OUTSIDE the package.

Usage: python3 download_data.py <scratch_dir>
Raw participant-level data are never written into the package tree; only
derived aggregates are committed. Source: CDC/NCHS NHANES public data files.
"""
import hashlib
import os
import sys
import urllib.request

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/"
FILES = ["DEMO_L", "BMX_L", "BPQ_L", "BPXO_L", "TCHOL_L", "HDL_L",
         "DIQ_L", "SMQ_L", "TRIGLY_L"]


def main():
    dest = sys.argv[1]
    os.makedirs(dest, exist_ok=True)
    for name in FILES:
        url = BASE + name + ".xpt"
        path = os.path.join(dest, name + ".xpt")
        urllib.request.urlretrieve(url, path)
        digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
        print(f"{name}.xpt {os.path.getsize(path)} bytes sha256={digest}")


if __name__ == "__main__":
    main()
