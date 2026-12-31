"""Build a crosswalk from Census geography files. Public data, standard library, Python 3.10+."""

from pathlib import Path
import argparse, io, csv, hashlib, collections, zipfile, os, time
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor

BASE = "https://www2.census.gov/"
ROOT = Path(__file__).resolve().parent


def check(cond, why):
    if not cond:
        raise ValueError(why)


def fetch(folder, name, url):
    check(url.startswith((BASE, "https://data.cdc.gov/resource/")), url)
    path = folder / name
    if not path.exists():
        for attempt in range(3):
            try:
                with urlopen(
                    Request(
                        url, headers={"User-Agent": "LocalHealthGeographyReview/1.0"}
                    ),
                    timeout=110,
                ) as resp:
                    b = resp.read()
                check(b and b"<html" not in b[:256].lower(), "bad response")
                path.write_bytes(b)
                break
            except OSError as err:
                if getattr(err, "code", 0) in (403, 429) or attempt == 2:
                    raise
                time.sleep(attempt + 1)
    b = path.read_bytes()
    return dict(
        filename=name, source=url, bytes=len(b), sha256=hashlib.sha256(b).hexdigest()
    )


def fetch_all(folder, files):
    folder.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        return list(pool.map(lambda k: fetch(folder, k, files[k]), sorted(files)))


def save(out, items):
    check(len(items) > 0, "empty " + str(out))
    with out.open("x", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=items[0])
        w.writeheader()
        w.writerows(items)


def read(f):
    with f.open(encoding="utf-8-sig", newline="") as s:
        return list(csv.DictReader(s))


def gaz(folder, y, kind):
    name = f"{y}_Gaz_{kind}_national"
    with zipfile.ZipFile(folder / (name + ".zip")) as z:
        raw = z.read(name + ".txt")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("latin1")
    by = collections.defaultdict(list)
    for r in csv.DictReader(io.StringIO(text), delimiter="\t"):
        k = (r["USPS"], int(r["ALAND"]), int(r["AWATER"]))
        if k[1] > 0:
            by[k].append((r["GEOID"], r["ANSICODE"], r["NAME"]))
    return by


def candidates(folder, year):
    counties = gaz(folder, year, "counties")
    places = gaz(folder, year, "place")
    hits = {}
    for k in sorted(counties.keys() & places.keys()):
        check(len(counties[k]) == len(places[k]) == 1, "ambiguous area " + str(k))
        (c, cs, n), (p, ps, u) = counties[k][0], places[k][0]
        check(
            c[:2] == p[:2] and len(c) == 5 and len(p) == 7 and (c, p) not in hits,
            "ambiguous keys",
        )
        hits[c, p] = dict(
            county=c,
            place=p,
            state=k[0],
            county_name=n,
            place_name=u,
            county_ansi=cs,
            place_ansi=ps,
        )
    return hits


def blockfile(s, code):
    return f"BlockAssign_ST{code[:2]}_{s}"


def lookup(folder):
    files = {}
    years = (2020, 2022, 2023)
    for y in years:
        for kind in ("counties", "place"):
            n = f"{y}_Gaz_{kind}_national.zip"
            files[n] = BASE + f"geo/docs/maps-data/data/gazetteer/{y}_Gazetteer/" + n
    files["national_county2020.txt"] = (
        BASE + "geo/docs/reference/codes2020/national_county2020.txt"
    )
    refs = fetch_all(folder, files)
    sets = [candidates(folder, y) for y in years]
    common = set.intersection(*(set(s) for s in sets))
    allpairs = set.union(*(set(s) for s in sets))
    print(
        "Gazetteer pair counts",
        [len(d) for d in sets],
        "common",
        len(common),
        "dropped",
        sorted(allpairs - common),
        flush=True,
    )
    check(common == allpairs, "review changing geographies")
    with (folder / "national_county2020.txt").open(encoding="latin1") as f:
        c7 = {
            r["STATEFP"] + r["COUNTYFP"]
            for r in csv.DictReader(f, delimiter="|")
            if r["CLASSFP"] == "C7"
        }
    check(len(c7) == 41 and c7 <= {c for c, p in common}, "C7 coverage")
    statepairs = collections.defaultdict(dict)
    for c, p in common:
        k = blockfile(sets[0][c, p]["state"], c)
        statepairs[k][c] = p
    refs += fetch_all(
        folder,
        {
            k + ".zip": BASE + "geo/docs/maps-data/data/baf2020/" + k + ".zip"
            for k in statepairs
        },
    )
    out = []
    for k in sorted(statepairs):
        pairs = statepairs[k]
        targets = set(pairs.values())
        byco = collections.defaultdict(set)
        bypl = collections.defaultdict(set)
        with zipfile.ZipFile(folder / (k + ".zip")) as z, z.open(
            k + "_INCPLACE_CDP.txt"
        ) as f:
            check(f.readline().strip() == b"BLOCKID|PLACEFP", k)
            for raw in f:
                block, short = raw.rstrip(b"\r\n").decode("ascii").split("|")
                c, p = block[:5], block[:2] + short
                if c not in pairs and p not in targets:
                    continue
                check(
                    len(block) == 15 and block.isdigit() and block not in byco[c],
                    k + " invalid block",
                )
                byco[c].add(block)
                if p in targets:
                    bypl[p].add(block)
        for c, p in sorted(pairs.items()):
            a, b = byco[c], bypl[p]
            matched = bool(a and a == b)
            out.append(
                dict(
                    **sets[0][c, p],
                    cohort="original" if c in c7 else "extension",
                    county_blocks=len(a),
                    place_blocks=len(b),
                    county_only=len(a - b),
                    place_only=len(b - a),
                    equal=int(matched),
                )
            )
    print(
        "Block check",
        collections.Counter((r["cohort"], r["equal"]) for r in out),
        flush=True,
    )
    return sorted(out, key=lambda x: x["county"]), refs


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--cache", required=True, type=Path)
    a.add_argument("--out", required=True, type=Path)
    args = a.parse_args()
    data, refs = lookup(args.cache)
    args.out.mkdir(exist_ok=True, parents=True)
    save(args.out / "geography.csv", data)
    save(args.out / "geo_sources.csv", refs)
