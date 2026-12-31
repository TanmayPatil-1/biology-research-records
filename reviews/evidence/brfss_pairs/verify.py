"""Verify bounds independently as two products and cross-check earlier records."""

from audit import ROOT, calc, load, rounded
from decimal import Decimal as D


def main():
    results, summary = calc(ROOT)
    for output, rows in [("comparison", results), ("summary", summary)]:
        assert load(ROOT / (output + ".csv")) == [
            {k: str(v) for k, v in row.items()} for row in rows
        ]
    core = ROOT.parent / "brfss_earlier"
    prior = {
        r["field"]: r
        for r in load(core / "estimates.csv")
        if r["year"] == "2022" and r["group"] == "Total"
    }
    paper = {
        r["field"]: r
        for r in load(core / "outcomes.csv")
        if r["year"] == "2022" and r["group"] == "Total"
    }
    assert len(paper) == len(prior) == 10
    for key, row in paper.items():
        assert rounded(D(row["median"])) == D(row["reported"])
    base = {(r["field"], r["frame"]): r for r in load(ROOT / "frames.csv")}
    assert len(results) == len(base) == 42
    assert len(set(r["field"] for r in results)) == 6
    assert len(summary) == 7
    for r in results:
        k = r["field"]
        g = r["frame"]
        a = base[k, g]
        assert r["rate"] == D(paper[k]["reported"])
        assert D(a["census_2022_adults"]) == 260614133
        assert D(a["event_m"]) < D(a["valid_m"]) <= D(a["respondent_m"])
        assert int(a["positive"]) < int(a["valid"]) <= int(a["respondents"])
        assert abs(100 * r["event_m"] / r["valid_m"] - D(a["percent"])) < D("1e-8")
        if g in prior[k]:
            assert abs(D(a["percent"]) - D(prior[k][g])) < D("1e-7")
        if g == "all":
            assert abs(D(prior[k]["weight"]) - r["valid_m"] * 10**6) < D(".001")
            assert int(prior[k]["n"]) == int(a["valid"])
            assert int(prior[k]["cases"]) == int(a["positive"])
        for col, w in [("valid_fits", D("0.05")), ("wide_valid_fits", D(".5"))]:
            low = r["valid_m"] * (r["rate"] - D(".05")) / 100
            high = r["valid_m"] * (r["rate"] + D(".05")) / 100
            assert r[col] == (max(low, r["count_m"] - w) <= min(high, r["count_m"] + w))
    for key in {r["field"] for r in results}:
        for col in ["valid_m", "event_m", "respondent_m"]:
            full = D(base[key, "all"][col])
            territory = sum(
                full - D(base[key, "no_" + region][col])
                for region in ["pr", "gu", "vi"]
            )
            assert abs(full - territory - D(base[key, "state_dc"][col])) < D("5e-9")
            dc = full - D(base[key, "no_dc"][col])
            assert abs(
                D(base[key, "state_dc"][col]) - D(base[key, "states"][col]) - dc
            ) < D("5e-9")
    sit = {r["frame"]: r for r in summary}
    assert (
        sit["all"]["rate_matches"],
        sit["all"]["count_matches"],
        sit["all"]["valid_fits"],
        sit["all"]["wide_valid_fits"],
    ) == (1, 5, 1, 3)
    assert sit["no_gu"]["count_matches"] == 6
    assert sit["state_dc"]["count_matches"] == 0
    assert max(r["valid_fits"] for r in summary) == 2
    bad = {r["field"] for r in results if not r["wide_valid_fits"]}
    assert bad == {"MEDCOST1", "HAVARTH4", "ADDEPEV3"}
    assert not any(r["wide_valid_fits"] for r in results if r["field"] in bad)
    assert {
        r["field"] for r in results if r["frame"] == "all" and not r["count_matches"]
    } == {"CHCKDNY2"}
    assert len(load(ROOT / "locator.csv")) == 15
    print(
        "PASS 6 pairs, 7 frames, 42 aggregate cells, 84 product checks, 10 state-median headlines and geographic additivity."
    )
    print(
        "PASS three gaps persist with half a million allowed on counts, across all seven choices of reporting jurisdictions."
    )


if __name__ == "__main__":
    main()
