import json,os,re,math,collections,tempfile
import os
PKG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in work/ or data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH")
           or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "geriatric-label-insufficiency-scratch"))
os.makedirs(SCRATCH, exist_ok=True)
WORK=SCRATCH
W4=PKG
# classifier regex copied verbatim from the earlier analyze.py INS65 (post-fix version)
INS65=re.compile(r"did not include (a )?sufficient[^.]{0,80}(65|elderly|geriatric|older adult)|insufficient numbers? of (patients|subjects|elderly|geriatric)[^.]{0,60}(65|elderly|geriatric)|"
                 r"not been studied in (the )?geriatric|no geriatric experience|not studied in patients (aged )?65|"
                 r"(number of (subjects|patients)[^.]{0,80}65[^.]{0,80}not sufficient)|"
                 r"not sufficient to determine whether[^.]{0,80}(respond|differ)|"
                 r"did not include (any )?patients (over|aged) 65|did not include patients 65|"
                 r"insufficient (elderly|geriatric) (patients|subjects)",re.I)
manual=set()
for line in open(f"{PKG}/results/manual_codes.txt"):
    if line.startswith("#"): continue
    manual|={int(x) for x in line.strip().rstrip(",").split(",") if x.strip()}
ids=json.load(open(f"{WORK}/holdout_ids.json"))
d=json.load(open(f"{WORK}/nme_cohort_labels.json"))
byapp={a["application_number"]:a for a in d}
def wilson(k,n):
    p=k/n;z=1.96;den=1+z*z/n;c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [round(100*(c-h),1),round(100*(c+h),1)]
rows=[]
for r in ids:
    a=byapp[r["app"]]; pred=bool(INS65.search(a["geriatric_use"])); truth=r["i"] in manual
    rows.append({**r,"manual":truth,"classifier":pred,"agree":pred==truth})
tp=sum(r["manual"] and r["classifier"] for r in rows); fp=sum(not r["manual"] and r["classifier"] for r in rows)
fn=sum(r["manual"] and not r["classifier"] for r in rows); tn=sum(not r["manual"] and not r["classifier"] for r in rows)
acc=tp+tn; n=len(rows)
po=acc/n; pe=((tp+fp)*(tp+fn)+(fn+tn)*(fp+tn))/n**2; kappa=(po-pe)/(1-pe)
res={"n":n,"manual_pos":tp+fn,"classifier_pos":tp+fp,"TP":tp,"FP":fp,"FN":fn,"TN":tn,
 "accuracy":f"{acc}/{n}","accuracy_pct":round(100*acc/n,1),"wilson95":wilson(acc,n),
 "sensitivity_pct":round(100*tp/(tp+fn),1),"specificity_pct":round(100*tn/(tn+fp),1),
 "ppv_pct":round(100*tp/(tp+fp),1) if tp+fp else None,"npv_pct":round(100*tn/(tn+fn),1),
 "kappa":round(kappa,3),"gate_ge90":acc/n>=0.90,
 "errors":[r for r in rows if not r["agree"]]}
# sensitivity: flip ambiguous H-137 to negative
rows2=[{**r,"manual":(False if r["i"]==137 else r["manual"])} for r in rows]
acc2=sum(r["manual"]==r["classifier"] for r in rows2)
res["sens_flip_H137_accuracy"]=f"{acc2}/{n} ({100*acc2/n:.1f}%)"
# era breakdown
for lo,hi in [(2012,2015),(2016,2019),(2020,2020),(2021,2025)]:
    s=[r for r in rows if lo<=r["year"]<=hi]
    res[f"era_{lo}_{hi}"]=f"{sum(r['agree'] for r in s)}/{len(s)}"
print(json.dumps(res,indent=1))
json.dump({**res,"rows":rows},open(f"{WORK}/holdout_results.json","w"),indent=1)
for r in res["errors"]:
    a=byapp[r["app"]]
    print("\nERR H-%d %s %d %s manual=%s classifier=%s"%(r["i"],r["brand"],r["year"],r["app"],r["manual"],r["classifier"]))
    print(re.sub(r"\s+"," ",a["geriatric_use"])[:600])
