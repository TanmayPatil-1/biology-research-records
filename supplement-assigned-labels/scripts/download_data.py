#!/usr/bin/env python3
"""Download public NHANES files used here into scratch outside the package.
Raw participant data are NOT redistributed in this package.
Source pattern: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt
Cycles: 2011-12 through Aug 2021-Aug 2023 (all five DSQ cycles) + DSQTOT_L.
Expected DSQIDS report counts are asserted in analysis.py; a partial
file fails loudly instead of silently changing the era series.
"""
import os, tempfile, urllib.request
from pathlib import Path
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or Path(tempfile.gettempdir()) / "supplement-labels-scratch") / "data"
DATA.mkdir(parents=True, exist_ok=True)
FILES = [(2011, "DSQIDS_G"), (2011, "DEMO_G"),
         (2013, "DSQIDS_H"), (2013, "DEMO_H"),
         (2015, "DSQIDS_I"), (2015, "DEMO_I"),
         (2017, "DSQIDS_J"), (2017, "DEMO_J"),
         (2021, "DSQIDS_L"), (2021, "DEMO_L"), (2021, "DSQTOT_L")]
for year, name in FILES:
    dest = DATA / f"{name}.xpt"
    if dest.exists() and dest.stat().st_size > 10000:
        print("skip", name); continue
    url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"
    print("download", url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        dest.write_bytes(r.read())
print("done", DATA)
