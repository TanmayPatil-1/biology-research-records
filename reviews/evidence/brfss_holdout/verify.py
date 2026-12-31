"""Offline checks for labels, denominators, local controls and headline comparisons."""

from score import read, metrics, HERE, show, key, FRAMES, D


def main():
    rows = read(HERE / "predictions.csv")
    scores, bench = metrics(HERE)
    for output, values in [("scores", scores), ("benchmarks", bench)]:
        assert read(HERE / (output + ".csv")) == [
            {k: str(v) for k, v in r.items()} for r in values
        ]
    prior = {
        (r["survey"], r["measure"]): r
        for r in read(HERE.parent / "brfss_ahr/screen.csv")
    }
    lookup = {(r["year"], r["field"], r["group"], r["sex"]): r for r in rows}
    assert len(lookup) == len(rows) == 135
    group = [r for r in rows if r["sex"] == "_SEX" and r["group"] != "Total"]
    totals = [r for r in rows if r["group"] == "Total"]
    assert len(group) == 54 and len(totals) == 27
    assert (
        sum(int(r["local_match"]) for r in totals)
        == sum(int(r["local_valid"]) for r in totals)
        == 1323
    )
    for r in rows:
        q = prior[r["year"], r["measure"]]
        prefix = "" if r["group"] == "Total" else r["group"].lower() + "_"
        assert D(r["reported"]) == D(q[prefix + "us"]) and D(r["median"]) == D(
            q[prefix + "median_dc"]
        )
        assert r["local_valid"] == q[prefix + "n"]
        assert 0 < int(r["cases"]) < int(r["n"]) and D(r["weight"]) > 0
        for frame in FRAMES:
            assert D(r[frame + "_lo"]) < D(r[frame]) < D(r[frame + "_hi"])
            assert abs(D(r[frame + "_hi"]) + D(r[frame + "_lo"]) - 2 * D(r[frame])) < D(
                "3e-9"
            )
        assert abs(D(r["all_hi"]) - D(r["all"]) - D("1.96") * D(r["se"])) < D("2e-9")
    for r in totals:
        for variant in ["_SEX", "SEXVAR"]:
            subs = [lookup[key(r) + (label, variant)] for label in ("Female", "Male")]
            for col in ("n", "cases"):
                assert sum(int(x[col]) for x in subs) == int(r[col])
            total = sum(D(x["weight"]) for x in subs)
            mixed = sum(D(x["weight"]) * D(x["all"]) for x in subs) / total
            assert abs(total - D(r["weight"])) < D(".000003") and abs(
                mixed - D(r["all"])
            ) < D("2e-9")
    assert all(
        D(r["reported"]) == show(r["median"]) and D(r["reported"]) != show(r["all"])
        for r in totals
    )
    assert all(
        D(r["reported"]) == show(r["all"])
        and D(r["lower"]) == show(r["all_lo"])
        and D(r["upper"]) == show(r["all_hi"])
        for r in group
    )
    assert (
        sum(int(r["local_match"]) for r in group)
        == sum(int(r["local_valid"]) for r in group)
        == 2645
    )
    assert len(read(HERE / "discrepancies.csv")) == 144
    assert all(
        r["sex"] == "SEXVAR" and show(r["replay"]) != D(r["published"])
        for r in read(HERE / "discrepancies.csv")
    )
    assert [(x["national_match"], x["limits_match"]) for x in scores[:7]] == [
        (54, 108),
        (35, 63),
        (34, 57),
        (54, 107),
        (34, 64),
        (54, 108),
        (2, ""),
    ]
    assert all(not r["either_tie"] for r in bench if r["changed"])
    assert (
        sum(r["changed"] for r in bench) == 4
        and sum(r["changed_over_01"] for r in bench) == 3
    )
    for r in bench:
        if r["changed"]:
            total = lookup[key(r) + ("Total", "_SEX")]
            assert all(
                (r["published"] > show(total[frame])) == bool(r["above_pool"])
                for frame in ("all", "state_dc", "no_vi")
            )
    assert (
        sum(
            show(lookup[key(r) + ("Total", "_SEX")]["state_dc"]) < r["published"]
            for r in bench
        )
        >= 1
    )
    print(
        "PASS 27 headlines, 54 groups, 108 interval endpoints, 2,645 local matches and 144 discrepancies under alternate sex coding."
    )
    print(
        "PASS coverage controls, covariance-free mixture identities and four benchmark changes including three separated by more than 0.1 point."
    )


if __name__ == "__main__":
    main()
