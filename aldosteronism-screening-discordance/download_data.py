"""Fetch NHANES 2017-Mar 2020 public-use files into scratch OUTSIDE package.
Raw participant-level data are not redistributed here.
Usage: python3 download_data.py <scratch_data_dir>"""
import os, sys, urllib.request

FILES = ["P_DEMO", "P_BPQ", "P_BPXO", "P_BIOPRO", "P_RXQ_RX", "P_SLQ"]
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{}.xpt"
dest = sys.argv[1]
os.makedirs(dest, exist_ok=True)
for f in FILES:
    path = os.path.join(dest, f + ".xpt")
    if os.path.exists(path) and os.path.getsize(path) > 10000:
        print("present", f, os.path.getsize(path))
        continue
    print("downloading", f)
    urllib.request.urlretrieve(BASE.format(f), path)
    assert os.path.getsize(path) > 10000, f
    print("fetched", f, os.path.getsize(path))
