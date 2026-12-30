#!/usr/bin/env python3
"""Extract selected columns from BRFSS LLCP XPT (chunked; full file is 1.2GB)."""
import zipfile, io, sys, os
import pandas as pd

SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH")
assert SCRATCH, "OPENBIOLOGY_SCRATCH must be set (scratch outside package; see reproduce.sh)"
BASE = os.path.join(SCRATCH, "data")
os.makedirs(BASE, exist_ok=True)
WANT = ["_STATE","IMONTH","IYEAR","IDATE","_PSU","_STSTR","_LLCPWT",
        "COVIDPO1","COVIDSM1","COVIDACT","COVIDPOS","COVIDSMP","COVIDPRM",
        "_IMPAGE","_AGE80","_AGE_G","_AGE65YR","SEXVAR","_SEX","_RACE","_HISPANC",
        "_EDUCAG","EDUCA","_METSTAT","MSCODE","CELLFON5","_DUALUSE","QSTLANG",
        "GENHLTH","PHYSHLTH","MENTHLTH","DIABETE4","ASTHMA3","ASTHNOW","ADDEPEV3",
        "CHCCOPD3","HAVARTH4","_BMI5CAT","_RFHLTH","PERSDOC3","MEDCOST1","CHECKUP1",
        "EMPLOY1","INCOME3","MARITAL","_URBSTAT"]
for year in [2023, 2022]:
    zp = os.path.join(BASE, f"LLCP{year}XPT.zip")
    out = os.path.join(BASE, f"brfss{year}_sel.csv.gz")
    if not os.path.exists(zp):
        raise SystemExit(f"missing {zp}; run code/download_data.py first")
    if os.path.exists(out):
        print(year, "already extracted"); continue
    z = zipfile.ZipFile(zp)
    name = z.namelist()[0]
    print(year, name, flush=True)
    # stream XPT to temp file (pandas needs seekable)
    tmp = os.path.join(BASE, f"LLCP{year}.XPT")
    if not os.path.exists(tmp):
        with z.open(name) as src, open(tmp, "wb") as dst:
            while True:
                b = src.read(1 << 22)
                if not b: break
                dst.write(b)
    parts, cols = [], None
    reader = pd.read_sas(tmp, format="xport", chunksize=60000)
    for i, chunk in enumerate(reader):
        if cols is None:
            cols = [c for c in WANT if c in chunk.columns]
            print(" cols kept:", cols, flush=True)
            print(" all cols sample:", list(chunk.columns)[:40], flush=True)
        parts.append(chunk[cols].copy())
        print(year, "chunk", i, chunk.shape, flush=True)
    df = pd.concat(parts, ignore_index=True)
    df.to_csv(out, index=False)
    print(year, "saved", df.shape, out)
    os.remove(tmp)
