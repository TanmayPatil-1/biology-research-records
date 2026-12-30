import json,re,math,collections,subprocess,tempfile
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
INS65=re.compile(r"did not include (a )?sufficient[^.]{0,80}(65|elderly|geriatric|older adult)|insufficient numbers? of (patients|subjects|elderly|geriatric)[^.]{0,60}(65|elderly|geriatric)|"
                 r"not been studied in (the )?geriatric|no geriatric experience|not studied in patients (aged )?65|"
                 r"(number of (subjects|patients)[^.]{0,80}65[^.]{0,80}not sufficient)|"
                 r"not sufficient to determine whether[^.]{0,80}(respond|differ)|"
                 r"did not include (any )?patients (over|aged) 65|did not include patients 65|"
                 r"insufficient (elderly|geriatric) (patients|subjects)",re.I)
data=json.load(open(f"{WORK}/at_approval_results.json")); rows=data["rows"]
TOC=re.compile(r"CONTRAINDICATIONS|DOSAGE FORMS AND STRENGTHS|WARNINGS AND PRECAUTIONS|FULL PRESCRIBING INFORMATION|TABLE OF CONTENTS")
def extract(txt):
    # v3: anchor on numbered heading 8.4/8.5 Geriatric Use; no outcome-based scoring
    cands=[]
    for m in re.finditer(r"8\.[45]\s*\.?\s+Geriatric [Uu]se",txt):
        win=txt[m.start():m.start()+6000]
        stop=re.search(r"\n\s*8\.[6-9]\s+[A-Z]|\n\s*(9|10|11|12|13|14|15|16|17)\s+[A-Z]{3,}|\n\s*9\.\d\s",win[50:])
        if stop: win=win[:50+stop.start()]
        win_n=re.sub(r"\s+"," ",win).strip()
        if len(win_n)<60 or len(TOC.findall(win_n[:1200]))>=2 or "...." in win[:300]: continue
        if re.search(r"FULL PRESCRIBING|1 INDICATIONS AND USAGE",win_n[:500]): continue
        if len(re.findall(r"\b(?:5\.\d|8\.[67]|10|11|12|13|14) [A-Z][A-Za-z]",win_n[:600]))>=3: continue
        cands.append(win_n)
    if cands:
        # longest numbered-heading candidate (body vs TOC remnant), cap influence
        return max(cands,key=lambda w:min(len(w),1500)/1500-2*len(re.findall(r"\b(?:2\.\d|5\.\d|8\.[67]|10|11|12) [A-Z][A-Za-z]",w[:600]))),"numbered"
    # fallback: unnumbered Geriatric Use with sentence-like start
    cands=[]
    for m in re.finditer(r"Geriatric Use",txt):
        win=txt[m.start():m.start()+6000]
        stop=re.search(r"\n\s*8\.[6-9]\s+[A-Z]|\n\s*(9|10|11|12|13|14|15|16|17)\s+[A-Z]{3,}|\n\s*9\.\d\s",win[50:])
        if stop: win=win[:50+stop.start()]
        win_n=re.sub(r"\s+"," ",win).strip()
        if len(win_n)<60 or len(TOC.findall(win_n[:1200]))>=2 or "...." in win[:300]: continue
        if re.search(r"FULL PRESCRIBING|1 INDICATIONS AND USAGE",win_n[:500]): continue
        if len(re.findall(r"\b(?:5\.\d|8\.[67]|10|11|12|13|14) [A-Z][A-Za-z]",win_n[:600]))>=3: continue
        if not re.search(r"Geriatric Use (Clinical|Of|The|In|No|There|Safety|Patients|Because)",win_n): continue
        cands.append(win_n)
    if cands: return max(cands,key=lambda w:min(len(w),3000)),"unnumbered"
    return "","none"
changed=[]
for r in rows:
    if not r["url"]: continue
    txt=subprocess.run(["pdftotext","-layout",f"{WORK}/pdfs/{r['application_number']}.pdf","-"],
                       capture_output=True,text=True,timeout=60).stdout
    win,kind=extract(txt)
    old_at_ins=r.get("at_ins")  # step-06 extraction, before rescore overwrites it
    r["geriatric_window"]=win[:4000]; r["window_len"]=len(win); r["extract_kind"]=kind
    r["at_ins"]=bool(INS65.search(win)) if win else None
    r["at_mention85"]=bool(re.search(r"\b85\b",win)) if win else None
    if old_at_ins!=r["at_ins"]: changed.append((r["brand"],r["approval_year"],old_at_ins,r["at_ins"],kind,win[:250]))
print("changed step06->07 rescore:",len(changed))
for c in changed: print(c)
print(collections.Counter(r.get("extract_kind") for r in rows if r["url"]))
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
      "current_mention85_pct":round(100*sum(r["current_mention85"] for r in got)/len(got),1),
      "window_no_65":sum(1 for r in got if not re.search(r"65|elderly",r["geriatric_window"],re.I)),
      "missed_brands":[r["brand"] for r in s if not r["url"]],
      "no_window_brands":[r["brand"] for r in s if r["url"] and r.get("at_ins") is None]}
    print(lo,hi,summary[f"{lo}-{hi}"])
ps=[]
for lo,hi in [(2016,2019),(2021,2025)]:
    got=[r for r in rows if lo<=r["approval_year"]<=hi and r.get("at_ins") is not None]
    ps.append((sum(r["at_ins"] for r in got)/len(got),len(got)))
diff=ps[1][0]-ps[0][0]; se=math.sqrt(sum(p*(1-p)/n for p,n in ps))
print(f"at-approval diff 2021-25 minus 2016-19: {100*diff:+.1f}pp 95%CI [{100*(diff-1.96*se):+.1f},{100*(diff+1.96*se):+.1f}]")
summary["diff_pp"]=round(100*diff,1); summary["diff_ci95"]=[round(100*(diff-1.96*se),1),round(100*(diff+1.96*se),1)]
got=[r for r in rows if r.get("at_ins") is not None]
print("pooled transitions",collections.Counter((r["at_ins"],r["current_ins"]) for r in got),
      "at",round(100*sum(r["at_ins"] for r in got)/len(got),1),"current",round(100*sum(r["current_ins"] for r in got)/len(got),1),"n",len(got))
# discordant audit print
for r in got:
    if r["at_ins"]!=r["current_ins"]:
        print("\nDISCORD",r["brand"],r["approval_year"],"at",r["at_ins"],"cur",r["current_ins"],"|",r["geriatric_window"][:500])
json.dump({"summary":summary,"rows":[{k:v for k,v in r.items() if not k.endswith("_v2")} for r in rows]},
          open(f"{WORK}/at_approval_results.json","w"),indent=1)
