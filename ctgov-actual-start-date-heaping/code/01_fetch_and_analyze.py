#!/usr/bin/env python3
"""ClinicalTrials.gov API v2 census of date heaping. Aggregates only out.

Fetch: partitioned by StudyFirstPostDate year 1999-2026 (disjoint,
exhaustive; partition totalCounts summed vs unfiltered totalCount),
pageSize=1000, 8 parallel partition streams, pageToken within partition.
Raw rows held in memory only (interned tuples), never written to disk.
Endpoint: GET https://clinicaltrials.gov/api/v2/studies
  ?format=json&pageSize=1000&countTotal=true&fields=<FIELDS>
  &query.term=AREA[StudyFirstPostDate]RANGE[YYYY-01-01,YYYY-12-31]
"""
import calendar, csv, json, math, os, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import requests

BASE = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ("NCTId,StudyType,OverallStatus,Phase,LeadSponsorClass,StartDate,"
          "StartDateType,PrimaryCompletionDate,PrimaryCompletionDateType,"
          "CompletionDate,CompletionDateType,StudyFirstPostDate,"
          "StudyFirstSubmitDate")
OUT = os.path.dirname(os.path.abspath(__file__))
I = sys.intern
# record tuple: type,status,phases,sponsor, start_d,start_t, pcd_d,pcd_t,
#               comp_d,comp_t, post, submit
FIDX = {"start": (4, 5), "pcd": (6, 7), "completion": (8, 9)}

def extract(st):
    sm = st.get("statusModule", {})
    def ds(key):
        v = sm.get(key) or {}
        return (I(v["date"]) if v.get("date") else None,
                I(v["type"]) if v.get("type") else None)
    sd, stt = ds("startDateStruct"); pd, pt = ds("primaryCompletionDateStruct")
    cd, ct = ds("completionDateStruct")
    dm = st.get("designModule", {})
    return (st["identificationModule"]["nctId"],
            I(dm["studyType"]) if dm.get("studyType") else None,
            I(sm["overallStatus"]) if sm.get("overallStatus") else None,
            I("|".join(dm.get("phases") or []) or "NA"),
            I((st.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {})
               or {}).get("class") or "MISSING"),
            sd, stt, pd, pt, cd, ct,
            I((sm.get("studyFirstPostDateStruct") or {}).get("date") or "") or None,
            I(sm.get("studyFirstSubmitDate") or "") or None)

def fetch_partition(year):
    q = f"AREA[StudyFirstPostDate]RANGE[{year}-01-01,{year}-12-31]"
    rows, token, total = [], None, None
    s = requests.Session()
    while True:
        params = {"format": "json", "pageSize": 1000, "countTotal": "true",
                  "fields": FIELDS, "query.term": q}
        if token:
            params["pageToken"] = token
        for attempt in range(6):
            try:
                r = s.get(BASE, params=params, timeout=90)
                if r.status_code == 429:
                    time.sleep(20 * (attempt + 1)); continue
                r.raise_for_status(); break
            except requests.RequestException:
                if attempt == 5: raise
                time.sleep(5 * (attempt + 1))
        d = r.json()
        total = d.get("totalCount", total)
        rows.extend(extract(x["protocolSection"]) for x in d.get("studies", []))
        token = d.get("nextPageToken")
        if not token:
            break
    assert len(rows) == total, (year, len(rows), total)
    print(year, total, flush=True)
    return year, total, rows

_parse_cache = {}
def parse(s):
    """-> (precision, y, m, d); precision day/month/year/missing/other"""
    if s in _parse_cache: return _parse_cache[s]
    if not s: out = ("missing", None, None, None)
    else:
        p = s.split("-")
        try:
            if len(p) == 3: out = ("day", int(p[0]), int(p[1]), int(p[2]))
            elif len(p) == 2: out = ("month", int(p[0]), int(p[1]), None)
            elif len(p) == 1 and len(p[0]) == 4: out = ("year", int(p[0]), None, None)
            else: out = ("other", None, None, None)
        except ValueError:
            out = ("other", None, None, None)
    _parse_cache[s] = out
    return out

_dim_cache = {}
def dim(y, m):
    k = (y, m)
    if k not in _dim_cache:
        _dim_cache[k] = calendar.monthrange(y, m)[1]
    return _dim_cache[k]

_wd1_cache = {}
def wd_first(y, m):
    k = (y, m)
    if k not in _wd1_cache:
        _wd1_cache[k] = date(y, m, 1).weekday()
    return _wd1_cache[k]

def wilson(k, n):
    if not n: return (None, None)
    z, p = 1.959964, k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (round(100 * (c - h), 3), round(100 * (c + h), 3))

def pct(k, n):
    return round(100 * k / n, 3) if n else None

def era(y):
    if y is None: return "missing"
    if y <= 2004: return "<=2004"
    if y <= 2009: return "2005-09"
    if y <= 2014: return "2010-14"
    if y <= 2019: return "2015-19"
    if y <= 2022: return "2020-22"
    if y <= 2026: return "2023-26"
    return ">=2027"

def main():
    snapshot = date.today().isoformat()
    snap = date.fromisoformat(snapshot)
    r = requests.get(BASE, params={"format": "json", "pageSize": 1,
                     "countTotal": "true"}, timeout=60)
    grand_total = r.json()["totalCount"]
    years = list(range(1999, 2027))
    with ThreadPoolExecutor(8) as ex:
        fetched = list(ex.map(fetch_partition, years))
    partitions = {str(y): t for y, t, _ in fetched}
    recs = [row[1:] for _, _, rows in fetched for row in rows]
    ncts = {row[0] for _, _, rows in fetched for row in rows}
    print(f"snapshot={snapshot} grand={grand_total} "
          f"part_sum={sum(partitions.values())} recs={len(recs)} "
          f"unique_nct={len(ncts)}", flush=True)
    unique_nct = len(ncts)
    del fetched, ncts

    by_type = Counter()
    # FS[(field,typ,stype)] = dict(prec,dom,dimc,jan,jan1,last)
    FS = defaultdict(lambda: {"prec": Counter(), "dom": Counter(),
                              "dimc": Counter(), "jan": 0, "jan1": 0, "last": 0})
    # STR[(name,key)] = [typed, dayprec, day1, last, month_only]
    STR = defaultdict(lambda: [0, 0, 0, 0, 0])
    # WK[(field,stype)] start/pcd/comp ACTUAL
    WK = defaultdict(Counter)
    # FLIP[name] counter
    FLIP = defaultdict(Counter)
    SENS = defaultdict(lambda: [0, 0, 0, 0, 0])
    anom = {f: Counter() for f in FIDX}

    def add_str(name, key, parsed):
        c = STR[(name, str(key))]
        c[0] += 1
        if parsed[0] == "day":
            c[1] += 1
            if parsed[3] == 1: c[2] += 1
            if parsed[3] == dim(parsed[1], parsed[2]): c[3] += 1
        elif parsed[0] == "month":
            c[4] += 1

    def add_sens(name, parsed):
        c = SENS[name]
        c[0] += 1
        if parsed[0] == "day":
            c[1] += 1
            if parsed[3] == 1: c[2] += 1
            if parsed[3] == dim(parsed[1], parsed[2]): c[3] += 1
        elif parsed[0] == "month":
            c[4] += 1

    for rec in recs:
        typ, status, phases, sponsor = rec[0], rec[1], rec[2], rec[3]
        by_type[typ] += 1
        interv = typ == "INTERVENTIONAL"
        parsed = {}
        for field, (di, ti) in FIDX.items():
            p = parse(rec[di]); parsed[field] = p
            t = rec[ti]
            if not rec[di]: anom[field]["missing_date_all_types"] += 1
            if t == "ACTUAL" and p[0] == "day" and date(p[1], p[2], p[3]) > snap:
                anom[field]["actual_dayprec_after_snapshot"] += 1
            if t == "ACTUAL" and p[1] is not None and p[1] < 1950:
                anom[field]["actual_before_1950"] += 1
            stypes = ["ALL"] + ([typ] if typ in ("INTERVENTIONAL", "OBSERVATIONAL") else [])
            for stype in stypes:
                if t is None and stype != "ALL":
                    continue
                fs = FS[(field, t, stype)]
                fs["prec"][p[0]] += 1
                if p[0] == "day":
                    fs["dom"][p[3]] += 1
                    fs["dimc"][dim(p[1], p[2])] += 1
                    if p[3] == dim(p[1], p[2]): fs["last"] += 1
                    if p[2] == 1:
                        fs["jan"] += 1
                        if p[3] == 1: fs["jan1"] += 1
            # weekday counters: ACTUAL only
            if t == "ACTUAL" and p[0] == "day" and 1900 <= p[1] <= 2100:
                for stype in (["ALL", "INTERVENTIONAL"] if interv else ["ALL"]):
                    if field != "start" and stype == "ALL":
                        continue
                    w = WK[(field, stype)]
                    w["n"] += 1
                    w[f"m{p[2]}_n"] += 1
                    if p[3] == 1: w[f"m{p[2]}_d1"] += 1
                    we1 = wd_first(p[1], p[2]) >= 5
                    w["first_we_n" if we1 else "first_wd_n"] += 1
                    if p[3] == 1:
                        w["first_we_d1" if we1 else "first_wd_d1"] += 1
                    if 2 <= p[3] <= 28:
                        w["mid_n"] += 1
                        if (wd_first(p[1], p[2]) + p[3] - 1) % 7 >= 5:
                            w["mid_we"] += 1
                    if p[2] == 1:
                        jwe = wd_first(p[1], 1) >= 5
                        w["jan_we_n" if jwe else "jan_wd_n"] += 1
                        if p[3] == 1:
                            w["jan_we_d1" if jwe else "jan_wd_d1"] += 1
        # strata
        sp, pp = parsed["start"], parse(rec[10])
        if sp[0] in ("day", "month") and pp[0] == "day":
            reg = ("post_before_start_month" if (pp[1], pp[2]) < (sp[1], sp[2])
                   else "post_same_month" if (pp[1], pp[2]) == (sp[1], sp[2])
                   else "post_after_start_month")
        else:
            reg = "unknown"
        if interv and rec[5] == "ACTUAL":
            add_str("start_ACTUAL_interv_by_sponsor", sponsor, sp)
            add_str("start_ACTUAL_interv_by_era_start", era(sp[1]), sp)
            add_str("start_ACTUAL_interv_by_era_post", era(pp[1]), sp)
            add_str("start_ACTUAL_interv_by_year_start", sp[1], sp)
            add_str("start_ACTUAL_interv_by_phase", phases, sp)
            add_str("start_ACTUAL_interv_by_status", status, sp)
            add_str("start_ACTUAL_interv_by_reg_timing", reg, sp)
            add_str("start_ACTUAL_interv_sponsor_x_era",
                    f"{sponsor}|{era(sp[1])}", sp)
            add_sens("primary_all_interv", sp)
            if status != "UNKNOWN": add_sens("excl_unknown_status", sp)
            if status != "WITHDRAWN": add_sens("excl_withdrawn", sp)
            if status == "COMPLETED": add_sens("completed_only", sp)
            if sp[1] and 2000 <= sp[1] <= 2026: add_sens("start_2000_2026", sp)
            if sp[1] and 2015 <= sp[1] <= 2022: add_sens("start_2015_2022_era", sp)
            if reg == "post_before_start_month":
                add_sens("post_before_start_month_only", sp)
            if reg == "post_after_start_month":
                add_sens("post_after_start_month_only", sp)
        if typ == "OBSERVATIONAL" and rec[5] == "ACTUAL":
            add_str("start_ACTUAL_obs_by_sponsor", sponsor, sp)
        if interv and rec[5] == "ESTIMATED":
            add_str("start_ESTIMATED_interv_by_sponsor", sponsor, sp)
            add_str("start_ESTIMATED_interv_by_era_start", era(sp[1]), sp)
        if interv:
            for field, ti in (("pcd", 7), ("completion", 9)):
                if rec[ti] == "ACTUAL":
                    add_str(f"{field}_ACTUAL_interv_by_sponsor", sponsor, parsed[field])
                    add_str(f"{field}_ACTUAL_interv_by_era", era(parsed[field][1]), parsed[field])
                    add_str(f"{field}_ACTUAL_interv_by_status", status, parsed[field])
        # flip-risk
        if rec[5] == "ACTUAL":
            variants = ["flip_all_post"]
            if interv:
                variants += ["flip_interv_post", f"flip_interv_sponsor_{sponsor}",
                             f"flip_interv_era_{era(sp[1])}"]
            if typ == "OBSERVATIONAL":
                variants.append("flip_obs_post")
            for vname, rp in [(v, pp) for v in variants] + \
                    ([("flip_interv_submit", parse(rec[11]))] if interv else []):
                f = FLIP[vname]
                if sp[0] == "month":
                    f["month_only"] += 1
                    if rp[0] == "day" and (rp[1], rp[2]) == (sp[1], sp[2]):
                        f["month_only_same_month"] += 1
                    continue
                if sp[0] != "day" or rp[0] != "day":
                    continue
                f["n_dp"] += 1
                if sp[3] == 1: f["d1"] += 1
                sdate, pdate = date(sp[1], sp[2], sp[3]), date(rp[1], rp[2], rp[3])
                f["before" if sdate < pdate else
                  "equals" if sdate == pdate else "after"] += 1
                if (rp[1], rp[2]) == (sp[1], sp[2]) and rp[3] > 1:
                    f["cohort"] += 1
                    f["cohort_exp_x1000"] += 1000 / dim(sp[1], sp[2])
                    if sp[3] == 1: f["flip"] += 1
    del recs

    S = {"snapshot_date": snapshot, "grand_total_unfiltered": grand_total,
         "partition_sum": sum(partitions.values()),
         "records_fetched": sum(by_type.values()), "unique_nct": unique_nct,
         "partitions": partitions, "by_study_type": dict(by_type),
         "anomalies": {f: dict(anom[f]) for f in anom}}

    field_summary, dom_rows = {}, []
    for (field, t, stype), fs in sorted(FS.items(), key=lambda kv: str(kv[0])):
        n = sum(fs["dom"].values())
        typed = sum(fs["prec"].values())
        exp = {d: sum(c / dm for dm, c in fs["dimc"].items() if dm >= d)
               for d in range(1, 32)}
        exp_last = sum(c / dm for dm, c in fs["dimc"].items())
        chi2 = sum((fs["dom"][d] - exp[d]) ** 2 / exp[d]
                   for d in range(1, 32) if exp[d] > 0)
        field_summary[f"{field}|{t}|{stype}"] = {
            "n_records_with_type": typed, "precision": dict(fs["prec"]),
            "month_only_share_of_typed_pct": pct(fs["prec"]["month"], typed),
            "n_day_precision": n, "day1_n": fs["dom"][1],
            "day1_pct": pct(fs["dom"][1], n),
            "day1_wilson95": wilson(fs["dom"][1], n),
            "day1_uniform_expected_pct": pct(exp[1], n),
            "day1_excess_pp": round(pct(fs["dom"][1], n) - pct(exp[1], n), 3) if n else None,
            "day1_ratio_to_uniform": round(fs["dom"][1] / exp[1], 3) if exp[1] else None,
            "mean_share_days2_28_pct": pct(sum(fs["dom"][d] for d in range(2, 29)) / 27, n),
            "day15_pct": pct(fs["dom"][15], n),
            "lastday_n": fs["last"], "lastday_pct": pct(fs["last"], n),
            "lastday_uniform_expected_pct": pct(exp_last, n),
            "jan_share_pct": pct(fs["jan"], n), "jan1_n": fs["jan1"],
            "jan1_pct_of_jan": pct(fs["jan1"], fs["jan"]),
            "jan1_pct_of_all": pct(fs["jan1"], n),
            "chi2_vs_uniform_df30": round(chi2, 1)}
        if stype in ("INTERVENTIONAL", "ALL"):
            for d in range(1, 32):
                dom_rows.append([field, t, stype, d, fs["dom"][d],
                                 pct(fs["dom"][d], n), round(exp[d], 1),
                                 pct(exp[d], n)])
    S["field_summary"] = field_summary
    with open(os.path.join(OUT, "day_of_month.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["field", "date_type", "study_type", "day_of_month",
                    "count", "share_pct", "uniform_expected_count",
                    "uniform_expected_share_pct"])
        w.writerows(dom_rows)

    def strat_out(name):
        out = {}
        for (nm, key), c in sorted(STR.items()):
            if nm != name: continue
            out[key] = {"n_typed": c[0], "n_dayprec": c[1], "day1_n": c[2],
                        "day1_pct": pct(c[2], c[1]),
                        "day1_wilson95": wilson(c[2], c[1]),
                        "lastday_pct": pct(c[3], c[1]),
                        "month_only_n": c[4],
                        "month_only_pct_of_typed": pct(c[4], c[0])}
        return out
    for name in sorted({nm for nm, _ in STR}):
        S[name] = strat_out(name)

    def wk_out(field, stype):
        w = WK[(field, stype)]
        return {"n_dayprec": w["n"],
                "day1_pct_when_1st_weekend": pct(w["first_we_d1"], w["first_we_n"]),
                "n_1st_weekend": w["first_we_n"],
                "day1_pct_when_1st_weekday": pct(w["first_wd_d1"], w["first_wd_n"]),
                "n_1st_weekday": w["first_wd_n"],
                "weekend_share_days2_28_pct": pct(w["mid_we"], w["mid_n"]),
                "jan1_pct_of_jan_when_jan1_weekend": pct(w["jan_we_d1"], w["jan_we_n"]),
                "n_jan_jan1_weekend": w["jan_we_n"],
                "jan1_pct_of_jan_when_jan1_weekday": pct(w["jan_wd_d1"], w["jan_wd_n"]),
                "n_jan_jan1_weekday": w["jan_wd_n"],
                "day1_pct_by_month": {str(m): pct(w[f"m{m}_d1"], w[f"m{m}_n"])
                                      for m in range(1, 13)}}
    S["weekday_start_ACTUAL_interv"] = wk_out("start", "INTERVENTIONAL")
    S["weekday_start_ACTUAL_all"] = wk_out("start", "ALL")
    S["weekday_pcd_ACTUAL_interv"] = wk_out("pcd", "INTERVENTIONAL")
    S["weekday_completion_ACTUAL_interv"] = wk_out("completion", "INTERVENTIONAL")

    def flip_out(name):
        f = FLIP[name]
        exp = f["cohort_exp_x1000"] / 1000
        return {"n_actual_dayprec_with_post": f["n_dp"], "day1_n": f["d1"],
                "flip_zone_n": f["flip"],
                "flip_pct_of_actual_dayprec": pct(f["flip"], f["n_dp"]),
                "flip_pct_of_day1": pct(f["flip"], f["d1"]),
                "same_month_cohort_n": f["cohort"],
                "flip_uniform_expected_n": round(exp, 1),
                "flip_excess_n": round(f["flip"] - exp, 1),
                "flip_excess_pct_of_actual_dayprec": pct(f["flip"] - exp, f["n_dp"]),
                "recorded_order": {"start_before_post": f["before"],
                                   "start_equals_post": f["equals"],
                                   "start_after_post": f["after"]},
                "recorded_prospective_pct": pct(f["after"] + f["equals"], f["n_dp"]),
                "month_only_actual_n": f["month_only"],
                "month_only_post_same_month_n": f["month_only_same_month"],
                "month_only_ambiguous_pct_of_month_only": pct(
                    f["month_only_same_month"], f["month_only"])}
    S["flip_interv_post"] = flip_out("flip_interv_post")
    S["flip_all_post"] = flip_out("flip_all_post")
    S["flip_obs_post"] = flip_out("flip_obs_post")
    S["flip_interv_submit"] = flip_out("flip_interv_submit")
    S["flip_interv_by_sponsor"] = {sp: flip_out(f"flip_interv_sponsor_{sp}")
        for sp in ["INDUSTRY", "OTHER", "OTHER_GOV", "FED"]}
    S["flip_interv_by_era_start"] = {e: flip_out(f"flip_interv_era_{e}")
        for e in ["<=2004", "2005-09", "2010-14", "2015-19", "2020-22", "2023-26"]}

    S["sensitivities"] = {name: {"n_typed": c[0], "n_dayprec": c[1],
        "day1_n": c[2], "day1_pct": pct(c[2], c[1]),
        "day1_wilson95": wilson(c[2], c[1]), "lastday_pct": pct(c[3], c[1]),
        "month_only_n": c[4], "month_only_pct_of_typed": pct(c[4], c[0])}
        for name, c in sorted(SENS.items())}

    json.dump(S, open(os.path.join(OUT, "aggregates.json"), "w"), indent=1)
    with open(os.path.join(OUT, "strata_start_actual_interv.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["dimension", "value", "n_typed", "n_dayprec", "day1_n",
                    "day1_pct", "wilson_lo", "wilson_hi", "lastday_pct",
                    "month_only_n", "month_only_pct_of_typed"])
        for dimname in ["by_sponsor", "by_era_start", "by_era_post", "by_phase",
                    "by_status", "by_reg_timing", "by_year_start"]:
            for k, v in S[f"start_ACTUAL_interv_{dimname}"].items():
                w.writerow([dimname, k, v["n_typed"], v["n_dayprec"], v["day1_n"],
                            v["day1_pct"], v["day1_wilson95"][0],
                            v["day1_wilson95"][1], v["lastday_pct"],
                            v["month_only_n"], v["month_only_pct_of_typed"]])
    print(json.dumps(S["field_summary"]["start|ACTUAL|INTERVENTIONAL"], indent=1))
    print(json.dumps(S["flip_interv_post"], indent=1))
    print("DONE")

if __name__ == "__main__":
    main()
