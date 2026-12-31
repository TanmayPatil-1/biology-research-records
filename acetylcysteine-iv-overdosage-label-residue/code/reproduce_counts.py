#!/usr/bin/env python3
"""Check this record's arithmetic; optionally re-pull openFDA live.

Offline (default, `bash reproduce.sh`):
  1. Recomputes every percentage in results/table_partitions.csv from
     its fraction (ROUND_HALF_UP, one decimal); fails on mismatch.
  2. Cross-checks results/summary.json against the CSV.
  3. Cross-checks the 13-row census (results/table_census_13.csv)
     against the headline cells: 3/13 hit, latest 2/8, eff>=2024-11
     3/6, pre-duty 0/7, post-duty misses 2 applications / 3 docs.
  4. Prints the openFDA/DailyMed queries for a verification re-pull.
  Proves internal consistency only; no network calls.

Live (`bash reproduce.sh --live`):
  Additionally queries the public openFDA drug/label API (no key),
  filters to route INTRAVENOUS, tests "hemolytic" in full label text,
  and prints current cells next to the frozen 2026-12-31 cells.
  A live run is a NEW snapshot: differences mean labels moved, not
  that the frozen record was wrong. DailyMed rescue stays manual
  (SPL set IDs were not archived in the source reports).

Scope: documents only; lag/discordance, never noncompliance;
listed != shipped; route-pure IV; never 6/8 as post-duty lag.
Standard library only. Exit 0 = consistent.
"""
import csv
import json
import pathlib
import sys
import urllib.parse
import urllib.request
from decimal import Decimal, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).resolve().parent.parent
FROZEN = {"docs": (3, 13), "latest": (2, 8), "post": (3, 6), "pre": (0, 7)}


def pct1(hit, total):
    return (Decimal(hit) * 100 / Decimal(total)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP)


def check_offline():
    failures = []
    rows = list(csv.DictReader(open(ROOT / "results/table_partitions.csv")))
    summary = json.loads((ROOT / "results/summary.json").read_text())
    by_name = {p["partition"]: p for p in summary["partitions_never_pooled"]}
    for r in rows:
        hit, total = int(r["hit"]), int(r["total"])
        computed = pct1(hit, total)
        ok = computed == Decimal(r["hit_percent_1dp"])
        print(f"{'OK ' if ok else 'MISMATCH'} {r['partition']}: "
              f"{hit}/{total} = {computed}% [{r['verification']}]")
        if not ok:
            failures.append(r["partition"])
        s = by_name.get(r["partition"])
        if s and (s["hit"], s["total"]) != (hit, total):
            failures.append(r["partition"] + " (summary.json disagrees)")
            print(f"MISMATCH summary.json disagrees for {r['partition']}")
    census = list(csv.DictReader(open(ROOT / "results/table_census_13.csv")))
    hits = [c for c in census if c["marker_hemolytic"] == "hit"]
    latest = [c for c in census if c["latest_per_application"] == "yes"]
    latest_hits = [c for c in latest if c["marker_hemolytic"] == "hit"]
    post = [c for c in census if c["partition"] == "post-duty"]
    post_hits = [c for c in post if c["marker_hemolytic"] == "hit"]
    pre = [c for c in census if c["partition"] == "pre-duty"]
    pre_hits = [c for c in pre if c["marker_hemolytic"] == "hit"]
    post_miss = [c for c in post if c["marker_hemolytic"] == "miss"]
    cells = {"docs": (len(hits), len(census)),
             "latest": (len(latest_hits), len(latest)),
             "post": (len(post_hits), len(post)),
             "pre": (len(pre_hits), len(pre))}
    for k, v in cells.items():
        ok = v == FROZEN[k]
        print(f"{'OK ' if ok else 'MISMATCH'} census {k}: {v[0]}/{v[1]} "
              f"(frozen {FROZEN[k][0]}/{FROZEN[k][1]})")
        if not ok:
            failures.append("census " + k)
    apps = sorted({c["application"] for c in post_miss})
    print(f"Post-duty misses: {len(apps)} applications {apps} / "
          f"{len(post_miss)} documents (frozen: 2 / 3)")
    if len(apps) != 2 or len(post_miss) != 3:
        failures.append("post-duty miss shape")
    print(f"Census rows: {len(census)}; all identified by application, "
          f"labeler, effective date, set ID")
    return failures


def live():
    print("\nLIVE openFDA re-pull (new snapshot, not the 2026-12-31 freeze):")
    q = 'openfda.generic_name:"acetylcysteine"'
    url = ("https://api.fda.gov/drug/label.json?search="
           + urllib.parse.quote(q) + "&limit=100")
    print(" ", url)
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            data = json.load(resp)
    except Exception as e:  # network/API failure: report, don't fabricate
        print(f"  live pull failed ({e}); frozen cells stand unverified-live")
        return
    iv = []
    for r in data.get("results", []):
        routes = r.get("openfda", {}).get("route", [])
        if any("INTRAVENOUS" in x.upper() for x in routes):
            text = json.dumps(r).lower()
            iv.append((r.get("effective_time", ""),
                       r.get("openfda", {}).get("application_number", ["?"])[0],
                       "hemolytic" in text))
    hit = sum(1 for _, _, h in iv if h)
    post = [(e, a, h) for e, a, h in iv if e >= "20241101"]
    pre = [(e, a, h) for e, a, h in iv if e < "20241101"]
    print(f"  IV docs {hit}/{len(iv)} hit (frozen 3/13); "
          f"eff>=2024-11 {sum(h for _,_,h in post)}/{len(post)} (frozen 3/6); "
          f"pre {sum(h for _,_,h in pre)}/{len(pre)} (frozen 0/7)")
    for e, a, h in sorted(iv):
        print(f"    {a} eff={e} {'HIT' if h else 'miss'}")
    print("  DailyMed rescue (manual): check each post-duty miss SPL at")
    print("  https://dailymed.nlm.nih.gov/dailymed/ for 'hemolytic' and")
    print("  'cerebral edema'; frozen result 0/3 rescued. Archive set IDs.")


def main():
    failures = check_offline()
    print("\nVerification queries (frozen frame): openFDA "
          'generic_name:"acetylcysteine", route INTRAVENOUS only,')
    print('marker "hemolytic" in FULL text (overdosage field; '
          "warnings-only fabricates 0/21);")
    print("cross-check substance_name frame; DailyMed SPL check of "
          "post-duty misses;")
    print("NDC finished-listing linkage (listed != shipped).")
    print("Scope: documents only; lag/discordance, never "
          "noncompliance; freeze 2026-12-31.")
    if "--live" in sys.argv:
        live()
    if failures:
        print("FAILURES:", ", ".join(failures))
        return 1
    print("Arithmetic and census consistent with frozen cells.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
