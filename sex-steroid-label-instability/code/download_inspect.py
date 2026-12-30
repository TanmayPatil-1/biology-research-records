#!/usr/bin/env python3
"""Download NHANES XPT (CDC public) to ../data and print columns/shapes.
No publish. Aggregates only in downstream analysis."""
import os, urllib.request, pandas as pd
BASE = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(BASE, exist_ok=True)
# cycle label -> (start year, suffix) ; P = 2017-Mar2020 pre-pandemic, L = Aug2021-Aug2023
CYCLES = {"2011-12": (2011, "_G"), "2013-14": (2013, "_H"), "2015-16": (2015, "_I"),
          "2017-18": (2017, "_J"), "2017-Mar2020": (2017, "P_"), "2021-23": (2021, "_L")}
def fname(stem, suf):
    return f"P_{stem}" if suf == "P_" else f"{stem}{suf}"
FILES = {  # stem -> cycles to try
 "DEMO": list(CYCLES), "TST": list(CYCLES), "BMX": ["2013-14","2015-16","2017-Mar2020","2021-23"],
}
for stem, cycles in FILES.items():
    for cyc in cycles:
        year, suf = CYCLES[cyc]; fn = fname(stem, suf)
        dest = os.path.join(BASE, fn + ".xpt")
        if not os.path.exists(dest) or os.path.getsize(dest) < 1000:
            url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{fn}.xpt"
            try:
                urllib.request.urlretrieve(url, dest); print("DL", fn, os.path.getsize(dest))
            except Exception as e:
                print("FAIL", fn, e); continue
        try:
            df = pd.read_sas(dest, format="xport")
            print(f"\n{fn} ({cyc}) shape={df.shape}\n cols={list(df.columns)}")
            # aggregates only: no participant rows printed
        except Exception as e:
            print("READFAIL", fn, e, os.path.getsize(dest))
