#!/usr/bin/env python3
"""Download public HRSA/CHR source files into scratch outside the package.
Raw downloads are NOT redistributed in this package.
Register is a live file: committed results use warehouse snapshot 2026-12-29;
a later warehouse date will drift (01_verify_sites.py prints the date).
"""
import os, tempfile, urllib.request
from pathlib import Path
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or Path(tempfile.gettempdir()) / "hrsa-capacity-scratch") / "data"
DATA.mkdir(parents=True, exist_ok=True)
FILES = [
    ("fqhc_sites_fresh.csv",
     "https://data.hrsa.gov/DataDownload/DD_Files/Health_Center_Service_Delivery_and_LookAlike_Sites.csv"),
    ("H80-2024.xlsx", "https://data.hrsa.gov/DataDownload/StaticDocuments/H80-2024.xlsx"),
    ("LAL-2024.xlsx", "https://data.hrsa.gov/DataDownload/StaticDocuments/LAL-2024.xlsx"),
    ("chr2025.csv",
     "https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025.csv"),
]
for name, url in FILES:
    dest = DATA / name
    if dest.exists() and dest.stat().st_size > 10000:
        print("skip", name); continue
    print("download", url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=300) as r:
        dest.write_bytes(r.read())
print("done", DATA)
