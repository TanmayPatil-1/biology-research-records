"""Verify all primary outputs from included public aggregates and check secondary tables."""

from geos import ROOT, read, check
from analyse import build
from pathlib import Path
from tempfile import TemporaryDirectory
from decimal import Decimal
from collections import Counter


def run():
    with TemporaryDirectory() as folder:
        out = Path(folder)
        build(ROOT, out)
        actual = {i.name: i.read_bytes() for i in out.glob("*.csv")}
        expected = {i.name: i.read_bytes() for i in (ROOT / "tables").glob("*.csv")}
        check(expected == actual and len(actual) == 6, "derived results")
    geo = read(ROOT / "geography.csv")
    check(
        len(geo) == 63
        and all(
            i["county_blocks"] == i["place_blocks"]
            and i["equal"] == "1"
            and i["county_only"] == i["place_only"] == "0"
            for i in geo
        ),
        "geography",
    )
    check(sum(int(i["county_blocks"]) for i in geo) == 135137, "blocks")
    check(len(read(ROOT / "tracts.csv")) == 4697, "tracts")
    check(
        sum(int(r["point_limits_checked"]) for r in read(ROOT / "gis_results.csv"))
        == 14823,
        "GIS checks",
    )
    d = [r for r in read(ROOT / "tables/overall.csv") if r["panel"] == "same_ids"]
    check(
        [
            (
                r["cohort"],
                int(r["year"]),
                int(r["switch"]),
                int(r["interval"]),
                int(r["clear"]),
            )
            for r in d
        ]
        == [
            ("extension", 2024, 179, 180, 151),
            ("extension", 2025, 44, 29, 10),
            ("original", 2024, 257, 231, 223),
            ("original", 2025, 33, 38, 8),
        ],
        "replication rows",
    )
    history = {r["release"]: r for r in read(ROOT / "secondary/history.csv")}
    controls = read(ROOT / "secondary/controls.csv")
    for y in ("2024", "2025"):
        c = {
            i["measure"]: i for i in controls if i["year"] == y and i["complete"] == "1"
        }
        check(
            len(c) == 32 and c["ACCESS2"]["switch"] == history[y]["switch"], "coverage"
        )
        for m, row in c.items():
            check(
                1 + sum(int(i["switch"]) > int(row["switch"]) for i in c.values())
                == int(row["rank"]),
                "ranking",
            )
    for i in read(ROOT / "secondary/control_changes.csv"):
        check(int(i["n_2024"]) - int(i["n_2025"]) == int(i["difference"]), "delta")
    check(
        all(
            Decimal(r["switch_diff_pp"]) > 0
            for r in read(ROOT / "tables/leave_out.csv")
        ),
        "leave-out",
    )
    print(
        "PASS | 63 block summaries | 4,697 tract rows | all 6 primary tables rebuilt | 32 complete measures per release"
    )


if __name__ == "__main__":
    run()
