import json,os,random,re,collections,tempfile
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
OUT=WORK
d=json.load(open(f"{WORK}/nme_cohort_labels.json"))
seen={}; dedup=[]
for a in sorted(d,key=lambda x:x["approval_date"]):
    k=tuple(a["ingredients"])
    if k in seen: continue
    seen[k]=a; dedup.append(a)
dev=set(json.load(open(f"{PKG}/results/dev_excluded_apps.json")))
g=[a for a in dedup if 2012<=a["approval_year"]<=2025 and a["geriatric_use"]]
elig=[a for a in g if a["application_number"] not in dev]
print(f"population {len(g)} dev-excluded {len(g)-len(elig)} eligible {len(elig)}")
eras=[(2012,2015),(2016,2019),(2020,2020),(2021,2025)]
random.seed(202612295)
N=150; samp=[]
pools=[[a for a in elig if lo<=a["approval_year"]<=hi] for lo,hi in eras]
raw=[N*len(p)/len(elig) for p in pools]
alloc=[int(x) for x in raw]
for j in sorted(range(len(eras)),key=lambda j:-(raw[j]-alloc[j]))[:N-sum(alloc)]: alloc[j]+=1
for (lo,hi),pool,n in zip(eras,pools,alloc):
    samp+=random.sample(pool,n); print(lo,hi,"pool",len(pool),"drawn",n)
random.shuffle(samp)
assert len(samp)==N
print("total",len(samp),collections.Counter(a["approval_year"] for a in samp))
with open(f"{OUT}/holdout_sheet.txt","w") as fh:
    for i,a in enumerate(samp):
        fh.write(f"\n### H-{i} {a['brand']} {a['approval_year']} {a['application_number']}\n")
        fh.write(re.sub(r"\s+"," ",a["geriatric_use"])[:3000]+"\n")
json.dump([{"i":i,"app":a["application_number"],"brand":a["brand"],"year":a["approval_year"]} for i,a in enumerate(samp)],
          open(f"{OUT}/holdout_ids.json","w"),indent=1)
