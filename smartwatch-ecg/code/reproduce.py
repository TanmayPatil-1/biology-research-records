#!/usr/bin/env python3
"""Reproduce smartwatch ECG yield record. Preliminary, AI-assisted.
Downloads PhysioNet v1.0.0 metadata CSVs to scratch, stdlib counting."""
import csv, json, collections, statistics, os, pathlib, random, urllib.request
BASE="https://physionet.org/files/smartwatch-and-12-lead-ecg/1.0.0/"
scratch=pathlib.Path(os.environ.get("OPENBIOLOGY_SCRATCH",".")); scratch.mkdir(parents=True,exist_ok=True)
def load(name):
    p=scratch/name
    if not p.exists(): urllib.request.urlretrieve(BASE+name,p)
    with open(p,newline="") as f: return list(csv.DictReader(f))
w=load("watch_windows.csv"); a=load("alignment.csv"); p=load("participants.csv")
def inc(r): return r["device_rhythm_classification"].startswith("INCONCLUSIVE")
def hr(r): return int(r["device_heart_rate_bpm"])
out={"n_windows":len(w),"n_participants":len(p)}
for cond in ["pre_exercise","post_exercise"]:
    g=[r for r in w if r["condition"]==cond]; k=sum(inc(r) for r in g)
    out[cond]={"n":len(g),"inconclusive":k,"pct":round(100*k/len(g),4)}
    bands={}
    for name,f in [("hr0",lambda x:x==0),("1-49",lambda x:1<=x<=49),("50-100",lambda x:50<=x<=100),
                   ("101-120",lambda x:101<=x<=120),(">120",lambda x:x>120)]:
        b=[r for r in g if f(hr(r))]
        bands[name]={"n":len(b),"inconclusive":sum(inc(r) for r in b)}
    out[cond]["hr_bands"]=bands
    out[cond]["by_order"]={str(o):{"n":len(gg),"inconclusive":sum(inc(r) for r in gg)}
        for o in sorted({int(r["order_in_condition"]) for r in g})
        for gg in [[r for r in g if int(r["order_in_condition"])==o]]}
diffs=[]
for pid in sorted({r["participant"] for r in w}):
    pre=[r for r in w if r["participant"]==pid and r["condition"]=="pre_exercise"]
    post=[r for r in w if r["participant"]==pid and r["condition"]=="post_exercise"]
    diffs.append(sum(inc(r) for r in post)/len(post)-sum(inc(r) for r in pre)/len(pre))
rng=random.Random(0)
boots=sorted(100*statistics.mean(rng.choices(diffs,k=len(diffs))) for _ in range(10000))
out["paired"]={"mean_pp":round(100*statistics.mean(diffs),4),
  "bootstrap95":[round(boots[250],2),round(boots[9750],2)],
  "gt0":sum(d>0 for d in diffs),"lt0":sum(d<0 for d in diffs),"eq0":sum(d==0 for d in diffs)}
out["afib_n"]=sum(r["device_rhythm_classification"]=="AFIB" for r in w)
print(json.dumps(out,indent=2))
ok=(out["pre_exercise"]["inconclusive"]==32 and out["post_exercise"]["inconclusive"]==89
    and out["n_windows"]==647 and out["afib_n"]==3)
print("MATCH" if ok else "DRIFT")
raise SystemExit(0 if ok else 1)
