#!/usr/bin/env python3
"""DMC field-validity census (ClinicalTrials.gov API v2). Aggregates only.
Usage: 01_fetch_and_analyze.py <output_dir>  (output dir must be scratch
outside the package tree; reproduce.sh enforces this). No row-level data,
NCT lists, or parsed-row cache are written. Yes / explicit No / Missing are
never pooled; No% denominator is Yes+No. History endpoint is unavailable via
public API (404/403, probed 2026-12-30, not bypassed); recency is a proxy.
Protocol-document validation aggregates in the committed summary.json are a
frozen 2026-12-30 coded sample (see README) and are NOT regenerated here.
"""
import urllib.request, urllib.parse, json, re, time, csv, collections, statistics, os, math, sys
from concurrent.futures import ThreadPoolExecutor

OUT = sys.argv[1] if len(sys.argv) > 1 else "results"; os.makedirs(OUT, exist_ok=True)
FIELDS = ("NCTId,Phase,LeadSponsorName,LeadSponsorClass,CollaboratorName,CollaboratorClass,"
          "StartDate,StudyFirstPostDate,LastUpdatePostDate,PrimaryCompletionDate,"
          "EnrollmentCount,EnrollmentType,DesignAllocation,DesignMasking,DesignWhoMasked,"
          "DesignInterventionModel,DesignPrimaryPurpose,PrimaryOutcomeMeasure,StdAge,"
          "OverallStatus,OversightModule,InterventionType,LocationCountry,IPDSharing,HasResults")
ADV_A = ("AREA[StudyType]INTERVENTIONAL AND (AREA[Phase]PHASE1 OR AREA[Phase]PHASE2 "
         "OR AREA[Phase]PHASE3 OR AREA[Phase]PHASE4) "
         "AND AREA[StartDate]RANGE[2008-01-01,2025-12-31]")
ADV_B = ("AREA[StudyType]INTERVENTIONAL AND AREA[Phase]NA "
         "AND AREA[StartDate]RANGE[2015-01-01,2024-12-31] "
         "AND AREA[EnrollmentCount]RANGE[500,MAX]")
LEX = re.compile(r"\b(death|mortality|survival|hospitali[sz]ation|myocardial infarction|"
                 r"stroke|major adverse|mace|mechanical ventilation|intubation|"
                 r"organ failure|icu admission)\b", re.I)
LEX_STRICT = re.compile(r"\b(death|mortality|overall survival)\b", re.I)
LEX_CARDIO = re.compile(r"\b(myocardial infarction|stroke|major adverse|mace|hospitali[sz]ation)\b", re.I)
LEX_SURV = re.compile(r"\bsurvival\b", re.I)

def fetch(adv, label):
    rows, token, total = [], None, None
    while True:
        p = {"format": "json", "pageSize": "1000", "countTotal": "true",
             "filter.advanced": adv, "fields": FIELDS}
        if token: p["pageToken"] = token
        url = "https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(p)
        for attempt in range(6):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "dmc-census/1.0"})
                with urllib.request.urlopen(req, timeout=90) as r: d = json.load(r)
                break
            except Exception as e:
                print(label, "retry", attempt, e, flush=True); time.sleep(4*(attempt+1))
        else: raise RuntimeError(f"fetch failed {label}")
        total = d.get("totalCount", total)
        rows.extend(parse(s) for s in d.get("studies", []))
        token = d.get("nextPageToken")
        print(f"{label} fetched {len(rows)}/{total}", flush=True)
        if not token: break
        time.sleep(0.15)
    return rows, total

def parse(s):
    ps = s.get("protocolSection", {})
    dm = ps.get("designModule", {}); st = ps.get("statusModule", {})
    ov = ps.get("oversightModule", None)
    has = None if (ov is None or "oversightHasDmc" not in ov) else bool(ov["oversightHasDmc"])
    outcomes = [o.get("measure", "") for o in ps.get("outcomesModule", {}).get("primaryOutcomes", [])]
    locs = ps.get("contactsLocationsModule", {}).get("locations", []) or []
    countries = {l.get("country") for l in locs if l.get("country")}
    start = (st.get("startDateStruct") or {}).get("date", "")
    sc = ps.get("sponsorCollaboratorsModule", {})
    lead = sc.get("leadSponsor") or {}
    collabs = sc.get("collaborators") or []
    di = dm.get("designInfo") or {}
    mi = di.get("maskingInfo") or {}
    ipd = ps.get("ipdSharingStatementModule") or {}
    def yr(x): return int(x[:4]) if x and x[:4].isdigit() else None
    return {
        "nct": ps.get("identificationModule", {}).get("nctId"),
        "phases": dm.get("phases") or [],
        "phase_key": "+".join(dm.get("phases") or []) or "MISSING",
        "sponsor": lead.get("class") or "MISSING",
        "sponsor_name": lead.get("name") or "MISSING",
        "collab_classes": sorted({c.get("class") for c in collabs if c.get("class")}),
        "year": yr(start),
        "first_post_year": yr((st.get("studyFirstPostDateStruct") or {}).get("date", "")),
        "last_update_year": yr((st.get("lastUpdatePostDateStruct") or {}).get("date", "")),
        "enroll": (dm.get("enrollmentInfo") or {}).get("count"),
        "enroll_type": (dm.get("enrollmentInfo") or {}).get("type"),
        "alloc": di.get("allocation"), "masking": mi.get("masking"),
        "who_masked": mi.get("whoMasked") or [],
        "interv_model": di.get("interventionModel"), "purpose": di.get("primaryPurpose"),
        "status": st.get("overallStatus"), "has_dmc": has,
        "ov_present": ov is not None,
        "fda_drug": (ov or {}).get("isFdaRegulatedDrug"),
        "fda_device": (ov or {}).get("isFdaRegulatedDevice"),
        "mort_lex": any(LEX.search(o) for o in outcomes),
        "strict_os": any(LEX_STRICT.search(o) for o in outcomes),
        "cardio_lex": any(LEX_CARDIO.search(o) for o in outcomes),
        "surv_lex": any(LEX_SURV.search(o) for o in outcomes),
        "n_primary_outcomes": len(outcomes),
        "std_ages": ps.get("eligibilityModule", {}).get("stdAges") or [],
        "interv_types": sorted({i.get("type") for i in ps.get("armsInterventionsModule", {}).get("interventions", []) if i.get("type")}),
        "n_sites": len(locs), "us_site": "United States" in countries,
        "ipd": ipd.get("ipdSharing"), "has_results": bool(s.get("hasResults")),
    }

def wilson(k, n):
    if not n: return None
    z = 1.959964; p = k/n; den = 1+z*z/n
    c = (p+z*z/(2*n))/den; h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return [round(100*max(0, c-h), 2), round(100*min(1, c+h), 2)]

def summ(rows, label=""):
    n = len(rows); yes = sum(r["has_dmc"] is True for r in rows)
    no = sum(r["has_dmc"] is False for r in rows); miss = n-yes-no
    return {"stratum": label, "n": n, "yes": yes, "no": no, "missing": miss,
            "no_pct_nonmissing": round(100*no/(yes+no), 2) if yes+no else None,
            "no_ci95": wilson(no, yes+no),
            "no_pct_all": round(100*no/n, 2) if n else None,
            "missing_pct": round(100*miss/n, 2) if n else None,
            "yes_pct_nonmissing": round(100*yes/(yes+no), 2) if yes+no else None}

def grad(base, keyfn, min_n=0):
    g = collections.defaultdict(list)
    for r in base: g[keyfn(r)].append(r)
    return {str(k): summ(v, str(k)) for k, v in sorted(g.items(), key=lambda x: str(x[0]))
            if len(v) >= min_n}

def era(r):
    y = r["year"] or 0
    return ("2008-10" if y <= 2010 else "2011-14" if y <= 2014 else "2015-17" if y <= 2017
            else "2018-20" if y <= 2020 else "2021-24" if y <= 2024 else "2025")
def sizebin(r):
    e = r["enroll"] or 0
    return ("<100" if e < 100 else "100-299" if e < 300 else "300-499" if e < 500
            else "500-999" if e < 1000 else "1000-2999" if e < 3000 else ">=3000")

def main():
    chunks = [(f"A{y0}-{y1}", ADV_A.replace("RANGE[2008-01-01,2025-12-31]",
               f"RANGE[{y0}-01-01,{y1}-12-31]"))
              for y0, y1 in [(2008,2010),(2011,2013),(2014,2016),(2017,2019),(2020,2022),(2023,2025)]]
    chunks.append(("B", ADV_B))
    with ThreadPoolExecutor(max_workers=7) as ex:
        results = list(ex.map(lambda c: fetch(c[1], c[0]), chunks))
    A = [r for rows, _ in results[:6] for r in rows]; totalA = sum(t for _, t in results[:6])
    B, totalB = results[6]
    assert len(A) == totalA and len(B) == totalB, (len(A), totalA, len(B), totalB)
    assert len({r["nct"] for r in A}) == len(A) and len({r["nct"] for r in B}) == len(B)
    rnd = lambda r: r["alloc"] == "RANDOMIZED"
    p3 = lambda r: "PHASE3" in r["phases"]
    enr = lambda r, x: (r["enroll"] or 0) >= x
    rep = [r for r in A if 2015 <= (r["year"] or 0) <= 2024]
    hra = lambda rows: [r for r in rows if rnd(r) and p3(r) and enr(r, 500) and r["mort_lex"]]
    HRA = hra(rep); HRA_all = hra(A)
    excl = lambda rows, classes: [r for r in rows if r["sponsor"] not in classes]
    out = {"snapshot_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "filter_A": ADV_A, "filter_B": ADV_B,
           "fetched_A": len(A), "totalCount_A": totalA, "fetched_B": len(B), "totalCount_B": totalB,
           "unique_A": len({r["nct"] for r in A}), "unique_B": len({r["nct"] for r in B})}
    strata = {
        "A_all_2008-25": A, "A_rep_2015-24": rep, "A_rep_randomized": [r for r in rep if rnd(r)],
        "HR-A_rep": HRA, "HR-A_all_2008-25": HRA_all,
        "HR-A_excl_NIH_NETWORK": excl(HRA, {"NIH", "NETWORK"}),
        "HR-A_excl_NIHonly": excl(HRA, {"NIH"}),
        "HR-A_excl_NCIonly": [r for r in HRA if "National Cancer Institute" not in r["sponsor_name"]],
        "HR-strictOS": [r for r in HRA if r["strict_os"]],
        "HR-strictOS_excl_NIH_NETWORK": excl([r for r in HRA if r["strict_os"]], {"NIH", "NETWORK"}),
        "HR-cardio": [r for r in HRA if r["cardio_lex"]],
        "HR-cardio_excl_NIH_NETWORK": excl([r for r in HRA if r["cardio_lex"]], {"NIH", "NETWORK"}),
        "HR-strictOS_or_cardio_excl_NIH_NETWORK": excl([r for r in HRA if r["strict_os"] or r["cardio_lex"]], {"NIH", "NETWORK"}),
        "HR-PFSonly_surv_not_strict_not_cardio": [r for r in HRA if r["surv_lex"] and not r["strict_os"] and not r["cardio_lex"]],
        "HR-PFSonly_excl_NIH_NETWORK": excl([r for r in HRA if r["surv_lex"] and not r["strict_os"] and not r["cardio_lex"]], {"NIH", "NETWORK"}),
        "HR-B_randP3_enr>=1000": [r for r in rep if rnd(r) and p3(r) and enr(r, 1000)],
        "HR-C_randP3_enr>=500": [r for r in rep if rnd(r) and p3(r) and enr(r, 500)],
        "HR-blind": [r for r in HRA if r["masking"] in ("SINGLE", "DOUBLE", "TRIPLE", "QUADRUPLE")],
        "HR-blind_excl_NIH_NETWORK": excl([r for r in HRA if r["masking"] in ("SINGLE", "DOUBLE", "TRIPLE", "QUADRUPLE")], {"NIH", "NETWORK"}),
        "HR-FDA_drug": [r for r in HRA if r["fda_drug"] is True],
        "HR-multi>=10sites": [r for r in HRA if r["n_sites"] >= 10],
        "HR-multi>=50sites": [r for r in HRA if r["n_sites"] >= 50],
        "HR-multi>=50_excl_NIH_NETWORK": excl([r for r in HRA if r["n_sites"] >= 50], {"NIH", "NETWORK"}),
        "HR-child_randP23_enr>=500": [r for r in rep if rnd(r) and ("PHASE2" in r["phases"] or p3(r)) and "CHILD" in r["std_ages"] and enr(r, 500)],
        "HR-A_USsite": [r for r in HRA if r["us_site"]],
        "HR-A_noUSsite": [r for r in HRA if not r["us_site"]],
        "HR-A_excl_withdrawn_terminated": [r for r in HRA if r["status"] not in ("WITHDRAWN", "TERMINATED")],
        "HR-A_completed_with_results": [r for r in HRA if r["status"] == "COMPLETED" and r["has_results"]],
        "HR-A_hardest_masked>=1000>=50sites_exclNIHNET": [r for r in excl(HRA, {"NIH", "NETWORK"})
            if r["masking"] in ("DOUBLE", "TRIPLE", "QUADRUPLE") and enr(r, 1000) and r["n_sites"] >= 50],
        "LOW_randP2only_enr<100_nomort": [r for r in rep if rnd(r) and r["phases"] == ["PHASE2"]
            and (r["enroll"] or 10**9) < 100 and not r["mort_lex"]],
        "B_NA_enr>=500_all": B,
        "HR-NA_rand_enr>=500_lex": [r for r in B if rnd(r) and enr(r, 500) and r["mort_lex"]],
        "HR-NA_rand_enr>=500_anyoutcome": [r for r in B if rnd(r) and enr(r, 500)],
    }
    out["strata"] = {k: summ(v, k) for k, v in strata.items()}
    # gradients
    out["HRA_by_sponsor"] = grad(HRA, lambda r: r["sponsor"])
    out["HRA_by_era_all"] = grad(HRA_all, era)
    out["HRA_by_phasekey"] = grad(HRA, lambda r: r["phase_key"])
    out["HRA_by_masking"] = grad(HRA, lambda r: r["masking"] or "MISSING")
    out["HRA_by_size"] = grad(HRA, sizebin)
    out["HRA_by_status"] = grad(HRA, lambda r: r["status"] or "MISSING")
    out["HRA_by_enrolltype"] = grad(HRA, lambda r: r["enroll_type"] or "MISSING")
    out["HRA_sponsor_x_era"] = {f"{s}|{e}": summ([r for r in HRA_all if r["sponsor"] == s and era(r) == e], f"{s}|{e}")
        for s in ("INDUSTRY", "OTHER", "NIH", "NETWORK", "FED")
        for e in ("2008-10", "2011-14", "2015-17", "2018-20", "2021-24", "2025")}
    # intervention type: any-type (multi-count disclosed)
    def by_interv(rows):
        types = sorted({t for r in rows for t in r["interv_types"]})
        return {t: summ([r for r in rows if t in r["interv_types"]], t) for t in types}
    out["HRA_by_intervention_anytype"] = by_interv(HRA)
    out["HRA_exclNIHNET_by_intervention_anytype"] = by_interv(strata["HR-A_excl_NIH_NETWORK"])
    out["rep_by_intervention_anytype"] = by_interv(rep)
    out["HRNA_by_intervention_anytype"] = by_interv(strata["HR-NA_rand_enr>=500_lex"])
    out["HRNA_by_sponsor"] = grad(strata["HR-NA_rand_enr>=500_lex"], lambda r: r["sponsor"])
    # sponsor class / phase / era on rep + randomized P3 gradients (K8)
    out["rep_by_sponsor"] = grad(rep, lambda r: r["sponsor"])
    out["rep_by_phasekey"] = grad(rep, lambda r: r["phase_key"])
    out["A_by_era"] = grad(A, era)
    out["A_by_sponsor_x_era"] = {f"{s}|{e}": summ([r for r in A if r["sponsor"] == s and era(r) == e], f"{s}|{e}")
        for s in ("INDUSTRY", "OTHER", "NIH", "NETWORK", "FED")
        for e in ("2008-10", "2011-14", "2015-17", "2018-20", "2021-24", "2025")}
    rp3 = [r for r in rep if rnd(r) and p3(r)]
    out["randP3_rep_by_size"] = grad(rp3, sizebin)
    out["randP3_rep_by_sponsor"] = grad(rp3, lambda r: r["sponsor"])
    out["randP3_rep_by_era_all"] = grad([r for r in A if rnd(r) and p3(r)], era)
    # NIH institutes / NETWORK names
    nih_p3 = [r for r in rep if r["sponsor"] == "NIH" and p3(r)]
    nih_all = [r for r in rep if r["sponsor"] == "NIH"]
    out["NIH_P3_rep"] = summ(nih_p3, "NIH_P3_rep")
    out["NIH_P3_by_institute"] = grad(nih_p3, lambda r: r["sponsor_name"])
    out["NIH_allphases_by_institute_min20"] = grad(nih_all, lambda r: r["sponsor_name"], min_n=20)
    out["NCI_P3_by_era_all"] = grad([r for r in A if "National Cancer Institute" in r["sponsor_name"] and p3(r)], era)
    out["otherNIH_P3_rep"] = summ([r for r in nih_p3 if "National Cancer Institute" not in r["sponsor_name"]], "otherNIH_P3")
    net_p3 = [r for r in rep if r["sponsor"] == "NETWORK" and p3(r)]
    out["NETWORK_P3_rep"] = summ(net_p3, "NETWORK_P3_rep")
    out["NETWORK_P3_by_name_min5"] = grad(net_p3, lambda r: r["sponsor_name"], min_n=5)
    out["NETWORK_all_by_era"] = grad([r for r in A if r["sponsor"] == "NETWORK"], era)
    out["FED_P3_rep"] = summ([r for r in rep if r["sponsor"] == "FED" and p3(r)], "FED_P3")
    # attribution + collaborator check
    hra_no = [r for r in HRA if r["has_dmc"] is False]
    out["attribution_HRA_no"] = {
        "n_no": len(hra_no),
        "nih_or_network_lead": sum(r["sponsor"] in ("NIH", "NETWORK") for r in hra_no),
        "nci_lead": sum("National Cancer Institute" in r["sponsor_name"] for r in hra_no),
        "collab_nih_or_network_any_lead": sum(bool(set(r["collab_classes"]) & {"NIH", "NETWORK"}) for r in hra_no),
        "excl_lead_nihnet_but_collab_nihnet": sum(r["sponsor"] not in ("NIH", "NETWORK")
            and bool(set(r["collab_classes"]) & {"NIH", "NETWORK"}) for r in hra_no)}
    collab_subset = [r for r in excl(HRA, {"NIH", "NETWORK"})
                     if set(r["collab_classes"]) & {"NIH", "NETWORK"}]
    out["HRA_excl_leadNIHNET_with_collabNIHNET"] = summ(collab_subset, "collab")
    out["HRA_excl_leadNIHNET_no_collabNIHNET"] = summ(
        [r for r in excl(HRA, {"NIH", "NETWORK"}) if not (set(r["collab_classes"]) & {"NIH", "NETWORK"})], "nocollab")
    # K9 concentration in residual No
    resid_no = [r for r in strata["HR-A_excl_NIH_NETWORK"] if r["has_dmc"] is False]
    def shares(rows, keyfn):
        c = collections.Counter()
        for r in rows:
            for k in keyfn(r): c[k] += 1
        return {k: {"count": v, "share_pct_of_resid_no": round(100*v/len(rows), 1) if rows else None}
                for k, v in c.most_common()}
    out["residual_no_concentration"] = {
        "n_resid_no": len(resid_no),
        "by_intervention_anytype": shares(resid_no, lambda r: r["interv_types"] or ["NONE_LISTED"]),
        "by_sponsor_class": shares(resid_no, lambda r: [r["sponsor"]]),
        "top_sponsor_names": dict(list(shares(resid_no, lambda r: [r["sponsor_name"]]).items())[:10]),
        "no_us_site": sum(not r["us_site"] for r in resid_no),
        "open_label": sum(r["masking"] == "NONE" for r in resid_no),
        "median_enroll": statistics.median([r["enroll"] for r in resid_no if r["enroll"]]) if resid_no else None,
        "median_sites": statistics.median([r["n_sites"] for r in resid_no]) if resid_no else None}
    hra_yes = [r for r in HRA if r["has_dmc"] is True]
    out["HRA_yes_profile"] = {"median_enroll": statistics.median([r["enroll"] for r in hra_yes if r["enroll"]]),
        "median_sites": statistics.median([r["n_sites"] for r in hra_yes]),
        "pct_us": round(100*sum(r["us_site"] for r in hra_yes)/len(hra_yes), 1)}
    out["HRA_no_profile"] = {"median_enroll": statistics.median([r["enroll"] for r in hra_no if r["enroll"]]),
        "median_sites": statistics.median([r["n_sites"] for r in hra_no]),
        "pct_us": round(100*sum(r["us_site"] for r in hra_no)/len(hra_no), 1)}
    # comparator-field missingness
    FIELDS_CMP = {
        "oversightHasDmc": lambda r: r["has_dmc"] is None,
        "isFdaRegulatedDrug": lambda r: r["fda_drug"] is None,
        "isFdaRegulatedDevice": lambda r: r["fda_device"] is None,
        "allocation": lambda r: r["alloc"] is None,
        "masking": lambda r: r["masking"] is None,
        "whoMasked_empty": lambda r: len(r["who_masked"]) == 0,
        "interventionModel": lambda r: r["interv_model"] is None,
        "primaryPurpose": lambda r: r["purpose"] is None,
        "enrollmentCount": lambda r: r["enroll"] is None,
        "enrollmentType": lambda r: r["enroll_type"] is None,
        "primaryOutcome_absent": lambda r: r["n_primary_outcomes"] == 0,
        "ipdSharing": lambda r: r["ipd"] is None,
        "oversightModule_absent": lambda r: not r["ov_present"],
    }
    def cmp_missing(rows):
        return {k: {"n": len(rows), "missing": sum(f(r) for r in rows),
                    "missing_pct": round(100*sum(f(r) for r in rows)/len(rows), 2) if rows else None}
                for k, f in FIELDS_CMP.items()}
    out["comparator_missing_rep_all"] = cmp_missing(rep)
    out["comparator_missing_HRA"] = cmp_missing(HRA)
    out["comparator_missing_rep_by_sponsor"] = {s: cmp_missing([r for r in rep if r["sponsor"] == s])
        for s in ("INDUSTRY", "OTHER", "NIH", "NETWORK", "FED")}
    nci_p3 = [r for r in nih_p3 if "National Cancer Institute" in r["sponsor_name"]]
    out["comparator_missing_NCI_P3"] = cmp_missing(nci_p3)
    out["comparator_missing_otherNIH_P3"] = cmp_missing([r for r in nih_p3 if "National Cancer Institute" not in r["sponsor_name"]])
    out["comparator_missing_INDUSTRY_P3"] = cmp_missing([r for r in rep if r["sponsor"] == "INDUSTRY" and p3(r)])
    out["comparator_missing_OTHER_P3"] = cmp_missing([r for r in rep if r["sponsor"] == "OTHER" and p3(r)])
    out["comparator_missing_by_era"] = {e: cmp_missing([r for r in A if era(r) == e])
        for e in ("2008-10", "2011-14", "2015-17", "2018-20", "2021-24", "2025")}
    # partial oversight module
    def module_profile(rows, label):
        n = len(rows)
        return {"label": label, "n": n,
            "module_absent": sum(not r["ov_present"] for r in rows),
            "module_present_dmc_absent": sum(r["ov_present"] and r["has_dmc"] is None for r in rows),
            "dmc_yes": sum(r["has_dmc"] is True for r in rows),
            "dmc_no": sum(r["has_dmc"] is False for r in rows),
            "dmc_present_fda_drug_absent": sum(r["has_dmc"] is not None and r["fda_drug"] is None for r in rows),
            "dmc_absent_fda_drug_present": sum(r["has_dmc"] is None and r["fda_drug"] is not None for r in rows)}
    out["module_profile"] = {
        "rep_all": module_profile(rep, "rep_all"), "HRA": module_profile(HRA, "HRA"),
        "NCI_P3": module_profile(nci_p3, "NCI_P3"),
        **{f"rep_{s}": module_profile([r for r in rep if r["sponsor"] == s], s)
           for s in ("INDUSTRY", "OTHER", "NIH", "NETWORK", "FED")}}
    # plausibility floor/ceiling
    out["plausibility"] = {
        "tiny_enr<50_rep": summ([r for r in rep if (r["enroll"] or 10**9) < 50], "tiny"),
        "single_site_rep": summ([r for r in rep if r["n_sites"] <= 1], "single"),
        "enr>=3000_sites>=50_rep": summ([r for r in rep if enr(r, 3000) and r["n_sites"] >= 50], "huge"),
        "randP3_enr>=3000_masked_rep": summ([r for r in rp3 if enr(r, 3000)
            and r["masking"] in ("DOUBLE", "TRIPLE", "QUADRUPLE")], "huge_masked")}
    # recency / maturity proxy (NOT history)
    def recency(rows, label):
        lu = [r["last_update_year"] for r in rows if r["last_update_year"]]
        lag = [r["first_post_year"]-r["year"] for r in rows if r["first_post_year"] and r["year"]]
        return {"label": label, "n": len(rows),
                "median_last_update_year": statistics.median(lu) if lu else None,
                "pct_updated_2024plus": round(100*sum(y >= 2024 for y in lu)/len(lu), 1) if lu else None,
                "median_firstpost_minus_start_years": statistics.median(lag) if lag else None,
                "pct_retrospective_firstpost_after_start": round(100*sum(x > 0 for x in lag)/len(lag), 1) if lag else None}
    out["recency_proxy_HRA_by_dmc"] = {
        "yes": recency(hra_yes, "yes"), "no": recency(hra_no, "no"),
        "missing": recency([r for r in HRA if r["has_dmc"] is None], "missing"),
        "nci_p3_no": recency([r for r in nci_p3 if r["has_dmc"] is False], "nci_no")}
    out["history_endpoint_probe"] = {
        "v2_history": "404 Not Found (probed 2026-12-30, exemplar NCT02506153 from b2 report)",
        "internal_history": "403 Forbidden (not bypassed)",
        "consequence": "field-change trajectories unavailable via public API; recency proxy only"}

    # --- post-hoc decomposition (labelled post-hoc in README): name/class, NCTN, residual
    resid = strata["HR-A_excl_NIH_NETWORK"]; resid_no2 = [r for r in resid if r["has_dmc"] is False]
    GROUPS = ["Alliance for Clinical Trials in Oncology","SWOG","ECOG-ACRIN","NRG Oncology",
              "Children's Oncology Group","Canadian Cancer Trials Group"]
    def group_of(r):
        for g in GROUPS:
            if g.lower() in r["sponsor_name"].lower(): return g
        return None
    out["extra"] = {
      "NCI_name_P3_rep_by_class": grad([r for r in rep if "National Cancer Institute" in r["sponsor_name"] and p3(r)], lambda r: r["sponsor"]),
      "NCTN_groups_P3_rep": {g: summ([r for r in rep if p3(r) and group_of(r)==g], g) for g in GROUPS},
      "HRA_NCTN_name_any_class": summ([r for r in HRA if group_of(r)], "nctn"),
      "HRA_excl_NCIname_NCTNname": summ([r for r in HRA if "National Cancer Institute" not in r["sponsor_name"] and not group_of(r)], "excl_nci_nctn"),
      "resid_by_status": grad(resid, lambda r: r["status"] or "MISSING"),
      "resid_by_sitebin": grad(resid, lambda r: "0-1" if r["n_sites"]<=1 else "2-9" if r["n_sites"]<10 else "10-49" if r["n_sites"]<50 else ">=50"),
      "resid_completed_with_results": summ([r for r in resid if r["status"]=="COMPLETED" and r["has_results"]], "comp_results"),
      "resid_no_profile": {"n": len(resid_no2), "sites_le1": sum(r["n_sites"]<=1 for r in resid_no2),
        "no_us": sum(not r["us_site"] for r in resid_no2),
        "status": dict(collections.Counter(r["status"] for r in resid_no2)),
        "enroll_type": dict(collections.Counter(r["enroll_type"] for r in resid_no2))},
    }
    with open(os.path.join(OUT, "aggregates.json"), "w") as f: json.dump(out, f, indent=1)
    # flat tables.csv: every summ-shaped dict
    rows_csv = []
    def collect(prefix, obj):
        if isinstance(obj, dict):
            if "no_pct_nonmissing" in obj and "n" in obj:
                rows_csv.append({"table": prefix, **{k: obj.get(k) for k in
                    ("stratum", "n", "yes", "no", "missing", "no_pct_nonmissing", "no_pct_all", "missing_pct")},
                    "no_ci_lo": (obj.get("no_ci95") or [None])[0], "no_ci_hi": (obj.get("no_ci95") or [None, None])[1]})
            else:
                for k, v in obj.items(): collect(f"{prefix}.{k}", v)
    collect("root", out)
    with open(os.path.join(OUT, "tables.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_csv[0].keys())); w.writeheader(); w.writerows(rows_csv)
    print(json.dumps({k: out[k] for k in ("snapshot_utc", "fetched_A", "totalCount_A", "fetched_B", "totalCount_B")}, indent=1))
    for k in ("HR-A_rep", "HR-A_excl_NIH_NETWORK", "HR-strictOS_or_cardio_excl_NIH_NETWORK",
              "HR-blind_excl_NIH_NETWORK", "HR-NA_rand_enr>=500_lex", "LOW_randP2only_enr<100_nomort"):
        print(k, out["strata"][k])
    print("NIH_P3", out["NIH_P3_rep"], "otherNIH", out["otherNIH_P3_rep"], "NETWORK_P3", out["NETWORK_P3_rep"])
    print("NIH institutes P3:", json.dumps(out["NIH_P3_by_institute"], indent=1))

if __name__ == "__main__": main()
