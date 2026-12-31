"""Rebuild all combined tables. Check threshold margins, ties and alternate populations."""

from combine import combined, D, dec, get
from collections import Counter


def main():
    a, b, c = combined()
    for name, rows in zip(("headlines", "fit", "benchmarks"), (a, b, c), strict=True):
        assert get("brfss_benchmarks/" + name + ".csv") == [
            {k: str(v) for k, v in r.items()} for r in rows
        ]
    assert len(a) == 45 and len(c) == 90 and len(b) == 36
    assert sum(x["local_n"] for x in a) == sum(x["local_ok"] for x in a) == 4463
    seen = set((r["survey"], r["field"]) for r in a)
    assert len(seen) == 45
    assert set(Counter(k[0] for k in seen).values()) == {9}
    assert set(Counter(k[1] for k in seen).values()) == {5}
    for r in a:
        assert dec(r["median"]) == r["headline"]
        assert (
            min(D(r["female"]), D(r["male"]))
            <= D(r["pool"])
            <= max(D(r["female"]), D(r["male"]))
        )
        assert r["edition"] == int(r["survey"]) + 1
    for r in c:
        a1 = r["published"] - r["headline"]
        a2 = r["published"] - r["pool"]
        assert r["changed"] == ((a1 > 0) != (a2 > 0))
        assert r["strict"] == (a1 * a2 < 0 and abs(a1) > D(".1") and abs(a2) > D(".1"))
        assert (
            r["changed"]
            == r["change_no_vi"]
            == r["change_state_reference"]
            == r["change_state_both"]
            == r["change_unrounded"]
        )
    overall = {
        r["frame"]: (r["overall_match"], r["group_match"], r["limits_match"])
        for r in b
        if r["survey"] == "all"
    }
    assert overall == {
        "all": (2, 90, 179),
        "no_vi": (2, 90, 180),
        "no_gu": (2, 90, 179),
        "no_pr": (6, 54, 109),
        "state_dc": (6, 54, 107),
        "median": (45, 7, ""),
    }
    changed = [r for r in c if r["changed"]]
    assert (
        len(changed) == 8
        and sum(r["strict"] for r in c) == 5
        and sum(r["tied_either"] for r in changed) == 1
    )
    assert {r["group"] for r in changed} == {"Male"}
    assert dict(Counter(r["field"] for r in changed)) == {
        "GENHLTH": 4,
        "MEDCOST1": 3,
        "CHCKDNY2": 1,
    }
    print(
        "PASS 45 headline medians, 90 subgroup percentages, 179 of 180 confidence limits and 4,463 available state/DC subgroup cells."
    )
    print(
        "PASS eight threshold changes, five separated by more than 0.1 point. Same eight across four alternate comparisons."
    )


if __name__ == "__main__":
    main()
