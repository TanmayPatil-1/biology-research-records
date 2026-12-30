#!/usr/bin/env python3
"""Multicenter-title vs listed-location discordance census (ClinicalTrials.gov API v2).

Aggregates only: records are parsed in memory and only counts are printed/written.
Snapshot drifts as records update. Usage:
  python3 code/01_fetch_and_analyze.py [--out summary.json] [--hand-sample /tmp/hand.json]
  (normally run via ./reproduce.sh, which writes to scratch space)
--hand-sample additionally writes a stratified random sample of flagged records
(titles/summaries) to the given path for manual validation; delete after coding.
"""
import argparse, json, random, re, statistics, sys, time, urllib.parse, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

BASE = "https://clinicaltrials.gov/api/v2/studies?"
HDR = {"User-Agent": "OpenBiology-hunt aggregates-only research (bounded)"}
I = "AREA[StudyType]INTERVENTIONAL"
MULTI_PLAIN = "(AREA[OfficialTitle]multicenter OR AREA[OfficialTitle]multicentre)"
MULTI_BROAD = ('(AREA[OfficialTitle]multicenter OR AREA[OfficialTitle]multicentre OR '
               'AREA[OfficialTitle]"multi-center" OR AREA[OfficialTitle]"multi-centre")')
SINGLE = '(AREA[OfficialTitle]"single-center" OR AREA[OfficialTitle]"single-centre")'
FIELDS = ("NCTId,OfficialTitle,OverallStatus,StartDate,"
          "LeadSponsorClass,Phase,EnrollmentCount,EnrollmentType,HasResults,"
          "LocationCountry")
LIGHT = "NCTId,LeadSponsorClass,Phase,LocationCountry"

MULTI_RE = re.compile(r"multi[-\s]?(center|centre)", re.I)
PLAIN_RE = re.compile(r"multi(center|centre)", re.I)
SINGLE_RE = re.compile(r"single[-\s](center|centre)", re.I)


def fetch(query, fields):
    token = None
    while True:
        p = {"filter.advanced": query, "pageSize": 1000, "fields": fields}
        if token:
            p["pageToken"] = token
        req = urllib.request.Request(BASE + urllib.parse.urlencode(p), headers=HDR)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=180) as r:
                    d = json.load(r)
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(5 * (attempt + 1))
        time.sleep(0.15)
        print(".", end="", file=sys.stderr, flush=True)
        yield from d.get("studies", [])
        token = d.get("nextPageToken")
        if not token:
            return


def fetch_many(queries, fields, workers=8):
    """Fetch independent subqueries concurrently (bounded); aggregates only."""
    def one(q):
        return [parse(s) for s in fetch(q, fields)]
    out = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for recs in ex.map(one, queries):
            out.extend(recs)
    return out


def parse(s):
    p = s.get("protocolSection", {})
    ident = p.get("identificationModule", {})
    status = p.get("statusModule", {})
    design = p.get("designModule", {})
    locs = p.get("contactsLocationsModule", {}).get("locations", []) or []
    title = ident.get("officialTitle", "") or ""
    start = (status.get("startDateStruct", {}) or {}).get("date", "") or ""
    phases = design.get("phases") or ["MISSING"]
    enr = (design.get("enrollmentInfo", {}) or {}).get("count")
    ivs = [x.get("type") for x in
           p.get("armsInterventionsModule", {}).get("interventions", []) or []]
    return {
        "nct": ident.get("nctId"), "title": title,
        "summary": p.get("descriptionModule", {}).get("briefSummary", "") or "",
        "status": status.get("overallStatus"),
        "start": start, "year": int(start[:4]) if start[:4].isdigit() else None,
        "sponsor": (p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {})
                    or {}).get("class") or "MISSING",
        "phase": "+".join(phases), "enrollment": enr,
        "enr_type": (design.get("enrollmentInfo", {}) or {}).get("type"),
        "has_results": bool(s.get("hasResults")),
        "ivs": ivs, "nloc": len(locs),
        "ncountries": len({l.get("country") for l in locs if l.get("country")}),
        "ndistinct_fac": len({((l.get("facility") or "").lower(),
                               (l.get("city") or "").lower()) for l in locs}),
        "multi_broad": bool(MULTI_RE.search(title)),
        "multi_plain": bool(PLAIN_RE.search(title)),
        "single": bool(SINGLE_RE.search(title)),
    }


def era(y):
    if y is None: return "missing"
    if y <= 2009: return "2005-2009"
    if y <= 2014: return "2010-2014"
    if y <= 2019: return "2015-2019"
    if y <= 2022: return "2020-2022"
    return "2023-2025"


def enr_band(e):
    if not e: return "missing_or_0"
    if e < 50: return "<50"
    if e < 100: return "50-99"
    if e < 500: return "100-499"
    return ">=500"


def loc_band(n):
    if n == 0: return "0"
    if n == 1: return "1"
    if n == 2: return "2"
    if n <= 5: return "3-5"
    if n <= 10: return "6-10"
    if n <= 20: return "11-20"
    if n <= 50: return "21-50"
    return ">50"


def tabulate(recs, keyfn, flagfn):
    out = {}
    groups = defaultdict(list)
    for r in recs:
        groups[keyfn(r)].append(r)
    for k in sorted(groups, key=str):
        g = groups[k]
        out[str(k)] = {"n": len(g), "flagged": sum(flagfn(r) for r in g)}
    return out


def summarize_multi(recs, label):
    """recs: multicenter-titled; flagged = <=1 listed location."""
    flag = lambda r: r["nloc"] <= 1
    completed = [r for r in recs if r["status"] == "COMPLETED"]
    c2020 = [r for r in completed if r["year"] and 2020 <= r["year"] <= 2025]
    locs = [r["nloc"] for r in c2020]
    return {
        "label": label, "total_fetched": len(recs),
        "completed_by_era": tabulate(completed, lambda r: era(r["year"]), flag),
        "era_x_results_completed": tabulate(
            completed, lambda r: f"{era(r['year'])}|{r['has_results']}", flag),
        "completed_by_year_2015_2025": tabulate(
            [r for r in completed if r["year"] and r["year"] >= 2015],
            lambda r: r["year"], flag),
        "start2020_2025_by_status": tabulate(
            [r for r in recs if r["year"] and 2020 <= r["year"] <= 2025],
            lambda r: r["status"], flag),
        "completed2020_2025": {
            "n": len(c2020), "le1": sum(flag(r) for r in c2020),
            "exactly1": sum(r["nloc"] == 1 for r in c2020),
            "zero": sum(r["nloc"] == 0 for r in c2020),
            "ge2": sum(r["nloc"] >= 2 for r in c2020),
            "loc_distribution": dict(Counter(loc_band(n) for n in locs)),
            "loc_median": statistics.median(locs) if locs else None,
            "loc_mean": round(statistics.mean(locs), 2) if locs else None,
            "loc_median_ge2": (statistics.median([n for n in locs if n >= 2])
                               if any(n >= 2 for n in locs) else None),
            "by_sponsor": tabulate(c2020, lambda r: r["sponsor"], flag),
            "by_phase": tabulate(c2020, lambda r: r["phase"], flag),
            "by_enrollment": tabulate(c2020, lambda r: enr_band(r["enrollment"]), flag),
            "by_has_results": tabulate(c2020, lambda r: r["has_results"], flag),
            "sponsor_x_results": tabulate(
                c2020, lambda r: f"{r['sponsor']}|{r['has_results']}", flag),
            "phase_x_results": tabulate(
                c2020, lambda r: f"{r['phase']}|{r['has_results']}", flag),
            "by_enr_type": tabulate(c2020, lambda r: r["enr_type"], flag),
            "flagged_enrollment_median": (
                statistics.median([r["enrollment"] for r in c2020
                                   if flag(r) and r["enrollment"]])
                if any(flag(r) and r["enrollment"] for r in c2020) else None),
            "flagged_ge100_enrollment": sum(
                1 for r in c2020 if flag(r) and (r["enrollment"] or 0) >= 100),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--hand-sample")
    args = ap.parse_args()
    out = {"snapshot_note": "API v2 live query; record snapshot date at run time"}

    # Broad multicenter-titled interventional, start 2005-2025, all statuses
    multi_qs = [f"{I} AND {MULTI_BROAD} AND AREA[OverallStatus]COMPLETED "
                f"AND AREA[StartDate]RANGE[{a}-01-01,{b}-12-31]"
                for a, b in [(2005, 2009), (2010, 2014), (2015, 2019), (2020, 2025)]]
    multi_qs.append(f"{I} AND {MULTI_BROAD} AND NOT AREA[OverallStatus]COMPLETED "
                    "AND AREA[StartDate]RANGE[2020-01-01,2025-12-31]")
    multi = fetch_many(multi_qs, FIELDS)
    out["multi_broad"] = summarize_multi(multi, "broad (incl. multi-center hyphen)")
    out["multi_plain_only"] = summarize_multi(
        [r for r in multi if r["multi_plain"]], "plain multicenter/multicentre")
    out["multi_hyphen_only"] = summarize_multi(
        [r for r in multi if not r["multi_plain"]], "hyphen/space multi-center only")

    # Reverse: single-center titled
    single_qs = [f"{I} AND {SINGLE} AND AREA[OverallStatus]COMPLETED "
                 f"AND AREA[StartDate]RANGE[{a}-01-01,{b}-12-31]"
                 for a, b in [(2005, 2009), (2010, 2014), (2015, 2019), (2020, 2025)]]
    single_qs.append(f"{I} AND {SINGLE} AND NOT AREA[OverallStatus]COMPLETED "
                     "AND AREA[StartDate]RANGE[2020-01-01,2025-12-31]")
    single = fetch_many(single_qs, FIELDS)
    scomp = [r for r in single if r["status"] == "COMPLETED"]
    s2020 = [r for r in scomp if r["year"] and 2020 <= r["year"] <= 2025]
    out["single_reverse"] = {
        "completed_by_era_ge2": tabulate(scomp, lambda r: era(r["year"]),
                                         lambda r: r["nloc"] >= 2),
        "completed2020_2025": {
            "n": len(s2020), "ge2": sum(r["nloc"] >= 2 for r in s2020),
            "exactly1": sum(r["nloc"] == 1 for r in s2020),
            "zero": sum(r["nloc"] == 0 for r in s2020),
            "loc_distribution": dict(Counter(loc_band(r["nloc"]) for r in s2020)),
            "by_sponsor_ge2": tabulate(s2020, lambda r: r["sponsor"],
                                       lambda r: r["nloc"] >= 2),
            "by_phase_ge2": tabulate(s2020, lambda r: r["phase"],
                                     lambda r: r["nloc"] >= 2),
            "also_multi_titled": sum(r["multi_broad"] for r in s2020),
        },
        "start2020_2025_by_status_ge2": tabulate(
            [r for r in single if r["year"] and 2020 <= r["year"] <= 2025],
            lambda r: r["status"], lambda r: r["nloc"] >= 2),
    }

    # Observational secondary slice
    obs = [parse(s) for s in fetch(
        f"AREA[StudyType]OBSERVATIONAL AND {MULTI_BROAD} AND "
        "AREA[OverallStatus]COMPLETED AND AREA[StartDate]RANGE[2020-01-01,2025-12-31]",
        "NCTId,OfficialTitle,LocationCountry")]
    out["observational_completed2020_2025_multi_broad"] = {
        "n": len(obs), "le1": sum(r["nloc"] <= 1 for r in obs),
        "plain_n": sum(r["multi_plain"] for r in obs),
        "plain_le1": sum(r["nloc"] <= 1 for r in obs if r["multi_plain"])}

    # Summary-only substitute field (B8 replication + broad title exclusion)
    summ = [parse(s) for s in fetch(
        f"{I} AND (AREA[BriefSummary]multicenter OR AREA[BriefSummary]multicentre) "
        f"AND NOT {MULTI_BROAD} AND AREA[OverallStatus]COMPLETED "
        "AND AREA[StartDate]RANGE[2020-01-01,2025-12-31]", LIGHT)]
    out["summary_only_completed2020_2025"] = {
        "n": len(summ), "le1": sum(r["nloc"] <= 1 for r in summ)}

    # Full completed population cross-tab (consequence quantification)
    for lab, rng in [("2015_2019", "RANGE[2015-01-01,2019-12-31]"),
                     ("2020_2025", "RANGE[2020-01-01,2025-12-31]")]:
        y0, y1 = (2015, 2019) if lab == "2015_2019" else (2020, 2025)
        pop = fetch_many(
            [f"{I} AND AREA[OverallStatus]COMPLETED AND "
             f"AREA[StartDate]RANGE[{y}-01-01,{y}-12-31]"
             for y in range(y0, y1 + 1)], LIGHT)

        multi_ncts = {r["nct"] for r in multi}
        single_ncts = {r["nct"] for r in single}

        def title_class(r):
            m, sg = r["nct"] in multi_ncts, r["nct"] in single_ncts
            if m and sg: return "both"
            if m: return "multi_title"
            if sg: return "single_title"
            return "neither"

        def fac_class(r):
            return "zero" if r["nloc"] == 0 else "exactly1" if r["nloc"] == 1 else "ge2"

        cross = Counter((title_class(r), fac_class(r)) for r in pop)
        entry = {
            "n": len(pop),
            "facility": dict(Counter(fac_class(r) for r in pop)),
            "title": dict(Counter(title_class(r) for r in pop)),
            "cross_title_x_facility": {f"{a}|{b}": v for (a, b), v in
                                       sorted(cross.items())},
            "loc_distribution": dict(Counter(loc_band(r["nloc"]) for r in pop)),
        }
        if lab == "2020_2025":
            entry["by_sponsor"] = {}
            for sp in sorted({r["sponsor"] for r in pop}):
                g = [r for r in pop if r["sponsor"] == sp]
                entry["by_sponsor"][sp] = {
                    "n": len(g),
                    "facility_exactly1": sum(r["nloc"] == 1 for r in g),
                    "facility_ge2": sum(r["nloc"] >= 2 for r in g),
                    "multi_title_le1": sum(r["nct"] in multi_ncts and r["nloc"] <= 1
                                           for r in g),
                    "single_title_ge2": sum(r["nct"] in single_ncts and r["nloc"] >= 2
                                            for r in g),
                }
            entry["by_phase"] = {}
            for ph in sorted({r["phase"] for r in pop}):
                g = [r for r in pop if r["phase"] == ph]
                entry["by_phase"][ph] = {
                    "n": len(g),
                    "facility_exactly1": sum(r["nloc"] == 1 for r in g),
                    "multi_title_n": sum(r["nct"] in multi_ncts for r in g),
                    "multi_title_le1": sum(r["nct"] in multi_ncts and r["nloc"] <= 1
                                           for r in g),
                }
        out[f"population_completed_{lab}"] = entry

    if args.hand_sample:
        flagged = [r for r in multi if r["status"] == "COMPLETED"
                   and r["year"] and 2020 <= r["year"] <= 2025 and r["nloc"] <= 1]
        rng = random.Random(20261230)
        plain = [r for r in flagged if r["multi_plain"]]
        hyph = [r for r in flagged if not r["multi_plain"]]
        sample = rng.sample(plain, 75) + rng.sample(hyph, 75)
        rng.shuffle(sample)
        ids = ",".join(r["nct"] for r in sample)
        p = {"filter.ids": ids, "pageSize": 1000,
             "fields": "NCTId,BriefSummary,DetailedDescription"}
        req = urllib.request.Request(BASE + urllib.parse.urlencode(p), headers=HDR)
        with urllib.request.urlopen(req, timeout=180) as resp:
            extra = {parse(x)["nct"]: x for x in json.load(resp).get("studies", [])}
        for r in sample:
            dm = (extra.get(r["nct"], {}).get("protocolSection", {})
                  .get("descriptionModule", {}))
            r["summary"] = dm.get("briefSummary", "") or ""
            r["detailed"] = dm.get("detailedDescription", "") or ""
        with open(args.hand_sample, "w") as f:
            json.dump(sample, f)
        out["hand_sample"] = {"plain_flagged_pool": len(plain),
                              "hyphen_flagged_pool": len(hyph),
                              "sampled": len(sample), "seed": 20261230}

    text = json.dumps(out, indent=1)
    if args.out:
        with open(args.out, "w") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
