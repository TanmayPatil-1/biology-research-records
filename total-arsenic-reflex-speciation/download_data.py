#!/usr/bin/env python3
"""Download public NHANES files used here into scratch outside the package.
Raw participant data are NOT redistributed in this package.
Source pattern: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt
"""
import os, tempfile, urllib.request
from pathlib import Path
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or Path(tempfile.gettempdir()) / "total-arsenic-reflex-scratch")
DATA.mkdir(parents=True, exist_ok=True)
FILES = [(2015, "UAS_I"), (2015, "UTAS_I"), (2015, "DEMO_I"), (2015, "ALB_CR_I"),
         (2017, "P_UAS"), (2017, "P_UTAS"), (2017, "P_DEMO"), (2017, "P_ALB_CR")]
for year, name in FILES:
    dest = DATA / f"{name}.xpt"
    if dest.exists() and dest.stat().st_size > 0:
        print("skip", name); continue
    url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"
    print("download", url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        dest.write_bytes(r.read())
print("done", DATA)
