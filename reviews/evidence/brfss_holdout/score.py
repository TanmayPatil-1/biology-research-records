"""Score pre-specified survey reconstructions with decimal display conventions."""

import csv, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
FRAMES = ["all", "state_dc", "states", "no_gu", "no_pr", "no_vi"]


def read(p):
    with p.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def save(p, rows):
    with p.open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def show(x):
    return D(x).quantize(D(".1"), rounding=ROUND_HALF_UP)


def key(r):
    return (r["year"], r["field"])


def metrics(src):
    rows = read(src / "predictions.csv")
    totals = {key(r): r for r in rows if r["group"] == "Total"}
    assert len(rows) == 135 and len(totals) == 27
    details = []
    score = []
    for sex in ("_SEX", "SEXVAR"):
        sub = [r for r in rows if r["sex"] == sex and r["group"] != "Total"]
        assert len(sub) == 54
        for frame in [*FRAMES, "median"]:
            matched = sum(show(r[frame]) == D(r["reported"]) for r in sub)
            bounds = (
                ""
                if frame == "median"
                else sum(
                    show(r[frame + suffix]) == D(r[col])
                    for r in sub
                    for suffix, col in [("_lo", "lower"), ("_hi", "upper")]
                )
            )
            exact = (
                ""
                if frame == "median"
                else sum(
                    all(
                        show(r[frame + suffix]) == D(r[col])
                        for suffix, col in [
                            ("", "reported"),
                            ("_lo", "lower"),
                            ("_hi", "upper"),
                        ]
                    )
                    for r in sub
                )
            )
            headline = sum(show(r[frame]) == D(r["reported"]) for r in totals.values())
            score.append(
                dict(
                    variable=sex,
                    frame=frame,
                    local_match=sum(int(r["local_match"]) for r in sub),
                    local_count=sum(int(r["local_valid"]) for r in sub),
                    national_match=matched,
                    limits_match=bounds,
                    triples_match=exact,
                    headline_match=headline,
                )
            )
        if sex != "_SEX":
            continue
        for r in sub:
            a = totals[key(r)]
            pub = D(r["reported"])
            h = D(a["reported"])
            harmonized = show(a["all"])
            equal = pub == h or pub == harmonized
            flag = (pub > h) != (pub > harmonized)
            gap = min(abs(pub - h), abs(pub - harmonized))
            details.append(
                dict(
                    year=r["year"],
                    field=r["field"],
                    group=r["group"],
                    published=pub,
                    headline=h,
                    overall_pool=harmonized,
                    matched_point=int(pub == show(r["all"])),
                    above_headline=int(pub > h),
                    above_pool=int(pub > harmonized),
                    changed=int(flag),
                    either_tie=int(equal),
                    changed_over_01=int(flag and gap > D(".1")),
                    min_gap=gap,
                )
            )
    return score, details


def main(src):
    score, details = metrics(src)
    save(src / "scores.csv", score)
    save(src / "benchmarks.csv", details)
    print("Primary", score[0])
    print("Median", score[6])
    for label, pick in [
        ("Published", details),
        ("Matched only", [r for r in details if r["matched_point"]]),
    ]:
        for flag in ("changed", "changed_over_01"):
            sel = [r for r in pick if r[flag]]
            print(
                label,
                flag,
                len(sel),
                "/",
                len(pick),
                "ties",
                sum(r["either_tie"] for r in sel),
                "measure-years",
                len(set(map(key, sel))),
            )


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
