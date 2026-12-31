"""Combine five matched Annual CSV editions. No web or participant files."""

import csv, sys
from collections import defaultdict
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent


def get(name):
    with (HERE.parent / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def save(file, rows):
    with file.open("w", encoding="utf8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def dec(v):
    return D(v).quantize(D(".1"), rounding=ROUND_HALF_UP)


def matches(a, b):
    return int(dec(a) == D(b))


def paired():
    reading = {r["field"]: r["measure"] for r in get("brfss_holdout/predictions.csv")}
    raw = {
        (r["year"], r["field"], r["group"]): r
        for r in get("brfss_earlier/estimates.csv")
    }
    cells = defaultdict(dict)
    for a in get("brfss_earlier/outcomes.csv"):
        k = (a["year"], a["field"])
        if k[1] not in reading or k[0] == "2020":
            continue
        p = raw[(*k, a["group"])]
        cells[k][a["group"]] = dict(
            p,
            reported=a["reported"],
            lower=a["lo"],
            upper=a["hi"],
            median=a["median"],
            local_valid=a["local_n"],
            local_match=a["local_ok"],
        )
    for p in get("brfss_holdout/predictions.csv"):
        if p["sex"] == "_SEX":
            cells[p["year"], p["field"]][p["group"]] = p
    assert len(cells) == 45
    main = []
    alt = []
    detail = []
    for (y, field), tr in sorted(cells.items()):
        assert set(tr) == {"Total", "Male", "Female"}
        total = tr["Total"]
        headline = D(total["reported"])
        pooled = dec(total["all"])
        sub = [tr["Female"], tr["Male"]]
        evidence = dict(
            survey=y, edition=int(y) + 1, field=field, measure=reading[field]
        )
        main.append(
            dict(
                **evidence,
                headline=headline,
                median=total["median"],
                pool=pooled,
                raw_pool=total["all"],
                states_dc=dec(total["state_dc"]),
                female=sub[0]["reported"],
                male=sub[1]["reported"],
                observed_n=total["n"],
                weight=total["weight"],
                local_n=sum(int(q["local_valid"]) for q in sub),
                local_ok=sum(int(q["local_match"]) for q in sub)
            )
        )
        for frame in ["all", "no_vi", "no_gu", "no_pr", "state_dc", "median"]:
            alt.append(
                dict(
                    **evidence,
                    frame=frame,
                    total=matches(total[frame], headline),
                    groups=sum(matches(r[frame], r["reported"]) for r in sub),
                    limits=(
                        ""
                        if frame == "median"
                        else sum(
                            matches(r[frame + "_" + n], r[s])
                            for r in sub
                            for n, s in [("lo", "lower"), ("hi", "upper")]
                        )
                    )
                )
            )
        for r in sub:
            pub = D(r["reported"])
            a, b = pub > headline, pub > pooled
            gap = min(abs(pub - headline), abs(pub - pooled))
            # Main comparison changes only the benchmark. Sensitivities re-estimate both values.
            change = int(a != b)
            state_ref = dec(total["state_dc"])
            onset = dec(r["state_dc"])
            detail.append(
                dict(
                    **evidence,
                    group=r["group"],
                    published=pub,
                    headline=headline,
                    pool=pooled,
                    above_headline=int(a),
                    above_pool=int(b),
                    changed=change,
                    tied_either=int(pub in (headline, pooled)),
                    strict=int(change and gap > D(".1")),
                    change_no_vi=int(a != (pub > dec(total["no_vi"]))),
                    change_state_reference=int(a != (pub > state_ref)),
                    change_state_both=int(a != (onset > state_ref)),
                    pooled_group_minus_total_pp=round(D(r["all"]) - D(total["all"]), 6),
                    change_unrounded=int(a != (D(r["all"]) > D(total["all"])))
                )
            )
    return main, alt, detail


def combined():
    main, alt, detail = paired()
    score = []
    for frame in ("all", "no_vi", "no_gu", "no_pr", "state_dc", "median"):
        for y in ["2021", "2022", "2023", "2024", "2025", "all"]:
            sel = [
                r
                for r in alt
                if r["frame"] == frame and (r["survey"] == y or y == "all")
            ]
            score.append(
                dict(
                    survey=y,
                    frame=frame,
                    total_n=len(sel),
                    overall_match=sum(a["total"] for a in sel),
                    group_match=sum(a["groups"] for a in sel),
                    limits_match=(
                        sum(a["limits"] for a in sel) if frame != "median" else ""
                    ),
                )
            )
    return main, score, detail


if __name__ == "__main__":
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    dest.mkdir(exist_ok=True, parents=True)
    for name, out in zip(("headlines", "fit", "benchmarks"), combined(), strict=True):
        save(dest / (name + ".csv"), out)
    print("Combined 45 measure-years, six summary rules and 90 benchmarks")
