"""Build deduped NME cohort: Drugs@FDA (openFDA drugsfda) TYPE 1 / TYPE 1/4 ORIG approvals,
joined to current openFDA label by application_number (1 label/app: latest effective_time,
preferring labels carrying geriatric_use or dosage sections). Generics excluded by construction
(ANDA originals are not Type 1)."""
import requests, json, os, time, collections, tempfile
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
S=requests.Session()
def get(endpoint,params):
    for a in range(4):
        r=S.get(f"https://api.fda.gov/drug/{endpoint}.json",params=params,timeout=60)
        if r.status_code==200: return r.json()
        if r.status_code==404: return None
        time.sleep(2*(a+1))
    raise RuntimeError(f"{endpoint} {params} {r.status_code}")

apps={}
for code in ["TYPE 1","TYPE 1/4"]:
    skip=0
    while True:
        j=get("drugsfda",{"search":f'submissions.submission_class_code:"{code}"',"limit":1000,"skip":skip})
        if not j: break
        for x in j["results"]:
            orig=[s for s in x.get("submissions",[]) if s.get("submission_type")=="ORIG"
                  and s.get("submission_status")=="AP" and code in (s.get("submission_class_code") or "")]
            if not orig: continue
            o=min(orig,key=lambda s:s.get("submission_status_date") or "99999999")
            d=o.get("submission_status_date") or ""
            if len(d)!=8: continue
            prods=x.get("products",[])
            ings=sorted({i["name"] for p in prods for i in p.get("active_ingredients",[])})
            apps[x["application_number"]]={"application_number":x["application_number"],
                "approval_date":d,"approval_year":int(d[:4]),"class_code":o.get("submission_class_code"),
                "sponsor":x.get("sponsor_name"),"brand":(prods[0].get("brand_name") if prods else None),
                "ingredients":ings,
                "marketing_statuses":sorted({p.get("marketing_status") for p in prods if p.get("marketing_status")})}
        skip+=len(j["results"])
        if skip>=j["meta"]["results"]["total"]: break
print("TYPE1 apps all years",len(apps))
cohort=[a for a in apps.values() if 1998<=a["approval_year"]<=2025]
cohort.sort(key=lambda a:a["approval_date"])
print("1998-2025",len(cohort),collections.Counter(a["approval_year"]//5*5 for a in cohort))
# dedup check: same ingredient set approved twice (e.g. reformulation as Type1?)
seen=collections.defaultdict(list)
for a in cohort: seen[tuple(a["ingredients"])].append(a["application_number"])
dups={k:v for k,v in seen.items() if len(v)>1}
print("ingredient-set duplicates",len(dups),list(dups.items())[:10])

# fetch labels in OR batches
labels={}
apps_list=[a["application_number"] for a in cohort]
for i in range(0,len(apps_list),15):
    batch=apps_list[i:i+15]
    q=" OR ".join(f'openfda.application_number:"{a}"' for a in batch)
    skip=0
    while True:
        j=get("label",{"search":q,"limit":1000,"skip":skip})
        if not j: break
        for x in j["results"]:
            for app in x.get("openfda",{}).get("application_number",[]):
                if app not in batch: continue
                score=(x.get("effective_time") or "", bool(x.get("geriatric_use")), bool(x.get("dosage_and_administration")))
                if app not in labels or score>labels[app][0]: labels[app]=(score,x)
        skip+=len(j["results"])
        if skip>=j["meta"]["results"]["total"]: break
    if i%300==0: print(i,len(labels))
print("labels found",len(labels),"of",len(cohort))

out=[]
for a in cohort:
    x=labels.get(a["application_number"],(None,{}))[1]
    of=x.get("openfda",{})
    def join(field):
        v=x.get(field); return "\n".join(v) if isinstance(v,list) else (v or "")
    out.append({**a,"label_found":bool(x),"effective_time":x.get("effective_time"),
        "generic_name":(of.get("generic_name") or [None])[0],
        "pharm_class_epc":of.get("pharm_class_epc"),"pharm_class_cs":of.get("pharm_class_cs"),
        "product_type":(of.get("product_type") or [None])[0],"route":of.get("route"),
        "geriatric_use":join("geriatric_use"),
        "dosage_and_administration":join("dosage_and_administration"),
        "use_in_specific_populations":join("use_in_specific_populations"),
        "contraindications":join("contraindications"),
        "warnings_and_cautions":join("warnings_and_cautions") or join("warnings"),
        "indications_and_usage":join("indications_and_usage")[:2000]})
with open(f"{WORK}/nme_cohort_labels.json","w") as f: json.dump(out,f)
print("label by era",collections.Counter((a["approval_year"]//5*5,a["label_found"]) for a in out))
print("geriatric section present",sum(bool(a["geriatric_use"]) for a in out))
