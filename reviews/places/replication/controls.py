"""Specificity in other measures and earlier releases. Exploratory diagnostics."""

from geos import ROOT, check, read, save, fetch_all
from inputs import SOURCES
from urllib.parse import urlencode
from pathlib import Path
from decimal import Decimal as D
from argparse import ArgumentParser
from collections import defaultdict, Counter
from statistics import median
import hashlib


def group(rows):
    d = defaultdict(dict)
    for r in rows:
        k = r["locationid"]
        m = r["measureid"]
        check(k not in d[m], "duplicate code")
        if r["data_value"]:
            d[m][k] = D(r["data_value"])
    return d


def spec(pairs):
    urls = {}
    for y, ids in SOURCES.items():
        for level, did in zip(("county", "place", "tract"), ids):
            key = "countyfips" if level == "tract" else "locationid"
            codes = pairs.values() if level == "place" else pairs.keys()
            where = (
                "datavaluetypeid='CrdPrv' AND "
                + key
                + " IN ("
                + ",".join("'" + k + "'" for k in sorted(codes))
                + ")"
            )
            query = {
                "$select": "locationid,measureid,data_value,year",
                "$where": where,
                "$limit": 90000,
                "$order": "measureid,locationid",
            }
            urls[f"controls_{level}_{y}.csv"] = (
                "https://data.cdc.gov/resource/" + did + ".csv?" + urlencode(query)
            )
    return urls


def verify(pairs, values, tl):
    c, p, t = values
    res = []
    for m in sorted(set(c) | set(p) | set(t)):
        have = [
            len(set(c[m]) & set(pairs)),
            len(set(p[m]) & set(pairs.values())),
            len(set(t[m]) & tl),
        ]
        complete = have == [len(pairs), len(pairs), len(tl)]
        r = dict(
            measure=m,
            counties=have[0],
            places=have[1],
            tracts=have[2],
            complete=int(complete),
            switch="",
            rank="",
            ties="",
            common_rank="",
        )
        if complete:
            r["switch"] = sum(
                (t[m][i] > c[m][i[:5]]) != (t[m][i] > p[m][pairs[i[:5]]]) for i in tl
            )
        res.append(r)
    counts = [a["switch"] for a in res if a["complete"]]
    for r in res:
        if r["complete"]:
            r.update(
                rank=1 + sum(a > r["switch"] for a in counts),
                ties=counts.count(r["switch"]) - 1,
            )
    return res


def main(cache, historical, out):
    out.mkdir(exist_ok=True, parents=True)
    pairs = {
        i["county"]: i["place"]
        for i in read(ROOT / "areas.csv")
        if i["cohort"] == "extension" and i["year"] == "2025" and int(i["complete"])
    }
    earlier = {
        i["county"]: i["place"]
        for i in read(ROOT / "areas.csv")
        if i["cohort"] == "extension" and i["year"] == "2024" and int(i["complete"])
    }
    check(len(pairs) == 19 and pairs.items() <= earlier.items(), "cohort")
    refs = fetch_all(cache, spec(pairs))
    data = {}
    for y in SOURCES:
        entries = [
            read(cache / f"controls_{k}_{y}.csv") for k in ("county", "place", "tract")
        ]
        check(all(len(v) < 90000 for v in entries), "truncated")
        vals = list(map(group, entries))
        tl = {
            x["tract"]
            for x in read(ROOT / "tracts.csv")
            if x["year"] == str(y) and x["tract"][:5] in pairs
        }
        check(len(tl) == 1087 and set(vals[2]["ACCESS2"]) == tl, "coverage")
        data[y] = verify(pairs, vals, tl)
        years = defaultdict(set)
        for panel in entries:
            for entry in panel:
                years[entry["measureid"]].add(entry["year"])
        for r in data[y]:
            r["survey_years"] = "|".join(sorted(years[r["measure"]]))
            if r["complete"]:
                check(len(years[r["measure"]]) == 1, "mixed survey years")
        focal = next(i for i in data[y] if i["measure"] == "ACCESS2")
        check(focal["switch"] == {2024: 179, 2025: 44}[y], "prior comparison")
    common = set.intersection(
        *({r["measure"] for r in u if r["complete"]} for u in data.values())
    )
    combined = []
    for y, rr in data.items():
        for r in rr:
            if r["measure"] in common:
                r["common_rank"] = 1 + sum(
                    i["switch"] > r["switch"] for i in rr if i["measure"] in common
                )
            combined.append(dict(year=y, **r))
    both = {
        k: {int(r["year"]): r["switch"] for r in combined if r["measure"] == k}
        for k in common
    }
    diffs = {k: d[2024] - d[2025] for k, d in both.items()}
    changes = [
        dict(
            measure=k,
            n_2024=both[k][2024],
            n_2025=both[k][2025],
            difference=diffs[k],
            rank=1 + sum(v > diffs[k] for v in diffs.values()),
        )
        for k in sorted(common)
    ]
    save(out / "controls.csv", combined)
    save(out / "control_changes.csv", changes)
    save(out / "control_sources.csv", refs)
    for y in SOURCES:
        print(
            y,
            sum(i["complete"] for i in data[y]),
            next(i for i in data[y] if i["measure"] == "ACCESS2"),
        )
    print("common", len(common), sorted(diffs.items(), key=lambda x: -x[1])[:5])
    hist = []
    refs = []
    for y in range(2021, 2026):

        def estimates(level):
            source = historical / f"{level}{y}.csv"
            meta = next(
                r
                for r in read(ROOT.parent / "summary/sources.csv")
                if r["file"] == source.name
            )
            check(
                hashlib.sha256(source.read_bytes()).hexdigest() == meta["sha256"],
                "source hash",
            )
            refs.append(meta)
            all_rows = read(source)
            check(
                len(set(r["locationid"] for r in all_rows)) == len(all_rows),
                "duplicate location",
            )
            return {
                r["locationid"]: D(r["data_value"]) for r in all_rows if r["data_value"]
            }

        c, p, t = map(estimates, ["county", "places", "census"])
        available = {
            i: j
            for i, j in pairs.items()
            if i in c and j in p and any(k.startswith(i) for k in t)
        }
        gaps = [c[i] - p[j] for i, j in available.items()]
        tx = [i for i in t if i[:5] in available]
        changed = sum((t[i] > c[i[:5]]) != (t[i] > p[available[i[:5]]]) for i in tx)
        hist.append(
            dict(
                release=y,
                pairs=len(available),
                omitted="|".join(sorted(set(pairs) - set(available))),
                county_lower=sum(d < 0 for d in gaps),
                median_gap_pp=median(gaps),
                tracts=len(tx),
                switch=changed,
                share_pct=round(100 * changed / len(tx), 4),
            )
        )
    save(out / "history.csv", hist)
    save(out / "history_sources.csv", refs)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    for key in ("cache", "historical", "out"):
        p.add_argument("--" + key, required=True, type=Path)
    a = p.parse_args()
    main(a.cache, a.historical, a.out)
