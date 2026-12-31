#!/usr/bin/env python3
"""Appendix census for ipd-unresolved record 40 (era-split access pointers).
Bounded aggregate census: IPD=YES COMPLETED, completion <=2020 vs 2021-2023.
Field-limited CT.gov API v2, sequential, aggregates only, no row-level output.
Stops hard on 403/429."""
import urllib.request, urllib.parse, urllib.error, json, time, collections, sys

BASE = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ("NCTId,OverallStatus,CompletionDate,StudyType,HasResults,LeadSponsorClass,"
          "IPDSharing,IPDSharingDescription,IPDSharingInfoType,IPDSharingTimeFrame,"
          "IPDSharingAccessCriteria,IPDSharingURL,AvailIPDType,AvailIPDURL,AvailIPDId")

def fetch_cohort(label, rng):
    q = f"AREA[IPDSharing]YES AND AREA[OverallStatus]COMPLETED AND AREA[CompletionDate]{rng}"
    token, studies, total, pages = None, [], None, 0
    while True:
        params = {"format": "json", "pageSize": 1000, "countTotal": "true",
                  "filter.advanced": q, "fields": FIELDS}
        if token: params["pageToken"] = token
        url = BASE + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": "OpenBiology-aggregate-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                status, d = r.status, json.load(r)
        except urllib.error.HTTPError as e:
            print(f"HARD STOP HTTP {e.code} cohort={label} page={pages+1}", file=sys.stderr)
            raise SystemExit(2)
        pages += 1
        if total is None: total = d.get("totalCount")
        studies.extend(d.get("studies", []))
        print(f"{label} page {pages} status {status} cum {len(studies)}/{total}", file=sys.stderr)
        token = d.get("nextPageToken")
        if not token: break
        time.sleep(0.8)
    return q, total, pages, studies

def agg(label, rng):
    q, total, pages, studies = fetch_cohort(label, rng)
    n = len(studies)
    ncts = [s["protocolSection"]["identificationModule"]["nctId"] for s in studies]
    c = collections.Counter()
    types = collections.Counter(); infotypes = collections.Counter()
    sponsor = collections.Counter(); sponsor_avail = collections.Counter(); sponsor_neither = collections.Counter()
    year = collections.Counter(); year_avail = collections.Counter(); year_neither = collections.Counter()
    entries_dist = collections.Counter()
    for s in studies:
        ps = s.get("protocolSection", {})
        ipd = ps.get("ipdSharingStatementModule") or {}
        ref = ps.get("referencesModule")
        avail = (ref or {}).get("availIpds") or []
        avail_types = [a.get("type") for a in avail]
        has_avail = len(avail) > 0
        has_dataset = "Individual Participant Data Set" in avail_types
        has_url = bool((ipd.get("url") or "").strip())
        has_info = bool(ipd.get("infoTypes"))
        for t in set(avail_types): types[t] += 1
        for t in set(ipd.get("infoTypes") or []): infotypes[t] += 1
        entries_dist[len(avail)] += 1
        c["ipd_module_present"] += "ipdSharingStatementModule" in ps
        c["ipd_value_YES"] += ipd.get("ipdSharing") == "YES"
        c["ref_module_absent"] += ref is None
        c["ref_module_empty"] += ref == {}
        c["ref_avail_key_present"] += bool(ref) and "availIpds" in ref
        c["avail_any"] += has_avail
        c["avail_dataset"] += has_dataset
        c["avail_any_entry_url"] += any((a.get("url") or "").strip() for a in avail)
        c["ipd_url"] += has_url
        c["infoTypes_nonempty"] += has_info
        c["infoTypes_empty_or_absent"] += not has_info
        c["description"] += bool((ipd.get("description") or "").strip())
        c["timeFrame"] += bool((ipd.get("timeFrame") or "").strip())
        c["accessCriteria"] += bool((ipd.get("accessCriteria") or "").strip())
        c["all3_desc_time_access"] += all((ipd.get(k) or "").strip() for k in ("description","timeFrame","accessCriteria"))
        c["avail_or_url"] += has_avail or has_url
        c["neither_avail_nor_url"] += (not has_avail) and (not has_url)
        c["neither_dataset_nor_url"] += (not has_dataset) and (not has_url)
        c["neither_avail_url_info"] += (not has_avail) and (not has_url) and (not has_info)
        c["avail_and_url"] += has_avail and has_url
        c["url_no_avail"] += has_url and not has_avail
        c["avail_no_url"] += has_avail and not has_url
        c["hasResults"] += s.get("hasResults") is True
        c["hasResults_and_avail"] += s.get("hasResults") is True and has_avail
        c["hasResults_and_neither"] += s.get("hasResults") is True and (not has_avail) and (not has_url)
        c["noResults"] += s.get("hasResults") is not True
        c["noResults_and_avail"] += s.get("hasResults") is not True and has_avail
        c["noResults_and_neither"] += s.get("hasResults") is not True and (not has_avail) and (not has_url)
        c["interventional"] += (ps.get("designModule") or {}).get("studyType") == "INTERVENTIONAL"
        sp = ((ps.get("sponsorCollaboratorsModule") or {}).get("leadSponsor") or {}).get("class") or "ABSENT"
        sponsor[sp] += 1
        if has_avail: sponsor_avail[sp] += 1
        if (not has_avail) and (not has_url): sponsor_neither[sp] += 1
        date = ((ps.get("statusModule") or {}).get("completionDateStruct") or {}).get("date") or ""
        y = date[:4] if len(date) >= 4 else "ABSENT"
        year[y] += 1
        if has_avail: year_avail[y] += 1
        if (not has_avail) and (not has_url): year_neither[y] += 1
    assert n == total == len(set(ncts)), (label, n, total, len(set(ncts)))
    out = {"label": label, "query": q, "totalCount": total, "pages": pages,
           "fetched": n, "unique_nct": len(set(ncts)),
           "cells": {k: {"n": v, "pct_of_fetched": round(100*v/n, 2) if n else None} for k, v in sorted(c.items())},
           "avail_type_study_counts": dict(types.most_common()),
           "infoType_study_counts": dict(infotypes.most_common()),
           "avail_entries_per_record": {str(k): v for k, v in sorted(entries_dist.items())},
           "sponsor": {k: {"n": sponsor[k], "avail_any": sponsor_avail[k], "neither_avail_nor_url": sponsor_neither[k]} for k in sponsor},
           "completion_year": {k: {"n": year[k], "avail_any": year_avail[k], "neither_avail_nor_url": year_neither[k]} for k in sorted(year)}}
    return out

if __name__ == "__main__":
    results = [agg("completed_le2020", "RANGE[MIN,2020-12-31]"),
               agg("completed_2021_2023", "RANGE[2021-01-01,2023-12-31]")]
    print(json.dumps(results, indent=2))
