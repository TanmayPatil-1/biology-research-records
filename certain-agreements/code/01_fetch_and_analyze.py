#!/usr/bin/env python3
"""Certain Agreements census: sponsor restrictions on PI publication rights.

Kill criteria (pre-stated by scout, before census):
 (a) restrictive <10% AND OTHER <25% of restrictions -> kill
 (b) certainAgreement missing >40% of eligible -> kill
 (c) >=90% of hand-coded OTHER are plain <=90d embargoes -> downgrade/kill
 (d) sponsor gradient <5pp and era flat -> kill
Aggregates only. No contact info fetched. Snapshot date printed.
"""
import json, re, sys, urllib.parse, urllib.request, collections, csv, pathlib, datetime

BASE = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ",".join(["NCTId","StudyType","LeadSponsorClass","ResultsFirstPostDate","Phase",
 "EnrollmentCount","AgreementPISponsorEmployee","AgreementRestrictiveAgreement",
 "AgreementRestrictionType","AgreementOtherDetails"])
OUT = pathlib.Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)

def fetch_all():
    studies, token, total = [], None, None
    while True:
        params = {"filter.advanced":"AREA[HasResults]true","pageSize":1000,"format":"json",
                  "countTotal":"true","fields":FIELDS}
        if token: params["pageToken"] = token
        url = BASE + "?" + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        total = d.get("totalCount", total)
        studies.extend(d.get("studies", []))
        token = d.get("nextPageToken")
        print(f"fetched {len(studies)}/{total}", flush=True)
        if not token: break
    assert len(studies) == total, (len(studies), total)
    ncts = [s["protocolSection"]["identificationModule"]["nctId"] for s in studies]
    assert len(set(ncts)) == len(ncts), "duplicate NCTs"
    return studies, total

def get(s, *path):
    x = s
    for p in path:
        if not isinstance(x, dict): return None
        x = x.get(p)
    return x

OTHER_PATTERNS = {
 "multi_site_first": r"multi.?cent|multicent|multi.?site|consortium|primary publication|first publication|joint publication|coordinat.*publication",
 "sponsor_consent_approval": r"consent|approval|approve|permission|authoriz|written agreement of (the )?sponsor",
 "content_change_right": r"modify|amend|change|delete|remove.*(content|information|material)|sponsor.*(comment|review).*incorporat",
 "confidential_removal": r"confidential|proprietary|trade secret",
 "embargo_days_mentioned": r"\b\d{1,3}\s*(day|days)\b",
 "embargo_months_mentioned": r"\b\d{1,2}\s*(month|months)\b",
 "publication_committee": r"publication committee|publications committee|steering committee",
 "delay_until": r"until|delay|defer|postpone|embargo",
}

def main():
    snapshot = datetime.datetime.now(datetime.timezone.utc).isoformat()
    studies, total = fetch_all()
    rows = []
    for s in studies:
        p = s.get("protocolSection", {}); r = s.get("resultsSection", {})
        ca = get(r, "moreInfoModule", "certainAgreement") or {}
        date = get(p, "statusModule", "resultsFirstPostDateStruct", "date") or ""
        rows.append({
            "nct": get(p, "identificationModule", "nctId"),
            "study_type": get(p, "designModule", "studyType"),
            "sponsor_class": get(p, "sponsorCollaboratorsModule", "leadSponsor", "class"),
            "results_date": date, "results_year": int(date[:4]) if date[:4].isdigit() else None,
            "phases": get(p, "designModule", "phases") or [],
            "enrollment": get(p, "designModule", "enrollmentInfo", "count"),
            "pi_employee": ca.get("piSponsorEmployee"),
            "restrictive": ca.get("restrictiveAgreement"),
            "restriction_type": ca.get("restrictionType"),
            "other_details": ca.get("otherDetails") or "",
            "ca_present": bool(ca),
        })
    # Primary denominator
    elig = [x for x in rows if x["study_type"]=="INTERVENTIONAL" and x["results_year"] and 2018 <= x["results_year"] <= 2024]
    denom = [x for x in elig if x["pi_employee"] is False and x["restrictive"] is not None]
    restr = [x for x in denom if x["restrictive"] is True]
    types = collections.Counter(x["restriction_type"] or "MISSING_TYPE" for x in restr)
    def share(a,b): return round(100*a/b,2) if b else None
    summary = {
        "snapshot_utc": snapshot, "registry_has_results_total": total, "fetched": len(rows),
        "eligible_interventional_results_2018_2024": len(elig),
        "ca_missing_share_eligible_pct": share(sum(1 for x in elig if not x["ca_present"]), len(elig)),
        "pi_employee_true": sum(1 for x in elig if x["pi_employee"] is True),
        "pi_employee_false": sum(1 for x in elig if x["pi_employee"] is False),
        "pi_employee_missing": sum(1 for x in elig if x["pi_employee"] is None),
        "denominator_nonemployee_pi_restrictive_known": len(denom),
        "restrictive_n": len(restr), "restrictive_pct": share(len(restr), len(denom)),
        "restriction_types": dict(types),
        "other_pct_of_restrictions": share(types.get("OTHER",0), len(restr)),
        "lte60_pct_of_restrictions": share(types.get("LTE60",0), len(restr)),
        "gt60_pct_of_restrictions": share(types.get("GT60",0), len(restr)),
    }
    # Stratifications
    def strat(keyfn, data):
        out = {}
        for k in sorted(set(keyfn(x) for x in data), key=lambda v: str(v)):
            sub = [x for x in data if keyfn(x)==k]; sr = [x for x in sub if x["restrictive"]]
            t = collections.Counter(x["restriction_type"] or "MISSING_TYPE" for x in sr)
            out[str(k)] = {"denominator":len(sub),"restrictive":len(sr),"restrictive_pct":share(len(sr),len(sub)),
                           "other":t.get("OTHER",0),"other_pct_of_restrictions":share(t.get("OTHER",0),len(sr)),
                           "lte60":t.get("LTE60",0),"gt60":t.get("GT60",0)}
        return out
    summary["by_sponsor_class"] = strat(lambda x: x["sponsor_class"] or "MISSING", denom)
    summary["by_era"] = strat(lambda x: "2018-2020" if x["results_year"]<=2020 else "2021-2024", denom)
    summary["by_results_year"] = strat(lambda x: x["results_year"], denom)
    # Secondary all-era trend (interventional, non-employee PI)
    all_denom = [x for x in rows if x["study_type"]=="INTERVENTIONAL" and x["pi_employee"] is False and x["restrictive"] is not None and x["results_year"]]
    summary["secondary_all_era_by_period"] = strat(
        lambda x: "<=2012" if x["results_year"]<=2012 else "2013-2017" if x["results_year"]<=2017 else "2018-2020" if x["results_year"]<=2020 else "2021-2024" if x["results_year"]<=2024 else "2025+", all_denom)
    # OTHER text coding (regex, aggregates only)
    others = [x for x in restr if x["restriction_type"]=="OTHER"]
    summary["other_with_text"] = sum(1 for x in others if x["other_details"].strip())
    coding = {}
    for name, pat in OTHER_PATTERNS.items():
        n = sum(1 for x in others if re.search(pat, x["other_details"], re.I))
        coding[name] = {"n":n, "pct_of_other":share(n,len(others))}
    summary["other_text_regex_coding"] = coding
    # embargo day numbers mentioned
    days = []
    for x in others:
        for m in re.finditer(r"\b(\d{1,3})\s*(?:day|days)\b", x["other_details"], re.I):
            v=int(m.group(1))
            if 1<=v<=730: days.append(v)
    days.sort()
    if days:
        summary["other_embargo_day_mentions"] = {"n_mentions":len(days),
            "median":days[len(days)//2], "p90":days[int(len(days)*0.9)],
            "share_le90_pct":share(sum(1 for d in days if d<=90),len(days)),
            "share_gt180_pct":share(sum(1 for d in days if d>180),len(days))}
    # plain <=90d only heuristic: day mention <=90 and no consent/multi/content/committee
    plain = 0
    for x in others:
        t=x["other_details"]
        ds=[int(m.group(1)) for m in re.finditer(r"\b(\d{1,3})\s*(?:day|days)\b",t,re.I)]
        hard = any(re.search(OTHER_PATTERNS[k],t,re.I) for k in
                   ["multi_site_first","sponsor_consent_approval","content_change_right","publication_committee"])
        if ds and max(ds)<=90 and not hard: plain+=1
    summary["other_plain_le90_heuristic"] = {"n":plain,"pct_of_other":share(plain,len(others))}
    # enrollment-weighted
    den_enr = sum(x["enrollment"] or 0 for x in denom); res_enr = sum(x["enrollment"] or 0 for x in restr)
    summary["enrollment_weighted_restrictive_pct"] = share(res_enr, den_enr)
    # Kill checks
    summary["kill_checks"] = {
        "a_restrictive_lt10_and_other_lt25": summary["restrictive_pct"]<10 and summary["other_pct_of_restrictions"]<25,
        "b_ca_missing_gt40": summary["ca_missing_share_eligible_pct"]>40,
        "c_plain_le90_ge90": summary["other_plain_le90_heuristic"]["pct_of_other"]>=90,
    }
    (OUT/"summary.json").write_text(json.dumps(summary,indent=2))
    with open(OUT/"by_sponsor_class.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["sponsor_class","denominator","restrictive","restrictive_pct","other","other_pct_of_restrictions","lte60","gt60"])
        for k,v in summary["by_sponsor_class"].items(): w.writerow([k,v["denominator"],v["restrictive"],v["restrictive_pct"],v["other"],v["other_pct_of_restrictions"],v["lte60"],v["gt60"]])
    with open(OUT/"by_era.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["era","denominator","restrictive","restrictive_pct","other","other_pct_of_restrictions","lte60","gt60"])
        for k,v in {**summary["secondary_all_era_by_period"]}.items(): w.writerow([k,v["denominator"],v["restrictive"],v["restrictive_pct"],v["other"],v["other_pct_of_restrictions"],v["lte60"],v["gt60"]])
    # hand-check sample NCTs (seeded, aggregates-safe identifiers are public registry IDs)
    import random
    random.seed(20261230)
    sample = random.sample(others, min(30,len(others))) if others else []
    (OUT/"handcheck_sample_ncts.json").write_text(json.dumps(
        [{"nct":x["nct"],"sponsor_class":x["sponsor_class"],"results_year":x["results_year"]} for x in sample],indent=2))
    print(json.dumps(summary,indent=2))

if __name__ == "__main__":
    main()
