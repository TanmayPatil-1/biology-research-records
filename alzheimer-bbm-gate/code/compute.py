import argparse,csv,collections,os
ap=argparse.ArgumentParser(); ap.add_argument("--out",required=True); a=ap.parse_args()
os.makedirs(a.out,exist_ok=True)
rows=list(csv.DictReader(open("results/census.csv")))
def cat(r):
    c=r["code"]
    return "broad" if c.startswith("covered-broad") else "narrow" if c.startswith("covered-narrow") else "investigational"
cnt=collections.Counter(cat(r) for r in rows); n=len(rows)
fam={}
for r in rows: fam.setdefault(r["template_family"],cat(r))
fc=collections.Counter(fam.values()); nf=len(fam)
mand=sum(1 for r in rows if r["confirmatory_csf_pet_mandate"].strip().lower().startswith("yes"))
era=[r for r in rows if not ("DRAFT" in r["effective_or_review"] or "legacy" in r["code"])]
ec=collections.Counter(cat(r) for r in era)
inp={r["input"]:float(r["value"]) for r in csv.DictReader(open("results/inputs.csv"))}
broad=inp["anthem_elevance_enrollment"]; inv=inp["aetna_enrollment"]+inp["uhc_enrollment"]
silent=inp["cigna_enrollment_silent"]+inp["kaiser_enrollment_silent_approx"]+inp["humana_ma_enrollment_unretrieved"]
out=[]
def add(m,num,den,note): out.append(dict(metric=m,numerator=round(num,1) if isinstance(num,float) else num,denominator=round(den,1) if isinstance(den,float) else den,share_pct=round(100*num/den,1),note=note))
add("docs_broad_conditional",cnt["broad"],n,"documents not lives; 23 codable primary payer docs accessed 2026-12-30")
add("docs_narrow_single_assay",cnt["narrow"],n,"documents not lives")
add("docs_investigational_incl_partial",cnt["investigational"],n,"documents not lives; includes 2 partial-named; investigational is the blood/plasma position, not a denial rate")
add("docs_covered_any",cnt["broad"]+cnt["narrow"],n,"documents not lives")
add("docs_confirmatory_csf_pet_mandate",mand,n,"documents not lives; no document mandated triage-to-confirm; practice not measured")
add("families_investigational",fc["investigational"],nf,"template families not lives")
add("families_covered_any",fc["broad"]+fc["narrow"],nf,"template families not lives")
add("era_current_docs_broad",ec["broad"],len(era),"era-current subset excl draft and legacy templates; documents not lives")
add("era_current_docs_narrow",ec["narrow"],len(era),"documents not lives")
add("era_current_docs_investigational",ec["investigational"],len(era),"documents not lives; includes 2 partial-named")
add("era_current_docs_confirmatory_csf_pet_mandate",sum(1 for r in era if r["confirmatory_csf_pet_mandate"].strip().lower().startswith("yes")),len(era),"era-current documents not lives")
efam={}
for r in era: efam.setdefault(r["template_family"],cat(r))
efc=collections.Counter(efam.values())
add("era_current_families_investigational",efc["investigational"],len(efam),"era-current template families not lives")
add("era_current_families_covered_any",efc["broad"]+efc["narrow"],len(efam),"era-current template families not lives")
add("enrollment_proxy_assignable_broad_millions",broad,broad+inv,"enrollment-proxy sensitivity: Q3 2026 total enrollment, not policy-governed or eligible lives; regional lives unassignable")
add("enrollment_proxy_assignable_investigational_millions",inv,broad+inv,"enrollment-proxy sensitivity, not covered/eligible lives; investigational is not a denial rate")
add("enrollment_proxy_bound_all_silent_broad_millions",broad+silent,broad+inv+silent,"bounding sensitivity within 157.9M national-enrollment frame; Kaiser approx; not all US covered lives")
add("enrollment_proxy_bound_all_silent_investigational_millions",inv+silent,broad+inv+silent,"bounding sensitivity within 157.9M national-enrollment frame; Kaiser approx")
with open(os.path.join(a.out,"aggregates.csv"),"w",newline="") as f:
    wr=csv.DictWriter(f,fieldnames=["metric","numerator","denominator","share_pct","note"]); wr.writeheader(); wr.writerows(out)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
labels=["Broad-conditional\n1/20 documents","Narrow single-assay\n10/20 documents","Investigational\n(incl. 2 partial-named)\n9/20 documents","Confirmatory CSF/PET\nmandate 0/20 documents"]
vals=[ec["broad"],ec["narrow"],ec["investigational"],0]
pcts=[round(100*v/len(era),1) for v in vals]
fig,ax=plt.subplots(figsize=(9,5.2))
bars=ax.bar(labels,vals,color=["#2e7d32","#f9a825","#c62828","#616161"],edgecolor="black")
for b,v,p in zip(bars,vals,pcts): ax.text(b.get_x()+b.get_width()/2,v+0.3,f"{v}/20 = {p}%",ha="center",fontsize=11)
ax.set_ylabel("Era-current payer documents (count of 20; documents are not covered lives)")
ax.set_ylim(0,12)
ax.set_title("Alzheimer blood-biomarker coverage in 20 era-current payer documents (accessed 2026-12-30):\nbroad-conditional 1/20, narrow single-assay 10/20, investigational incl. 2 partial-named 9/20, mandate 0/20\nDocuments/families are not covered lives (7 families; investigational is not a denial rate)",fontsize=11)
ax.grid(axis="y",alpha=0.3); fig.tight_layout()
fig.savefig(os.path.join(a.out,"fig1_alzheimer_bbm_gate.png"),dpi=200)
print("wrote",len(out),"aggregate rows")
