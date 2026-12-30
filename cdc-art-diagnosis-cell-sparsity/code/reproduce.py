#!/usr/bin/env python3
"""CDC ART diagnosis-cell sparsity census + 2023 encoding splice (aggregates only).

Server-side grouped Socrata queries against data.cdc.gov; no raw rows are
downloaded or retained (clinic-size bins are computed in memory from grouped
counts and only bin aggregates are written).

Estimand: headline question 'intended egg retrievals -> live-birth deliveries',
patients using own eggs, clinic rowset x diagnosis filter (9 incl. No filter)
x age band (4), reporting years 2020-2023.
Categories parse data_value correctly: 'N/A' is NOT a fraction (it contains a
slash). Pre-2023 'no cycles' cells are encoded 0.0 with a footnote; 2023 they
are 'N/A'/blank. plain_corrected removes footnote no-cycle cells from the
pre-2023 plain count; plain_of_reported divides by cells with any reported
value (n - no_cycle_footnote).
"""
import urllib.request, urllib.parse, json, collections, re, csv, os

DS = {2020: "3x54-3thk", 2021: "ey8b-ejrf", 2022: "6b72-bttu", 2023: "cchw-gdwa"}
Q = "What percentage of intended egg retrievals resulted in live-birth deliveries?"
CATS = ["plain_percent", "fraction_plain", "fraction_suppressed",
        "no_cycles_NA", "blank", "star_only"]

def q(ds, params):
    url = f"https://data.cdc.gov/resource/{ds}.json?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "OpenBiology-research/1.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)

def columns(ds):
    req = urllib.request.Request(f"https://data.cdc.gov/api/views/{ds}",
                                 headers={"User-Agent": "OpenBiology-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return [c["fieldName"] for c in json.load(r)["columns"]]

def cat(v):
    if v is None or str(v).strip() == "":
        return "blank"
    s = str(v).strip().strip('"')
    if s == "N/A":
        return "no_cycles_NA"
    if re.match(r"^(\*|\d+)/(\*|\d+)$", s):
        return "fraction_suppressed" if "*" in s else "fraction_plain"
    if "*" in s:
        return "star_only"
    return "plain_percent"

results = {}
for y, ds in DS.items():
    rows = q(ds, {"$select": "`filter`,breakout,clinic_status,facilityname,data_value,data_value_footnote,count(*) as n",
                  "$where": f"question='{Q}'",
                  "$group": "`filter`,breakout,clinic_status,facilityname,data_value,data_value_footnote",
                  "$limit": 50000})
    def tab(sel):
        c = collections.Counter(); tot = 0; nc = 0
        for r in rows:
            if sel(r):
                c[cat(r.get("data_value"))] += int(r["n"]); tot += int(r["n"])
                if "No cycles" in str(r.get("data_value_footnote")):
                    nc += int(r["n"])
        d = {"n": tot, **{k: c.get(k, 0) for k in CATS}, "no_cycle_footnote": nc}
        d["plain_corrected"] = d["plain_percent"] - (nc if y < 2023 else 0)
        d["plain_of_reported_pct"] = round(100 * d["plain_corrected"] / (tot - nc), 1) if tot > nc else None
        d["plain_raw_pct"] = round(100 * d["plain_percent"] / tot, 1) if tot else None
        return d
    filters = sorted(set(r["filter"] for r in rows))
    ages = sorted(set(r["breakout"] for r in rows))
    # naive vs corrected mean over numeric-parseable cells (plain + fraction_plain)
    vals = []
    for r in rows:
        v = str(r.get("data_value")).strip().strip('"'); n = int(r["n"]); c = cat(r.get("data_value"))
        if c == "fraction_plain":
            a, b = v.split("/"); vals += [100 * int(a) / int(b)] * n
        elif c == "plain_percent":
            vals += [float(v)] * n
    nc_all = tab(lambda r: True)["no_cycle_footnote"]
    naive = sum(vals) / len(vals)
    if y < 2023:  # remove that many encoded 0.0 no-cycle cells
        cv, rem = [], 0
        for v in vals:
            if v == 0.0 and rem < nc_all:
                rem += 1; continue
            cv.append(v)
        corrected = sum(cv) / len(cv)
    else:
        corrected = naive
    dvn0 = int(q(ds, {"$select": "count(*) as n",
                      "$where": f"question='{Q}' AND data_value_num=0"})[0]["n"])
    results[str(y)] = {
        "dataset": ds, "has_cycle_count_column": "cycle_count" in columns(ds),
        "all": tab(lambda r: True),
        "all_excl_national": tab(lambda r: r["facilityname"] != "National"),
        "no_filter": tab(lambda r: r["filter"] == "No filter"),
        "diagnosis_filtered": tab(lambda r: r["filter"] != "No filter"),
        "diagnosis_filtered_excl_national": tab(
            lambda r: r["filter"] != "No filter" and r["facilityname"] != "National"),
        "diagnosis_open": tab(lambda r: r["filter"] != "No filter" and r["clinic_status"] == "Open"),
        "per_filter": {f: tab(lambda r, f=f: r["filter"] == f) for f in filters},
        "per_age_diagnosis": {a: tab(lambda r, a=a: r["filter"] != "No filter" and r["breakout"] == a) for a in ages},
        "per_age_no_filter": {a: tab(lambda r, a=a: r["filter"] == "No filter" and r["breakout"] == a) for a in ages},
        "naive_parseable_mean_pct": round(naive, 2),
        "corrected_mean_pct": round(corrected, 2),
        "parseable_n": len(vals), "data_value_num_zero_n": dvn0}
    print(y, "diag plain", results[str(y)]["diagnosis_filtered"]["plain_percent"],
          "/", results[str(y)]["diagnosis_filtered"]["n"],
          "naive", round(naive, 2), "corrected", round(corrected, 2))

# Clinic-size partition: size = 2022 cycle_count (clinic total intended
# retrievals, repeated on each row; column absent in 2023). Bins applied to
# 2022 (contemporaneous) and 2023 (lagged). Aggregates only are written.
size_rows = q(DS[2022], {"$select": "clinicid,max(cycle_count) as s",
                         "$where": f"question='{Q}' AND `filter`='No filter' AND facilityname!='National'",
                         "$group": "clinicid", "$limit": 5000})
size = {r["clinicid"]: float(r["s"]) for r in size_rows if r.get("s") is not None}
def binof(c):
    if c not in size:
        return "unknown_no_2022_size"
    s = size[c]
    return "<100" if s < 100 else "100-299" if s < 300 else "300-999" if s < 1000 else ">=1000"
results["clinic_size_bins_2022_cycle_count"] = dict(collections.Counter(binof(c) for c in size))
for y in (2022, 2023):
    rows = q(DS[y], {"$select": "clinicid,`filter`,data_value,data_value_footnote,count(*) as n",
                     "$where": f"question='{Q}' AND facilityname!='National'",
                     "$group": "clinicid,`filter`,data_value,data_value_footnote", "$limit": 50000})
    agg = {}
    for r in rows:
        b = binof(r["clinicid"])
        for key in [(b, "diagnosis" if r["filter"] != "No filter" else "no_filter"), (b, r["filter"])]:
            a = agg.setdefault(key, collections.Counter())
            a["n"] += int(r["n"]); a[cat(r.get("data_value"))] += int(r["n"])
            if "No cycles" in str(r.get("data_value_footnote")):
                a["no_cycle_footnote"] += int(r["n"])
    out = {}
    for (b, cut), a in sorted(agg.items()):
        pc = a["plain_percent"] - (a["no_cycle_footnote"] if y < 2023 else 0)
        rep = a["n"] - a["no_cycle_footnote"]
        out[f"{b}|{cut}"] = {"n": a["n"], "plain_percent": a["plain_percent"],
                             "fraction_suppressed": a["fraction_suppressed"],
                             "no_cycle_footnote": a["no_cycle_footnote"],
                             "plain_of_reported_pct": round(100 * pc / rep, 1) if rep else None}
    results[f"size_partition_{y}"] = out
    print(y, "size partition done")

here = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")
os.makedirs(here, exist_ok=True)
json.dump(results, open(os.path.join(here, "aggregates.json"), "w"), indent=1)
with open(os.path.join(here, "aggregates.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "cut", "n", "plain_percent", "plain_raw_pct", "plain_of_reported_pct",
                "fraction_plain", "fraction_suppressed", "no_cycles_NA", "blank", "no_cycle_footnote"])
    for y in DS:
        for cut in ["all", "all_excl_national", "no_filter", "diagnosis_filtered",
                    "diagnosis_filtered_excl_national", "diagnosis_open"]:
            d = results[str(y)][cut]
            w.writerow([y, cut, d["n"], d["plain_percent"], d["plain_raw_pct"],
                        d["plain_of_reported_pct"], d["fraction_plain"],
                        d["fraction_suppressed"], d["no_cycles_NA"], d["blank"],
                        d["no_cycle_footnote"]])
        for fname, d in results[str(y)]["per_filter"].items():
            w.writerow([y, f"filter:{fname}", d["n"], d["plain_percent"], d["plain_raw_pct"],
                        d["plain_of_reported_pct"], d["fraction_plain"],
                        d["fraction_suppressed"], d["no_cycles_NA"], d["blank"],
                        d["no_cycle_footnote"]])
print("wrote aggregates.json / aggregates.csv")
