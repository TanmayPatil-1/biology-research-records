"""Validate published counts, sample transcripts and independent SQL results offline."""

from pathlib import Path
from collections import Counter
from decimal import Decimal as D
import csv, json

ROOT = Path(__file__).resolve().parent / "results"


def files(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check():
    a = {(r["level"], r["grouping"], r["release"]): r for r in files("overall_before")}
    b = {(r["level"], r["grouping"], r["release"]): r for r in files("overall_after")}
    sql = {r["release"]: r for r in files("sql")}
    hist = files("gaps")
    assert a.keys() == b.keys() and len(b) == 24 and len(sql) == 6
    for k, v in a.items():
        z = b[k]
        assert all(z[h] == v[h] for h in ["groups", "valid", "pooled", "singleton_n"])
        assert (
            all(
                z[h] == "0"
                for h in [
                    "different",
                    "singleton_errors",
                    "quartile_outside",
                    "no_values",
                ]
            )
            and z["returned"] == z["groups"]
        )
        assert int(v["singleton_errors"]) + int(v["returned"]) == int(v["groups"])
        if k[1] != "countyname":
            continue
        y = k[2]
        g = [r for r in hist if r["release"] == y]
        s = sql[y]
        assert (
            s["matching_groups"] == v["groups"]
            and s["returned"] == v["returned"]
            and s["midpoint_differs"] == v["different"]
        )

        def ct(fn):
            return sum(
                int(i["groups"])
                for i in g
                if fn(
                    int(i["n_tracts"]),
                    int(i["midpoint_gap_hundredths"] or 0),
                    int(i["pooled"]),
                    int(i["quartile_outside"] or 0),
                )
            )

        assert ct(lambda n, x, p, q: n > 0) == int(v["groups"])
        assert ct(lambda n, x, p, q: n == 1) == int(v["singleton_n"])
        assert ct(lambda n, x, p, q: x and n % 2) == 0
        assert ct(lambda n, x, p, q: q and n != 2) == 0
        assert ct(lambda n, x, p, q: q) == int(v["quartile_outside"])
        assert ct(lambda n, x, p, q: x and not p) == int(v["diff_nonpooled"])
        assert ct(lambda n, x, p, q: x > 0) == int(v["different"])
        assert ct(lambda n, x, p, q: x > 10) == int(v["gt_0_1"])
        assert ct(lambda n, x, p, q: x >= 50) == int(v["ge_0_5"])
        assert ct(lambda n, x, p, q: x >= 100) == int(v["ge_1"])
        assert (
            max(int(i["midpoint_gap_hundredths"] or 0) for i in g)
            == D(v["max_pp"]) * 100
        )
    roster = files("by_name_2025")
    keys = {(r["state"], r["county"]) for r in roster}
    assert len(keys) == len(roster) == 2950
    for r in roster:
        x, y, d = map(D, [r["lower"], r["upper"], r["midpoint"]])
        assert (x + y) / 2 == d == D(r["after"])
        if int(r["tracts"]) == 1:
            assert r["before"] == "singleton error"
        else:
            assert D(r["before"]) in (x, y) and abs(d - D(r["before"])) == D(
                r["abs_gap_pp"]
            )
    assert sum(D(r["abs_gap_pp"] or 0) > 0 for r in roster) == 1229
    assert (
        sum(
            D(r["abs_gap_pp"] or 0) >= D(".5") and int(r["tracts"]) >= 10
            for r in roster
        )
        == 54
    )
    for variant in ("before", "after"):
        live = json.loads((ROOT / f"direct_{variant}.json").read_text())
        assert len(live) == 5
        for r in live:
            county = r["input"]["county"]
            out = r["output"]
            corrected = variant == "after"
            assert corrected == r["patched"]
            if county == "Aleutians East" and not corrected:
                assert "at least two data points" in out["message"]
                continue
            st = out["stats"]
            target = {
                "Stewart": [14.9, 24.0],
                "Live Oak": [29.8, 23.95],
                "Presidio": [54.5, 42.1],
                "Howard": [5.1, 5.1],
                "Aleutians East": [None, 15.9],
            }
            assert st["median"]["value"] == target[county][int(corrected)]
            if corrected and county in ("Stewart", "Live Oak", "Presidio"):
                assert st["median"]["location"] is None
                assert len(st["median"]["middle_observations"]) == 2
    pre = files("pooled")
    post = files("disambiguated")
    assert len(pre) == 12 and len(post) == 24
    for y in ["2024", "2025"]:
        assert sum(int(r["count"]) for r in pre if r["release"] == y) == 1173
        for v in (r for r in pre if r["release"] == y):
            by_code = [
                i
                for i in post
                if (i["release"], i["state"], i["county"])
                == (y, v["state"], v["county"])
            ]
            assert {i["selected"] for i in by_code} == set(v["source_keys"].split("|"))
            assert sum(int(i["count"]) for i in by_code) == int(v["count"])
            assert all(D(i["median"]) == D(i["midpoint"]) for i in by_code)
    print(
        "PASS | 24 panels | 18,567 county name × release groups | 2,950 latest groups | 10 live-call transcripts"
    )


if __name__ == "__main__":
    check()
