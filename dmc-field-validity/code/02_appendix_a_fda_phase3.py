#!/usr/bin/env python3
"""Appendix A: FDA-regulated randomised Phase 3 slice of oversightHasDmc.

Frame (ClinicalTrials.gov API v2):
  AREA[Phase]PHASE3 AND AREA[DesignAllocation]RANDOMIZED
  AND AREA[IsFDARegulatedDrug]true
Outcome is Yes / explicit No / Missing, never pooled. Explicit-No shares
are coding shares with labelled denominators (of all / of answered);
they are NOT no-DMC, no-oversight, or non-compliance rates.
Aggregates only; writes JSON to stdout (or a path given as argv[1]).
Python 3 standard library only.
"""
import json, math, statistics, sys, urllib.parse, urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone

FILTER = ("AREA[Phase]PHASE3 AND AREA[DesignAllocation]RANDOMIZED "
          "AND AREA[IsFDARegulatedDrug]true")
FIELDS = ["NCTId", "Phase", "DesignAllocation", "OversightHasDMC",
          "LeadSponsorName", "LeadSponsorClass", "DesignMasking",
          "EnrollmentCount", "StartDate", "OverallStatus", "InterventionType"]

def fetch():
    rows, token, total = [], None, None
    while True:
        q = {"filter.advanced": FILTER, "fields": ",".join(FIELDS),
             "pageSize": "1000", "countTotal": "true", "format": "json"}
        if token:
            q["pageToken"] = token
        url = "https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(q)
        with urllib.request.urlopen(url, timeout=120) as r:
            d = json.load(r)
        if total is None:
            total = d.get("totalCount")
        rows.extend(d.get("studies", []))
        token = d.get("nextPageToken")
        if not token:
            break
    return rows, total

def p(study, *keys):
    cur = study.get("protocolSection", {})
    for k in keys:
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
    return cur

def dmc(study):
    v = p(study, "oversightModule", "oversightHasDmc")
    return "yes" if v is True else "no" if v is False else "missing"

def wilson(k, n):
    if not n:
        return None
    z, ph = 1.959964, k / n
    den = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / den
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return [round(100 * max(0.0, c - h), 2), round(100 * min(1.0, c + h), 2)]

def cell(rows):
    c = Counter(dmc(s) for s in rows)
    n, ans = len(rows), c["yes"] + c["no"]
    return {"n": n, "yes": c["yes"], "no": c["no"], "missing": c["missing"],
            "answered": ans,
            "no_pct_all": round(100 * c["no"] / n, 2) if n else None,
            "no_pct_answered": round(100 * c["no"] / ans, 2) if ans else None,
            "missing_pct": round(100 * c["missing"] / n, 2) if n else None,
            "no_pct_all_wilson95": wilson(c["no"], n),
            "no_pct_answered_wilson95": wilson(c["no"], ans)}

def group(rows, keyfn):
    g = defaultdict(list)
    for s in rows:
        g[keyfn(s)].append(s)
    return {k: cell(v) for k, v in sorted(g.items(), key=lambda kv: str(kv[0]))}

def era(s):
    sd = p(s, "statusModule", "startDateStruct", "date") or ""
    y = int(sd[:4]) if sd[:4].isdigit() else None
    if y is None: return "unknown"
    if y < 2010: return "pre-2010"
    if y <= 2014: return "2010-14"
    if y <= 2019: return "2015-19"
    if y <= 2024: return "2020-24"
    return "2025+"

def main():
    rows, total = fetch()
    ncts = [p(s, "identificationModule", "nctId") for s in rows]
    assert len(rows) == total, (len(rows), total)
    assert len(set(ncts)) == len(ncts), "duplicate NCTs"
    nci = [s for s in rows if p(s, "sponsorCollaboratorsModule", "leadSponsor", "name")
           == "National Cancer Institute (NCI)"]
    other_nih = [s for s in rows
                 if p(s, "sponsorCollaboratorsModule", "leadSponsor", "class") == "NIH"
                 and s not in nci]
    nih_class = [s for s in rows
                 if p(s, "sponsorCollaboratorsModule", "leadSponsor", "class") == "NIH"]
    def masking(s):
        m = p(s, "designModule", "designInfo", "maskingInfo", "masking")
        return "open_label" if m == "NONE" else "masked" if m else "masking_missing"
    def size(s):
        e = p(s, "designModule", "enrollmentInfo", "count")
        if e is None: return "enrollment_missing"
        return "<100" if e < 100 else "100-999" if e < 1000 else ">=1000"
    enr = sorted(p(s, "designModule", "enrollmentInfo", "count") for s in rows
                 if p(s, "designModule", "enrollmentInfo", "count") is not None)
    def quantiles(v):
        if not v: return None
        q = statistics.quantiles(v, n=4, method="inclusive")
        return {"n": len(v), "median": statistics.median(v),
                "q1": q[0], "q3": q[2]}
    out = {
        "appendix_a": {
            "label": "FDA-regulated randomised Phase 3 slice; explicit-No shares are coding shares, never no-DMC/no-oversight/non-compliance rates; Yes/No/Missing never pooled",
            "snapshot_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "filter": FILTER, "totalCount": total, "fetched": len(rows),
            "frame": cell(rows),
            "nci_named_lead": cell(nci),
            "other_nih_lead_class": cell(other_nih),
            "nih_class_all": cell(nih_class),
            "ex_nci_named": cell([s for s in rows if s not in nci]),
            "by_masking": group(rows, masking),
            "by_size": group(rows, size),
            "ge1000_and_masked": cell([s for s in rows if size(s) == ">=1000"
                                       and masking(s) == "masked"]),
            "by_status": group(rows, lambda s: p(s, "statusModule", "overallStatus")),
            "by_era": group(rows, era),
            "window_2015_24": cell([s for s in rows if era(s) in ("2015-19", "2020-24")]),
            "by_sponsor_class": group(rows, lambda s: p(
                s, "sponsorCollaboratorsModule", "leadSponsor", "class")),
            "enrollment": {"frame": quantiles(enr),
                           **{k: quantiles(sorted(
                               p(s, "designModule", "enrollmentInfo", "count")
                               for s in rows if dmc(s) == k and
                               p(s, "designModule", "enrollmentInfo", "count") is not None))
                              for k in ("yes", "no", "missing")}},
            "sensitivity_drug_intervention": cell([s for s in rows if "DRUG" in
                [i.get("type") for i in (p(s, "armsInterventionsModule", "interventions") or [])]]),
            "sensitivity_phase3_only": cell([s for s in rows if
                p(s, "designModule", "phases") == ["PHASE3"]]),
        }
    }
    text = json.dumps(out, indent=2)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()
