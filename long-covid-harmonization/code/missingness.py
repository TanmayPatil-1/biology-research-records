#!/usr/bin/env python3
"""Who is missing the BRFSS 2023 long-COVID section? Weighted profile, missing vs valid."""
import json, os
import numpy as np, pandas as pd
ROOT = os.path.join(os.path.dirname(__file__), "..")
SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH")
assert SCRATCH, "OPENBIOLOGY_SCRATCH must be set (scratch outside package; see reproduce.sh)"
df = pd.read_csv(os.path.join(SCRATCH, "data", "brfss2023_sel.csv.gz"),
                 usecols=["_STATE","COVIDPO1","COVIDSM1","_LLCPWT","_AGE80","_SEX","GENHLTH","_BMI5CAT","DIABETE4","CELLFON5","IMONTH"])
df = df[df._STATE <= 56]
df["miss"] = df.COVIDPO1.isna() | df.COVIDPO1.isin([7, 9])
def wmean(s, w):
    m = s.notna(); return float(np.average(s[m], weights=w[m]))
out = {"missing_share_w_pct": round(100*np.average(df.miss, weights=df._LLCPWT), 2),
       "missing_n": int(df.miss.sum()), "total_n": int(len(df))}
for nm, s in [("age", df._AGE80), ("female", (df._SEX == 2).astype(float)),
              ("fairpoor", df.GENHLTH.isin([4, 5]).astype(float).where(df.GENHLTH.isin([1,2,3,4,5]))),
              ("obese", (df._BMI5CAT == 4).astype(float).where(df._BMI5CAT.isin([1,2,3,4]))),
              ("diabetes", (df.DIABETE4 == 1).astype(float).where(df.DIABETE4.isin([1,2,3,4]))),
              ("cellphone", (df.CELLFON5 == 1).astype(float).where(df.CELLFON5.isin([1,2])))]:
    out[nm] = {"missing": round(wmean(s[df.miss], df._LLCPWT[df.miss]), 3),
               "valid": round(wmean(s[~df.miss], df._LLCPWT[~df.miss]), 3)}
out["missing_share_by_month_pct"] = {str(k): round(100*np.average(g.miss, weights=g._LLCPWT), 1)
                                     for k, g in df.groupby("IMONTH") if pd.notna(k)}
json.dump(out, open(os.path.join(ROOT, "results", "missingness.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
