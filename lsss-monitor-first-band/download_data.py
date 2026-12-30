#!/usr/bin/env python3
"""Fetch NHANES 2017-Mar 2020 pre-pandemic public XPT files to a scratch
directory OUTSIDE the package. Raw participant microdata is never written
into the package tree; only aggregates are committed.
Usage: python3 download_data.py <scratch-dir>
Verifies SHA-256 and row count per file (recorded 2026-12-30)."""
import hashlib, os, sys, urllib.request
import pandas as pd

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/"
FILES = {  # name: (sha256, rows)
    "P_DEMO": ("2e46c6c26bf77cd8989f64011ace12cbf42c0f3e03414eb59acc5328c8f87913", 15560),
    "P_BIOPRO": ("f242cb9f9da5787f77d81ffb02822350e01cea4adf072d23bc96eb008182010c", 10409),
    "P_BPQ": ("88af3557dd185cee2533c94c5302b361e89a54eb50754704f35d4e8120868c02", 10195),
    "P_KIQ_U": ("e1f6cc9b6b06c826731b453a77c8b44acd53f03e254f1a0690a0c6e3598d2e15", 9232),
    "P_RXQ_RX": ("0ee30345ccfee5ce0ff55e51fca4dec7389d3a8e985c59485d13400e9ec2ee2e", 32962),
    "P_BPXO": ("5edbcb81e99fe8dad38deb8b642570278b200c525d88ffa29ae3ceb4dd38bde4", 11656),
    "P_DR1TOT": ("02cf0fcb15cdef9442594747a6699c43a65fd280f0f807e82ca0b888b0d97b5e", 14300),
    "P_DIQ": ("79153f799fc2171792771c4aa250029c62807f14915f1f81405b03233b1e5ae3", 14986),
    "P_GHB": ("dac9e423f56041c2ec46486cb16be16d3347e0a81a575985882ffad5a60e1195", 10409),
}

dest = sys.argv[1]
os.makedirs(dest, exist_ok=True)
for name, (sha, rows) in FILES.items():
    path = os.path.join(dest, name + ".xpt")
    urllib.request.urlretrieve(BASE + name + ".xpt", path)
    got = hashlib.sha256(open(path, "rb").read()).hexdigest()
    n = len(pd.read_sas(path, format="xport"))
    status = "OK" if (got == sha and n == rows) else "MISMATCH"
    print(f"{name}: sha256 {'match' if got == sha else got} rows {n} "
          f"(expected {rows}) {status}")
    if status != "OK":
        raise SystemExit(f"download verification failed for {name}")
print("all downloads verified")
