"""Full tier census of NOT_POSTED outcome shells inside posted CT.gov results.
Universe: interventional trials with posted results (API v2). Aggregates only:
prints counters, never trial IDs. Freeze for headline numbers: 2026-12-30.
Legs: A anticipated date future (>=2026-12) | B anticipated date past |
C no date, trial not completed/terminated | D no date, completed, results >=2024 |
E no date, completed, results pre-2024 (stale undocumented) |
F no date, terminated, results pre-2024. D2 = terminated recent.
"""
import collections, hashlib, json, os, re, requests

B = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ",".join(["NCTId", "LeadSponsorClass", "OverallStatus", "Phase",
    "ResultsFirstPostDate", "CompletionDate", "OutcomeMeasureType",
    "OutcomeMeasureReportingStatus", "OutcomeMeasureAnticipatedPostingDate"])

def era(rfp):
    y = rfp[:4]
    return "<=2018" if y <= "2018" else "2019-21" if y <= "2021" else \
           "2022-23" if y <= "2023" else "2024-25" if y <= "2025" else "2026"

def leg(status, rfp, ap):
    if ap and ap >= "2026-12": return "A_future_due"
    if ap: return "B_past_due_date"
    if status not in ("COMPLETED", "TERMINATED"): return "C_nodate_notcompleted"
    if status == "COMPLETED" and rfp >= "2024": return "D_nodate_completed_recent"
    if status == "COMPLETED": return "E_nodate_completed_stale"
    if rfp >= "2024": return "D2_nodate_terminated_recent"
    return "F_nodate_terminated_stale"

def main():
    C = collections.Counter(); tok = None; stale_pool_hashes = []
    while True:
        p = {"format": "json", "pageSize": 1000, "countTotal": "true",
             "filter.advanced": "AREA[HasResults]true AND AREA[StudyType]INTERVENTIONAL",
             "fields": FIELDS}
        if tok: p["pageToken"] = tok
        d = requests.get(B, params=p, timeout=180).json()
        for s in d["studies"]:
            pr = s.get("protocolSection", {}); st = pr.get("statusModule", {})
            sp = (pr.get("sponsorCollaboratorsModule", {}).get("leadSponsor") or {}).get("class") or "MISSING"
            status = st.get("overallStatus") or "MISSING"
            rfp = (st.get("resultsFirstPostDateStruct") or {}).get("date", "") or ""
            comp = (st.get("completionDateStruct") or {}).get("date", "") or ""
            phases = (pr.get("designModule", {}) or {}).get("phases") or []
            ph = next((x for x in ["PHASE4", "PHASE3", "PHASE2", "PHASE1"] if x in phases),
                      "OTHER_PHASE" if phases else "NA")
            e = era(rfp) if rfp else "NO_RFP"
            C["trials"] += 1
            for k, v in [("era", e), ("sp", sp), ("phase", ph), ("status", status)]:
                C[f"trials_{k}_{v}"] += 1
            oms = s.get("resultsSection", {}).get("outcomeMeasuresModule", {}).get("outcomeMeasures", []) or []
            seen = set()
            for idx, o in enumerate(oms):
                t = o.get("type") or "MISSING"; rs = o.get("reportingStatus") or "MISSING"
                C[f"out_{t}"] += 1; C[f"out_{t}_{rs}"] += 1
                for k, v in [("era", e), ("sp", sp), ("phase", ph), ("status", status)]:
                    C[f"out_{t}_{k}_{v}"] += 1
                if rs == "NOT_POSTED":
                    seen.add(t); lg = leg(status, rfp, o.get("anticipatedPostingDate") or "")
                    C[f"np_{t}_leg_{lg}"] += 1
                    for k, v in [("era", e), ("sp", sp), ("phase", ph), ("status", status)]:
                        C[f"np_{t}_{k}_{v}"] += 1
                    if t == "SECONDARY" and lg == "E_nodate_completed_stale":
                        C[f"E_compyear_{comp[:4]}"] += 1
                    if t == "SECONDARY" and status == "COMPLETED" and rfp < "2024":
                        nct = pr.get("identificationModule", {}).get("nctId", "")
                        stale_pool_hashes.append(hashlib.sha256(f"{nct}:{idx}".encode()).hexdigest())
            for t in seen:
                C[f"trial_np_{t}"] += 1
            if seen: C["trial_np_ANY"] += 1
        tok = d.get("nextPageToken")
        if not tok: break
    out = os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
    payload = json.dumps(dict(sorted(C.items())), indent=1)
    if out:
        with open(os.path.join(out, "census_counters.json"), "w") as f: f.write(payload + "\n")
    print(payload)
    print("stale_secondary_np_pool", len(stale_pool_hashes),
          "hand_sample = first 160 by sha256(NCT:outcome_index) sort")

if __name__ == "__main__":
    main()
