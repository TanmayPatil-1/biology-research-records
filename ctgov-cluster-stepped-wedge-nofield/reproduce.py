#!/usr/bin/env python3
"""B12 aggregates only: extended text-source partition + allocation x model + operator check."""
import urllib.request, urllib.parse, json, datetime, os, time
BASE="https://clinicaltrials.gov/api/v2/studies?"
def count(q=None, **kw):
    p={"countTotal":"true","pageSize":1,"format":"json"}
    if q: p["filter.advanced"]=q
    p.update(kw)
    u=BASE+urllib.parse.urlencode(p)
    for a in range(3):
        try:
            with urllib.request.urlopen(u,timeout=60) as r: return json.load(r)["totalCount"]
        except Exception as e:
            if a==2: return f"ERR:{e}"
            time.sleep(2)
I="AREA[StudyType]INTERVENTIONAL"
CRCT=['"cluster randomized"','"cluster randomised"','"cluster-randomized"','"cluster-randomised"']
SW=['"stepped wedge"','"stepped-wedge"']
SRC={"brief_title":"BriefTitle","official_title":"OfficialTitle","brief_summary":"BriefSummary","detailed":"DetailedDescription",
 "model_desc":"DesignInterventionModelDescription","arm_desc":"ArmGroupDescription","intervention_desc":"InterventionDescription",
 "keyword":"Keyword","eligibility":"EligibilityCriteria","primary_outcome_measure":"PrimaryOutcomeMeasure",
 "primary_outcome_desc":"PrimaryOutcomeDescription","condition":"Condition","arm_label":"ArmGroupLabel",
 "intervention_name":"InterventionName","central_contact":"CentralContactName"}
def ph(f,ps): return "("+" OR ".join(f"AREA[{f}]{p}" for p in ps)+")"
def Q(*parts): return I+" AND "+" AND ".join(parts)
out={"snapshot":str(datetime.date.today()),"source":"CT.gov API v2 countTotal, interventional only","cohorts":{}}
out["interventional_total"]=count(I)
for name,phrases in [("cluster_randomized",CRCT),("stepped_wedge",SW)]:
    c={"source_counts":{},"increment_beyond_any4":{}}
    any4="("+" OR ".join(ph(SRC[s],phrases) for s in ["brief_title","official_title","brief_summary","detailed"])+")"
    c["any4"]=count(Q(any4))
    for s,f in SRC.items():
        c["source_counts"][s]=count(Q(ph(f,phrases)))
        if s not in ("brief_title","official_title","brief_summary","detailed"):
            c["increment_beyond_any4"][s]=count(Q(ph(f,phrases),"NOT "+any4))
    # cumulative union in recipe order
    order=["brief_title","official_title","brief_summary","detailed","model_desc","keyword","arm_desc","intervention_desc","eligibility","primary_outcome_measure","primary_outcome_desc"]
    c["cumulative_union"]={}
    for k in range(1,len(order)+1):
        u="("+" OR ".join(ph(SRC[s],phrases) for s in order[:k])+")"
        c["cumulative_union"]["+".join(order[:k])]=count(Q(u))
    anyN="("+" OR ".join(ph(SRC[s],phrases) for s in order)+")"
    c["anyN"]=c["cumulative_union"]["+".join(order)]
    c["any4_capture_of_anyN_pct"]=round(100*c["any4"]/c["anyN"],2)
    c["brief_title_capture_anyN_pct"]=round(100*c["source_counts"]["brief_title"]/c["anyN"],2)
    c["any_title"]=count(Q("("+ph("BriefTitle",phrases)+" OR "+ph("OfficialTitle",phrases)+")"))
    c["any_title_capture_anyN_pct"]=round(100*c["any_title"]/c["anyN"],2)
    c["summary_capture_anyN_pct"]=round(100*c["source_counts"]["brief_summary"]/c["anyN"],2)
    c["detailed_only_vs_any4"]=count(Q(ph("DetailedDescription",phrases),
        "NOT ("+ph("BriefTitle",phrases)+" OR "+ph("OfficialTitle",phrases)+" OR "+ph("BriefSummary",phrases)+")"))
    c["model_desc_only_vs_any4"]=c["increment_beyond_any4"]["model_desc"]
    # allocation x model cross-tab within any4
    c["alloc_x_model_any4"]={}
    for a in ["RANDOMIZED","NON_RANDOMIZED","NA"]:
        c["alloc_x_model_any4"][a]={m:count(Q(any4,f"AREA[DesignAllocation]{a}",f"AREA[DesignInterventionModel]{m}"))
            for m in ["PARALLEL","CROSSOVER","FACTORIAL","SEQUENTIAL","SINGLE_GROUP"]}
        c["alloc_x_model_any4"][a]["row_total"]=count(Q(any4,f"AREA[DesignAllocation]{a}"))
    c["alloc_missing"]=c["any4"]-sum(c["alloc_x_model_any4"][a]["row_total"] for a in c["alloc_x_model_any4"])
    c["masking_any4"]={v:count(Q(any4,f"AREA[DesignMasking]{v}")) for v in ["NONE","SINGLE","DOUBLE","TRIPLE","QUADRUPLE"]}
    c["purpose_any4"]={v:count(Q(any4,f"AREA[DesignPrimaryPurpose]{v}")) for v in ["TREATMENT","PREVENTION","DIAGNOSTIC","SUPPORTIVE_CARE","SCREENING","HEALTH_SERVICES_RESEARCH","BASIC_SCIENCE","DEVICE_FEASIBILITY","OTHER"]}
    out["cohorts"][name]=c
    print(name, json.dumps(c)[:400], flush=True)
# design enum inventory pools (proof of value sets, interventional)
out["design_value_pools"]={
 "allocation":{v:count(Q(f"AREA[DesignAllocation]{v}")) for v in ["RANDOMIZED","NON_RANDOMIZED","NA"]},
 "model":{v:count(Q(f"AREA[DesignInterventionModel]{v}")) for v in ["PARALLEL","CROSSOVER","FACTORIAL","SEQUENTIAL","SINGLE_GROUP"]},
 "masking":{v:count(Q(f"AREA[DesignMasking]{v}")) for v in ["NONE","SINGLE","DOUBLE","TRIPLE","QUADRUPLE"]},
 "purpose":{v:count(Q(f"AREA[DesignPrimaryPurpose]{v}")) for v in ["TREATMENT","PREVENTION","DIAGNOSTIC","SUPPORTIVE_CARE","SCREENING","HEALTH_SERVICES_RESEARCH","BASIC_SCIENCE","DEVICE_FEASIBILITY","OTHER"]}}
# search-operator quick check: naive default vs field-restricted (all types + interventional)
op={}
op["term_cluster_randomized_all"]=count(**{"query.term":'"cluster randomized"'})
op["term_cluster_randomized_interv"]=count(I,**{"query.term":'"cluster randomized"'})
op["term_stepped_wedge_all"]=count(**{"query.term":'"stepped wedge"'})
op["term_stepped_wedge_interv"]=count(I,**{"query.term":'"stepped wedge"'})
op["term_cluster_all"]=count(**{"query.term":"cluster"})
op["area_brieftitle_cluster_randomized_interv"]=count(Q('AREA[BriefTitle]"cluster randomized"'))
op["diabetes_area_condition"]=count("AREA[Condition]diabetes")
op["diabetes_query_cond"]=count(**{"query.cond":"diabetes"})
op["diabetes_query_term"]=count(**{"query.term":"diabetes"})
op["heart_attack_query_term"]=count(**{"query.term":"heart attack"})
op["heart_attack_area_condition"]=count('AREA[Condition]"heart attack"')
out["operator_check"]=op
print(json.dumps(out,indent=1))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"aggregates.json"),"w") as fh: json.dump(out,fh,indent=1)
