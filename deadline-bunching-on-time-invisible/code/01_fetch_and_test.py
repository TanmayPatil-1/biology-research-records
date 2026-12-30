#!/usr/bin/env python3
"""Deadline bunching in ClinicalTrials.gov results submission, by lead sponsor class.

Discovery cohort: primary completion date (PCD) 2018-2023.
Confirmatory held-out cohort: PCD 2024 (disjoint; hypotheses/thresholds fixed in
results/PRESTATE.md before the held-out pull). Secondary descriptive: PCD 2025H1.

Universe (HLACT-like approximation, identical across cohorts): INTERVENTIONAL,
COMPLETED/TERMINATED, >=1 US site, DRUG/BIOLOGICAL, Phase 2/3/4.
Endpoints: submit lag 331-365 d share; posted<=365 among on-time submitters;
submit<=365 share. INDUSTRY vs OTHER lead sponsor class.
Source: ClinicalTrials.gov API v2. Raw API caches and the trial-level CSV
go to scratch outside this package (never data/; not redistributed);
aggregate results go to results/.
"""
import urllib.request, urllib.parse, json, csv, re, math, os, datetime, collections, statistics, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH")
           or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "deadline-bunching-on-time-invisible-scratch"))
os.makedirs(SCRATCH, exist_ok=True)
FIELDS = ("NCTId,OverallStatus,PrimaryCompletionDate,ResultsFirstPostDate,ResultsFirstSubmitDate,"
          "LeadSponsorName,LeadSponsorClass,StudyType,Phase,InterventionType,InterventionName,"
          "Condition,EnrollmentCount")
INCRETIN = re.compile(r'semaglutide|tirzepatide|liraglutide|dulaglutide|exenatide|lixisenatide|'
                      r'albiglutide|retatrutide|orforglipron|danuglipron|mazdutide|survodutide|'
                      r'glp-?1|glucagon-like|incretin|gip\b|dual agonist', re.I)
COHORTS = [("discovery2018_2023", "2018-01-01", "2023-12-31"),
           ("heldout2024", "2024-01-01", "2024-12-31"),
           ("secondary2025H1", "2025-01-01", "2025-06-30")]

def fetch(lo, hi):
    adv = (f'AREA[PrimaryCompletionDate]RANGE[{lo},{hi}] AND AREA[StudyType]INTERVENTIONAL '
           'AND AREA[LocationCountry]"United States" AND (AREA[InterventionType]DRUG OR '
           'AREA[InterventionType]BIOLOGICAL) AND (AREA[Phase]PHASE2 OR AREA[Phase]PHASE3 '
           'OR AREA[Phase]PHASE4)')
    rows, token = [], None
    while True:
        p = {"filter.overallStatus": "COMPLETED,TERMINATED", "filter.advanced": adv,
             "pageSize": "1000", "format": "json", "countTotal": "true", "fields": FIELDS}
        if token: p["pageToken"] = token
        url = "https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(p)
        with urllib.request.urlopen(url, timeout=120) as r: d = json.load(r)
        rows += d.get("studies", []); token = d.get("nextPageToken")
        print(lo, hi, len(rows), "/", d.get("totalCount"), flush=True)
        if not token: break
    return rows

def pdate(s):
    if not s: return None, None
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', s): return datetime.date.fromisoformat(s), 'day'
    if re.fullmatch(r'\d{4}-\d{2}', s):
        y, m = map(int, s.split('-')); return datetime.date(y, m, 15), 'month'
    if re.fullmatch(r'\d{4}', s): return datetime.date(int(s), 7, 1), 'year'
    return None, None

def flatten(st, cohort):
    ps = st.get("protocolSection", {}); sm = ps.get("statusModule", {})
    pcd, prec = pdate(sm.get("primaryCompletionDateStruct", {}).get("date"))
    post, _ = pdate(sm.get("resultsFirstPostDateStruct", {}).get("date"))
    sub, _ = pdate(sm.get("resultsFirstSubmitDate"))
    conds = ps.get("conditionsModule", {}).get("conditions", [])
    ivnames = "; ".join(i.get("name", "") for i in
                        ps.get("armsInterventionsModule", {}).get("interventions", []))
    sponsor = ps.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {})
    return dict(cohort=cohort, nct=ps.get("identificationModule", {}).get("nctId"),
                status=sm.get("overallStatus"), pcd=str(pcd) if pcd else "", pcd_prec=prec or "",
                post=str(post) if post else "", submit=str(sub) if sub else "",
                lag_post=(post - pcd).days if post and pcd else "",
                lag_submit=(sub - pcd).days if sub and pcd else "",
                qc_gap=(post - sub).days if post and sub else "",
                sponsor=sponsor.get("name", ""), sponsor_class=sponsor.get("class", ""),
                phases=";".join(ps.get("designModule", {}).get("phases", [])),
                conditions="; ".join(conds), interventions=ivnames,
                diabetes=any('diabet' in c.lower() for c in conds),
                obesity=any('obes' in c.lower() or 'overweight' in c.lower() for c in conds),
                incretin=bool(INCRETIN.search(ivnames)))

def diff(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2; d = p1 - p2
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return dict(p_industry=round(100 * p1, 2), p_other=round(100 * p2, 2),
                diff_pp=round(100 * d, 2), ci_lo=round(100 * (d - 1.96 * se), 2),
                ci_hi=round(100 * (d + 1.96 * se), 2),
                k_industry=k1, n_industry=n1, k_other=k2, n_other=n2)

def endpoints(rows, label):
    ind = [r for r in rows if r['sponsor_class'] == 'INDUSTRY']
    oth = [r for r in rows if r['sponsor_class'] == 'OTHER']
    cnt = lambda rs, f: sum(1 for r in rs if f(r))
    bunch = lambda r: r['lag_submit'] != "" and 331 <= r['lag_submit'] <= 365
    ontime = lambda r: r['lag_submit'] != "" and r['lag_submit'] <= 365
    posted = lambda r: r['lag_post'] != "" and r['lag_post'] <= 365
    io, oo = [r for r in ind if ontime(r)], [r for r in oth if ontime(r)]
    out = dict(label=label, n=len(rows), n_industry=len(ind), n_other=len(oth),
               H1_bunch_331_365=diff(cnt(ind, bunch), len(ind), cnt(oth, bunch), len(oth)),
               H2_posted_le365_given_ontime=diff(cnt(io, posted), len(io), cnt(oo, posted), len(oo)),
               H3_submit_le365=diff(cnt(ind, ontime), len(ind), cnt(oth, ontime), len(oth)))
    for cls, rs in (("INDUSTRY", ind), ("OTHER", oth)):
        lags = [r['lag_submit'] for r in rs if r['lag_submit'] != ""]
        qc = [r['qc_gap'] for r in rs if r['qc_gap'] != ""]
        out[cls] = dict(never_submit_pct=round(100 * cnt(rs, lambda r: r['lag_submit'] == "") / len(rs), 1),
                        qc_median_days=statistics.median(qc) if qc else None,
                        submissions_day364_365=sum(1 for x in lags if x in (364, 365)),
                        submissions_day366_367=sum(1 for x in lags if x in (366, 367)),
                        submit_lag_day_counts_270_400={d: lags.count(d) for d in range(270, 401)})
    return out

def main():
    cohorts, allrows = {}, []
    for name, lo, hi in COHORTS:
        cache = os.path.join(SCRATCH, f"raw_{name}.json")
        if os.path.exists(cache): studies = json.load(open(cache))
        else:
            studies = fetch(lo, hi); json.dump(studies, open(cache, 'w'))
        seen = {}
        for s in studies:
            r = flatten(s, name); seen[r['nct']] = r
        cohorts[name] = list(seen.values()); allrows += cohorts[name]
        print(name, len(cohorts[name]), collections.Counter(r['sponsor_class'] for r in cohorts[name]))
    with open(os.path.join(SCRATCH, "trials.csv"), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(allrows[0].keys())); w.writeheader(); w.writerows(allrows)
    held = cohorts["heldout2024"]; pooled = held + cohorts["secondary2025H1"]
    res = {
        "discovery": endpoints(cohorts["discovery2018_2023"], "PCD 2018-2023 (discovery, post-hoc)"),
        "heldout_primary": endpoints(held, "PCD 2024 (confirmatory)"),
        "heldout_phase34": endpoints([r for r in held if 'PHASE3' in r['phases'] or 'PHASE4' in r['phases']],
                                     "PCD 2024 phase 3/4"),
        "heldout_dayprec": endpoints([r for r in held if r['pcd_prec'] == 'day'],
                                     "PCD 2024 day-precision PCD only"),
        "secondary2025H1": endpoints(cohorts["secondary2025H1"], "PCD 2025H1 (descriptive)"),
        "diabetes_pooled_heldout": endpoints([r for r in pooled if r['diabetes']],
                                             "diabetes, PCD 2024+2025H1 (descriptive)"),
        "incretin_pooled_heldout": endpoints(
            [r for r in pooled if r['incretin'] and (r['diabetes'] or r['obesity'])],
            "incretin diabetes/obesity, PCD 2024+2025H1 (descriptive)"),
    }
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    json.dump(res, open(os.path.join(ROOT, "results", "summary.json"), 'w'), indent=1)
    for k, v in res.items():
        print("\n==", k, v['label'], "n", v['n'])
        for h in ('H1_bunch_331_365', 'H2_posted_le365_given_ontime', 'H3_submit_le365'):
            print(" ", h, v[h])
    p = res['heldout_primary']
    ok = (p['H1_bunch_331_365']['diff_pp'] >= 5.0 and p['H1_bunch_331_365']['ci_lo'] > 0 and
          p['H2_posted_le365_given_ontime']['diff_pp'] <= -8.0 and
          p['H2_posted_le365_given_ontime']['ci_hi'] < 0 and
          p['H3_submit_le365']['diff_pp'] >= -3.0)
    print("\nPRE-STATED VERDICT:", "PASS" if ok else "KILL")

if __name__ == "__main__":
    main()
