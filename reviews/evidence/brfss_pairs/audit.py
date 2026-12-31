"""Test display compatibility, not sampling confidence or publisher intent."""

from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
HALF = D(".05")


def load(p):
    with p.open(newline="", encoding="utf8") as f:
        return list(csv.DictReader(f))


def rounded(x):
    return x.quantize(D(".1"), rounding=ROUND_HALF_UP)


def interval(rate, count, delta=HALF):
    return (count - delta) * 100 / (rate + HALF), (count + delta) * 100 / (rate - HALF)


def calc(root):
    f = {r["field"]: r for r in load(root / "figures.csv")}
    base = load(root / "frames.csv")
    results = []
    summary = []
    for x in base:
        r = f[x["field"]]
        rate = D(r["printed_percentage"])
        observed = D(r["printed_million"])
        event = D(x["event_m"])
        valid = D(x["valid_m"])
        census = D(x["census_2022_adults"]) / 10**6
        respondents = D(x["respondent_m"])
        low, high = interval(rate, observed)
        wide_low, wide_high = interval(rate, observed, D(".5"))
        results.append(
            dict(
                field=x["field"],
                frame=x["frame"],
                rate=rate,
                count_m=observed,
                valid_m=valid,
                event_m=event,
                pooled_pct=x["percent"],
                count_matches=int(rounded(event) == observed),
                rate_matches=int(rounded(D(x["percent"])) == rate),
                pct_times_valid_m=round(rate * valid / 100, 6),
                published_minus_product_m=round(observed - rate * valid / 100, 6),
                n_low_m=round(low, 6),
                n_high_m=round(high, 6),
                valid_fits=int(low <= valid <= high),
                wide_valid_fits=int(wide_low <= valid <= wide_high),
                wide_n_low_m=round(wide_low, 6),
                wide_n_high_m=round(wide_high, 6),
                census_fits=int(low <= census <= high),
                all_respondents_fit=int(low <= respondents <= high),
            )
        )
    for g in dict.fromkeys(x["frame"] for x in results):
        rows = [v for v in results if v["frame"] == g]
        summary.append(
            dict(
                frame=g,
                pairs=len(rows),
                **{
                    k: sum(x[k] for x in rows)
                    for k in (
                        "rate_matches",
                        "count_matches",
                        "valid_fits",
                        "wide_valid_fits",
                        "all_respondents_fit",
                        "census_fits",
                    )
                }
            )
        )
    return results, summary


def write(dest, rows):
    with dest.open("w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    import sys

    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    a, b = calc(ROOT)
    write(folder / "comparison.csv", a)
    write(folder / "summary.csv", b)
