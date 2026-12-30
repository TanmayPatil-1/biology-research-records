#!/usr/bin/env python3
"""Fetch ClinicalTrials.gov results submissions and measure first posting
with major QC comments. Analysis plan and stop criteria were written before
the census ran (see PRESTATE.md).
Public API v2 only; aggregates only. Cohorts:
 POSTED: interventional, ResultsFirstSubmit 2017-2025 (monthly slices)
 PENDING: EstimatedResultsFirstSubmit 2020-2026 (monthly; interventional in analysis)
"""
import calendar, csv, json, math, statistics, time, urllib.parse, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date

FIELDS = ("NCTId,StudyType,LeadSponsorClass,Phase,DesignPrimaryPurpose,OverallStatus,"
 "StartDate,PrimaryCompletionDate,CompletionDate,ResultsFirstSubmitDate,"
 "ResultsFirstSubmitQCDate,ResultsFirstPostDate,FirstMCPPostDate,"
 "EstimatedResultsFirstSubmitDate,SubmissionReleaseDate,SubmissionResetDate,"
 "SubmissionUnreleaseDate,SubmissionMCPReleaseN,IsFDARegulatedDrug,"
 "IsFDARegulatedDevice,IsPPSD,IsUSExport,LocationCountry,InterventionType,"
 "EnrollmentCount,DelayedPosting,VersionHolder,HasResults")
US_TERR = {"United States","Puerto Rico","Guam","American Samoa",
           "U.S. Virgin Islands","Northern Mariana Islands"}
CUT = date(2017,1,18); SUB0 = date(2020,1,1)

def fetch(term):
    studies, token, total = [], None, None
    while True:
        q = {"query.term": term, "pageSize": 1000, "format": "json",
             "countTotal": "true", "fields": FIELDS}
        if token: q["pageToken"] = token
        url = "https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(q)
        for attempt in range(4):
            try:
                req = urllib.request.Request(url, headers={"User-Agent":"biology-research-records-reproduction"})
                with urllib.request.urlopen(req, timeout=120) as r: d = json.loads(r.read())
                break
            except Exception:
                if attempt == 3: raise
                time.sleep(5*(attempt+1))
        total = d.get("totalCount", total); studies += d.get("studies", [])
        token = d.get("nextPageToken")
        if not token: break
    assert len(studies) == total, (term, len(studies), total)
    ncts = [s["protocolSection"]["identificationModule"]["nctId"] for s in studies]
    assert len(set(ncts)) == len(ncts), term
    return studies

def fetch_months(field, y0, y1, extra=""):
    def one(ym):
        y,m = ym; last = calendar.monthrange(y,m)[1]
        return fetch(f"{extra}AREA[{field}]RANGE[{m:02d}/01/{y},{m:02d}/{last}/{y}]")
    slices = [(y,m) for y in range(y0,y1+1) for m in range(1,13)]
    out = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for part in ex.map(one, slices): out += part
    ncts = [s["protocolSection"]["identificationModule"]["nctId"] for s in out]
    assert len(set(ncts)) == len(ncts), "dup across slices"
    return out

def pd(s):
    """-> (date, partial_bool) ; partial YYYY-MM -> 15th, YYYY -> Jul 1"""
    if not s: return None, False
    p = s.split("-")
    try:
        if len(p)==3: return date(int(p[0]),int(p[1]),int(p[2])), False
        if len(p)==2: return date(int(p[0]),int(p[1]),15), True
        return date(int(p[0]),7,1), True
    except ValueError: return None, False

def pct(a,b): return round(100*a/b,2) if b else None
def wilson(a,b):
    if not b: return None
    p=a/b; z=1.959964; den=1+z*z/b; c=(p+z*z/(2*b))/den
    h=z*math.sqrt(p*(1-p)/b+z*z/(4*b*b))/den
    return [round(100*(c-h),2), round(100*(c+h),2)]
def quant(xs):
    if not xs: return None
    xs=sorted(xs)
    def q(f): return xs[min(len(xs)-1,int(f*len(xs)))]
    return {"n":len(xs),"median":statistics.median(xs),"p25":q(.25),"p75":q(.75),
            "p90":q(.90),"p99":q(.99),"min":xs[0],"max":xs[-1],
            "share_gt_30d":pct(sum(1 for x in xs if x>30),len(xs)),
            "share_gt_90d":pct(sum(1 for x in xs if x>90),len(xs)),
            "share_gt_180d":pct(sum(1 for x in xs if x>180),len(xs)),
            "share_gt_365d":pct(sum(1 for x in xs if x>365),len(xs)),
            "share_neg":pct(sum(1 for x in xs if x<0),len(xs))}

PHASE_RANK={"EARLY_PHASE1":0,"PHASE1":1,"PHASE2":2,"PHASE3":3,"PHASE4":4,"NA":5}
def parse(s):
    ps=s.get("protocolSection",{}); st=ps.get("statusModule",{})
    misc=(s.get("derivedSection",{}) or {}).get("miscInfoModule",{}) or {}
    track=misc.get("submissionTracking") or {}
    ov=ps.get("oversightModule",{}) or {}
    dm=ps.get("designModule",{}) or {}
    phases=dm.get("phases") or []
    locs=(ps.get("contactsLocationsModule",{}) or {}).get("locations") or []
    countries=[l.get("country") for l in locs if l.get("country")]
    ivs=(ps.get("armsInterventionsModule",{}) or {}).get("interventions") or []
    infos=track.get("submissionInfos") or []
    start,sp_=pd((st.get("startDateStruct") or {}).get("date"))
    pcd,pp=pd((st.get("primaryCompletionDateStruct") or {}).get("date"))
    r={
     "nct":ps["identificationModule"]["nctId"],
     "study_type":dm.get("studyType"),
     "sponsor":(ps.get("sponsorCollaboratorsModule",{}).get("leadSponsor",{}) or {}).get("class","MISSING"),
     "status":st.get("overallStatus","MISSING"),
     "phases":phases,
     "phase_highest":max(phases,key=lambda x:PHASE_RANK.get(x,-1)) if phases else "MISSING",
     "purpose":(dm.get("designInfo",{}) or {}).get("primaryPurpose"),
     "enroll":(dm.get("enrollmentInfo",{}) or {}).get("count"),
     "start":start,"start_partial":sp_,"pcd":pcd,"pcd_partial":pp,
     "rsub":pd(st.get("resultsFirstSubmitDate"))[0],
     "rqc":pd(st.get("resultsFirstSubmitQcDate"))[0],
     "rpost":pd((st.get("resultsFirstPostDateStruct") or {}).get("date"))[0],
     "mcp":pd(((track.get("firstMcpInfo") or {}).get("postDateStruct") or {}).get("date"))[0],
     "est":pd(track.get("estimatedResultsFirstSubmitDate"))[0],
     "fda_drug":ov.get("isFdaRegulatedDrug") is True,
     "fda_device":ov.get("isFdaRegulatedDevice") is True,
     "ppsd":ov.get("isPpsd") is True,
     "us_export":ov.get("isUsExport") is True,
     "us_site":any(c in US_TERR for c in countries),
     "us_site_strict":any(c=="United States" for c in countries),
     "n_countries":len(set(countries)),
     "iv_types":sorted({i.get("type") for i in ivs if i.get("type")}),
     "infos":infos,
     "mcp_release_max":max([i.get("mcpReleaseN") or 0 for i in infos],default=0),
     "delayed":st.get("delayedPosting") is True,
     "has_results":s.get("hasResults") is True,
     "version_holder":misc.get("versionHolder"),
    }
    r["fda"]=r["fda_drug"] or r["fda_device"]
    # ACT_LIKE tiers (42 CFR 11.22(b); IND/IDE not public)
    drug_act = r["fda_drug"] and not (phases and all(p in ("EARLY_PHASE1","PHASE1") for p in phases))
    drug_act_strict = r["fda_drug"] and any(p in ("PHASE2","PHASE3","PHASE4") for p in phases)
    device_act = (r["fda_device"] and r["purpose"]!="DEVICE_FEASIBILITY") or r["ppsd"]
    r["act_product"]=drug_act or device_act
    r["act_product_strict"]=drug_act_strict or device_act
    r["us_link"]=r["us_site"] or r["us_export"]
    r["fda_us"]=r["fda"] and r["us_site_strict"]
    r["act_like"]=r["act_product"] and r["us_link"]
    r["act_like_strict"]=r["act_product_strict"] and r["us_link"]
    return r

def share(rows, keyfn):
    c=defaultdict(Counter)
    for r in rows:
        k=keyfn(r); c[k]["n"]+=1
        if r["mcp"]: c[k]["mcp"]+=1
    return {k:{"n":v["n"],"mcp":v["mcp"],"pct":pct(v["mcp"],v["n"]),
               "wilson95":wilson(v["mcp"],v["n"])} for k,v in sorted(c.items(),key=lambda x:str(x[0]))}

def main():
    out={}
    posted=[parse(s) for s in fetch_months("ResultsFirstSubmitDate",2017,2025,
            "AREA[StudyType]INTERVENTIONAL AND ")]
    pend=[parse(s) for s in fetch_months("EstimatedResultsFirstSubmitDate",2020,2026)]
    out["snapshot_versionHolder"]=Counter(r["version_holder"] for r in posted).most_common(3)
    out["posted_submit2017_2025_n"]=len(posted)
    out["pending_est2020_2026_n"]=len(pend)
    print("posted",len(posted),"pending",len(pend),flush=True)

    # --- replication of broad-proxy ---
    elig=[r for r in posted if r["rsub"] and date(2020,1,1)<=r["rsub"]<=date(2024,12,31)
          and r["start"] and r["start"]>=CUT]
    repl=[r for r in elig if r["rpost"] and date(2018,1,1)<=r["rpost"]<=date(2024,12,31)]
    out["replication_broad_proxy"]={"n":len(repl),"mcp":sum(1 for r in repl if r["mcp"]),
        "pct":pct(sum(1 for r in repl if r["mcp"]),len(repl)),
        "broad_proxy":"7373/15527=47.49",
        "fda_us":share(repl,lambda r:"fda_us" if r["fda_us"] else "not"),
        "fda":share(repl,lambda r:"fda" if r["fda"] else "nonfda")}
    # submit-defined (no post truncation), by maturity
    for lab,rows in [("submit2020_2024",elig),
                     ("submit2020_2023_mature",[r for r in elig if r["rsub"].year<=2023]),
                     ("submit2024",[r for r in elig if r["rsub"].year==2024])]:
        out[lab]={"n":len(rows),"mcp":sum(1 for r in rows if r["mcp"]),
                  "pct":pct(sum(1 for r in rows if r["mcp"]),len(rows)),
                  "wilson95":wilson(sum(1 for r in rows if r["mcp"]),len(rows))}
    # era incl pre-2020 submit + 2025
    era=[r for r in posted if r["start"] and r["start"]>=CUT and r["rsub"]]
    out["by_submit_year_startge2017"]=share(era,lambda r:str(r["rsub"].year))
    out["by_submit_year_act_like"]=share([r for r in era if r["act_like"]],lambda r:str(r["rsub"].year))

    # --- headline cohort: submit 2020-2023 mature, start>=cut ---
    H=[r for r in elig if r["rsub"].year<=2023]
    out["headline_mature2020_2023"]={
      "tiers":{t:share(H,lambda r,t=t:"in" if r[t] else "out") for t in
               ["fda_us","act_like","act_like_strict","fda","us_site_strict"]},
      "fda_x_us":share(H,lambda r:f"fda={r['fda']},us={r['us_site_strict']}"),
      "fda_kind":share(H,lambda r:("both" if r["fda_drug"] and r["fda_device"] else
                    "drug" if r["fda_drug"] else "device" if r["fda_device"] else "neither")),
      "nonfda_detail":share([r for r in H if not r["fda"]],
                    lambda r:",".join(r["iv_types"][:2]) or "none"),
      "sponsor_all":share(H,lambda r:r["sponsor"]),
      "sponsor_act_like":share([r for r in H if r["act_like"]],lambda r:r["sponsor"]),
      "phase_highest_all":share(H,lambda r:r["phase_highest"]),
      "phase_highest_act_like":share([r for r in H if r["act_like"]],lambda r:r["phase_highest"]),
      "status_act_like":share([r for r in H if r["act_like"]],lambda r:r["status"]),
      "enroll_act_like":share([r for r in H if r["act_like"]],
                    lambda r:"missing" if r["enroll"] is None else
                    "1-9" if r["enroll"]<10 else "10-99" if r["enroll"]<100 else
                    "100-499" if r["enroll"]<500 else "500+"),
      "start_partial_share":pct(sum(1 for r in H if r["start_partial"]),len(H)),
      "pcd_partial_share":pct(sum(1 for r in H if r["pcd_partial"]),len(H)),
      "delayed_posting_n":sum(1 for r in H if r["delayed"]),
    }
    # sponsor conditioned: ACT_LIKE only + phase2/3/4 drug
    out["sponsor_act_like_phase234"]=share([r for r in H if r["act_like"] and
        r["phase_highest"] in ("PHASE2","PHASE3","PHASE4")],lambda r:r["sponsor"])

    # --- timing (mature cohort) ---
    def lags(rows):
        m=[r for r in rows if r["mcp"]]; nm=[r for r in rows if not r["mcp"]]
        def L(rs,a,b): return quant([(r[b]-r[a]).days for r in rs if r[a] and r[b]])
        return {
         "submit_to_mcp":L(m,"rsub","mcp"),
         "mcp_to_qcpost":L(m,"mcp","rpost"),
         "submit_to_qcpost_mcp":L(m,"rsub","rpost"),
         "submit_to_qcpost_nomcp":L(nm,"rsub","rpost"),
         "submit_to_qcsubmit_mcp":L(m,"rsub","rqc"),
         "submit_to_qcsubmit_nomcp":L(nm,"rsub","rqc"),
         "pcd_to_submit_mcp":L(m,"pcd","rsub"),
         "pcd_to_submit_nomcp":L(nm,"pcd","rsub"),
         "pcd_to_firstpublic_mcp":quant([(r["mcp"]-r["pcd"]).days for r in m if r["pcd"]]),
         "pcd_to_firstpublic_nomcp":L(nm,"pcd","rpost"),
         "pcd_to_qcpost_mcp":L(m,"pcd","rpost"),
         "pcd_to_qcpost_nomcp":L(nm,"pcd","rpost"),
         "pcd_to_submit_gt365_mcp":pct(sum(1 for r in m if r["pcd"] and (r["rsub"]-r["pcd"]).days>365),
                                       sum(1 for r in m if r["pcd"])),
         "pcd_to_submit_gt365_nomcp":pct(sum(1 for r in nm if r["pcd"] and (r["rsub"]-r["pcd"]).days>365),
                                         sum(1 for r in nm if r["pcd"])),
        }
    out["timing_mature_all"]=lags(H)
    out["timing_mature_act_like"]=lags([r for r in H if r["act_like"]])
    out["mcp_to_post_by_submit_year_act_like"]={y:quant([(r["rpost"]-r["mcp"]).days
        for r in H if r["act_like"] and r["mcp"] and r["rpost"] and str(r["rsub"].year)==y])
        for y in ["2020","2021","2022","2023"]}
    out["mcp_to_post_by_sponsor_act_like"]={sp:quant([(r["rpost"]-r["mcp"]).days
        for r in H if r["act_like"] and r["mcp"] and r["rpost"] and r["sponsor"]==sp])
        for sp in ["INDUSTRY","OTHER","NIH","FED"]}
    # anomalies
    an=Counter()
    for r in posted:
        if r["mcp"] and r["rsub"] and r["mcp"]<r["rsub"]: an["mcp_before_submit"]+=1
        if r["mcp"] and r["rpost"] and r["mcp"]>r["rpost"]: an["mcp_after_post"]+=1
        if r["mcp"] and r["rpost"] and r["mcp"]==r["rpost"]: an["mcp_eq_post"]+=1
        if r["mcp"] and not r["rpost"]: an["mcp_no_post"]+=1
        if r["mcp"] and not r["has_results"]: an["mcp_no_hasresults"]+=1
        if r["rqc"] and r["rsub"] and r["rqc"]<r["rsub"]: an["qcsubmit_before_submit"]+=1
        if r["infos"]: an["posted_with_submissionInfos"]+=1
    out["anomalies_posted2017_2025"]=dict(an)
    out["mcp_total_posted2017_2025"]=sum(1 for r in posted if r["mcp"])

    # --- pending pool ---
    P=[r for r in pend if r["study_type"]=="INTERVENTIONAL" and r["start"]
       and r["start"]>=CUT and r["est"] and r["est"]>=SUB0]
    def pend_share(rows,keyfn):
        c=defaultdict(Counter)
        for r in rows:
            k=keyfn(r); c[k]["n"]+=1
            if r["mcp_release_max"]>0: c[k]["mcpRelease_pos"]+=1
            if r["mcp"]: c[k]["firstMcp"]+=1
        return {k:{**dict(v),"mcpRelease_pos_pct":pct(v["mcpRelease_pos"],v["n"])}
                for k,v in sorted(c.items(),key=lambda x:str(x[0]))}
    out["pending"]={"n_interventional_startge2017_estge2020":len(P),
      "firstMcp_present":sum(1 for r in P if r["mcp"]),
      "by_tier":pend_share(P,lambda r:"act_like" if r["act_like"] else "not_act_like"),
      "by_fda":pend_share(P,lambda r:"fda" if r["fda"] else "nonfda"),
      "by_est_year":pend_share(P,lambda r:str(r["est"].year)),
      "mcpRelease_max_dist_top":Counter(r["mcp_release_max"] for r in P).most_common(12),
      "cycles_dist":Counter(min(len(r["infos"]),6) for r in P).most_common(),
    }
    # combined ever-MCP lower bound, mature submit/est 2020-2023, ACT_LIKE
    Pm=[r for r in P if r["est"].year<=2023 and r["act_like"]]
    Hm=[r for r in H if r["act_like"]]
    out["combined_act_like_mature"]={
      "posted_n":len(Hm),"posted_mcp":sum(1 for r in Hm if r["mcp"]),
      "pending_n":len(Pm),"pending_mcpRelease_pos":sum(1 for r in Pm if r["mcp_release_max"]>0),
      "combined_pct_if_mcpRelease_is_mcp":pct(
        sum(1 for r in Hm if r["mcp"])+sum(1 for r in Pm if r["mcp_release_max"]>0),
        len(Hm)+len(Pm)),
      "posted_only_pct":pct(sum(1 for r in Hm if r["mcp"]),len(Hm))}
    # handcheck sample: deterministic stride over sorted NCTs, 20 MCP + 20 non-MCP in headline ACT_LIKE cohort
    import random
    rng=random.Random(20261230)
    mcp_rows=sorted([r for r in Hm if r["mcp"]],key=lambda r:r["nct"])
    nom_rows=sorted([r for r in Hm if not r["mcp"]],key=lambda r:r["nct"])
    sample=rng.sample(mcp_rows,20)+rng.sample(nom_rows,20)
    with open("handcheck_sample.json","w") as f:
        json.dump([{"nct":r["nct"],"rsub":str(r["rsub"]),"mcp":str(r["mcp"]) if r["mcp"] else None,
                    "rqc":str(r["rqc"]) if r["rqc"] else None,"rpost":str(r["rpost"]),
                    "sponsor":r["sponsor"],"phase":r["phase_highest"]} for r in sample],f,indent=1)
    with open("aggregates.json","w") as f: json.dump(out,f,indent=1,default=str)
    # flat CSV of headline strata
    with open("strata.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["table","stratum","n","mcp","pct","wilson_lo","wilson_hi"])
        for tname in ["sponsor_act_like","phase_highest_act_like","status_act_like","enroll_act_like","fda_kind","fda_x_us"]:
            for k,v in out["headline_mature2020_2023"][tname].items():
                w.writerow([tname,k,v["n"],v["mcp"],v["pct"],
                            v["wilson95"][0] if v["wilson95"] else "",
                            v["wilson95"][1] if v["wilson95"] else ""])
        for k,v in out["by_submit_year_act_like"].items():
            w.writerow(["submit_year_act_like",k,v["n"],v["mcp"],v["pct"],
                        v["wilson95"][0],v["wilson95"][1]])
    print(json.dumps(out,indent=1,default=str))

if __name__=="__main__":
    main()
