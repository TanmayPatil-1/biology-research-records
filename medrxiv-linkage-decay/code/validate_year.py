#!/usr/bin/env python3
"""Validation for one cohort year. Usage: validate_year.py YEAR N_UNPUB N_PUB EUROPE(0/1)
Re-pulls that year's first-posted cohort, seeded sample, Crossref relation +
title/author match (+Europe PMC title for primary years). Aggregates only."""
import json, re, random, difflib, collections, calendar, math, time, sys
from concurrent.futures import ThreadPoolExecutor
import requests
Y, NU, NP, EU = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] == "1"
def sess():
    s = requests.Session(); s.headers["User-Agent"] = "openbiology-hunt-g4/1.0 (research; aggregates only)"; return s
def get_json(s, url, params=None, tries=3, timeout=30):
    for i in range(tries):
        try:
            r = s.get(url, params=params, timeout=timeout)
            if r.status_code == 429: time.sleep(5*(i+1)); continue
            r.raise_for_status(); return r.json()
        except Exception:
            if i == tries-1: raise
            time.sleep(2*(i+1))
def fetch_month(m):
    s = sess(); end = calendar.monthrange(Y, m)[1]; rows, cur = [], 0
    while True:
        d = get_json(s, f"https://api.biorxiv.org/details/medrxiv/{Y}-{m:02d}-01/{Y}-{m:02d}-{end:02d}/{cur}/json", timeout=60)
        rows += d["collection"]; cur += len(d["collection"])
        if cur >= int(d["messages"][0]["total"]) or not d["collection"]: return rows
best = {}
with ThreadPoolExecutor(12) as ex:
    for rows in ex.map(fetch_month, range(1, 13)):
        for r in rows:
            if not re.match(rf"10\.1101/{Y}\.", r["doi"]): continue
            rec = {k: r.get(k) for k in ("doi","title","authors","version","published","category")}
            if r["doi"] not in best or int(r["version"]) > int(best[r["doi"]]["version"]):
                best[r["doi"]] = rec
recs = list(best.values())
def is_pub(r): return r["published"] not in ("NA", "", None)
raw = sum(is_pub(r) for r in recs)/len(recs)
print(Y, "n", len(recs), "raw", round(raw,4), flush=True)
def norm(t): return re.sub(r"[^a-z0-9 ]", "", (t or "").lower()).strip()
def surname(a):
    f = (a or "").split(";")[0].strip()
    return norm(f.split(",")[0]).split()[-1] if f else ""
def validate(rec):
    s = sess(); sn = surname(rec["authors"])
    out = dict(relation=False, title_strict=False, title_loose=False, europe=False,
               failed=0, match_year=None, exact_pub_doi=False, rel_only=False)
    try:
        m = get_json(s, f"https://api.crossref.org/works/{rec['doi']}")["message"]
        rel = (m.get("relation") or {}).get("is-preprint-of") or []
        out["relation"] = any(x.get("id") and x["id"].lower() != rec["doi"].lower() for x in rel)
    except Exception: out["failed"] += 1
    try:
        items = get_json(s, "https://api.crossref.org/works", params={
            "query.bibliographic": rec["title"], "rows": 5,
            "select": "DOI,title,type,published,author"})["message"]["items"]
        for it in items:
            if is_pub(rec) and it.get("DOI","").lower() == rec["published"].lower():
                out["exact_pub_doi"] = True
            if it.get("type") != "journal-article" or not it.get("title"): continue
            if it.get("DOI","").lower() == rec["doi"].lower(): continue
            ratio = difflib.SequenceMatcher(None, norm(rec["title"]), norm(it["title"][0])).ratio()
            fams = [norm(a.get("family","")) for a in it.get("author",[])]
            if sn and any(sn == f or sn in f.split() for f in fams):
                if ratio >= 0.85: out["title_loose"] = True
                if ratio >= 0.90:
                    out["title_strict"] = True
                    try: out["match_year"] = it["published"]["date-parts"][0][0]
                    except Exception: pass
    except Exception: out["failed"] += 1
    if EU:
        try:
            q = 'TITLE:"' + rec["title"].replace('"',"")[:200] + '"'
            res = get_json(s, "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                tries=1, timeout=12, params={"query": q, "format": "json",
                "resultType": "core", "pageSize": 5})["resultList"]["result"]
            for x in res:
                if (x.get("doi") or "").lower() == rec["doi"].lower(): continue
                if "Preprint" in ((x.get("pubTypeList") or {}).get("pubType", [])): continue
                ratio = difflib.SequenceMatcher(None, norm(rec["title"]), norm(x.get("title"))).ratio()
                if ratio >= 0.90 and sn and sn in norm(x.get("authorString")):
                    out["europe"] = True
                    if out["match_year"] is None and x.get("pubYear"): out["match_year"] = int(x["pubYear"])
        except Exception: out["failed"] += 1
    out["union"] = out["relation"] or out["title_strict"] or out["europe"]
    out["union_loose"] = out["relation"] or out["title_loose"] or out["europe"]
    out["rel_only"] = out["relation"] and not (out["title_strict"] or out["europe"])
    out["title_only"] = (out["title_strict"] or out["europe"]) and not out["relation"]
    return out
rng = random.Random(20261230 + Y)
unpub = rng.sample([r for r in recs if not is_pub(r)], NU)
pub = rng.sample([r for r in recs if is_pub(r)], NP)
def run(sample, label):
    done = []
    with ThreadPoolExecutor(16) as ex:
        for i, v in enumerate(ex.map(validate, sample)):
            done.append(v)
            if (i+1) % 50 == 0: print(Y, label, i+1, "/", len(sample), flush=True)
    return done
vu, vp = run(unpub, "unpub"), run(pub, "pub")
def wilson(k, n, z=1.96):
    p = k/n; d = 1+z*z/n; c = (p+z*z/(2*n))/d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return [round(max(0,c-h),4), round(min(1,c+h),4)]
def summ(v):
    n = len(v); u = sum(x["union"] for x in v)
    return dict(n=n, relation=sum(x["relation"] for x in v),
        title_strict=sum(x["title_strict"] for x in v), title_loose=sum(x["title_loose"] for x in v),
        europe=sum(x["europe"] for x in v), union=u, union_loose=sum(x["union_loose"] for x in v),
        rel_only=sum(x["rel_only"] for x in v), title_only=sum(x["title_only"] for x in v),
        union_rate=round(u/n,4), union_ci95=wilson(u,n),
        failed_calls=sum(x["failed"] for x in v),
        exact_pub_doi=sum(x["exact_pub_doi"] for x in v),
        match_year_dist=dict(sorted(collections.Counter(str(x["match_year"]) for x in v
            if x["union"] and x["match_year"]).items())))
su, sp = summ(vu), summ(vp)
out = dict(year=Y, n_cohort=len(recs), raw_rate=round(raw,4), europe_channel=EU,
    unpub=su, pub_controls=sp,
    corrected_lower=round(raw + (1-raw)*su["union_rate"], 4),
    corrected_sens_adj=round(raw + (1-raw)*min(1, su["union_rate"]/sp["union_rate"]), 4),
    missed_share_lower=round((1-raw)*su["union_rate"], 4))
json.dump(out, open(f"../results/validation_{Y}.json","w"), indent=1)
print(json.dumps(out, indent=1), flush=True)
