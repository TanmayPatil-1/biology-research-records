#!/usr/bin/env python3
"""Appendix full-census rerun (system-date negative control + joint duration heap) for ctgov-actual-start-date-heaping.

Aggregates only; row-level records held in memory, never written.
Census: ClinicalTrials.gov API v2, partitioned by StudyFirstPostDate year
1999-2026 (per-partition totalCount asserted against fetched count);
unfiltered totalCount fetched separately for drift comparison.
403/429 = hard stop (exit 2). Output: $APPENDIX_AGGREGATES_OUT if set
(reproduce.sh points it at scratch outside the tree), else
appendix_aggregates.json beside this script.
"""
import requests, time, json, calendar, collections, datetime, sys, os

U = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ("NCTId,StudyType,LeadSponsorClass,StartDate,StartDateType,"
          "PrimaryCompletionDate,PrimaryCompletionDateType,"
          "StudyFirstPostDate,StudyFirstSubmitDate,ResultsFirstPostDate,LastUpdatePostDate")
S = requests.Session()

def fetch(term):
    out, token, total = [], None, None
    while True:
        p = {"format": "json", "pageSize": 1000, "countTotal": "true",
             "fields": FIELDS, "query.term": term}
        if token: p["pageToken"] = token
        r = S.get(U, params=p, timeout=90)
        if r.status_code in (403, 429):
            print(r.status_code, "HARD STOP", term); sys.exit(2)
        r.raise_for_status(); d = r.json()
        if total is None: total = d.get("totalCount")
        out += d.get("studies", []); token = d.get("nextPageToken")
        if not token: break
        time.sleep(0.12)
    assert len(out) == total, (term, len(out), total)
    print(term, "total", total, flush=True)
    return out

def total_only(term=None):
    p = {"format": "json", "pageSize": 1, "countTotal": "true", "fields": "NCTId"}
    if term: p["query.term"] = term
    r = S.get(U, params=p, timeout=90)
    if r.status_code in (403, 429):
        print(r.status_code, "HARD STOP total"); sys.exit(2)
    r.raise_for_status(); return r.json().get("totalCount")

def get(s, *path):
    x = s
    for k in path:
        if not isinstance(x, dict): return None
        x = x.get(k)
    return x

def parse(v):
    if not v or len(v) != 10: return None
    try: return datetime.date.fromisoformat(v)
    except ValueError: return None

def era(y):
    return "<=2014" if y <= 2014 else "2015-17" if y <= 2017 else "2018-22" if y <= 2022 else "2023-26"

def dist(dates):
    ds = [d for d in dates if d]; n = len(ds)
    if not n: return {"n_dayprec": 0}
    c = collections.Counter(d.day for d in ds); jan = [d for d in ds if d.month == 1]
    return {"n_dayprec": n, "day1_n": c[1], "day1_pct": round(100*c[1]/n, 3),
            "day15_pct": round(100*c[15]/n, 3), "day2_pct": round(100*c[2]/n, 3),
            "weekend_pct": round(100*sum(d.weekday() >= 5 for d in ds)/n, 3),
            "jan_n": len(jan), "jan1_n": sum(d.day == 1 for d in jan),
            "jan1_pct_of_jan": round(100*sum(d.day == 1 for d in jan)/len(jan), 3) if jan else None,
            "lastday_pct": round(100*sum(d.day == calendar.monthrange(d.year, d.month)[1] for d in ds)/n, 3)}

def struct(s, name): return get(s, "protocolSection", "statusModule", name) or {}
def stype(s): return get(s, "protocolSection", "designModule", "studyType")
def sponsor(s): return get(s, "protocolSection", "sponsorCollaboratorsModule", "leadSponsor", "class")

SYS = [("study_first_post", lambda s: parse(struct(s, "studyFirstPostDateStruct").get("date"))),
       ("study_first_submit", lambda s: parse(get(s, "protocolSection", "statusModule", "studyFirstSubmitDate"))),
       ("results_first_post", lambda s: parse(struct(s, "resultsFirstPostDateStruct").get("date"))),
       ("last_update_post", lambda s: parse(struct(s, "lastUpdatePostDateStruct").get("date")))]

def joint(pairs):
    n = len(pairs)
    if not n: return {"n_pairs": 0}
    s1 = sum(a.day == 1 for a, b in pairs); p1 = sum(b.day == 1 for a, b in pairs)
    plast = sum(b.day == calendar.monthrange(b.year, b.month)[1] for a, b in pairs)
    j_1_last = sum(a.day == 1 and b.day == calendar.monthrange(b.year, b.month)[1] for a, b in pairs)
    j_1_1 = sum(a.day == 1 and b.day == 1 for a, b in pairs)
    def wm(a, b, shift=0):  # D8 definition: k>0 calendar months, b.day == a.day+shift
        k = (b.year*12 + b.month) - (a.year*12 + a.month)
        return k > 0 and b.day == a.day + shift
    def wm_shifted(a, b, days):  # diagnostic only: +1 shift is contaminated by the
        # start-day-1 x PCD-last-day boundary pair (b+1 = 1st of next month), so
        # shifted neighbours are NOT used as a baseline in the README.
        return wm(a, b + datetime.timedelta(days=days))
    w = sum(wm(a, b) for a, b in pairs)
    w_m = sum(wm(a, b, -1) for a, b in pairs); w_p = sum(wm(a, b, 1) for a, b in pairs)
    w_sm = sum(wm_shifted(a, b, -1) for a, b in pairs); w_sp = sum(wm_shifted(a, b, 1) for a, b in pairs)
    cs = collections.Counter(a.day for a, b in pairs); cp = collections.Counter(b.day for a, b in pairs)
    indep_wm = sum((cs[d]/n) * (cp[d]/n) for d in range(1, 32))
    dur = sorted((b - a).days for a, b in pairs)
    yr = sum(b.month == a.month and b.day == a.day and b.year > a.year for a, b in pairs)
    anniv = sum(d in (365, 730, 1095, 1460, 1825) for d in dur)
    anniv_nb = sum(d in (364, 366, 729, 731, 1094, 1096, 1459, 1461, 1824, 1826) for d in dur)
    sub1 = [(a, b) for a, b in pairs if a.day == 1]; subN = [(a, b) for a, b in pairs if a.day != 1]
    return {"n_pairs": n, "start_day1_n": s1, "start_day1_pct": round(100*s1/n, 3),
            "pcd_day1_pct": round(100*p1/n, 3), "pcd_lastday_pct": round(100*plast/n, 3),
            "joint_start1_pcdlast_n": j_1_last, "joint_start1_pcdlast_pct": round(100*j_1_last/n, 3),
            "indep_expected_pct": round(100*(s1/n)*(plast/n), 3),
            "joint_over_indep": round(j_1_last/(n*(s1/n)*(plast/n)), 3) if s1 and plast else None,
            "joint_start1_pcd1_n": j_1_1, "joint_start1_pcd1_pct": round(100*j_1_1/n, 3),
            "indep_1_1_pct": round(100*(s1/n)*(p1/n), 3),
            "joint11_over_indep": round(j_1_1/(n*(s1/n)*(p1/n)), 3) if s1 and p1 else None,
            "exact_whole_calendar_months_n": w, "exact_whole_months_pct": round(100*w/n, 3),
            "neighbour_minus1day_pct": round(100*w_m/n, 3), "neighbour_plus1day_pct": round(100*w_p/n, 3),
            "whole_months_over_neighbour_mean": round(w/((w_m + w_p)/2), 3) if w_m + w_p else None,
            "shifted_neighbour_minus1day_pct": round(100*w_sm/n, 3),
            "shifted_neighbour_plus1day_pct": round(100*w_sp/n, 3),
            "indep_whole_months_expected_pct": round(100*indep_wm, 3),
            "whole_months_over_indep": round((w/n)/indep_wm, 3) if indep_wm else None,
            "whole_months_pct_start_day1_subset": round(100*sum(wm(a, b) for a, b in sub1)/len(sub1), 3) if sub1 else None,
            "n_start_day1_subset": len(sub1),
            "whole_months_pct_start_not_day1_subset": round(100*sum(wm(a, b) for a, b in subN)/len(subN), 3) if subN else None,
            "n_start_not_day1_subset": len(subN),
            "exact_year_anniversary_n": yr, "exact_year_anniversary_pct": round(100*yr/n, 3),
            "duration_365multiples_n": anniv, "duration_365mult_pct": round(100*anniv/n, 3),
            "duration_365mult_neighbours_pct_per_day": round(100*anniv_nb/2/n, 3),
            "median_duration_days": dur[n//2]}

def main():
    res = {"snapshot_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "source": "ClinicalTrials.gov API v2 studies, partitioned by StudyFirstPostDate year 1999-2026"}
    res["unfiltered_total_before"] = total_only()
    records, seen = [], set()
    part = {}
    for y in range(1999, 2027):
        batch = fetch(f"AREA[StudyFirstPostDate]RANGE[{y}-01-01,{y}-12-31]")
        part[str(y)] = len(batch)
        for s in batch:
            nct = get(s, "protocolSection", "identificationModule", "nctId")
            if nct not in seen:
                seen.add(nct); records.append(s)
    res["partition_counts_by_first_posted_year"] = part
    res["partition_sum"] = sum(part.values())
    res["unique_nct"] = len(seen)
    res["unfiltered_total_after"] = total_only()
    assert res["partition_sum"] == len(seen), (res["partition_sum"], len(seen))
    print("census", res["partition_sum"], "unique", len(seen),
          "unfiltered", res["unfiltered_total_before"], res["unfiltered_total_after"], flush=True)

    # A: system dates, full census + era (by that date's year) + sponsor class (first-post)
    res["A_system_dates_full_census"] = {}
    for label, fn in SYS:
        dates = [fn(s) for s in records]
        entry = {"overall": dist(dates), "n_records": len(records),
                 "n_missing_or_not_dayprec": sum(1 for d in dates if not d), "by_era": {}}
        for e in ["<=2014", "2015-17", "2018-22", "2023-26"]:
            entry["by_era"][e] = dist([d for d in dates if d and era(d.year) == e])
        res["A_system_dates_full_census"][label] = entry
    fp = SYS[0][1]
    res["A_study_first_post_by_lead_sponsor_class"] = {
        c: dist([fp(s) for s in records if sponsor(s) == c])
        for c in sorted({sponsor(s) for s in records if sponsor(s)})}

    # A contrast: sponsor-entered starts, same census, strata never pooled
    res["A_contrast_sponsor_entered_starts_full_census"] = {}
    for typ in ["ACTUAL", "ESTIMATED"]:
        for st in ["INTERVENTIONAL", "OBSERVATIONAL"]:
            sel = [s for s in records if stype(s) == st and struct(s, "startDateStruct").get("type") == typ]
            dates = [parse(struct(s, "startDateStruct").get("date")) for s in sel]
            res["A_contrast_sponsor_entered_starts_full_census"][f"start_{typ}_{st}"] = {
                **dist(dates), "n_typed": len(sel),
                "n_month_only": sum(1 for s in sel if len(struct(s, "startDateStruct").get("date") or "") == 7)}
    # D8 replication slice from same census: first-posted 2023
    fp23 = [s for s in records if (d := fp(s)) and d.year == 2023]
    res["A_replication_first_posted_2023"] = {"n": len(fp23), "study_first_post": dist([fp(s) for s in fp23])}
    sel = [s for s in fp23 if stype(s) == "INTERVENTIONAL" and struct(s, "startDateStruct").get("type") == "ACTUAL"]
    res["A_replication_first_posted_2023"]["start_ACTUAL_INTERVENTIONAL"] = dist(
        [parse(struct(s, "startDateStruct").get("date")) for s in sel])

    # B: joint duration, full census
    res["B_joint_duration_full_census"] = {}
    for st in ["INTERVENTIONAL", "OBSERVATIONAL"]:
        pairs, neg, typed_both = [], 0, 0
        for s in records:
            if stype(s) != st: continue
            sd, pd = struct(s, "startDateStruct"), struct(s, "primaryCompletionDateStruct")
            if sd.get("type") != "ACTUAL" or pd.get("type") != "ACTUAL": continue
            typed_both += 1
            a, b = parse(sd.get("date")), parse(pd.get("date"))
            if a and b:
                if b >= a: pairs.append((a, b, sponsor(s)))
                else: neg += 1
        ab = [(a, b) for a, b, _ in pairs]
        entry = {"n_typed_both_ACTUAL": typed_both, "n_dayprec_both": len(ab) + neg,
                 "n_pcd_before_start_excluded": neg, "overall": joint(ab), "by_pcd_era": {},
                 "duration_ge_180d": joint([(a, b) for a, b in ab if (b - a).days >= 180])}
        for e in ["<=2014", "2015-17", "2018-22", "2023-26"]:
            entry["by_pcd_era"][e] = joint([(a, b) for a, b in ab if era(b.year) == e])
        if st == "INTERVENTIONAL":
            entry["by_lead_sponsor_class"] = {
                c: joint([(a, b) for a, b, cc in pairs if cc == c])
                for c in sorted({cc for _, _, cc in pairs if cc})}
            pcd23 = [(a, b) for a, b in ab if b.year == 2023]
            entry["replication_pcd_2023"] = joint(pcd23)
        res["B_joint_duration_full_census"][st] = entry

    out = os.environ.get("APPENDIX_AGGREGATES_OUT") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "appendix_aggregates.json")
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps({k: res[k] for k in ["partition_sum", "unique_nct",
          "unfiltered_total_before", "unfiltered_total_after"]}, indent=1))
    print("wrote", out)

if __name__ == "__main__":
    main()
