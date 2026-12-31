from decimal import Decimal, ROUND_HALF_UP
import hashlib
import csv
from pathlib import Path
from math import isclose

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(flag, msg):
    if not flag:
        raise ValueError(msg)


def verify():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        value, name = line.split("  ", 1)
        check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == value, name)
    inputs = read("inputs.csv")
    check(
        len(inputs) == 3
        and all(
            int(r["singletons"]) < int(r["strata"]) <= int(r["psus"]) <= int(r["n"])
            for r in inputs
        ),
        "design counts",
    )
    data = read("national.csv")
    index = {(r["survey"], r["item"], r["group"]): r for r in data}
    check(len(data) == len(index) == 81, "predictions")
    for row in data:
        year, item, group = row["survey"], row["item"], row["group"]
        check(
            float(row["lo"]) < float(row["rate"]) < float(row["hi"])
            and isclose(
                float(row["rate"]) * 2,
                float(row["lo"]) + float(row["hi"]),
                abs_tol=1e-10,
            ),
            "interval",
        )
        for name in ("rate", "lo", "hi"):
            check(
                str(Decimal(row[name]).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
                == row[name + "_1d"],
                "rounding",
            )
        if group == "Overall":
            subs = [index[year, item, g] for g in ("Female", "Male")]
            check(
                sum(int(x["valid_n"]) for x in subs) == int(row["valid_n"]),
                "denominators",
            )
            rates = [float(x["rate"]) for x in subs]
            check(min(rates) <= float(row["rate"]) <= max(rates), "pooled bounds")
    compare = read("comparisons.csv")
    source = {(r["survey"], r["item"], r["group"]): r for r in compare}
    check(
        len(source) == len(compare) == 81 and index.keys() == source.keys(),
        "comparison keys",
    )
    check(
        all(index[k]["valid_n"] == source[k]["n"] for k in index),
        "reference denominators",
    )
    for ref, col in [("all", "rate"), ("all_lo", "lo"), ("all_hi", "hi")]:
        err = max(abs(Decimal(source[k][ref]) - Decimal(index[k][col])) for k in index)
        check(err < Decimal("0.00000000051"), ref)
        print(f"Maximum absolute gap vs {ref} over 81 rows = {err} percentage points")
    groups = [k for k in index if k[2] != "Overall"]
    overall = [k for k in index if k[2] == "Overall"]
    check(len(groups) == 54 and len(overall) == 27, "domain counts")
    for col, pub in [
        ("rate_1d", "published"),
        ("lo_1d", "published_lo"),
        ("hi_1d", "published_hi"),
    ]:
        hits = sum(Decimal(index[k][col]) == Decimal(source[k][pub]) for k in groups)
        check(hits == 54, col)
        print(f"Subgroup {col} {hits}/54 matches")
    check(
        all(
            not source[k]["published_lo"] and not source[k]["published_hi"]
            for k in overall
        ),
        "missing headline limits",
    )
    hits = sum(
        Decimal(index[k]["rate_1d"]) == Decimal(source[k]["published"]) for k in overall
    )
    check(hits == 0, "headline matches")
    print(
        f"Pooled overall {hits}/27 matches vs displayed headlines. No headline limits."
    )


def synthetic():
    from replay import ITEMS, calculate, pd, np, tenth, masks
    from math import sqrt

    # Repeated PSU IDs across strata, a split weight, an invalid item and a singleton.
    mock = pd.DataFrame(
        {
            "_PSU": [1, 1, 2, 3, 3],
            "_STSTR": [1, 1, 1, 1, 2],
            "_SEX": [2, 2, 2, 1, 1],
            "_LLCPWT": [0.25, 0.75, 1.0, 8.0, 1.0],
        }
    )
    for item in ITEMS:
        mock[item] = [1.0, 1.0, 2.0, 9.0, 2.0]
    rows = {row[2]: row for row in calculate(0, mock) if row[1] == "HAVARTH4"}
    # First stratum centered cluster sums (5,-4,-1)/27 give variance 7/81.
    for group, p, se in [
        ("Overall", 1 / 3, sqrt(7) / 9),
        ("Female", 0.5, sqrt(3) / 4),
        ("Male", 0, 0),
    ]:
        for x, y in zip(rows[group][4:7], (p, p - 1.96 * se, p + 1.96 * se)):
            check(isclose(float(x), 100 * y, abs_tol=1e-10), group)
    valid, case = masks(
        "MENTHLTH", np.array([0, 1, 13, 14, 30, 31, 77, 88, 99, np.nan])
    )
    check(
        np.array_equal(np.where(valid)[0], [1, 2, 3, 4, 7])
        and np.array_equal(np.where(case)[0], [3, 4]),
        "day codes",
    )
    check(tenth(1.25) == "1.3", "rounding")
    print("Synthetic design, day coding and rounding checks passed.")


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(
        description="Offline national QA. Base checks use only the Python standard library."
    )
    p.add_argument(
        "--synthetic",
        action="store_true",
        help="Test the estimator on simulated data with NumPy and pandas",
    )
    args = p.parse_args()
    verify()
    if args.synthetic:
        synthetic()
