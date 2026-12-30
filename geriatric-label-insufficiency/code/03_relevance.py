import json,os,re,math,random,collections,tempfile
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
for a in g: a["_ins"]=bool(INS65.search(a["geriatric_use"]))
def wilson(k,n):
    if not n: return [None,None]
    p=k/n;z=1.96;den=1+z*z/n;c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [round(100*(c-h),1),round(100*(c+h),1)]
def rate(s,label):
    k=sum(a["_ins"] for a in s); n=len(s)
    print(f"{label}: {k}/{n} = {100*k/n:.1f}% Wilson{wilson(k,n)}" if n else label+" n=0")
    return {"label":label,"k":k,"n":n,"pct":round(100*k/n,1) if n else None,"wilson95":wilson(k,n)}

def low_reason(a):
    ind=a["indications_and_usage"]; ger=a["geriatric_use"]; r=[]
    if re.search(r"largely a (disease|condition) of (pediatric|children|young)|largely.*(pediatric|young adult) patients|disease of children and young adults|condition associated with pregnancy",ger,re.I): r.append("label:largely-pediatric/young-or-pregnancy")
    if re.search(r"prevent pregnancy|contracept|postpartum depression|females of reproductive potential",ind,re.I): r.append("indication:contraception/postpartum/reproductive")
    if re.search(r"women less than 65 years|premenopausal women",ind[:350],re.I): r.append("indication:age-capped/premenopausal")
    if re.search(r"in pediatric patients",ind,re.I) and not re.search(r"\badult",ind,re.I): r.append("indication:pediatric-only")
    return r
def low_strict_extra(a):
    ind=a["indications_and_usage"]; r=[]
    if re.search(r"acne vulgaris|attention deficit hyperactivity",ind,re.I): r.append("low-elderly-prevalence:acne/ADHD")
    if re.search(r"Dravet|Lennox-Gastaut|neuroblastoma|perinatal/infantile|juvenile-onset|Duchenne",ind,re.I): r.append("pediatric-onset-disease")
    return r
flagged=[(a,low_reason(a)) for a in g if low_reason(a)]
print(f"LOW-RELEVANCE FLAGGED n={len(flagged)}")
for a,r in flagged: print(" ",a["brand"],a["approval_year"],"ins" if a["_ins"] else "   ",r,"|",re.sub(r"\s+"," ",a["indications_and_usage"])[:130])
rel=[a for a in g if not low_reason(a)]
strict=[a for a in rel if not low_strict_extra(a)]
extra=[a for a in rel if low_strict_extra(a)]
print("\nstrict-extra excluded:",[(a["brand"],low_strict_extra(a)) for a in extra])
out=[]
out.append(rate(g,"ALL 2012-25"))
out.append(rate([a for a in g if low_reason(a)],"LOW-relevance excluded set"))
out.append(rate(rel,"RELEVANT-broad (primary)"))
out.append(rate(strict,"RELEVANT-strict (+acne/ADHD/pediatric-onset excl)"))
for lo,hi in [(2012,2019),(2020,2020),(2021,2025)]:
    out.append(rate([a for a in rel if lo<=a["approval_year"]<=hi],f"RELEVANT-broad {lo}-{hi}"))
    out.append(rate([a for a in strict if lo<=a["approval_year"]<=hi],f"RELEVANT-strict {lo}-{hi}"))

# high geriatric-burden keyword subset
HIGH=r"cancer|carcinoma|leukemia|lymphoma|myeloma|melanoma|sarcoma|neoplasm|diabetes|heart failure|hypertension|atrial fibrillation|chronic obstructive|COPD|osteoporosis|Alzheimer|Parkinson|dementia|chronic kidney|prostate|stroke|hypercholesterolemia|dyslipidemia|macular degeneration|glaucoma|overactive bladder|benign prostatic|osteoarthritis|myocardial infarction|atherosclerotic|anemia due to chronic kidney|gout"
high=[a for a in rel if re.search(HIGH,a["indications_and_usage"],re.I)]
out.append(rate(high,"HIGH geriatric-burden keyword subset (of relevant-broad)"))
out.append(rate([a for a in high if a["approval_year"]>=2021],"HIGH-burden 2021-25"))
out.append(rate([a for a in rel if not re.search(HIGH,a["indications_and_usage"],re.I)],"relevant-broad non-high-burden"))

# therapeutic-area keyword strata (first-match priority, exploratory)
AREAS=[("Oncology",r"cancer|carcinoma|leukemia|lymphoma|myeloma|melanoma|sarcoma|neoplasm|tumor|tumour"),
("Cardiometabolic",r"diabetes|heart failure|hypertension|atrial fibrillation|cholesterol|lipid|obesity|myocardial|stroke|atherosclerotic|glycemic"),
("Neuro/psych",r"Alzheimer|Parkinson|dementia|schizophrenia|depress|seizure|epilep|migraine|multiple sclerosis|insomnia|bipolar"),
("Infectious",r"HIV|hepatitis|influenza|bacterial|antibacterial|infection|fungal|candidiasis|malaria|tuberculosis"),
("Immune/inflammatory",r"rheumatoid|psoriasis|Crohn|ulcerative colitis|atopic dermatitis|lupus|ankylosing|arthritis"),
("Respiratory",r"asthma|chronic obstructive|COPD|cystic fibrosis|pulmonary"),
("Ophthalmic",r"macular|glaucoma|dry eye|intraocular|retinal|blepharitis"),
("Rare/genetic/metabolic-other",r"deficiency|syndrome|dystrophy|lysosomal|enzyme|rare")]
assigned={}
for a in rel:
    cat="Other"
    for name,p in AREAS:
        if re.search(p,a["indications_and_usage"],re.I): cat=name; break
    assigned.setdefault(cat,[]).append(a)
for cat in [n for n,_ in AREAS]+["Other"]:
    if cat in assigned: out.append(rate(assigned[cat],f"AREA {cat}"))
json.dump({"rates":out,"flagged":[{"brand":a["brand"],"app":a["application_number"],"year":a["approval_year"],"ins":a["_ins"],"reasons":r} for a,r in flagged],
 "strict_extra":[{"brand":a["brand"],"app":a["application_number"],"ins":a["_ins"],"reasons":low_strict_extra(a)} for a in extra]},
 open(f"{WORK}/relevance_results.json","w"),indent=1)
# audit sample of unflagged
random.seed(7)
print("\nAUDIT 50 unflagged (brand | indication head):")
for a in random.sample(rel,50):
    print(" ",a["brand"],"|",re.sub(r"\s+"," ",a["indications_and_usage"])[:150])
