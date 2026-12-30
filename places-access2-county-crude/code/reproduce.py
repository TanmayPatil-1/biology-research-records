#!/usr/bin/env python3
"""Reproduce headline numbers for the PLACES ACCESS2 county-crude anomaly.

Pulls ACCESS2 county subsets (2022/2023/2024/2025 releases) and tract/ZCTA
crude aggregates from data.cdc.gov Socrata, prints aggregates, and asserts
the README headline values within rounding. Aggregates only.

Usage: ./reproduce.sh   (or: python3 code/reproduce.py)
REPRODUCE_STATUS: PARTIAL - headline county/tract/ZCTA aggregates are
rebuilt and asserted; the shipped all-measure tables are not rebuilt.
"""
import csv, io, json, statistics, sys, urllib.parse, urllib.request

BASE = "https://data.cdc.gov/resource/{}.csv"
COUNTY = {"2022rel": "duw2-7jbt", "2023rel": "h3ej-a9ec",
          "2024rel": "fu4u-a9bh", "2025rel": "swc5-untb"}
EXPECTED_GAP = {"2022rel": -0.657, "2023rel": -0.575,
                "2024rel": -3.149, "2025rel": -0.532}

def fetch(ds, where, select="year,locationid,measureid,datavaluetypeid,data_value", limit=10000):
    q = urllib.parse.urlencode({"$select": select, "$where": where, "$limit": limit})
    with urllib.request.urlopen(BASE.format(ds) + "?" + q, timeout=180) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode())))

def access_stats(rows):
    d = {(r["locationid"], r["datavaluetypeid"]): r for r in rows
         if len(r["locationid"]) == 5 and r["data_value"]}
    out = {}
    for t in ("CrdPrv", "AgeAdjPrv"):
        v = [float(r["data_value"]) for (loc, tt), r in d.items() if tt == t]
        out[t] = {"mean": round(statistics.mean(v), 3), "n": len(v)}
    gaps = [float(r["data_value"]) - float(d[(loc, "AgeAdjPrv")]["data_value"])
            for (loc, tt), r in d.items() if tt == "CrdPrv" and (loc, "AgeAdjPrv") in d]
    out["gap_mean"] = round(statistics.mean(gaps), 3)
    return out

EXPECTED = {
    # label: (crude mean, age-adj mean, gap, n)
    "2022rel": (16.142, 16.798, -0.657, 3143),
    "2023rel": (11.683, 12.258, -0.575, 3076),
    "2024rel": (8.737, 11.886, -3.149, 3144),
    "2025rel": (11.142, 11.674, -0.532, 2956),
}
EXPECTED_GEO = {  # label: (crude mean, n)
    "tract2024": (11.478, 83522), "tract2025": (11.336, 78815),
    "zcta2024": (10.025, 32520), "zcta2025": (9.951, 29983),
}
FAILURES = []

def check(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"{'MATCH' if ok else 'DRIFT'} {name}: got {got} expected {want} (tol {tol})")
    if not ok:
        FAILURES.append(name)

def county_map(rows):
    return {(r["locationid"], r["datavaluetypeid"]): float(r["data_value"])
            for r in rows if len(r["locationid"]) == 5 and r["data_value"]}

def main():
    maps = {}
    for label, ds in COUNTY.items():
        rows = fetch(ds, "measureid='ACCESS2'")
        maps[label] = county_map(rows)
        stats = access_stats(rows)
        print(label, ds, stats)
        crude, adj, gap, n = EXPECTED[label]
        check(f"{label} crude mean", stats["CrdPrv"]["mean"], crude, 0.01)
        check(f"{label} age-adj mean", stats["AgeAdjPrv"]["mean"], adj, 0.01)
        check(f"{label} gap", stats["gap_mean"], gap, 0.01)
        check(f"{label} n", stats["CrdPrv"]["n"], n, 0)
    # 2024 -> 2025 change on counties present with values in both
    deltas = {}
    for typ in ("CrdPrv", "AgeAdjPrv"):
        locs = [loc for (loc, tt) in maps["2024rel"]
                if tt == typ and (loc, typ) in maps["2025rel"]]
        deltas[typ] = {loc: maps["2025rel"][(loc, typ)] - maps["2024rel"][(loc, typ)]
                       for loc in locs}
        vals = list(deltas[typ].values())
        print(typ, "delta n", len(vals), "mean", round(statistics.mean(vals), 3),
              "median", round(statistics.median(vals), 3),
              "share_up_pct", round(100 * sum(v > 0 for v in vals) / len(vals), 1))
    check("delta crude mean", round(statistics.mean(deltas["CrdPrv"].values()), 3), 2.226, 0.01)
    check("delta age-adj mean", round(statistics.mean(deltas["AgeAdjPrv"].values()), 3), -0.453, 0.01)
    big = [loc for loc in deltas["CrdPrv"]
           if abs(deltas["CrdPrv"][loc]) >= 0.5 and abs(deltas["AgeAdjPrv"][loc]) >= 0.5]
    disagree = sum((deltas["CrdPrv"][loc] > 0) != (deltas["AgeAdjPrv"][loc] > 0) for loc in big)
    print("sign disagreement:", disagree, "/", len(big))
    check("sign-disagree n", disagree, 1136, 0)
    check("sign-disagree denominator", len(big), 2176, 0)
    # tract / ZCTA crude aggregates via SoQL avg
    for label, ds in [("tract2024", "ai6z-tcin"), ("tract2025", "cwsq-ngmh"),
                      ("zcta2024", "4r2x-hcfq"), ("zcta2025", "qnzd-25i4")]:
        q = urllib.parse.urlencode({
            "$select": "avg(data_value) as avgv,count(data_value) as n",
            "$where": "measureid='ACCESS2' AND datavaluetypeid='CrdPrv'"})
        url = f"https://data.cdc.gov/resource/{ds}.json?" + q
        with urllib.request.urlopen(url, timeout=180) as r:
            agg = json.loads(r.read())[0]
        print(label, ds, agg)
        mean, n = EXPECTED_GEO[label]
        check(f"{label} crude mean", round(float(agg["avgv"]), 3), mean, 0.01)
        check(f"{label} n", int(agg["n"]), n, 0)
    print("REPRODUCE_STATUS: PARTIAL (all-measure tables shipped, not rebuilt)")
    if FAILURES:
        print("DRIFT in:", ", ".join(FAILURES))
        sys.exit(1)
    print("All headline cells MATCH within rounding.")

if __name__ == "__main__":
    main()
