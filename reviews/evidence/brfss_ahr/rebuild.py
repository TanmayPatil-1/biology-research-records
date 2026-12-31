"""Recompute derived comparison rows from three public AHR annual files and a pooled comparison."""

from pathlib import Path
from collections import defaultdict
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import median, mean
from urllib.request import urlopen
import argparse, csv, hashlib

BASE = Path(__file__).resolve().parent
CODE = "Behavioral Risk Factor Surveillance System"
NA = ("", "NULL")


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def rows(p):
    with p.open(encoding="cp1252", newline="") as f:
        yield from csv.DictReader(f)


def rounded(x):
    return x.quantize(D(".1"), rounding=ROUND_HALF_UP)


def sources(root, refresh):
    for r in rows(BASE / "sources.csv"):
        if r["role"] != "input":
            continue
        p = root / r["filename"]
        if refresh and not p.exists():
            with urlopen(r["url"], timeout=60) as req:
                body = req.read()
        else:
            body = p.read_bytes()
        require(
            hashlib.sha256(body).hexdigest() == r["sha256"], "input changed " + p.name
        )
        if not p.exists():
            with p.open("xb") as f:
                f.write(body)


def read_report(root, year):
    t = defaultdict(dict)
    for r in rows(root / f"data{year-2000}.csv"):
        if CODE not in r["Source"] or r["Data Year(s)"] != str(year - 1):
            continue
        require(r["Report"] == f"{year} Annual", "edition")
        group = t[r["Measure"]]
        s = r["State"]
        require(s not in group, "duplicate geography")
        if r["Value"] not in NA:
            group[s] = D(r["Value"])
        else:
            group[s] = None
        if s == "ALL":
            group["_interval"] = int(r["LowerCI"] not in NA and r["UpperCI"] not in NA)
            require((r["LowerCI"] in NA) == (r["UpperCI"] in NA), "incomplete interval")
    for g in t.values():
        require("ALL" in g and "DC" in g and len(g) == 53, "unexpected columns")
    return t


def stats(group):
    vals = {k: v for k, v in group.items() if len(k) == 2 and v is not None}
    central = sorted(vals.values())
    n = len(central)
    return dict(
        n=n,
        us=group["ALL"],
        has_ci=group["_interval"],
        mid_low=central[(n - 1) // 2],
        mid_high=central[n // 2],
        median_dc=median(central),
        median_states=median(v for k, v in vals.items() if k != "DC"),
        mean_dc=rounded(mean(central)),
    )


def gap(t, a, b):
    return max(D(0), t - max(a, b), min(a, b) - t)


def extract(root):
    output = []
    obesity = []
    byyear = {}
    for yr in (2024, 2025, 2026):
        n = read_report(root, yr)
        for name, g in sorted(n.items()):
            if " -" in name or g["ALL"] is None:
                continue
            row = dict(edition=yr, survey=yr - 1, measure=name, **stats(g))
            if name == "Obesity":
                byyear[yr] = g.copy()
            pair = [n.get(name + " - " + s) for s in ("Female", "Male")]
            fields = {}
            for k, z in zip(("female", "male"), pair):
                for x in ("us", "n", "median_dc", "has_ci"):
                    fields[k + "_" + x] = stats(z)[x] if z else ""
            fields.update(us_gap="", local_n="", local_outside="", local_gap_gt_01="")
            if all(pair):
                a, b = pair
                gaps = [
                    gap(g[s], a[s], b[s])
                    for s in g
                    if len(s) == 2 and None not in (g[s], a[s], b[s])
                ]
                fields.update(
                    us_gap=gap(g["ALL"], a["ALL"], b["ALL"]),
                    local_n=len(gaps),
                    local_outside=sum(x > 0 for x in gaps),
                    local_gap_gt_01=sum(x > D(".1") for x in gaps),
                )
            output.append(dict(**row, **fields))
    pooled = {
        r["episode"]: r
        for r in rows(root / "episodes.csv")
        if r["indicator"] == "obesity"
    }
    for yr in (2024, 2025):
        pair = pooled[f"{yr-1}->{yr}"]
        a, b = byyear[yr], byyear[yr + 1]
        common = [s for s in a if len(s) == 2 and a[s] is not None and b[s] is not None]
        for j, z in enumerate((a, b)):
            geo = sorted(s for s in z if len(s) == 2 and z[s] is None)
            ranked = sorted(
                (v, s) for s, v in z.items() if len(s) == 2 and v is not None
            )
            centers = ranked[(len(ranked) - 1) // 2 : len(ranked) // 2 + 1]
            obesity.append(
                dict(
                    comparison=pair["episode"],
                    survey=yr - 1 + j,
                    missing=" ".join(geo),
                    ahr=z["ALL"],
                    center=" ".join(s + "=" + str(v) for v, s in centers),
                    available_median=stats(z)["median_dc"],
                    common_n=len(common),
                    common_median=median(z[s] for s in common),
                    pooled=pair[f"p_y{j}_all"],
                    common_pooled=pair[f"p_y{j}_bal"],
                )
            )
    return {"screen.csv": output, "obesity.csv": obesity}


def write(table, path):
    with path.open("x", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--refresh", action="store_true", help="Fetch missing source files over HTTPS"
    )
    a = parser.parse_args()
    a.inputs.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    sources(a.inputs, a.refresh)
    for name, table in extract(a.inputs).items():
        write(table, a.out / name)
