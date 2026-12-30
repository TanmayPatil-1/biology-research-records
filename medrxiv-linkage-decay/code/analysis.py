#!/usr/bin/env python3
"""HUNT-G4 worker3: medRxiv linkage decay, full-year cohorts + validation.

Pre-stated gates (before full-year results; Jan-cohort G3 context known):
 SURVIVOR (Preliminary record) if ALL: (a) full-year raw published-field gap
   2021 vs 2023 >=10pp; (b) validation n>=200 unpub/cohort shows detected-
   published share among 'unpublished' >=8pp higher in 2023 than 2021
   (two-sided Fisher p<0.05); (c) linkage component >=40% of raw gap.
 BACKUP if raw gap >=10pp but (b) or (c) fails / corrected gap still >=10pp
   (real conversion decline dominates -> different claim, needs maturity work).
 KILL if full-year raw gap <5pp (Jan artefact) or detected share diff <3pp.
No raw rows saved: records kept in memory, aggregates only written.
Cohort: first-posted in year Y = DOI date segment year==Y, version posted in Y
(first version necessarily in Y), dedupe DOI keep max version. Follow-up to
2026-12-30: 2021 cohort 5-6y, 2023 3-4y, 2024 2-3y (maturity caveat).
Validation channels per sampled record:
 A Crossref relation is-preprint-of on preprint DOI.
 B Crossref title search (rows=5): journal-article, title ratio>=0.90 strict
   (>=0.85 loose) AND preprint first-author surname among any Crossref author families.
 C Europe PMC TITLE search (2021/2023 unpub only): non-preprint result,
   ratio>=0.90, surname in authorString, DOI != preprint DOI.
Positive controls = published-field records; channel sensitivity there.
Corrected lower bound = raw + (1-raw)*p_union_unpub.
NOTE: union-sensitivity adjustment in this script is superseded by summarize.py
(title/Europe sensitivity only; Crossref relation is the server own link).
"""
import json, re, random, difflib, collections, calendar, math, time
from concurrent.futures import ThreadPoolExecutor
import requests

BASE = "https://api.biorxiv.org/details/medrxiv"
def sess():
    s = requests.Session()
    s.headers["User-Agent"] = "openbiology-hunt-g4/1.0 (research; aggregates only)"
    return s

def get_json(s, url, params=None, tries=4, timeout=60):
    for i in range(tries):
        try:
            r = s.get(url, params=params, timeout=timeout)
            if r.status_code == 429:
                time.sleep(5*(i+1)); continue
            r.raise_for_status(); return r.json()
        except Exception:
            if i == tries-1: raise
            time.sleep(2*(i+1))

def fetch_month(ym):
    y, m = ym; s = sess()
    end = calendar.monthrange(y, m)[1]
    rows, cursor = [], 0
    while True:
        d = get_json(s, f"{BASE}/{y}-{m:02d}-01/{y}-{m:02d}-{end:02d}/{cursor}/json")
        rows += d["collection"]; cursor += len(d["collection"])
        if cursor >= int(d["messages"][0]["total"]) or not d["collection"]:
            return ym, rows

def doi_year(doi):
    mm = re.match(r"10\.1101/(\d{4})\.(\d{2})\.(\d{2})\.", doi or "")
    return (int(mm.group(1)), int(mm.group(2))) if mm else (None, None)

def is_pub(r): return r.get("published") not in ("NA", "", None)

# ---- census ----
months = [(y, m) for y in (2021, 2022, 2023, 2024) for m in range(1, 13)]
cohorts = {}
with ThreadPoolExecutor(12) as ex:
    for (y, m), rows in ex.map(fetch_month, months):
        best = {}
        for r in rows:
            if doi_year(r["doi"])[0] != y:  # first-posted in cohort year only
                continue
            if r["doi"] not in best or int(r["version"]) > int(best[r["doi"]]["version"]):
                best[r["doi"]] = {k: r.get(k) for k in ("doi","title","authors","version","published","category")}
        cohorts.setdefault(y, {}).update(best)
        print(f"{y}-{m:02d} versions={len(rows)} cohort_dois_cum={len(cohorts[y])}", flush=True)

def wilson(k, n, z=1.96):
    if n == 0: return [None, None]
    p = k/n; d = 1+z*z/n; c = (p+z*z/(2*n))/d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return [round(max(0, c-h), 4), round(min(1, c+h), 4)]

census = {}
for y in sorted(cohorts):
    recs = list(cohorts[y].values()); pub = [r for r in recs if is_pub(r)]
    by_month, by_cat = {}, {}
    for r in recs:
        mo = doi_year(r["doi"])[1]
        a = by_month.setdefault(mo, [0, 0]); a[0] += 1; a[1] += is_pub(r)
        a = by_cat.setdefault(r["category"], [0, 0]); a[0] += 1; a[1] += is_pub(r)
    census[y] = dict(
        n=len(recs), n_published_field=len(pub),
        raw_rate=round(len(pub)/len(recs), 4), raw_ci95=wilson(len(pub), len(recs)),
        by_doi_month={str(k): dict(n=v[0], pub=v[1], rate=round(v[1]/v[0], 4))
                      for k, v in sorted(by_month.items())},
        by_category={k: dict(n=v[0], pub=v[1], rate=round(v[1]/v[0], 4))
                     for k, v in sorted(by_cat.items()) if v[0] >= 50},
        version_dist=dict(collections.Counter(r["version"] for r in recs)),
        dup_published_dois=sum(1 for k, v in collections.Counter(
            r["published"] for r in pub).items() if v > 1))
    print(y, census[y]["n"], census[y]["raw_rate"], flush=True)

# category standardization: 2023 rate at 2021 category mix (cats n>=50 both)
cats = [c for c in census[2021]["by_category"] if c in census[2023]["by_category"]]
w = {c: census[2021]["by_category"][c]["n"] for c in cats}; W = sum(w.values())
std23 = sum(w[c]/W * census[2023]["by_category"][c]["rate"] for c in cats)
std21 = sum(w[c]/W * census[2021]["by_category"][c]["rate"] for c in cats)
census["category_standardized"] = dict(
    cats_used=len(cats), share_2021_n_covered=round(W/census[2021]["n"], 4),
    rate_2021_at_2021_mix=round(std21, 4), rate_2023_at_2021_mix=round(std23, 4))

json.dump(census, open("../results/census_checkpoint.json","w"), indent=1)
import sys as _sys
if "--census-only" in _sys.argv:
    print("census-only: superseded in-file validation skipped; use validate_year.py + summarize.py")
    raise SystemExit(0)
# ---- validation ----
def norm(t): return re.sub(r"[^a-z0-9 ]", "", (t or "").lower()).strip()
def surname(authors):
    first = (authors or "").split(";")[0].strip()
    return norm(first.split(",")[0]).split()[-1] if first else ""

def validate(rec, europe=False):
    s = sess(); out = dict(relation=False, title_strict=False, title_loose=False,
                           europe=False, failed=0, best_ratio=0.0,
                           match_year=None, exact_pub_doi_in_search=False)
    sn = surname(rec["authors"])
    try:
        m = get_json(s, f"https://api.crossref.org/works/{rec['doi']}", tries=3, timeout=30)["message"]
        rel = (m.get("relation") or {}).get("is-preprint-of") or []
        out["relation"] = any(x.get("id") and x["id"].lower() != rec["doi"].lower() for x in rel)
    except Exception: out["failed"] += 1
    try:
        items = get_json(s, "https://api.crossref.org/works", tries=3, timeout=30, params={
            "query.bibliographic": rec["title"], "rows": 5,
            "select": "DOI,title,type,published,author"})["message"]["items"]
        for it in items:
            if is_pub(rec) and it.get("DOI", "").lower() == rec["published"].lower():
                out["exact_pub_doi_in_search"] = True
            if it.get("type") != "journal-article" or not it.get("title"):
                continue
            if it.get("DOI", "").lower() == rec["doi"].lower():
                continue
            ratio = difflib.SequenceMatcher(None, norm(rec["title"]), norm(it["title"][0])).ratio()
            fams = [norm(a.get("family", "")) for a in it.get("author", [])]
            author_ok = bool(sn) and any(sn == f or sn in f.split() for f in fams)
            if author_ok:
                out["best_ratio"] = max(out["best_ratio"], round(ratio, 3))
                if ratio >= 0.85: out["title_loose"] = True
                if ratio >= 0.90:
                    out["title_strict"] = True
                    try: out["match_year"] = it["published"]["date-parts"][0][0]
                    except Exception: pass
    except Exception: out["failed"] += 1
    if europe:
        try:
            q = 'TITLE:"' + rec["title"].replace('"', "")[:200] + '"'
            res = get_json(s, "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                           tries=1, timeout=12, params={"query": q, "format": "json",
                           "resultType": "core", "pageSize": 5})["resultList"]["result"]
            for x in res:
                if (x.get("doi") or "").lower() == rec["doi"].lower(): continue
                types = (x.get("pubTypeList") or {}).get("pubType", [])
                if "Preprint" in types: continue
                ratio = difflib.SequenceMatcher(None, norm(rec["title"]), norm(x.get("title"))).ratio()
                if ratio >= 0.90 and sn and sn in norm(x.get("authorString")):
                    out["europe"] = True
                    if out["match_year"] is None and x.get("pubYear"):
                        out["match_year"] = int(x["pubYear"])
        except Exception: out["failed"] += 1
    out["union"] = out["relation"] or out["title_strict"] or out["europe"]
    out["union_loose"] = out["relation"] or out["title_loose"] or out["europe"]
    return out

rng = random.Random(20261230)
plan = {2021: (300, 200), 2022: (200, 100), 2023: (300, 200), 2024: (200, 100)}
validation = {}
for y, (nu, np_) in plan.items():
    recs = list(cohorts[y].values())
    unpub = rng.sample([r for r in recs if not is_pub(r)], nu)
    pub = rng.sample([r for r in recs if is_pub(r)], np_)
    with ThreadPoolExecutor(12) as ex:
        vu = list(ex.map(lambda r: validate(r, europe=y in (2021, 2023)), unpub))
    with ThreadPoolExecutor(12) as ex:
        vp = list(ex.map(lambda r: validate(r, europe=False), pub))
    def summ(v):
        n = len(v)
        return dict(n=n,
            relation=sum(x["relation"] for x in v),
            title_strict=sum(x["title_strict"] for x in v),
            title_loose=sum(x["title_loose"] for x in v),
            europe=sum(x["europe"] for x in v),
            union=sum(x["union"] for x in v), union_loose=sum(x["union_loose"] for x in v),
            union_rate=round(sum(x["union"] for x in v)/n, 4),
            union_ci95=wilson(sum(x["union"] for x in v), n),
            failed_calls=sum(x["failed"] for x in v),
            exact_pub_doi_in_search=sum(x["exact_pub_doi_in_search"] for x in v),
            match_year_dist=dict(sorted(collections.Counter(
                str(x["match_year"]) for x in v if x["union"] and x["match_year"]).items())))
    su, sp = summ(vu), summ(vp)
    raw = census[y]["raw_rate"]
    p_u, sens = su["union_rate"], sp["union_rate"]
    validation[y] = dict(unpub=su, pub_controls=sp,
        corrected_lower=round(raw + (1-raw)*p_u, 4),
        corrected_sens_adj=round(raw + (1-raw)*min(1, p_u/sens), 4) if sens else None,
        missed_share_of_cohort_lower=round((1-raw)*p_u, 4))
    print(y, validation[y], flush=True)

# Fisher exact 2021 vs 2023 unpub union (two-sided, hypergeometric)
def fisher(a, b, c, d):
    n = a+b+c+d
    def prob(x):
        return (math.comb(a+c, x)*math.comb(b+d, a+b-x))/math.comb(n, a+b)
    lo, hi = max(0, a-d), min(a+b, a+c); p0 = prob(a)
    return sum(prob(x) for x in range(lo, hi+1) if prob(x) <= p0*1.0000001)
u21, u23 = validation[2021]["unpub"], validation[2023]["unpub"]
raw_gap = census[2021]["raw_rate"] - census[2023]["raw_rate"]
corr_gap_lb = validation[2021]["corrected_lower"] - validation[2023]["corrected_lower"]
corr_gap_adj = validation[2021]["corrected_sens_adj"] - validation[2023]["corrected_sens_adj"]
decomp = dict(raw_gap_pp=round(100*raw_gap, 2),
    corrected_gap_lower_pp=round(100*corr_gap_lb, 2),
    corrected_gap_sens_adj_pp=round(100*corr_gap_adj, 2),
    linkage_component_lower_pp=round(100*(raw_gap-corr_gap_lb), 2),
    linkage_share_of_raw_gap_lower=round((raw_gap-corr_gap_lb)/raw_gap, 4),
    linkage_share_sens_adj=round((raw_gap-corr_gap_adj)/raw_gap, 4),
    fisher_unpub_union_2021_vs_2023=round(fisher(
        u21["union"], u21["n"]-u21["union"], u23["union"], u23["n"]-u23["union"]), 6))

out = dict(census=census, validation=validation, decomposition_2021_vs_2023=decomp,
           pull_date="2026-12-30", seed=20261230)
json.dump(out, open("../results/results.json", "w"), indent=1)
print(json.dumps(decomp, indent=1))
