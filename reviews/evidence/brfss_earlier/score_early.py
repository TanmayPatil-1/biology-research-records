"""Audit earlier outcomes with rules fixed before report retrieval."""

from decimal import Decimal as D, ROUND_HALF_UP
from collections import Counter
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def show(x):
    return D(x).quantize(D(".1"), rounding=ROUND_HALF_UP)


def read(p):
    with p.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def key(r):
    return (r["year"], r["field"], r["group"])


def cell_match(r, p, frame):
    return show(p[frame]) == D(r["reported"])


def compute():
    predicted = {key(r): r for r in read(HERE / "estimates.csv")}
    rows = read(HERE / "outcomes.csv")
    results = []
    for year in ("2020", "2021", "2022"):
        for series in ["core", "obesity"]:
            chosen = [
                r
                for r in rows
                if r["year"] == year
                and (r["field"] == "_BMI5CAT") == (series == "obesity")
            ]
            if not chosen:
                continue
            group = [r for r in chosen if r["group"] != "Total"]
            headline = [r for r in chosen if r["group"] == "Total"]
            limits = [(r, c) for r in group for c in ("lo", "hi") if r[c] != ""]
            med_hits = sum(
                show(r["median"]) == D(r["reported"]) for r in headline if r["median"]
            )
            md = sum(bool(r["median"]) for r in headline)
            for frame in ("all", "state_dc", "no_pr", "no_gu", "no_vi"):
                agree = sum(cell_match(r, predicted[key(r)], frame) for r in group)
                ends = sum(
                    show(predicted[key(r)][frame + "_" + col]) == D(r[col])
                    for r, col in limits
                )
                rate_hits = sum(
                    cell_match(r, predicted[key(r)], frame) for r in headline
                )
                results.append(
                    dict(
                        year=year,
                        series=series,
                        frame=frame,
                        sex_matched=agree,
                        sex_count=len(group),
                        limits_matched=ends,
                        limits_n=len(limits),
                        pooled_headlines=rate_hits,
                        headlines=len(headline),
                        median_matched=med_hits,
                        medians_n=md,
                        local_matched=sum(int(r["local_ok"] or 0) for r in group),
                        local_n=sum(int(r["local_n"] or 0) for r in group),
                    )
                )
    return results


if __name__ == "__main__":
    rows = compute()
    with (HERE / "scores.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
