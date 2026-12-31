"""Obtain public PLACES county, place and tract estimates plus county SAHIE."""

from geos import BASE, ROOT, read, save, check, fetch_all
from urllib.parse import urlencode
from pathlib import Path
from zipfile import ZipFile
from io import TextIOWrapper
from decimal import Decimal
from argparse import ArgumentParser
import re

SOURCES = {
    2024: ("fu4u-a9bh", "sd8v-uq83", "ai6z-tcin"),
    2025: ("swc5-untb", "eav7-hnsx", "cwsq-ngmh"),
}


def links(accepted):
    urls = {}
    for yr, ids in SOURCES.items():
        for level, did in zip(("county", "place", "tract"), ids):
            key = "countyfips" if level == "tract" else "locationid"
            matches = ",".join(
                "'" + r["place" if level == "place" else "county"] + "'"
                for r in accepted
            )
            where = f"measureid='ACCESS2' AND datavaluetypeid='CrdPrv' AND {key} IN ({matches})"
            cols = (
                "locationid,year,data_value,low_confidence_limit,high_confidence_limit"
            )
            query = {
                "$select": cols,
                "$where": where,
                "$limit": 20000,
                "$order": "locationid",
            }
            urls[f"{level}{yr}.csv"] = (
                f"https://data.cdc.gov/resource/{did}.csv?" + urlencode(query)
            )
        n = f"sahie-{yr-2}-csv.zip"
        urls[n] = (
            BASE + "programs-surveys/sahie/datasets/time-series/estimates-acs/" + n
        )
    return urls


def sahie(source, year, subset):
    rows = {}
    with ZipFile(source) as z, z.open(f"sahie_{year}.csv") as raw:
        f = TextIOWrapper(raw, encoding="latin1")
        header = next(r for r in f if r.startswith("year,version,")).lower().split(",")
        check(
            header[2:9]
            == [
                "statefips",
                "countyfips",
                "geocat",
                "agecat",
                "racecat",
                "sexcat",
                "iprcat",
            ]
            and header[15:17] == ["pctui", "pctui_moe"],
            "SAHIE schema",
        )
        for line in f:
            values = line.split(",", 17)
            if len(values) < 17 or values[4:9] != ["50", "1", "0", "0", "0"]:
                continue
            code = values[2] + values[3]
            if code not in subset:
                continue
            check(int(values[0]) == year and code not in rows, "SAHIE year/key")
            if values[15].strip() in ("", "."):
                continue
            rows[code] = (values[15].strip(), values[16].strip())
    return rows


def load_cache(cache, out, geo):
    accepted = [x for x in read(geo) if int(x["equal"])]
    refs = fetch_all(cache, links(accepted))
    keys = {x["county"]: x for x in accepted}
    tracts = []
    areas = []
    for year in SOURCES:
        m = {}
        for role, nd in (("county", 5), ("place", 7), ("tract", 11)):
            data = read(cache / f"{role}{year}.csv")
            valid = {x["place" if role == "place" else "county"] for x in accepted}
            check(len(data) < 20000, "possible truncation")
            z = {}
            seen = set()
            for r in data:
                i = r["locationid"]
                check(
                    i not in seen
                    and len(i) == nd
                    and i.isdigit()
                    and int(r["year"]) == year - 2
                    and (i[:5] if role == "tract" else i) in valid,
                    "PLACES year/key",
                )
                seen.add(i)
                if r["data_value"] == "" or r["data_value"] is None:
                    continue
                v = (
                    r["data_value"],
                    r["low_confidence_limit"],
                    r["high_confidence_limit"],
                )
                check(0 <= Decimal(v[1]) <= Decimal(v[0]) <= Decimal(v[2]) <= 100, "CI")
                z[i] = v
                if role == "tract":
                    tracts.append(
                        dict(year=year, tract=i, estimate=v[0], low=v[1], high=v[2])
                    )
            m[role] = z
        ext = sahie(cache / f"sahie-{year-2}-csv.zip", year - 2, keys)
        for i, a in sorted(keys.items()):
            j = a["place"]
            z = dict(
                year=year,
                county=i,
                place=j,
                cohort=a["cohort"],
                state=a["state"],
                name=a["county_name"],
            )
            for role, k in [("county", i), ("place", j)]:
                for s, v in zip(("rate", "lo", "hi"), m[role].get(k, ["", "", ""])):
                    z[role + "_" + s] = v
            z["sahie"], z["sahie_moe"] = ext.get(i, ["", ""])
            z["tracts"] = sum(t[:5] == i for t in m["tract"])
            z["complete"] = int(
                i in m["county"] and j in m["place"] and z["tracts"] > 0
            )
            areas.append(z)
    save(out / "areas.csv", areas)
    save(out / "tracts.csv", tracts)
    save(out / "source_files.csv", refs)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--geography", type=Path, default=ROOT / "geography.csv")
    a = p.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    load_cache(a.cache, a.out, a.geography)
