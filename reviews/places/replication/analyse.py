"""Recompute all descriptive benchmark and external-comparison tables, offline."""

from geos import ROOT, read, save, check
from argparse import ArgumentParser
from decimal import Decimal as D
from statistics import median, mean
from collections import defaultdict
from pathlib import Path

YRS = ("2024", "2025")
FIELDS = ("county_rate", "place_rate", "county_hi", "place_hi")


def pct(a, b):
    return round(100 * a / b, 4)


def calc(a, tx):
    c, p, ch, ph = (D(a[k]) for k in FIELDS)
    g = {k: a[k] for k in ("year", "cohort", "state", "county", "place", "name")}
    g.update(gap_pp=c - p, tracts=len(tx))
    counts = defaultdict(int)
    for i, (v, lo) in tx.items():
        flag = (v > c) != (v > p)
        interval = (lo > ch) != (lo > ph)
        counts["county_only"] += int(v > c and v <= p)
        counts["place_only"] += int(v > p and v <= c)
        counts["switch"] += flag
        counts["interval"] += interval
        counts["both"] += flag and interval
        counts["clear"] += flag and min(abs(v - c), abs(v - p)) > D(".1")
        counts["equal_threshold"] += flag and (v == c or v == p)
    check(
        counts["switch"]
        == counts["county_only"] + counts["place_only"]
        == abs(sum(v > c for v, l in tx.values()) - sum(v > p for v, l in tx.values())),
        "nesting",
    )
    g.update(counts)
    g["share_pct"] = pct(counts["switch"], len(tx))
    return g


def summary(rows):
    s = lambda j: sum(i[j] for i in rows)
    gaps = [i["gap_pp"] for i in rows]
    r = dict(
        areas=len(rows),
        states=len({i["state"] for i in rows}),
        tracts=s("tracts"),
        below=sum(v < 0 for v in gaps),
        above=sum(v > 0 for v in gaps),
        tied=gaps.count(0),
        median_gap_pp=median(gaps),
        median_absolute_gap_pp=median(map(abs, gaps)),
        median_share_pct=round(
            median(100 * i["switch"] / i["tracts"] for i in rows), 4
        ),
    )
    for k in [
        "switch",
        "county_only",
        "place_only",
        "interval",
        "both",
        "clear",
        "equal_threshold",
    ]:
        r[k] = s(k)
        if k in ("switch", "interval", "clear"):
            r[k + "_pct"] = pct(s(k), s("tracts"))
    return r


def external(rows):
    sub = [r for r in rows if r["sahie"]]
    r = dict(areas=len(rows), available=len(sub))
    for k in ("county", "place"):
        d = [D(i[k + "_rate"]) - D(i["sahie"]) for i in sub]
        r.update(
            {
                k + "_mean_signed_pp": round(mean(d), 4),
                k + "_median_signed_pp": median(d),
                k + "_mean_absolute_pp": round(mean(map(abs, d)), 4),
                k + "_median_absolute_pp": median(map(abs, d)),
            }
        )
    z = defaultdict(int)
    for i in sub:
        c, p, t, m = map(
            D, [i["county_rate"], i["place_rate"], i["sahie"], i["sahie_moe"]]
        )
        f = lambda x: abs(c - x) - abs(p - x)
        z["tied"] += int(f(t) == 0)
        for name, sign in [("county", -1), ("place", 1)]:
            z[name + "_closer"] += int(sign * f(t) > 0)
            z[name + "_gt_0_1"] += int(sign * f(t) > D(".1"))
            # The difference of the two absolute distances is monotone in the reference.
            z[name + "_whole_moe"] += int(min(sign * f(t - m), sign * f(t + m)) > 0)
    r.update(z)
    return r


def build(src, out):
    ar = read(src / "areas.csv")
    info = {(v["year"], v["county"]): v for v in ar}
    check(len(info) == len(ar) == 126, "crosswalk count")
    raw = read(src / "tracts.csv")
    ts = defaultdict(dict)
    for v in raw:
        i = v["tract"]
        key = (v["year"], i[:5])
        check(key in info and i not in ts[key], "tract key")
        ts[key][i] = D(v["estimate"]), D(v["low"])
    for k, a in info.items():
        check(len(ts[k]) == int(a["tracts"]), "tract count")
        check(
            int(a["complete"])
            == int(bool(ts[k] and a["place_rate"] and a["county_rate"])),
            "completeness",
        )
    rows = []
    table = []
    ext = []
    loo = []
    paired = []
    missing = []
    for cohort in ("extension", "original"):
        ra = {i["county"] for i in ar if i["cohort"] == cohort}
        both = {k for k in ra if all(int(info[y, k]["complete"]) for y in YRS)}
        for k in sorted(ra - both):
            for y in YRS:
                a = info[y, k]
                missing.append(
                    {
                        j: a[j]
                        for j in [
                            "county",
                            "place",
                            "name",
                            "year",
                            "county_rate",
                            "place_rate",
                            "tracts",
                            "complete",
                        ]
                    }
                )
        match = {k: set(ts["2024", k]) & set(ts["2025", k]) for k in both}
        check(all(match.values()), "no matched tracts")
        panels = {}
        for kind in ("all_available", "same_ids"):
            for y in YRS:
                base = [
                    info[y, k]
                    for k in sorted(both if kind == "same_ids" else ra)
                    if int(info[y, k]["complete"])
                ]
                key = dict(cohort=cohort, panel=kind, year=y)
                ext.append(dict(**key, **external(base)))
                rr = []
                for a in base:
                    k = a["county"]
                    full = ts[y, k]
                    t = (
                        full
                        if kind == "all_available"
                        else {i: full[i] for i in sorted(match[k])}
                    )
                    r = calc(a, t)
                    rr.append(r)
                    rows.append(dict(panel=kind, **r))
                table.append(dict(**key, **summary(rr)))
                if kind == "same_ids":
                    panels[y] = {r["county"]: r for r in rr}
        yr1, yr2 = [panels[y] for y in YRS]
        for k in sorted(both):
            a, b = yr1[k], yr2[k]
            check(a["tracts"] == b["tracts"], "n")
            paired.append(
                dict(
                    cohort=cohort,
                    county=k,
                    name=a["name"],
                    state=a["state"],
                    tracts=a["tracts"],
                    share_2024=a["share_pct"],
                    share_2025=b["share_pct"],
                    change_n=a["switch"] - b["switch"],
                    difference_pp=pct(a["switch"] - b["switch"], a["tracts"]),
                    lost_2024=len(ts["2024", k]) - a["tracts"],
                    lost_2025=len(ts["2025", k]) - a["tracts"],
                )
            )
        largest = max(sorted(both), key=lambda k: yr1[k]["tracts"])
        drops = [("none", "", set()), ("largest", largest, {largest})] + [
            ("state", s, {i for i in both if yr1[i]["state"] == s})
            for s in sorted(set(r["state"] for r in yr1.values()))
        ]
        for typ, exclude, cut in drops:
            keys = sorted(both - cut)
            row = dict(
                cohort=cohort,
                omit=typ,
                excluded=exclude,
                areas=len(keys),
                tracts=sum(yr1[k]["tracts"] for k in keys),
            )
            for rule in ("switch", "interval", "clear"):
                minus = [yr1[k][rule] - yr2[k][rule] for k in keys]
                row[rule + "_2024"] = sum(yr1[k][rule] for k in keys)
                row[rule + "_2025"] = sum(yr2[k][rule] for k in keys)
                row[rule + "_higher_2024"] = sum(i > 0 for i in minus)
                row[rule + "_equal"] = minus.count(0)
                row[rule + "_higher_2025"] = sum(i < 0 for i in minus)
                row[rule + "_diff_pp"] = pct(sum(minus), row["tracts"])
            loo.append(row)
    out.mkdir(exist_ok=True, parents=True)
    for fname, items in [
        ("overall", table),
        ("by_area", rows),
        ("matched", paired),
        ("leave_out", loo),
        ("external", ext),
        ("missing", missing),
    ]:
        save(out / (fname + ".csv"), items)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--src", type=Path, default=ROOT)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    build(a.src, a.out)
