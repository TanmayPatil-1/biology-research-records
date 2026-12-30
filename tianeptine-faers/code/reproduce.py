#!/usr/bin/env python3
"""Independent rerun: tianeptine FAERS invisibility (Team Publish-D worker3).
Fresh code, urllib only. openFDA drug/event + food/event (CAERS).
Reporting != incidence/causation. Counts are reports received, latest version.
"""
import urllib.parse, urllib.request, urllib.error, json, collections, time, sys

BASE = "https://api.fda.gov"
def get(path, params):
    url = BASE + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 rerun-check"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r), url
        except urllib.error.HTTPError as e:
            if e.code == 404:  # openFDA: no matches
                return {"meta": {"results": {"total": 0}}, "results": []}, url
            if e.code == 429:
                print("RATE LIMITED 429 - STOP", file=sys.stderr); raise
            time.sleep(2 * (attempt + 1))
        except Exception:
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("fetch failed: " + url)

def total(search, path="/drug/event.json"):
    d, url = get(path, {"search": search, "limit": 1})
    return d["meta"]["results"]["total"], d["meta"].get("last_updated"), url

def count_by(search, field, path="/drug/event.json"):
    d, _ = get(path, {"search": search, "count": field, "limit": 100})
    return [(r["term"], r["count"]) for r in d.get("results", [])]

def fetch_all(search, path="/drug/event.json"):
    out, skip = [], 0
    while True:
        d, _ = get(path, {"search": search, "limit": 100, "skip": skip})
        batch = d.get("results", [])
        out += batch
        if len(batch) < 100:
            return out, d["meta"].get("last_updated")
        skip += 100
        time.sleep(0.3)

T = "patient.drug.medicinalproduct:TIANEPTINE"
res = {}

n, upd, url = total(T); res["mention_total"] = n; res["last_updated"] = upd
print(f"mention_total={n} last_updated={upd}")
print("query_url:", url)
res["occurcountry_top"] = count_by(T, "occurcountry.exact")[:10]
print("occurcountry_top:", res["occurcountry_top"])
n_us, _, _ = total(T + ' AND occurcountry:"US"'); res["us_occur_total"] = n_us
print("us_occur_total:", n_us)

# Brand mention totals (report-level, any country / US)
for brand in ["STABLON", "COAXIL", "ZAZA", "TIANAA", "NEPTUNE", "PEGASUS"]:
    b, _, _ = total(f"patient.drug.medicinalproduct:{brand}")
    bu, _, _ = total(f'patient.drug.medicinalproduct:{brand} AND occurcountry:"US"')
    res[f"brand_{brand}"] = b; res[f"brand_{brand}_US"] = bu
    print(f"brand {brand}: total={b} US={bu}")
# STABLON as count aggregation (mentions across drug entries) to explain 836 vs 818
res["medicinalproduct_counts_in_T_set"] = count_by(T, "patient.drug.medicinalproduct.exact")[:12]
print("medicinalproduct counts within TIANEPTINE-mention set:", res["medicinalproduct_counts_in_T_set"])

# Adversarial: alternative capture routes that could undermine invisibility
for label, s in [
    ("activesubstance_TIANEPTINE", "patient.drug.activesubstance.activesubstancename:TIANEPTINE"),
    ("activesubstance_US", 'patient.drug.activesubstance.activesubstancename:TIANEPTINE AND occurcountry:"US"'),
    ("ZA_ZA", 'patient.drug.medicinalproduct:"ZA ZA"'),
    ("ZA_ZA_US", 'patient.drug.medicinalproduct:"ZA ZA" AND occurcountry:"US"'),
    ("NEPTUNES_FIX", 'patient.drug.medicinalproduct:"NEPTUNE\'S FIX"'),
    ("TIANEPTINE_SODIUM", 'patient.drug.medicinalproduct:"TIANEPTINE SODIUM"'),
]:
    try:
        v, _, _ = total(s); res[label] = v; print(label, v)
    except Exception as e:
        res[label] = f"ERR {e}"; print(label, "ERR", e)

# Record-level: fetch all US-occur tianeptine-mention records, filter suspect
recs, _ = fetch_all(T + ' AND occurcountry:"US"')
print("fetched US mention records:", len(recs))
def drugs(r): return r.get("patient", {}).get("drug", []) or []
sus = [r for r in recs if any("TIANEPTINE" in (d.get("medicinalproduct") or "").upper()
                              and d.get("drugcharacterization") == "1" for d in drugs(r))]
res["us_suspect_n"] = len(sus)
res["us_suspect_years"] = sorted(collections.Counter((r.get("receivedate") or "")[:4] for r in sus).items())
res["us_suspect_reactions"] = collections.Counter(
    x.get("reactionmeddrapt") for r in sus for x in (r.get("patient", {}).get("reaction") or [])).most_common(15)
res["us_suspect_reporter"] = dict(collections.Counter(
    (r.get("primarysource") or {}).get("qualification") for r in sus))
res["us_suspect_products"] = collections.Counter(
    d.get("medicinalproduct") for r in sus for d in drugs(r)
    if "TIANEPTINE" in (d.get("medicinalproduct") or "").upper()
    or (d.get("medicinalproduct") or "").upper() in ("ZAZA", "TIANAA", "ZA ZA", "ZA ZA RED")).most_common(12)
res["us_mention_years"] = sorted(collections.Counter((r.get("receivedate") or "")[:4] for r in recs).items())
res["us_suspect_serious"] = dict(collections.Counter(r.get("serious") for r in sus))
for k in ["us_suspect_n", "us_suspect_years", "us_mention_years", "us_suspect_reactions",
          "us_suspect_reporter", "us_suspect_products", "us_suspect_serious"]:
    print(k, res[k])

# Dedupe / 2021 batch inspection
ids = [r.get("safetyreportid") for r in sus]
res["unique_safetyreportid"] = len(set(ids))
res["duplicate_flag"] = dict(collections.Counter(r.get("duplicate") for r in sus))
y2021 = [r for r in sus if (r.get("receivedate") or "").startswith("2021")]
res["y2021_n"] = len(y2021)
res["y2021_receivedates"] = sorted(collections.Counter(r.get("receivedate") for r in y2021).items())
res["y2021_companynumb_prefix"] = collections.Counter(
    (r.get("companynumb") or "?").split("-")[0] for r in y2021).most_common()
res["y2021_sender_org"] = collections.Counter(
    (r.get("sender") or {}).get("senderorganization") for r in y2021).most_common()
res["y2021_reporter"] = dict(collections.Counter(
    (r.get("primarysource") or {}).get("qualification") for r in y2021))
res["y2021_reactions"] = collections.Counter(
    x.get("reactionmeddrapt") for r in y2021
    for x in (r.get("patient", {}).get("reaction") or [])).most_common(8)
for k in ["unique_safetyreportid", "duplicate_flag", "y2021_n", "y2021_receivedates",
          "y2021_companynumb_prefix", "y2021_sender_org", "y2021_reporter", "y2021_reactions"]:
    print(k, res[k])

# Brand-only US suspect records NOT captured by TIANEPTINE name (adversarial)
for brand in ["ZAZA", "TIANAA", "NEPTUNE"]:
    brecs, _ = fetch_all(f'patient.drug.medicinalproduct:{brand} AND occurcountry:"US"')
    bsus = [r for r in brecs if any(brand in (d.get("medicinalproduct") or "").upper()
                                    and d.get("drugcharacterization") == "1" for d in drugs(r))]
    overlap = sum(1 for r in bsus if any("TIANEPTINE" in (d.get("medicinalproduct") or "").upper()
                                         for d in drugs(r)))
    res[f"brandonly_{brand}_US_suspect"] = len(bsus)
    res[f"brandonly_{brand}_also_tianeptine_named"] = overlap
    print(f"{brand} US suspect={len(bsus)} also-tianeptine-named={overlap} "
          f"years={sorted(collections.Counter((r.get('receivedate') or '')[:4] for r in bsus).items())}")

# CAERS (food/event) - second capture system, README next-step
for label, s in [("caers_tianeptine", "products.name_brand:TIANEPTINE"),
                 ("caers_zaza", "products.name_brand:ZAZA"),
                 ("caers_neptune", "products.name_brand:NEPTUNE")]:
    try:
        v, upd2, _ = total(s, path="/food/event.json")
        res[label] = v; print(label, v, "last_updated", upd2)
    except Exception as e:
        res[label] = f"ERR {e}"; print(label, "ERR", e)

import os,pathlib
_out=pathlib.Path(os.environ.get("OPENBIOLOGY_SCRATCH","."))/"rerun_results.json"
with open(_out, "w") as f:
    json.dump(res, f, indent=1, default=str)
print("WROTE rerun_results.json")

_expected={"mention_total":818,"us_suspect_n":54,"caers_tianeptine":52}
_drift={k:(res.get(k),v) for k,v in _expected.items() if res.get(k)!=v}
print("MATCH" if not _drift else f"DRIFT vs 2026-10-28 snapshot: {_drift}")
