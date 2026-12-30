"""NWSS WVAL appendix rerun. Aggregates only via CDC Socrata
(dataset atcp-73re); site ids processed in memory, never written.
Vintage rowsUpdatedAt 1798560187 (2026-12-29T16:03:07Z) = published vintage;
no newer vintage existed at audit check 2026-12-30. Full minimal-field pull
(~603k rows, ~2 min) is needed only for tenure/balanced-panel legs."""
import collections, csv, datetime, os
import requests

URL = "https://data.cdc.gov/resource/atcp-73re.json"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results"); os.makedirs(OUT, exist_ok=True)  # staging fix: script lives in code/, CSVs in ../results/
def q(p, timeout=120):
    r = requests.get(URL, params=p, timeout=timeout); r.raise_for_status(); return r.json()
def dump(name, rows):
    with open(f"{OUT}/{name}", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows: print(name, r)

meta = requests.get("https://data.cdc.gov/api/views/atcp-73re", timeout=30).json()
print("rowsUpdatedAt", meta.get("rowsUpdatedAt"))
assert meta.get("rowsUpdatedAt") == 1798560187, "vintage drifted; re-derive all numbers"

# 1) State concentration of >1000 tail 
st = q({"$select": "state_territory,count(*) as n,sum(case(site_wval>1000,1,true,0)) as gt1000,"
        "sum(case(site_wval>1000000,1,true,0)) as gt1m", "$group": "state_territory",
        "$order": "gt1000 DESC", "$limit": 60})
rows = [{"state": x["state_territory"], "n": int(x["n"]), "gt1000": int(x["gt1000"]),
         "gt1000000": int(x["gt1m"])} for x in st]
assert sum(r["gt1000"] for r in rows) == 387 and rows[0]["gt1000"] == 167 and rows[1]["gt1000"] == 112
dump("state-tail.csv", rows)
# VA/OK split by pathogen x source (State_Territory-only rows)
rows = []
for x in q({"$select": "state_territory,pathogen_target,count(*) as n,"
            "sum(case(site_wval>1000,1,true,0)) as gt1000,sum(case(site_wval>1000000,1,true,0)) as gt1m",
            "$where": "state_territory in('Virginia','Oklahoma') AND source='State_Territory'",
            "$group": "state_territory,pathogen_target", "$order": "state_territory,pathogen_target"}):
    rows.append({"state": x["state_territory"], "pathogen": x["pathogen_target"], "n": int(x["n"]),
                 "gt1000": int(x["gt1000"]), "gt1000000": int(x["gt1m"])})
dump("va-ok-state-territory.csv", rows)

# 2) Tail + floor by calendar year 
rows = []
for y in range(2022, 2027):
    for x in q({"$select": "pathogen_target,count(*) as n,sum(case(site_wval=1,1,true,0)) as eq1,"
                "sum(case(site_wval>1000,1,true,0)) as gt1000,sum(case(site_wval>1000000,1,true,0)) as gt1m",
                "$where": f"week_end>='{y}-01-01' AND week_end<'{y+1}-01-01'",
                "$group": "pathogen_target", "$order": "pathogen_target"}):
        n = int(x["n"]); rows.append({"year": y, "pathogen": x["pathogen_target"], "n": n,
            "eq1_pct": round(int(x["eq1"]) / n * 100, 2), "gt1000": int(x["gt1000"]),
            "gt1000_per10k": round(int(x["gt1000"]) / n * 10000, 2), "gt1000000": int(x["gt1m"])})
dump("year-tail.csv", rows)

# 3) Population-weighted floor share 
rows = []
for x in q({"$select": "pathogen_target,count(*) as n,sum(case(site_wval=1,1,true,0)) as eq1,"
            "sum(population_served) as pop,sum(case(site_wval=1,population_served,true,0)) as pop_eq1",
            "$group": "pathogen_target", "$order": "pathogen_target"}):
    n, e = int(x["n"]), int(x["eq1"])
    rows.append({"pathogen": x["pathogen_target"], "n": n, "eq1_pct_unweighted": round(e / n * 100, 2),
                 "eq1_pct_population_weighted": round(float(x["pop_eq1"]) / float(x["pop"]) * 100, 2)})
dump("popweighted-floor.csv", rows)

# 4) Tenure + balanced-panel gradient (full minimal pull, in memory only)
allrows, off = [], 0
while True:
    b = q({"$select": "site,pathogen_target,week_end,site_wval,population_served",
           "$limit": 50000, "$offset": off, "$order": "site,pathogen_target,week_end"})
    if not b: break
    allrows += b; off += len(b); print("pulled", off)
    if len(b) < 50000: break
assert len(allrows) == 603133
first, cnt = {}, collections.Counter()
for r in allrows:
    k = (r["site"], r["pathogen_target"]); cnt[k] += 1
    d = r["week_end"][:10]
    if k not in first or d < first[k]: first[k] = d
def tbucket(days):
    w = days // 7
    return "0-7wk" if w < 8 else "8-25wk" if w < 26 else "26-51wk" if w < 52 else "52-103wk" if w < 104 else "104+wk"
agg = collections.defaultdict(lambda: [0, 0, 0])
for r in allrows:
    d = (datetime.date.fromisoformat(r["week_end"][:10])
         - datetime.date.fromisoformat(first[(r["site"], r["pathogen_target"])])).days
    a = agg[(r["pathogen_target"], tbucket(d))]
    a[0] += 1; a[1] += float(r["site_wval"]) == 1; a[2] += float(r["site_wval"]) > 1000
rows = [{"pathogen": k[0], "tenure_since_first_observed": k[1], "n": v[0],
         "eq1_pct": round(v[1] / v[0] * 100, 2), "gt1000": v[2],
         "gt1000_per10k": round(v[2] / v[0] * 10000, 2)} for k, v in sorted(agg.items())]
dump("tenure.csv", rows)

def popbin(pop):
    return "<10k" if pop < 1e4 else "10-50k" if pop < 5e4 else "50-200k" if pop < 2e5 else "200k-1M" if pop < 1e6 else ">=1M"
rows = []
for label, keep in [("all_2025plus", lambda r: True),
                    ("balanced_ge104wk_2025plus", lambda r: cnt[(r["site"], r["pathogen_target"])] >= 104)]:
    g = collections.defaultdict(lambda: [0, 0])
    for r in allrows:
        if r["week_end"] < "2025-01-01" or not keep(r): continue
        a = g[(r["pathogen_target"], popbin(float(r.get("population_served") or 0)))]
        a[0] += 1; a[1] += float(r["site_wval"]) == 1
    for k, v in sorted(g.items()):
        rows.append({"panel": label, "pathogen": k[0], "pop_bin": k[1], "n": v[0],
                     "eq1_pct": round(v[1] / v[0] * 100, 2)})
dump("balanced-panel-gradient.csv", rows)
print("combos", len(cnt), "ge104wk", sum(v >= 104 for v in cnt.values()))
print("PASS")
