"""Check every estimate against CDC's GIS format, then count via sorted intervals in integer tenths."""

from pathlib import Path
from argparse import ArgumentParser
from urllib.parse import urlencode
from bisect import bisect_right as right, bisect_left as left
from decimal import Decimal
from geos import ROOT, check, save, read, fetch_all

GIS = {
    "2024": ("d3i6-k6z5", "hbpe-6r8n", "k9zj-b28y"),
    "2025": ("i46a-9kgh", "vgc8-iyc4", "yjkw-uj5s"),
}


def links(geo):
    links = {}
    for y, ids in GIS.items():
        for k, did in zip(("county", "place", "tract"), ids):
            f = "place" if k == "place" else "county"
            keys = ",".join("'" + v[f] + "'" for v in geo)
            q = {
                "$select": k + "fips,access2_crudeprev,access2_crude95ci",
                "$where": f + "fips IN (" + keys + ")",
                "$order": k + "fips",
                "$limit": 5000,
            }
            links[k + y + "_gis.csv"] = (
                f"https://data.cdc.gov/resource/{did}.csv?" + urlencode(q)
            )
    return links


def ten(x):
    n = Decimal(x) * 10
    check(int(n) == n and 0 <= n <= 1000, "precision")
    return int(n)


def fetch_geo(cache, y, k):
    rows = read(cache / (k + y + "_gis.csv"))
    data = {}
    check(len(rows) < 5000, "truncation")
    for r in rows:
        key = r[k + "fips"]
        if not r["access2_crudeprev"]:
            continue
        v = ten(r["access2_crudeprev"])
        lo, hi = map(ten, r["access2_crude95ci"].strip("() ").split(","))
        check(lo <= v <= hi and key not in data, "GIS integrity")
        data[key] = (v, lo, hi)
    return data


def check_data(cache, out, src):
    geo = [i for i in read(src / "geography.csv") if i["equal"] == "1"]
    refs = fetch_all(cache, links(geo))
    maps = {}
    results = []
    area = read(src / "areas.csv")
    tx = read(src / "tracts.csv")
    for y in GIS:
        c, p, t = [fetch_geo(cache, y, k) for k in ("county", "place", "tract")]
        maps[y] = (c, p, t)
        for role, data in [("county", c), ("place", p)]:
            test = {
                r[role]: tuple(ten(r[role + "_" + k]) for k in ["rate", "lo", "hi"])
                for r in area
                if r["year"] == y and r[role + "_rate"]
            }
            check(test == data, "local rates or CI disagree")
        ref = {
            r["tract"]: tuple(ten(r[k]) for k in ["estimate", "low", "high"])
            for r in tx
            if r["year"] == y
        }
        check(ref == t, "tract rates or CI disagree")
        results.append(
            dict(
                year=y,
                counties=len(c),
                places=len(p),
                tracts=len(t),
                point_limits_checked=3 * (len(c) + len(p) + len(t)),
                coverage_and_values="identical",
            )
        )
    common = set(maps["2024"][2]) & set(maps["2025"][2])
    for r in read(src / "tables/by_area.csv"):
        c, p, t = maps[r["year"]]
        loc = r["county"]
        tc = c[loc]
        tp = p[r["place"]]
        rows = [
            v
            for i, v in t.items()
            if i[:5] == loc and (r["panel"] == "all_available" or i in common)
        ]
        v = sorted(x[0] for x in rows)
        l = sorted(x[1] for x in rows)
        m, n = sorted([tc[0], tp[0]])
        a, b = sorted([tc[2], tp[2]])
        changed = right(v, n) - right(v, m)
        interval = right(l, b) - right(l, a)
        robust = max(0, left(v, n - 1) - right(v, m + 1))
        shared = sum(m < x <= n and a < y <= b for x, y, z in rows)
        check(
            (len(rows), changed, interval, robust, shared)
            == tuple(
                int(r[k]) for k in ["tracts", "switch", "interval", "clear", "both"]
            ),
            "count disagreement",
        )
        check(
            changed
            == (int(r["county_only"]) if tc[0] < tp[0] else int(r["place_only"])),
            "direction",
        )
    out.mkdir(exist_ok=True, parents=True)
    save(out / "gis_sources.csv", refs)
    save(out / "gis_results.csv", results)
    print(results)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--src", type=Path, default=ROOT)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--cache", type=Path, required=True)
    a = p.parse_args()
    check_data(a.cache, a.out, a.src)
