"""Exercise the patched area_summary_stats over FastMCP with six frozen CDC extracts.

The in-process client uses real MCP tool registration and serialization. Only
the CDC fetch is replaced. CSV files stay local and output is aggregate only.
"""
import argparse
import asyncio
import csv
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from importlib.metadata import version
from pathlib import Path
from statistics import median
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
CONTROLS = {("GA", "Stewart"), ("MD", "Howard"), ("AK", "Aleutians East")}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def verify(path, digest):
    require(hashlib.sha256(path.read_bytes()).hexdigest() == digest,
            f"Pin mismatch for {path.name}")


def select_groups(file, year):
    groups = defaultdict(list)
    with file.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            require(row["year"] == year, "Unexpected survey year")
            code = row["countyfips"]
            require(len(code) == 5 and row["locationid"].startswith(code),
                    "Inconsistent tract prefix")
            groups[(row["stateabbr"], row["countyname"])].append(row)

    require(CONTROLS <= groups.keys(), "Missing control")
    for key in sorted(groups):
        rows = groups[key]
        codes = sorted({r["countyfips"] for r in rows})
        if key in CONTROLS or len(codes) > 1:
            require(len(codes) == (1 if key in CONTROLS else 2), "Unexpected group")
            yield key, rows, codes


def numerical_checks(output, selection, rows):
    # The expectation uses source decimal strings, independently of the
    # prototype's float ordering, rounding and selection of nearest locations.
    sample = {r["locationid"]: Decimal(r["data_value"])
              for r in rows if r["countyfips"] == selection}
    stats = output["stats"]
    require(output["county_fips"] == selection and stats["count"] == len(sample),
            "Count or geographic code mismatch")
    values = sorted(sample.values())
    expected_mean = round(sum(values) / len(values), 2)
    require(Decimal(str(stats["mean"])) == expected_mean, "Unexpected rounded mean")

    def observed(item, value):
        require(Decimal(str(item["value"])) == value and sample[item["location"]] == value,
                "Location/value pair absent from selected source group")

    observed(stats["min"], values[0])
    observed(stats["max"], values[-1])
    mid = stats["median"]
    target = median(values)
    require(Decimal(str(mid["value"])) == target, "Midpoint mismatch")
    if len(values) < 3:
        require([Decimal(str(stats[k])) for k in ("q1", "q3")] == [values[0], values[-1]],
                "Wrong small-sample quartiles")
    if target in sample.values():
        observed(mid, target)
        return "singleton" if len(values) == 1 else "observed"
    require(mid["location"] is None, "Interpolated value has a location")
    left, right = mid["middle_observations"]
    observed(left, values[len(values)//2 - 1])
    observed(right, values[len(values)//2])
    return "interpolated"


async def cases(client, tool, spec, cache):
    release = int(spec["release"])
    year = str(release - 2)
    file = cache / spec["file"]
    verify(file, spec["sha256"])
    endpoint = f"https://data.cdc.gov/resource/{spec['dataset']}.json"
    tally = Counter()
    for (state, name), rows, codes in select_groups(file, year):
        tally["groups"] += 1
        require("99999" not in codes, "Invalid-code control needs replacement")

        async def archived(url, params):
            require(url == endpoint and params["measureid"] == "ACCESS2"
                    and params["datavaluetypeid"] == "CrdPrv", "Unexpected request")
            require(params["$where"] == f"stateabbr = '{state}' AND countyname = '{name}'",
                    "Unexpected geographic query")
            fields = params["$select"].split(",")
            require({"countyfips", "data_value", "locationname"} <= set(fields)
                    and int(params["$limit"]) >= len(rows), "Projection or scope changed")
            # Deliberately reverse API order. Omit unneeded CI and population fields.
            return [{k: r[k] for k in fields if k in r} for r in reversed(rows)]

        with patch.object(tool, "_fetch_api", new=archived):
            for choice in (None, *codes, "99999"):
                query = dict(geo_scope="tracts_in_county", state_code=state, county=name,
                             year=year, measureid="ACCESS2", datavaluetypeid="CrdPrv")
                if choice is not None:
                    query["county_fips"] = choice
                reply = await client.call_tool("area_summary_stats", query)
                output = reply.structured_content or json.loads(reply.content[0].text)
                tally["calls"] += 1
                if choice == "99999":
                    require("error" in output and "stats" not in output, "Wrong code accepted")
                    tally["rejected"] += 1
                elif choice is None and len(codes) > 1:
                    require("error" in output and "stats" not in output
                            and output["county_fips_options"] == codes, "Ambiguous result")
                    tally["clarify"] += 1
                else:
                    citation = output["citation"]
                    require(citation["release_year"] == str(release)
                            and citation["brfss_survey_year"] == year
                            and citation["socrata_dataset_id"] == spec["dataset"],
                            "Citation does not match source release")
                    status = numerical_checks(output, choice or codes[0], rows)
                    tally["numeric"] += 1
                    tally[status] += 1
    return tally


async def replay(project, cache):
    for line in (ROOT / "runtime.sha256").read_text().splitlines():
        digest, rel = line.split(maxsplit=1)
        verify(project / rel, digest)
    sys.path.insert(0, str(project / "src"))
    from fastmcp import Client, FastMCP
    from places.tools import area_summary_stats, register_tools

    require(Path(area_summary_stats.__file__).resolve().is_relative_to(project),
            "Unexpected project imported")
    print("Python", sys.version.split()[0], "FastMCP", version("fastmcp"))
    with (ROOT / "inputs.csv").open(encoding="utf-8", newline="") as stream:
        specs = list(csv.DictReader(stream))
    require([int(s["release"]) for s in specs] == list(range(2020, 2026)), "Missing release")
    app = FastMCP("local-qa")
    register_tools(app)
    total = Counter()
    fields = "groups calls numeric clarify rejected singleton observed interpolated".split()
    print("release", *fields)
    async with Client(app) as client:
        for spec in specs:
            tally = await cases(client, area_summary_stats, spec, cache)
            print(spec["release"], *(tally[key] for key in fields))
            total.update(tally)
    require([total[k] for k in fields[:5]] == [30, 102, 60, 12, 30], "Coverage drift")
    print("all", *(total[key] for key in fields))
    print("PASS | 102 offline tool calls | no CDC requests")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--project", type=Path, required=True)
    cli.add_argument("--cache", type=Path, required=True)
    args = cli.parse_args()
    os.environ["FASTMCP_CHECK_FOR_UPDATES"] = "off"

    def offline(event, args):
        if event in ("socket.connect", "socket.getaddrinfo"):
            raise RuntimeError("This replay is offline")

    sys.addaudithook(offline)
    asyncio.run(replay(args.project.resolve(), args.cache.resolve()))
