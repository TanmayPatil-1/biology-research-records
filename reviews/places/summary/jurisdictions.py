"""Replay all shared county names against the registered callback with archived public data."""

import argparse, asyncio, sys, csv, hashlib, statistics
from collections import defaultdict
from pathlib import Path
from obtain import write
from reference import read

ROOT = Path(__file__).resolve().parent


class Register:
    def tool(self):
        def save(callback):
            self.callback = callback
            return callback

        return save


async def audit(project, cache, patched):
    sys.path.insert(0, str(project.resolve() / "src"))
    from places.tools import area_summary_stats as mod
    from places.models import MeasureID

    assert Path(mod.__file__).resolve().is_relative_to(project.resolve())
    registry = Register()
    mod.register(registry)
    evidence = []
    calls = 0
    for spec in read(ROOT / "sources.csv"):
        if spec["level"] != "census":
            continue
        path = cache / spec["file"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == spec["sha256"]
        groups = defaultdict(list)
        for r in read(path):
            groups[(r["stateabbr"], r["countyname"])].append(r)
        for (state, county), rows in sorted(groups.items()):
            codes = sorted({r["countyfips"] for r in rows})
            if len(codes) < 2:
                continue

            async def archived(url, q):
                assert url.endswith("/" + spec["dataset"] + ".json")
                assert (
                    q["$where"] == f"stateabbr = '{state}' AND countyname = '{county}'"
                )
                assert (
                    q["measureid"] == "ACCESS2"
                    and q["datavaluetypeid"] == "CrdPrv"
                    and int(q["$limit"]) >= len(rows)
                )
                assert ("countyfips" in q["$select"].split(",")) == patched
                # Only the actual fields used in the summary function are needed.
                return [
                    {k: r[k] for k in q["$select"].split(",") if k in r} for r in rows
                ]

            mod._fetch_api = archived
            args = (
                "tracts_in_county",
                state,
                rows[0]["year"],
                MeasureID.ACCESS2,
                "CrdPrv",
                county,
            )
            response = await registry.callback(*args)
            calls += 1
            if patched:
                assert (
                    response["county_fips_options"] == codes and "stats" not in response
                )
            for code in (codes if patched else ["pooled"]):
                if patched:
                    response = await registry.callback(*args, county_fips=code)
                    calls += 1
                    assert response["county_fips"] == code
                sample = [r for r in rows if not patched or r["countyfips"] == code]
                v = [float(i["data_value"]) for i in sample]
                s = response["stats"]
                assert s["count"] == len(v) and s["mean"] == round(
                    statistics.mean(v), 2
                )
                if patched:
                    assert abs(s["median"]["value"] - statistics.median(v)) < 1e-9
                    for stat in ("min", "median", "max"):
                        location = s[stat]["location"]
                        if location is not None:
                            assert location.startswith(code)
                evidence.append(
                    dict(
                        release=spec["release"],
                        state=state,
                        county=county,
                        source_keys="|".join(codes),
                        selected=code,
                        count=len(v),
                        mean=s["mean"],
                        median=s["median"]["value"],
                        midpoint=round(statistics.median(v), 2),
                    )
                )
    print(calls, "registered callback invocations")
    return evidence


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for k in ("cache", "out", "project"):
        p.add_argument("--" + k, type=Path, required=True)
    p.add_argument("--patched", action="store_true")
    a = p.parse_args()
    write(a.out, asyncio.run(audit(a.project, a.cache, a.patched)))
