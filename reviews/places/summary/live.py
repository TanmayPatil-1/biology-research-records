"""Small direct, public FastMCP integration check, using the prototype's normal HTTP client."""

import asyncio, json, sys, platform, csv
from pathlib import Path
import argparse


async def main(a):
    sys.path.insert(0, str(a.project.resolve() / "src"))
    from fastmcp import FastMCP, Client
    from places.tools import register_tools

    app = FastMCP("summary-review")
    register_tools(app)
    cases = [
        (2025, "GA", "Stewart"),
        (2025, "TX", "Live Oak"),
        (2023, "TX", "Presidio"),
        (2025, "MD", "Howard"),
        (2025, "AK", "Aleutians East"),
    ]
    with a.groups.open(encoding="utf-8") as f:
        expected = {
            (int(i["release"]), i["state"], i["key"]): i
            for i in csv.DictReader(f)
            if i["grouping"] == "countyname"
        }
    transcript = []
    async with Client(app) as client:
        for case in cases:
            release, state, county = case
            rq = dict(
                geo_scope="tracts_in_county",
                state_code=state,
                county=county,
                year=str(release - 2),
                measureid="ACCESS2",
                datavaluetypeid="CrdPrv",
            )
            r = expected[case]
            try:
                reply = await client.call_tool("area_summary_stats", rq)
                obj = reply.structured_content or json.loads(reply.content[0].text)
            except Exception as exc:
                if (
                    a.patched
                    or r["status"] != "singleton_error"
                    or "must have at least two data points" not in str(exc).lower()
                ):
                    raise
                obj = {
                    "error": "singleton quantiles error",
                    "type": type(exc).__name__,
                    "message": str(exc),
                }
            if "stats" in obj:
                assert int(r["n"]) == obj["stats"]["count"]
                truth = int(r["exact"] if a.patched else r["reported"]) / 100
                assert abs(obj["stats"]["median"]["value"] - truth) < 1e-8
                if a.patched and r["low"] != r["high"]:
                    assert obj["stats"]["median"]["location"] is None
            else:
                assert obj.get("error") == "singleton quantiles error", obj
            transcript.append(
                dict(
                    python=platform.python_version(),
                    patched=a.patched,
                    input=rq,
                    output=obj,
                )
            )
    print(json.dumps(transcript, sort_keys=True, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", type=Path, required=True)
    p.add_argument("--groups", type=Path, required=True)
    p.add_argument("--patched", action="store_true")
    asyncio.run(main(p.parse_args()))
