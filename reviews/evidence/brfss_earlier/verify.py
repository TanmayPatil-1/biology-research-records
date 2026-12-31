"""Verify the frozen earlier predictions, source links, scorecard and negative controls."""

from score_early import HERE, read, compute, show, key, D
from statistics import median
import hashlib


def main():
    for row in (HERE / "before.sha256").read_text().splitlines():
        h, p = row.split()
        assert hashlib.sha256((HERE / p).read_bytes()).hexdigest() == h
    table = compute()
    assert [{k: str(v) for k, v in r.items()} for r in table] == read(
        HERE / "scores.csv"
    )
    p = {key(r): r for r in read(HERE / "estimates.csv")}
    local = {key(r): r for r in read(HERE / "local.csv")}
    assert p.keys() == local.keys() and len(p) == 90
    observed = read(HERE / "outcomes.csv")
    assert len(observed) == 69 and len(set(map(key, observed))) == 69
    assert {r["field"] for r in observed if r["year"] == "2020"} == {
        "GENHLTH",
        "MENTHLTH",
        "MEDCOST1",
    }
    assert len(read(HERE / "discrepancies.csv")) == 0
    assert (
        len(read(HERE / "coverage.csv")) == 30
        and len(read(HERE / "narrative.csv")) == 3
    )
    for k, r in p.items():
        assert abs(D(r["all_hi"]) - D(r["all"]) - D("1.96") * D(r["se"])) < D(
            ".00000002"
        )
        assert abs(D(r["all_lo"]) - D(r["all"]) + D("1.96") * D(r["se"])) < D(
            ".00000002"
        )
        if r["group"] != "Total":
            continue
        subs = [p[k[:2] + (label,)] for label in ("Male", "Female")]
        assert all(sum(int(x[f]) for x in subs) == int(r[f]) for f in ("n", "cases"))
        den = sum(D(x["weight"]) for x in subs)
        assert abs(den - D(r["weight"])) < D("0.0001")
        assert abs(
            sum(D(x["weight"]) * D(x["all"]) for x in subs) / den - D(r["all"])
        ) < D("0.00000002")
    for r in observed:
        if r["group"] != "Total":
            continue
        local_values = [
            D(v) for name, v in local[key(r)].items() if len(name) == 2 and v
        ]
        assert len(local_values) == (50 if r["year"] == "2021" else 51)
        if r["year"] == "2020":
            assert show(median(local_values)) == D(r["reported"])
        else:
            assert median(show(x) for x in local_values) == D(r["median"]) and show(
                r["median"]
            ) == D(r["reported"])
    rows = {(r["year"], r["series"], r["frame"]): r for r in table}
    for y, sizes in [
        ("2020", (2, 6, 0, 0, 0)),
        ("2021", (18, 18, 35, 36, 900)),
        ("2022", (18, 18, 36, 36, 918)),
    ]:
        r = rows[y, "core", "all"]
        assert (
            tuple(
                r[k]
                for k in (
                    "sex_matched",
                    "sex_count",
                    "limits_matched",
                    "limits_n",
                    "local_matched",
                )
            )
            == sizes
        )
        if y != "2020":
            assert rows[y, "core", "no_vi"]["limits_matched"] == 36
            assert rows[y, "obesity", "all"]["sex_matched"] == 2
            assert rows[y, "obesity", "all"]["limits_matched"] == 4
    assert (
        rows["2020", "core", "state_dc"]["sex_matched"]
        == rows["2020", "core", "no_pr"]["sex_matched"]
        == 6
    )
    miss = [
        (key(r), k)
        for r in observed
        if r["group"] != "Total"
        for k in ["lo", "hi"]
        if r[k] and show(p[key(r)]["all_" + k]) != D(r[k])
    ]
    assert miss == [(("2021", "MENTHLTH", "Male"), "lo")]
    print(
        "PASS pre-comparison hashes and 90 earlier survey estimates. All 20 display medians in the 2022 and 2023 files matched."
    )
    print(
        "PASS nine measures, 36/36 subgroup values and 71/72 confidence endpoints. Only 2/6 subgroup values in the 2021 PDF matched all-jurisdiction pooling."
    )


if __name__ == "__main__":
    main()
