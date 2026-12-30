#!/usr/bin/env python3
"""Reproduce NAMCS 2019 visit-time record. Preliminary, AI-assisted.
Downloads public-use zip to OPENBIOLOGY_SCRATCH, recomputes headlines."""
import io, json, os, pathlib, urllib.request, zipfile
import numpy as np, pandas as pd
URL="https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NAMCS/2019/NAMCS2019-stata.zip"
scratch=pathlib.Path(os.environ.get("OPENBIOLOGY_SCRATCH",".")); scratch.mkdir(parents=True,exist_ok=True)
zpath=scratch/"NAMCS2019-stata.zip"
if not zpath.exists(): urllib.request.urlretrieve(URL,zpath)
with zipfile.ZipFile(zpath) as z:
    dta=[n for n in z.namelist() if n.lower().endswith(".dta")]; assert len(dta)==1
    raw=z.read(dta[0])
d=pd.read_stata(io.BytesIO(raw),columns=["TIMEMD","TIMEMDFL","PATWT","RACERFL","ETHNICFL"],convert_categoricals=False)
def wpct(mask,base): return 100.0*d.loc[base&mask,"PATWT"].sum()/d.loc[base,"PATWT"].sum()
valid=d.TIMEMD.between(1,240); out={"n_total":int(len(d))}
out["imputed_wtd_pct_flag01_base"]=wpct(d.TIMEMDFL==1,d.TIMEMDFL.isin([0,1]))
for name,f in [("reported",0),("imputed",1)]:
    base=valid&(d.TIMEMDFL==f); g=d[base]
    out[name]={"n_valid":int(base.sum()),"mult5_wtd_pct":wpct(d.TIMEMD%5==0,base),
      "exactly15_wtd_pct":wpct(d.TIMEMD==15,base),"le15_wtd_pct":wpct(d.TIMEMD<=15,base),
      "ge30_wtd_pct":wpct(d.TIMEMD>=30,base),
      "mean_wtd":float(np.average(g.TIMEMD,weights=g.PATWT)),"median_unwtd":float(g.TIMEMD.median())}
out["pooled"]={"n_valid":int(valid.sum()),"mult5_wtd_pct":wpct(d.TIMEMD%5==0,valid),
  "mean_wtd":float(np.average(d.loc[valid,"TIMEMD"],weights=d.loc[valid,"PATWT"])),
  **{f"exactly{k}_wtd_pct":wpct(d.TIMEMD==k,valid) for k in (14,15,16,20,30)}}
out["race_imputed_wtd_pct"]=wpct(d.RACERFL==1,d.RACERFL.isin([0,1]))
out["ethnic_imputed_wtd_pct"]=wpct(d.ETHNICFL==1,d.ETHNICFL.isin([0,1]))
expected={"n_total":8250,"imputed_wtd_pct_flag01_base":31.61,"reported.n_valid":5487,
 "reported.mult5_wtd_pct":97.48,"reported.exactly15_wtd_pct":35.06,"reported.le15_wtd_pct":43.52,
 "reported.ge30_wtd_pct":31.09,"reported.mean_wtd":23.63,"imputed.n_valid":2646,
 "imputed.mult5_wtd_pct":22.01,"imputed.exactly15_wtd_pct":4.59,"imputed.le15_wtd_pct":30.11,
 "imputed.ge30_wtd_pct":23.12,"imputed.mean_wtd":22.96,"pooled.exactly15_wtd_pct":25.32,
 "pooled.mult5_wtd_pct":73.35,"pooled.mean_wtd":23.42}
def get(p):
    v=out
    for x in p.split("."): v=v[x]
    return v
fails=[k for k,e in expected.items() if round(float(get(k)),2 if not float(e).is_integer() else 0)!=e]
print(json.dumps(out,indent=2))
print("MATCH" if not fails else f"DRIFT fails={fails}")
raise SystemExit(1 if fails else 0)
