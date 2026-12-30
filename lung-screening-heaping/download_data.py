#!/usr/bin/env python3
"""Fetch public-use NHANES + BRFSS files into scratch OUTSIDE this package.
Raw participant-level data are not redistributed here.
NHANES: DEMO+SMQ, 10 cycles 1999-00..2017-18, from CDC/NCHS.
BRFSS 2022: LLCP2022 SAS transport zip from CDC (445,132 records)."""
import os, shutil, sys, urllib.request, zipfile

SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH")
if not SCRATCH:
    sys.exit("OPENBIOLOGY_SCRATCH not set; run via reproduce.sh")
os.makedirs(SCRATCH, exist_ok=True)

CYCLES = [(1999, ""), (2001, "_B"), (2003, "_C"), (2005, "_D"), (2007, "_E"),
          (2009, "_F"), (2011, "_G"), (2013, "_H"), (2015, "_I"), (2017, "_J")]

def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 10000:
        print(f"skip (present): {os.path.basename(dest)}")
        return
    print(f"download: {url}")
    tmp = dest + ".part"
    urllib.request.urlretrieve(url, tmp)
    if os.path.getsize(tmp) < 10000:
        sys.exit(f"download too small, likely failed: {url}")
    os.replace(tmp, dest)

for year, suf in CYCLES:
    for stem in ("DEMO", "SMQ"):
        name = f"{stem}{suf}.xpt"
        fetch(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}",
              os.path.join(SCRATCH, name))

brfss_xpt = os.path.join(SCRATCH, "LLCP2022.XPT")
if not (os.path.exists(brfss_xpt) and os.path.getsize(brfss_xpt) > 1000000):
    zpath = os.path.join(SCRATCH, "LLCP2022XPT.zip")
    fetch("https://www.cdc.gov/brfss/annual_data/2022/files/LLCP2022XPT.zip", zpath)
    with zipfile.ZipFile(zpath) as z:
        names = [n for n in z.namelist() if n.strip().upper().endswith(".XPT")]
        if not names:
            sys.exit(f"no .XPT in BRFSS zip: {z.namelist()}")
        # stream-extract: the uncompressed XPT is several hundred MB
        with z.open(names[0]) as src, open(brfss_xpt, "wb") as f:
            shutil.copyfileobj(src, f, length=1024 * 1024)
    print(f"extracted {names[0]} -> LLCP2022.XPT ({os.path.getsize(brfss_xpt)} bytes)")
else:
    print("skip (present): LLCP2022.XPT")
print("download_data: done")
