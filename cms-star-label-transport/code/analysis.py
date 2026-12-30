#!/usr/bin/env python3
"""Independent rerun (Worker2, team-publish-g3): CMS star transport headlines.
Fresh code, public CMS Provider Data Catalog API only. Aggregates only saved.
Datasets: 23ew-n7w9 (dialysis facilities), xubh-q36u (hospital general info).
"""
import json, collections, statistics, urllib.request, urllib.parse, datetime, pathlib

OUT = pathlib.Path(__file__).parent / "rerun_results.json"
UA = {"User-Agent": "openbiology-publish-g3-rerun/1.0 (research; aggregates only)"}

def fetch_all(dataset):
    rows, offset = [], 0
    while True:
        q = urllib.parse.urlencode({"limit": 1000, "offset": offset})
        url = f"https://data.cms.gov/provider-data/api/1/datastore/query/{dataset}/0?{q}"
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.load(r)
        batch = d["results"]
        rows.extend(batch); offset += len(batch)
        if len(batch) < 1000:
            return rows, d.get("count")

def stars(rows, key):
    return [int(r[key]) for r in rows if str(r.get(key, "")).strip() in "12345" and len(str(r.get(key)).strip()) == 1]

def summ(rows, key):
    s = stars(rows, key); n = len(rows)
    return {
        "n": n, "n_rated": len(s),
        "unrated_pct": round(100*(n-len(s))/n, 2) if n else None,
        "dist": {str(k): s.count(k) for k in range(1, 6)},
        "mean": round(statistics.mean(s), 3) if s else None,
        "pct45_rated": round(100*sum(x >= 4 for x in s)/len(s), 2) if s else None,
        "pct5_rated": round(100*sum(x == 5 for x in s)/len(s), 2) if s else None,
        "pct5_all": round(100*sum(x == 5 for x in s)/n, 2) if n else None,
    }

def by(rows, key, group):
    return {g: summ([r for r in rows if str(r.get(group)) == g], key)
            for g in sorted({str(r.get(group)) for r in rows})}

dial, dial_count = fetch_all("23ew-n7w9")
hosp, hosp_count = fetch_all("xubh-q36u")
print("dialysis rows", len(dial), "api_count", dial_count, "keys_sample", sorted(dial[0])[:8])
print("hospital rows", len(hosp), "api_count", hosp_count)

res = {"fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
       "dialysis_api_count": dial_count, "hospital_api_count": hosp_count}

# Dialysis headlines
d_overall = summ(dial, "five_star")
res["dialysis_overall"] = d_overall
res["dialysis_five_star_date"] = collections.Counter(r.get("five_star_date") for r in dial).most_common()
res["dialysis_availability_codes"] = dict(collections.Counter(r.get("five_star_data_availability_code") for r in dial))
res["dialysis_by_code"] = {}
for code in sorted(res["dialysis_availability_codes"]):
    sub = [r for r in dial if r.get("five_star_data_availability_code") == code]
    e = summ(sub, "five_star")
    e["top_chains"] = collections.Counter(r.get("chain_organization") for r in sub).most_common(3)
    e["share_of_all_rated_pct"] = round(100*e["n_rated"]/d_overall["n_rated"], 2)
    res["dialysis_by_code"][code] = e
res["dialysis_by_profit"] = by(dial, "five_star", "profit_or_nonprofit")
res["dialysis_by_chain_top"] = {k: v for k, v in by(dial, "five_star", "chain_organization").items() if v["n"] >= 200}
# stations bands
def band(r):
    try: s = int(r["of_dialysis_stations"])
    except Exception: return None
    return "<=10" if s <= 10 else "11-20" if s <= 20 else "21-30" if s <= 30 else ">30"
res["dialysis_by_stations"] = {b: summ([r for r in dial if band(r) == b], "five_star")
                               for b in ["<=10", "11-20", "21-30", ">30"]}
res["dialysis_stations_missing"] = sum(1 for r in dial if band(r) is None)

# Hospital headlines
res["hospital_overall"] = summ(hosp, "hospital_overall_rating")
res["hospital_by_type"] = by(hosp, "hospital_overall_rating", "hospital_type")
acute = [r for r in hosp if r.get("hospital_type") == "Acute Care Hospitals"]
res["hospital_acute"] = summ(acute, "hospital_overall_rating")
res["hospital_acute_by_ownership"] = by(acute, "hospital_overall_rating", "hospital_ownership")
# voluntary non-profit pooled (all three subcategories) for README's ~3.33/~6.5 claim
vnp = [r for r in acute if str(r.get("hospital_ownership", "")).startswith("Voluntary non-profit")]
res["hospital_acute_voluntary_nonprofit_pooled"] = summ(vnp, "hospital_overall_rating")
res["hospital_footnotes"] = dict(collections.Counter(r.get("hospital_overall_rating_footnote") for r in hosp))

OUT.write_text(json.dumps(res, indent=1))
print(json.dumps({k: res[k] for k in ["dialysis_overall", "dialysis_availability_codes",
      "hospital_overall", "hospital_acute", "hospital_acute_voluntary_nonprofit_pooled"]}, indent=1))
print("by_code:", json.dumps(res["dialysis_by_code"], indent=1))
print("by_type:", json.dumps(res["hospital_by_type"], indent=1))
