#!/usr/bin/env python3
"""IPD-sharing statement unresolved after completion + results posting.

Preliminary descriptive census of ClinicalTrials.gov (API v2). Aggregates only:
no trial-level rows or free text are written. Usage:
    python3 01_fetch_and_analyze.py [output_dir]
Output dir defaults to ../results relative to this file; reproduce.sh passes
a scratch directory outside the package tree.

Kill criteria pre-stated before the original 2026-12-30 run (Hunt-B2 worker2):
K1 prior census of same completed+results denominator, or post-2019 YES
   field-presence census, exists -> kill (search: not found; generic IPD-YES
   prevalence is saturated by Chen et al. PLoS ONE 2024, and Zhang et al.
   BMC Medicine 2025 already reports undecided/missing pooled in an elite
   published cohort -- novelty is capped to the conditioning/split/scale).
K2 unresolved (UNDECIDED + ABSENT, always reported split) <10% overall or
   <5% among StartDate>=2019 -> kill.
K3 YES all-3 field presence >=85% overall and StartDate>=2019 -> kill that half.
K4 retrieved != totalCount or unique NCT != retrieved -> abort headline.
K5 >20% of ABSENT carry other IPD fields, or hand-check concordance <95% -> kill.
K6 unresolved <5% among records updated after results -> stale-record framing
   kill. NOTE disclosed flaw: LastUpdatePostDate >= ResultsFirstPostDate holds
   for every record because posting results updates it, so that version is
   vacuous; the meaningful stricter version (updated >=365 days after results)
   is computed and reported alongside.
K7 unresolved <5% among results posted >=3 years before snapshot -> lag, kill.

Definitions:
- Denominator: OverallStatus=COMPLETED AND StudyType=INTERVENTIONAL AND
  ResultsFirstPostDate in [2008-01-01,MAX] AND StudyFirstPostDate in
  [2016-01-01,MAX]. First-posted >=2016 avoids structural pre-field absence
  (IPD fields added Dec 2015; module expanded Jun 2017).
- IPD value verbatim YES/NO/UNDECIDED; ABSENT = ipdSharing missing, split into
  ABSENT_NO_FIELDS vs BLANK_WITH_FIELDS. ABSENT and UNDECIDED are never pooled
  in headlines/figures; "unresolved" is only their labelled sum in tables.
- Unresolved is descriptive ("no statement on record after results"), NOT
  non-compliance: the registry field was historically optional, and ICMJE
  applicability (enrollment beginning >=2019 + ICMJE-journal submission) is
  not observable in the registry. StartDate>=2019 is a descriptive proxy only.
- YES completeness = presence (non-empty) of description / timeFrame /
  accessCriteria (+ infoTypes, URL), not adequacy of text.
- Sponsor = leadSponsor.class verbatim (not funder). Phase = non-exclusive
  contains-flags with per-row denominators.
Attack checks integrated: description-only YES prose-rescue regex test
(aggregate counts only) and completed-without-results survivorship comparator
by count subtraction.
"""
import collections
import csv
import datetime
import json
import pathlib
import random
import re
import statistics
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://clinicaltrials.gov/api/v2/studies"
QUERY = ("AREA[OverallStatus]COMPLETED AND AREA[StudyType]INTERVENTIONAL "
         "AND AREA[ResultsFirstPostDate]RANGE[2008-01-01,MAX] "
         "AND AREA[StudyFirstPostDate]RANGE[2016-01-01,MAX]")
FIELDS = ("NCTId,OverallStatus,StudyType,Phase,LeadSponsorClass,StartDate,"
          "PrimaryCompletionDate,CompletionDate,ResultsFirstPostDate,"
          "StudyFirstPostDate,LastUpdatePostDate,IPDSharing,"
          "IPDSharingDescription,IPDSharingTimeFrame,IPDSharingAccessCriteria,"
          "IPDSharingInfoType,IPDSharingURL,EnrollmentCount")
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path(__file__).resolve().parent.parent / "results")


def get_json(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "OpenBiology-audit/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def fetch_all(query, fields=FIELDS):
    studies, token, total, pages = [], None, None, 0
    while True:
        params = {"format": "json", "pageSize": 1000, "countTotal": "true",
                  "query.term": query, "fields": fields}
        if token:
            params["pageToken"] = token
        d = get_json(BASE + "?" + urllib.parse.urlencode(params))
        pages += 1
        if total is None:
            total = d.get("totalCount")
        studies.extend(d.get("studies", []))
        token = d.get("nextPageToken")
        print(f"page {pages}: cum={len(studies)} totalCount={total}",
              flush=True)
        if not token:
            break
    return studies, total, pages


def count_only(query):
    params = {"format": "json", "pageSize": 1, "countTotal": "true",
              "query.term": query, "fields": "NCTId"}
    return get_json(BASE + "?" + urllib.parse.urlencode(params))["totalCount"]


def pdate(s):
    if not s:
        return None
    try:
        parts = [int(x) for x in s.split("-")]
        while len(parts) < 3:
            parts.append(1)
        return datetime.date(*parts[:3])
    except Exception:
        return None


def era(d):
    if not d:
        return "missing"
    y = int(d[:4])
    return "2016-2018" if y <= 2018 else ("2019-2021" if y <= 2021 else "2022+")


def pct(n, d):
    return round(100 * n / d, 2) if d else None


def tab(rows, keyfn):
    out = {}
    for r in rows:
        out.setdefault(str(keyfn(r)), collections.Counter())[r["ipd"]] += 1
    res = {}
    for k in sorted(out):
        c, n = out[k], sum(out[k].values())
        res[k] = {**dict(c), "_denominator": n,
                  "_absent_pct": pct(c.get("ABSENT", 0), n),
                  "_undecided_pct": pct(c.get("UNDECIDED", 0), n),
                  "_unresolved_n": c.get("UNDECIDED", 0) + c.get("ABSENT", 0),
                  "_unresolved_pct": pct(
                      c.get("UNDECIDED", 0) + c.get("ABSENT", 0), n),
                  "_yes_pct": pct(c.get("YES", 0), n)}
    return res


def subset_stats(label, sub):
    c = collections.Counter(r["ipd"] for r in sub)
    u = c.get("UNDECIDED", 0) + c.get("ABSENT", 0)
    return {"label": label, "denominator": len(sub), "counts": dict(c),
            "absent_pct": pct(c.get("ABSENT", 0), len(sub)),
            "undecided_pct": pct(c.get("UNDECIDED", 0), len(sub)),
            "unresolved_n": u, "unresolved_pct": pct(u, len(sub)),
            "yes_pct": pct(c.get("YES", 0), len(sub))}


def yes_comp(rows):
    yes = [r for r in rows if r["ipd"] == "YES"]
    if not yes:
        return {"denominator_yes": 0}
    out = {"denominator_yes": len(yes)}
    for f in ["desc", "timeframe", "access", "infotypes", "url"]:
        out[f] = {"n": sum(r[f] for r in yes),
                  "pct": pct(sum(r[f] for r in yes), len(yes))}
    core = sum(1 for r in yes if r["desc"] and r["timeframe"] and r["access"])
    out["all3"] = {"n": core, "pct": pct(core, len(yes))}
    out["missing_at_least_one_of_3"] = {
        "n": len(yes) - core, "pct": pct(len(yes) - core, len(yes))}
    out["none_of_3"] = {"n": sum(
        1 for r in yes if not (r["desc"] or r["timeframe"] or r["access"]))}
    pats = collections.Counter(
        "".join("1" if r[f] else "0"
                for f in ["desc", "timeframe", "access"]) for r in yes)
    out["pattern_desc_timeframe_access"] = dict(sorted(pats.items(),
                                                       reverse=True))
    lens = sorted(r["desc_len"] for r in yes if r["desc"])
    if lens:
        out["desc_len_chars"] = {
            "median": statistics.median(lens), "p10": lens[len(lens) // 10],
            "p90": lens[9 * len(lens) // 10],
            "lt50": sum(1 for x in lens if x < 50)}
    return out


TIME_RE = re.compile(
    r"\b(month|year|after|following|publication|approval|available from|"
    r"beginning|within|until|period)\b", re.I)
ACCESS_RE = re.compile(
    r"\b(request|proposal|qualified|researcher|investigator|agreement|"
    r"approval|committee|contact|email|portal|repository|vivli|"
    r"clinicalstudydatarequest|yoda|data sharing|upon)\b", re.I)


def main():
    snapshot_dt = datetime.datetime.now(datetime.timezone.utc)
    snap_date = snapshot_dt.date()
    studies, total, pages = fetch_all(QUERY)
    rows = []
    for s in studies:
        p = s.get("protocolSection", {})
        st = p.get("statusModule", {})
        ipd = p.get("ipdSharingStatementModule", {}) or {}
        desc = (ipd.get("description") or "").strip()
        r = {
            "nct": p.get("identificationModule", {}).get("nctId"),
            "first_post": (st.get("studyFirstPostDateStruct") or {}).get("date"),
            "results_post": (st.get("resultsFirstPostDateStruct")
                             or {}).get("date"),
            "start": (st.get("startDateStruct") or {}).get("date"),
            "last_update": (st.get("lastUpdatePostDateStruct") or {}).get("date"),
            "sponsor_class": ((p.get("sponsorCollaboratorsModule", {})
                               .get("leadSponsor") or {}).get("class")
                              or "MISSING"),
            "phases": p.get("designModule", {}).get("phases") or [],
            "ipd": ipd.get("ipdSharing") or "ABSENT",
            "desc": bool(desc), "desc_len": len(desc),
            "desc_text": desc,
            "timeframe": bool((ipd.get("timeFrame") or "").strip()),
            "access": bool((ipd.get("accessCriteria") or "").strip()),
            "infotypes": bool(ipd.get("infoTypes")),
            "url": bool((ipd.get("url") or "").strip()),
        }
        r["any_other_field"] = any(
            r[f] for f in ["desc", "timeframe", "access", "infotypes", "url"])
        rows.append(r)
    ncts = [r["nct"] for r in rows]
    assert len(rows) == total == len(set(ncts)), (
        f"K4 pagination: retrieved={len(rows)} totalCount={total} "
        f"unique={len(set(ncts))}")
    agg = {"status": "Preliminary",
           "snapshot_utc": snapshot_dt.isoformat(), "query": QUERY,
           "fields": FIELDS, "api_totalCount": total, "pages": pages,
           "retrieved": len(rows), "unique_nct": len(set(ncts)),
           "duplicate_nct": len(ncts) - len(set(ncts))}
    agg["overall_ipd"] = dict(collections.Counter(r["ipd"] for r in rows))
    n = len(rows)
    agg["overall_pct"] = {k: pct(v, n) for k, v in agg["overall_ipd"].items()}
    unres = [r for r in rows if r["ipd"] in ("UNDECIDED", "ABSENT")]
    agg["unresolved"] = {"n": len(unres), "denominator": n,
                         "pct": pct(len(unres), n),
                         "note": "labelled sum of ABSENT + UNDECIDED; "
                                 "headlines/figures report them split"}
    absent = [r for r in rows if r["ipd"] == "ABSENT"]
    agg["absent_split"] = {
        "denominator_absent": len(absent),
        "absent_no_fields": sum(1 for r in absent if not r["any_other_field"]),
        "blank_with_fields": sum(1 for r in absent if r["any_other_field"]),
        "blank_with_fields_pct_of_absent": pct(
            sum(1 for r in absent if r["any_other_field"]), len(absent))}
    start19 = [r for r in rows if (pdate(r["start"]) or datetime.date.min)
               >= datetime.date(2019, 1, 1)]
    agg["subset_start_ge_2019"] = subset_stats(
        "StartDate>=2019-01-01 (descriptive proxy clock only)", start19)
    agg["subset_start_lt_2019"] = subset_stats(
        "StartDate<2019-01-01 or missing",
        [r for r in rows if (pdate(r["start"]) or datetime.date.min)
         < datetime.date(2019, 1, 1)])
    agg["subset_firstpost_ge_2019"] = subset_stats(
        "StudyFirstPostDate>=2019",
        [r for r in rows if (r["first_post"] or "") >= "2019-01-01"])
    for yrs in [1, 2, 3, 5]:
        cutoff = snap_date - datetime.timedelta(days=365 * yrs)
        agg[f"subset_results_ge_{yrs}y_before_snapshot"] = subset_stats(
            f"ResultsFirstPostDate <= {cutoff} (>={yrs}y before snapshot)",
            [r for r in rows if (pdate(r["results_post"])
                                 or datetime.date.max) <= cutoff])
    upd_after = [r for r in rows if pdate(r["last_update"])
                 and pdate(r["results_post"])
                 and pdate(r["last_update"]) >= pdate(r["results_post"])]
    agg["subset_updated_on_or_after_results"] = subset_stats(
        "LastUpdatePostDate>=ResultsFirstPostDate (vacuous: posting results "
        "updates the record; see K6 flaw note)", upd_after)
    agg["subset_updated_ge_1y_after_results"] = subset_stats(
        "LastUpdatePostDate>=ResultsFirstPostDate+365d",
        [r for r in rows if pdate(r["last_update"])
         and pdate(r["results_post"])
         and (pdate(r["last_update"]) - pdate(r["results_post"])).days >= 365])
    agg["by_firstpost_era"] = tab(rows, lambda r: era(r["first_post"]))
    agg["by_start_era"] = tab(
        rows, lambda r: era(r["start"]) if r["start"]
        and int(r["start"][:4]) >= 2016
        else ("pre2016" if r["start"] else "missing"))
    agg["by_sponsor_class"] = tab(rows, lambda r: r["sponsor_class"])
    agg["by_sponsor_start19"] = tab(start19, lambda r: r["sponsor_class"])
    agg["by_results_post_year"] = tab(
        rows, lambda r: (r["results_post"] or "missing")[:4])
    phase_preds = [
        ("contains_PHASE3", lambda ph: "PHASE3" in ph),
        ("contains_PHASE4", lambda ph: "PHASE4" in ph),
        ("contains_PHASE2", lambda ph: "PHASE2" in ph),
        ("contains_PHASE1_or_EARLY",
         lambda ph: bool({"PHASE1", "EARLY_PHASE1"} & set(ph))),
        ("NA_only", lambda ph: ph == ["NA"]),
        ("no_phase_listed", lambda ph: not ph)]
    agg["by_phase_nonexclusive"] = {
        label: subset_stats(label, [r for r in rows if pred(r["phases"])])
        for label, pred in phase_preds}
    agg["yes_completeness_overall"] = yes_comp(rows)
    agg["yes_completeness_start19"] = yes_comp(start19)
    agg["yes_completeness_by_firstpost_era"] = {
        e: yes_comp([r for r in rows if era(r["first_post"]) == e])
        for e in ["2016-2018", "2019-2021", "2022+"]}
    agg["yes_completeness_by_sponsor"] = {
        s: yes_comp([r for r in rows if r["sponsor_class"] == s])
        for s in sorted(set(r["sponsor_class"] for r in rows))}
    agg["yes_completeness_by_phase"] = {
        label: yes_comp([r for r in rows if pred(r["phases"])])
        for label, pred in phase_preds
        if label in ("contains_PHASE3", "contains_PHASE2", "NA_only")}
    for val in ["UNDECIDED", "NO"]:
        sub = [r for r in rows if r["ipd"] == val]
        lens = sorted(r["desc_len"] for r in sub if r["desc"])
        agg[f"{val.lower()}_detail"] = {
            "denominator": len(sub), "n_desc": sum(r["desc"] for r in sub),
            "desc_pct": pct(sum(r["desc"] for r in sub), len(sub)),
            "desc_len_median": statistics.median(lens) if lens else None,
            "any_other_field_n": sum(r["any_other_field"] for r in sub)}
    # Attack 1: description-only YES prose-rescue (aggregate counts only;
    # description text is coded in memory and never written out).
    desc_only = [r for r in rows if r["ipd"] == "YES" and r["desc"]
                 and not r["timeframe"] and not r["access"]]
    agg["attack_desc_only_prose_rescue"] = {
        "desc_only_n": len(desc_only),
        "time_terms_n": sum(bool(TIME_RE.search(r["desc_text"]))
                            for r in desc_only),
        "access_terms_n": sum(bool(ACCESS_RE.search(r["desc_text"]))
                              for r in desc_only),
        "both_terms_n": sum(bool(TIME_RE.search(r["desc_text"]))
                            and bool(ACCESS_RE.search(r["desc_text"]))
                            for r in desc_only),
        "neither_terms_n": sum(not TIME_RE.search(r["desc_text"])
                               and not ACCESS_RE.search(r["desc_text"])
                               for r in desc_only),
        "note": "crude regex; terms present != adequate specification; "
                "URL targets not followed"}
    # Attack 2: survivorship comparator by count subtraction.
    base_q = ("AREA[OverallStatus]COMPLETED AND AREA[StudyType]INTERVENTIONAL "
              "AND AREA[StudyFirstPostDate]RANGE[2016-01-01,MAX]")
    all_counts = {"TOTAL": count_only(base_q)}
    for v in ["YES", "NO", "UNDECIDED"]:
        all_counts[v] = count_only(base_q + f" AND AREA[IPDSharing]{v}")
    all_counts["ABSENT_derived"] = all_counts["TOTAL"] - sum(
        all_counts[v] for v in ["YES", "NO", "UNDECIDED"])
    no_res = {v: all_counts[v] - agg["overall_ipd"].get(v, 0)
              for v in ["YES", "NO", "UNDECIDED"]}
    no_res["ABSENT"] = (all_counts["ABSENT_derived"]
                        - agg["overall_ipd"].get("ABSENT", 0))
    no_res["TOTAL"] = all_counts["TOTAL"] - n
    no_res["absent_pct"] = pct(no_res["ABSENT"], no_res["TOTAL"])
    no_res["undecided_pct"] = pct(no_res["UNDECIDED"], no_res["TOTAL"])
    no_res["unresolved_pct"] = pct(no_res["UNDECIDED"] + no_res["ABSENT"],
                                   no_res["TOTAL"])
    agg["attack_survivorship"] = {
        "all_completed_firstpost_ge2016_counts": all_counts,
        "completed_no_results_derived": no_res,
        "note": "count subtraction; ABSENT derived as total minus "
                "YES/NO/UNDECIDED count probes"}
    # Seeded stratified hand-check: 10 per cell, full-record refetch.
    rng = random.Random(20261230)
    by_nct = {r["nct"]: r for r in rows}
    hand = []
    for val in ["YES", "NO", "UNDECIDED", "ABSENT"]:
        pool = sorted(r["nct"] for r in rows if r["ipd"] == val)
        for nct in rng.sample(pool, 10):
            full = get_json(f"{BASE}/{nct}?format=json")
            mod = full.get("protocolSection", {}).get(
                "ipdSharingStatementModule")
            full_val = (mod or {}).get("ipdSharing") or "ABSENT"
            census_row = by_nct[nct]
            hand.append({
                "nct": nct, "census_ipd": val, "full_record_ipd": full_val,
                "module_present_in_full": mod is not None,
                "concordant": full_val == val,
                "census_yes_fields": (
                    {f: census_row[f] for f in
                     ["desc", "timeframe", "access", "infotypes", "url"]}
                    if val == "YES" else None),
                "full_yes_fields": (
                    {"desc": bool(((mod or {}).get("description")
                                   or "").strip()),
                     "timeframe": bool(((mod or {}).get("timeFrame")
                                        or "").strip()),
                     "access": bool(((mod or {}).get("accessCriteria")
                                     or "").strip()),
                     "infotypes": bool((mod or {}).get("infoTypes")),
                     "url": bool(((mod or {}).get("url") or "").strip())}
                    if val == "YES" else None),
                "sponsor_class": census_row["sponsor_class"],
                "start": census_row["start"],
                "results_post": census_row["results_post"],
                "last_update": census_row["last_update"]})
            print(f"handcheck {nct} census={val} full={full_val}", flush=True)
    agg["handcheck"] = {"seed": 20261230, "n": len(hand),
                        "concordant": sum(h["concordant"] for h in hand)}
    agg["kill_evaluation"] = {
        "K2_overall_unresolved_pct": agg["unresolved"]["pct"],
        "K2_start19_unresolved_pct":
            agg["subset_start_ge_2019"]["unresolved_pct"],
        "K3_yes_all3_pct": agg["yes_completeness_overall"]["all3"]["pct"],
        "K3_yes_all3_start19_pct":
            agg["yes_completeness_start19"]["all3"]["pct"],
        "K4_pagination_ok": len(rows) == total == len(set(ncts)),
        "K5_blank_with_fields_pct_of_absent":
            agg["absent_split"]["blank_with_fields_pct_of_absent"],
        "K5_handcheck_concordance": f"{agg['handcheck']['concordant']}/40",
        "K6_updated_ge_1y_after_results_unresolved_pct":
            agg["subset_updated_ge_1y_after_results"]["unresolved_pct"],
        "K6_note": "original K6 (>=results date) is vacuous; stricter "
                   ">=365d version reported",
        "K7_results_ge_3y_unresolved_pct":
            agg["subset_results_ge_3y_before_snapshot"]["unresolved_pct"]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(agg, indent=2) + "\n")
    (OUT / "handcheck_sample_ncts.json").write_text(json.dumps(
        {"seed": 20261230, "note": "public registry identifiers, seeded "
         "stratified sample 10/cell YES/NO/UNDECIDED/ABSENT, full-record "
         "refetch", "records": hand}, indent=2) + "\n")
    # Flat aggregate table; ABSENT and UNDECIDED always separate columns.
    table_rows = []

    def add(section, label, denom, counts):
        table_rows.append({
            "section": section, "stratum": label, "denominator": denom,
            "YES": counts.get("YES", 0), "NO": counts.get("NO", 0),
            "ABSENT": counts.get("ABSENT", 0),
            "UNDECIDED": counts.get("UNDECIDED", 0),
            "absent_pct": pct(counts.get("ABSENT", 0), denom),
            "undecided_pct": pct(counts.get("UNDECIDED", 0), denom),
            "unresolved_n_labelled_sum": counts.get("ABSENT", 0)
            + counts.get("UNDECIDED", 0),
            "unresolved_pct_labelled_sum": pct(
                counts.get("ABSENT", 0) + counts.get("UNDECIDED", 0), denom),
            "yes_pct": pct(counts.get("YES", 0), denom)})

    add("overall", "all", n, agg["overall_ipd"])
    for key in ["subset_start_ge_2019", "subset_start_lt_2019",
                "subset_firstpost_ge_2019",
                "subset_results_ge_1y_before_snapshot",
                "subset_results_ge_3y_before_snapshot",
                "subset_updated_ge_1y_after_results"]:
        s = agg[key]
        add("subset", s["label"], s["denominator"], s["counts"])
    for section, key in [("by_firstpost_era", "by_firstpost_era"),
                         ("by_start_era", "by_start_era"),
                         ("by_sponsor_class", "by_sponsor_class"),
                         ("by_sponsor_start19", "by_sponsor_start19")]:
        for label, d in agg[key].items():
            add(section, label, d["_denominator"], d)
    for label, s in agg["by_phase_nonexclusive"].items():
        add("by_phase_nonexclusive", label, s["denominator"], s["counts"])
    with open(OUT / "tables.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(table_rows[0].keys()))
        writer.writeheader()
        writer.writerows(table_rows)
    print(json.dumps(agg["kill_evaluation"], indent=2))
    print(json.dumps({"overall_ipd": agg["overall_ipd"],
                      "overall_pct": agg["overall_pct"],
                      "unresolved": agg["unresolved"],
                      "subset_start_ge_2019": agg["subset_start_ge_2019"],
                      "yes_all3": agg["yes_completeness_overall"]["all3"],
                      "handcheck": agg["handcheck"]}, indent=2))


if __name__ == "__main__":
    main()
