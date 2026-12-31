"""Cross-check the pinned prototype's tract medians using SQL window functions on public CDC rows."""

from pathlib import Path
import argparse, csv, sqlite3, hashlib, json, collections
from obtain import write
from fractions import Fraction


def tenths(value):
    x = Fraction(value) * 10
    if x.denominator != 1:
        raise ValueError("Expected rates in tenths")
    return int(x)


ROOT = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def audit(before, after, cache, out):
    data = []

    def keyed(p):
        return {
            (i["release"], i["state"], i["key"]): i
            for i in read(p / "groups_centi_pp.csv")
            if i["grouping"] == "countyname"
        }

    pre, post = map(keyed, (before, after))
    assert pre.keys() == post.keys()
    sql = sqlite3.connect(":memory:")
    sql.execute("CREATE TABLE obs(st TEXT, nm TEXT, value INTEGER)")
    freq = []
    full = []
    for ref in read(ROOT / "sources.csv"):
        if ref["level"] != "census":
            continue
        y = ref["release"]
        f = cache / ref["file"]
        assert hashlib.sha256(f.read_bytes()).hexdigest() == ref["sha256"]
        sql.execute("DELETE FROM obs")
        # Each crude estimate is published to a tenth. SQLite orders the integer tenths.
        sql.executemany(
            "INSERT INTO obs VALUES(?,?,?)",
            (
                (i["stateabbr"], i["countyname"], tenths(i["data_value"]))
                for i in read(f)
                if i["data_value"] and i["stateabbr"] != "US"
            ),
        )
        query = """WITH ranked AS (
   SELECT st,nm,value, row_number() OVER (PARTITION BY st,nm ORDER BY value) AS rn,
   count(*) OVER (PARTITION BY st,nm) AS n FROM obs)
   SELECT st,nm,n,min(value),max(value) FROM ranked WHERE rn IN ((n+1)/2,(n+2)/2)
   GROUP BY st,nm,n ORDER BY st,nm"""
        histogram = collections.Counter()
        for st, nm, n, lo, hi in sql.execute(query):
            key = y, st, nm
            u, v = pre[key], post[key]
            truth = 5 * (lo + hi)
            gap = 5 * (hi - lo)
            assert n == int(u["n"]) == int(v["n"]) and truth == int(
                v["reported"]
            ) == int(v["exact"]) == int(u["exact"])
            assert not int(v["quartile_outside"])
            if n == 1:
                assert u["status"] == "singleton_error" and not u["reported"]
            else:
                assert gap == int(u["abs_gap"]) == abs(int(u["reported"]) - truth)
            histogram[(n, gap, int(u["pooled"]), int(u["quartile_outside"] or 0))] += 1
            if y == "2025":
                full.append(
                    dict(
                        state=st,
                        county=nm,
                        fips=u["county_codes"],
                        tracts=n,
                        lower=lo / 10,
                        upper=hi / 10,
                        before=int(u["reported"]) / 100 if n > 1 else "singleton error",
                        midpoint=truth / 100,
                        after=int(v["reported"]) / 100,
                        abs_gap_pp=gap / 100 if n > 1 else "",
                    )
                )
        data.append(
            dict(
                release=y,
                matching_groups=sum(histogram.values()),
                returned=sum(i for (n, *_), i in histogram.items() if n > 1),
                midpoint_differs=sum(
                    i for (n, g, p, q), i in histogram.items() if g > 0
                ),
                patched_disagreement=0,
            )
        )
        for (n, g, p, q), count in sorted(histogram.items()):
            freq.append(
                dict(
                    release=y,
                    n_tracts=n,
                    midpoint_gap_hundredths=g if n > 1 else "",
                    pooled=p,
                    quartile_outside=q if n > 1 else "",
                    groups=count,
                )
            )
    assert sum(i["matching_groups"] for i in data) == len(pre)
    out.mkdir(exist_ok=True, parents=True)
    for k, rows in [("sql", data), ("gaps", freq), ("by_name_2025", full)]:
        write(out / (k + ".csv"), rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for k in ("before", "after", "cache", "out"):
        p.add_argument("--" + k, type=Path, required=True)
    a = p.parse_args()
    audit(a.before, a.after, a.cache, a.out)
