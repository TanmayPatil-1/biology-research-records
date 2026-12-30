#!/usr/bin/env python3
"""Follow-up: submission-year decomposition, major-comment cases outside the
ACT_LIKE cohort, combined posted-plus-pending shares, and a hand-check sample.
Pre-stated checks: the year rise must be decomposed before it is headlined, and
hand-check concordance must be at least 90%."""
import json, urllib.request
from collections import Counter, defaultdict
from census import fetch_months, parse, pct, wilson, CUT, SUB0
from datetime import date

posted=[parse(s) for s in fetch_months("ResultsFirstSubmitDate",2020,2025,
        "AREA[StudyType]INTERVENTIONAL AND ")]
pend=[parse(s) for s in fetch_months("EstimatedResultsFirstSubmitDate",2020,2026)]
H=[r for r in posted if r["start"] and r["start"]>=CUT]
P=[r for r in pend if r["study_type"]=="INTERVENTIONAL" and r["start"]
   and r["start"]>=CUT and r["est"] and r["est"]>=SUB0]
out={}
def share(rows,keyfn,mcpfn=lambda r:bool(r["mcp"])):
    c=defaultdict(Counter)
    for r in rows:
        k=keyfn(r); c[k]["n"]+=1
        if mcpfn(r): c[k]["mcp"]+=1
    return {k:{"n":v["n"],"mcp":v["mcp"],"pct":pct(v["mcp"],v["n"])}
            for k,v in sorted(c.items(),key=lambda x:str(x[0]))}
ACT_LIKE=[r for r in H if r["act_like"]]
out["era_act_like_by_kind"]={y:share([r for r in ACT_LIKE if r["rsub"].year==y],
    lambda r:"device" if r["fda_device"] and not r["fda_drug"] else
             "drug" if r["fda_drug"] and not r["fda_device"] else "both")
    for y in range(2020,2026)}
out["era_act_like_kind_mix"]={y:dict(Counter("device" if r["fda_device"] and not r["fda_drug"]
    else "drug" if r["fda_drug"] and not r["fda_device"] else "both"
    for r in ACT_LIKE if r["rsub"].year==y)) for y in range(2020,2026)}
out["era_act_like_by_sponsor"]={y:share([r for r in ACT_LIKE if r["rsub"].year==y],
    lambda r:r["sponsor"]) for y in range(2020,2026)}
out["era_act_like_by_phase"]={y:share([r for r in ACT_LIKE if r["rsub"].year==y],
    lambda r:r["phase_highest"]) for y in range(2020,2026)}
# combined posted+pending by submit/est year (ACT_LIKE)
comb={}
for y in range(2020,2026):
    ph=[r for r in ACT_LIKE if r["rsub"].year==y]
    pp=[r for r in P if r["act_like"] and r["est"].year==y]
    comb[str(y)]={"posted_n":len(ph),"posted_mcp":sum(1 for r in ph if r["mcp"]),
      "pending_n":len(pp),"pending_mcpRelease_pos":sum(1 for r in pp if r["mcp_release_max"]>0),
      "combined_pct":pct(sum(1 for r in ph if r["mcp"])+
          sum(1 for r in pp if r["mcp_release_max"]>0),len(ph)+len(pp))}
out["combined_by_year_act_like"]=comb
# Major-comment cases outside the ACT_LIKE cohort (mature 2020-23)
Hm=[r for r in H if r["rsub"].year<=2023]
out_mcp=[r for r in Hm if not r["act_like"] and r["mcp"]]
out["outside_act_like_mcp_mature"]={"n":len(out_mcp),
  "fda":sum(1 for r in out_mcp if r["fda"]),
  "fda_no_uslink":sum(1 for r in out_mcp if r["fda"] and not r["us_link"]),
  "fda_uslink_phase1only_or_feasibility":sum(1 for r in out_mcp if r["fda"] and r["us_link"]),
  "nonfda":sum(1 for r in out_mcp if not r["fda"]),
  "phase":dict(Counter(r["phase_highest"] for r in out_mcp)),
  "sponsor":dict(Counter(r["sponsor"] for r in out_mcp))}
# non-FDA MCP anatomy
nf=[r for r in Hm if not r["fda"] and r["mcp"]]
out["nonfda_mcp_mature"]={"n":len(nf),"us_site":sum(1 for r in nf if r["us_site_strict"]),
  "iv_types":dict(Counter(t for r in nf for t in r["iv_types"])),
  "phase":dict(Counter(r["phase_highest"] for r in nf))}
# start<cut but PCD>=cut sensitivity (ACT initiation alternative) submit2020-23
alt=[r for r in posted if r["rsub"].year<=2023 and r["start"] and r["start"]<CUT
     and r["pcd"] and r["pcd"]>=CUT and r["act_like"]]
out["alt_initiation_act_like_startpre2017_pcdpost"]={"n":len(alt),
  "mcp":sum(1 for r in alt if r["mcp"]),"pct":pct(sum(1 for r in alt if r["mcp"]),len(alt)),
  "note":"excluded by NLM MCP procedure start-date criterion regardless of ACT status"}
# handcheck: 40 sample single-record API vs list extraction
sample=json.load(open("handcheck_sample.json"))
hc=Counter(); details=[]
for row in sample:
    url=f"https://clinicaltrials.gov/api/v2/studies/{row['nct']}"
    req=urllib.request.Request(url,headers={"User-Agent":"biology-research-records-reproduction"})
    with urllib.request.urlopen(req,timeout=60) as resp: d=json.loads(resp.read())
    st=d["protocolSection"]["statusModule"]
    misc=(d.get("derivedSection",{}) or {}).get("miscInfoModule",{}) or {}
    mcp=(((misc.get("submissionTracking") or {}).get("firstMcpInfo") or {})
         .get("postDateStruct") or {}).get("date")
    got={"rsub":st.get("resultsFirstSubmitDate"),"mcp":mcp,
         "rqc":st.get("resultsFirstSubmitQcDate"),
         "rpost":(st.get("resultsFirstPostDateStruct") or {}).get("date")}
    ok=all(got[k]==row[k] for k in got)
    hc["n"]+=1; hc["concordant" if ok else "discordant"]+=1
    if row["mcp"]: hc["mcp_present"]+=1
    # date order
    ds=[row[k] for k in ["rsub","mcp","rpost"] if row[k]]
    if ds==sorted(ds): hc["date_order_ok"]+=1
    if not ok: details.append({"nct":row["nct"],"list":row,"single":got})
out["handcheck"]={"counts":dict(hc),"discordant_details":details,
  "method":"single-record GET /api/v2/studies/{nct} vs fields-filtered list extraction; "
           "public web label for firstMcpInfo date is 'Results First Posted with QC Comments' (glossary)"}
with open("aggregates_followup.json","w") as f: json.dump(out,f,indent=1,default=str)
print(json.dumps(out,indent=1,default=str)[:9000])
