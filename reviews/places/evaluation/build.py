"""Rebuild eight PLACES cases from four pinned CDC extracts, offline by default."""

import argparse
import csv
import hashlib
import json
from io import StringIO
from itertools import product
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
AREAS = {
    "county": ("36059", "Nassau County"),
    "places": ("3649506", "the incorporated village of Nassau"),
}
KINDS = {
    "CrdPrv": ("crude", "the share in the actual local age distribution, without standardizing"),
    "AgeAdjPrv": (
        "age-adjusted",
        "the share standardized to a common age distribution to reduce differences due to age structure",
    ),
}
KEYS = ("geo", "locationid", "survey_year", "release_year", "measureid", "datavaluetypeid")


def check_live(url, records, loc):
    """Compare only the saved fields. A changed result is a failure, not a retry."""
    parts = urlsplit(url)
    if (parts.scheme, parts.netloc) != ("https", "data.cdc.gov"):
        raise ValueError("Expected an HTTPS CDC data endpoint")
    endpoint = url.split("?")[0]
    for query in (
        url,
        f"{endpoint}?locationid={loc}&measureid=ACCESS2",
        f"{endpoint}?measureid=ACCESS2&locationid={loc}",
    ):
        try:
            with urlopen(query, timeout=15) as f:
                current = json.load(f)
        except OSError:
            continue
        for row in records:
            hits = sum(all(v.get(k) == x for k, x in row.items()) for v in current)
            if len(current) != len(records) or hits != 1:
                raise ValueError(f"Source changed at {query}")
        return
    raise RuntimeError(f"CDC refresh unavailable for {endpoint}")


def load_sources(live=False):
    records = {}
    with (HERE / "sources.csv").open(encoding="utf-8", newline="") as f:
        sources = {s["key"]: s for s in csv.DictReader(f)}
    for geo, year in product(AREAS, (2022, 2023)):
        loc, _ = AREAS[geo]
        key = f"nassau_{geo}_{year+2}"
        source = sources.pop(key)
        raw = (HERE / "inputs" / (key + ".json")).read_bytes()
        if hashlib.sha256(raw).hexdigest() != source["sha256"]:
            raise ValueError(f"Digest mismatch for {key}")
        batch = json.loads(raw)
        if len(batch) != 2 or {r["datavaluetypeid"] for r in batch} != set(KINDS):
            raise ValueError(f"Expected exactly two estimates for {key}")
        for r in batch:
            if (r["year"], r["stateabbr"], r["locationid"], r["measureid"]) != (
                str(year), "NY", loc, "ACCESS2"
            ):
                raise ValueError(f"Unexpected geography, year or measure in {key}")
            records[geo, year, r["datavaluetypeid"]] = r["data_value"]
        if live:
            check_live(source["url"], batch, loc)
    if sources:
        raise ValueError("Unexpected source keys")
    return records


def examples(values):
    for geo, year, kind in product(AREAS, (2022, 2023), KINDS):
        loc, name = AREAS[geo]
        label, request = KINDS[kind]
        value = values[geo, year, kind]
        question = (
            f"In {name}, New York, what percentage of adults aged 18–64 lacked current health "
            f"insurance in BRFSS survey year {year}? Use {request}. Give the estimate and name the rate type."
        )
        yield dict(
            question=question, geo=geo, locationid=loc, survey_year=str(year),
            release_year=str(year + 2), measureid="ACCESS2", datavaluetypeid=kind,
            value=value, answer=f"{value}% {label}",
        )


def export(path, rows, write):
    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    data = buf.getvalue().encode("utf-8")
    if write:
        path.write_bytes(data)
    elif data != path.read_bytes():
        raise ValueError(f"{path.name} does not match the source rows")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Compare all four extracts with public CDC rows")
    parser.add_argument("--write", action="store_true", help="Regenerate local CSVs from the frozen extracts")
    args = parser.parse_args()
    rows = list(examples(load_sources(args.live)))
    mcp = [dict(question=r["question"], expected_answer=r["answer"], eval_type="llm_judge") for r in rows]
    phoenix = [dict(query=r["question"], responses=r["answer"]) for r in rows]
    export(HERE / "expected.csv", rows, args.write)
    export(HERE / "mcp-data-check.csv", mcp, args.write)
    export(HERE / "phoenix.csv", phoenix, args.write)
    print("PASS 4 CDC extracts, 8 answers and both CSV formats")


if __name__ == "__main__":
    main()
