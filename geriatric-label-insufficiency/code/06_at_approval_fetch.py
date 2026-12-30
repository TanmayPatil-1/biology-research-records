import json,os,re,random,math,subprocess,concurrent.futures,collections,tempfile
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
import requests
W4=PKG
INS65=re.compile(r"did not include (a )?sufficient[^.]{0,80}(65|elderly|geriatric|older adult)|insufficient numbers? of (patients|subjects|elderly|geriatric)[^.]{0,60}(65|elderly|geriatric)|"
                 r"not been studied in (the )?geriatric|no geriatric experience|not studied in patients (aged )?65|"
                 r"(number of (subjects|patients)[^.]{0,80}65[^.]{0,80}not sufficient)|"
                 r"not sufficient to determine whether[^.]{0,80}(respond|differ)|"
                 r"did not include (any )?patients (over|aged) 65|did not include patients 65|"
                 r"insufficient (elderly|geriatric) (patients|subjects)",re.I)
d=json.load(open(f"{WORK}/nme_cohort_labels.json"))
seen={}; dedup=[]
for a in sorted(d,key=lambda x:x["approval_date"]):
    k=tuple(a["ingredients"])
    if k in seen: continue
    seen[k]=a; dedup.append(a)
g=[a for a in dedup if 2012<=a["approval_year"]<=2025 and a["geriatric_use"]]
# relevant-broad exclusion (same rules as relevance.py)
def low(a):
    ind=a["indications_and_usage"]; ger=a["geriatric_use"]
    return bool(re.search(r"largely a (disease|condition) of (pediatric|children|young)|largely.*(pediatric|young adult) patients|disease of children and young adults|condition associated with pregnancy",ger,re.I)
      or re.search(r"prevent pregnancy|contracept|postpartum depression|females of reproductive potential",ind,re.I)
      or re.search(r"women less than 65 years|premenopausal women",ind[:350],re.I)
      or (re.search(r"in pediatric patients",ind,re.I) and not re.search(r"\badult",ind,re.I)))
rel=[a for a in g if not low(a)]
random.seed(2026122951)
samp=[]
for lo,hi,n in [(2016,2019,75),(2021,2025,75)]:
    pool=[a for a in rel if lo<=a["approval_year"]<=hi]
    samp+=random.sample(pool,n); print(lo,hi,"pool",len(pool),"drawn",n)
os.makedirs(f"{WORK}/pdfs",exist_ok=True)
def fetch(a):
    app=re.sub(r"^(NDA|BLA)","",a["application_number"])
    urls=[]
    for y in [a["approval_year"],a["approval_year"]-1,a["approval_year"]+1]:
        for suf in ["s000lbl.pdf","s001lbl.pdf","lbl.pdf"]:
            urls.append(f"https://www.accessdata.fda.gov/drugsatfda_docs/label/{y}/{app}{suf}")
    for url in urls:
        try:
            r=requests.get(url,timeout=30,headers={"User-Agent":"Mozilla/5.0 research"})
            if r.status_code==200 and r.content[:4]==b"%PDF":
                path=f"{WORK}/pdfs/{a['application_number']}.pdf"
                open(path,"wb").write(r.content)
                return {**{k:a[k] for k in ("application_number","brand","approval_year","approval_date")},
                        "url":url,"bytes":len(r.content),"current_ins":bool(INS65.search(a["geriatric_use"])),
                        "current_mention85":bool(re.search(r"\b85\b",a["geriatric_use"]))}
        except Exception:
            pass
    return {**{k:a[k] for k in ("application_number","brand","approval_year","approval_date")},
            "url":None,"current_ins":bool(INS65.search(a["geriatric_use"])),
            "current_mention85":bool(re.search(r"\b85\b",a["geriatric_use"]))}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    rows=list(ex.map(fetch,samp))
print("fetched",sum(bool(r["url"]) for r in rows),"/",len(rows))
for r in rows:
    if not r["url"]: print(" MISS",r["brand"],r["approval_year"],r["application_number"]); continue
    txt=subprocess.run(["pdftotext","-layout",f"{WORK}/pdfs/{r['application_number']}.pdf","-"],
                       capture_output=True,text=True,timeout=60).stdout
    # candidate geriatric sections: heading occurrences, window to next 8.6/8.7/9 heading or 6000 chars
    cands=[]
    for m in re.finditer(r"Geriatric Use",txt):
        win=txt[m.start():m.start()+6000]
        stop=re.search(r"\n\s*8\.[6-9]\s+[A-Z]|\n\s*9\s+DRUG ABUSE|\n\s*9\.\d\s",win[50:])
        if stop: win=win[:50+stop.start()]
        win_n=re.sub(r"\s+"," ",win)
        # TOC entries are short / dotted leaders
        if len(win_n)<120 or "...." in win[:200]: continue
        cands.append(win_n)
    # prefer candidate containing 65/elderly and longest
    cands=[c for c in cands if re.search(r"65|elderly|geriatric",c,re.I)]
    win=max(cands,key=len) if cands else ""
    r["geriatric_window"]=win[:4000]
    r["window_len"]=len(win)
    r["at_ins"]=bool(INS65.search(win)) if win else None
    r["at_mention85"]=bool(re.search(r"\b85\b",win)) if win else None
def wilson(k,n):
    p=k/n;z=1.96;den=1+z*z/n;c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [round(100*(c-h),1),round(100*(c+h),1)]
summary={}
for lo,hi in [(2016,2019),(2021,2025)]:
    s=[r for r in rows if lo<=r["approval_year"]<=hi]
    got=[r for r in s if r.get("at_ins") is not None]
    k=sum(r["at_ins"] for r in got); kc=sum(r["current_ins"] for r in got)
    trans=collections.Counter((r["at_ins"],r["current_ins"]) for r in got)
    summary[f"{lo}-{hi}"]={"sampled":len(s),"fetched":sum(bool(r["url"]) for r in s),"with_window":len(got),
      "at_approval_ins":f"{k}/{len(got)}","at_pct":round(100*k/len(got),1),"wilson95":wilson(k,len(got)),
      "current_same_drugs":f"{kc}/{len(got)}","current_pct":round(100*kc/len(got),1),
      "transitions_at_to_current":{f"{a}->{b}":v for (a,b),v in sorted(trans.items())},
      "at_mention85_pct":round(100*sum(r["at_mention85"] for r in got)/len(got),1),
      "current_mention85_pct":round(100*sum(r["current_mention85"] for r in got)/len(got),1)}
    print(lo,hi,summary[f"{lo}-{hi}"])
# diff 2021-25 minus 2016-19 at approval, normal approx
import statistics
ps=[]
for lo,hi in [(2016,2019),(2021,2025)]:
    got=[r for r in rows if lo<=r["approval_year"]<=hi and r.get("at_ins") is not None]
    ps.append((sum(r["at_ins"] for r in got)/len(got),len(got)))
diff=ps[1][0]-ps[0][0]; se=math.sqrt(sum(p*(1-p)/n for p,n in ps))
print(f"at-approval diff 2021-25 minus 2016-19: {100*diff:+.1f}pp 95%CI [{100*(diff-1.96*se):+.1f},{100*(diff+1.96*se):+.1f}]")
summary["diff_pp"]=round(100*diff,1); summary["diff_ci95"]=[round(100*(diff-1.96*se),1),round(100*(diff+1.96*se),1)]
json.dump({"summary":summary,"rows":rows},open(f"{WORK}/at_approval_results.json","w"),indent=1)
for r in rows[:5]:
    print("\n",r["brand"],r["approval_year"],"at",r.get("at_ins"),"cur",r["current_ins"],"|",r.get("geriatric_window","")[:350])
