"""Compare saved national.csv against national cells only. No survey input needed."""

import argparse
import csv
import hashlib
from pathlib import Path

LABELS = {
    "HAVARTH4": "Arthritis",
    "MEDCOST1": "Avoided Care Due to Cost",
    "CHCKDNY2": "Chronic Kidney Disease",
    "ADDEPEV3": "Depression",
    "CHCCOPD3": "Chronic Obstructive Pulmonary Disease",
    "EXERANY2": "Physical Inactivity",
    "GENHLTH": "High Health Status",
    "MENTHLTH": "Frequent Mental Distress",
    "PHYSHLTH": "Frequent Physical Distress",
}


def rows(path):
    # Only the selected ASCII report labels are needed. Earlier reports include extended bytes.
    with path.open(encoding="latin-1", newline="") as h:
        yield from csv.DictReader(h)


def key(row):
    return row["survey"], row["item"], row["group"]


def load_reports(directory):
    cells = {}
    for survey in range(2023, 2026):
        edition = survey + 1
        path = directory / f"data{edition%100}.csv"
        expected = {
            label
            + ("" if group == "Overall" else " - " + group): (str(survey), item, group)
            for item, label in LABELS.items()
            for group in ("Overall", "Male", "Female")
        }
        for row in rows(path):
            if row["State"] != "ALL" or row["Measure"] not in expected:
                continue
            if (
                row["Report"] != f"{edition} Annual"
                or row["Data Year(s)"] != str(survey)
                or "Behavioral Risk Factor Surveillance System" not in row["Source"]
            ):
                raise ValueError(row["Measure"])
            k = expected[row["Measure"]]
            if k in cells:
                raise ValueError("Duplicate report cell")
            cells[k] = [
                "" if row[f] in ("", "NULL") else row[f]
                for f in ("Value", "LowerCI", "UpperCI")
            ]
    return cells


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("national", type=Path)
    p.add_argument("predictions", type=Path)
    p.add_argument(
        "reports",
        type=Path,
        help="Directory of Annual CSVs data24.csv through data26.csv",
    )
    p.add_argument("output", type=Path)
    args = p.parse_args()
    pub = load_reports(args.reports)
    qa = list(rows(args.national))
    model = [r for r in rows(args.predictions) if r["sex"] == "_SEX"]
    original = {
        (r["year"], r["field"], "Overall" if r["group"] == "Total" else r["group"]): r
        for r in model
    }
    if not (
        len(pub) == len(model) == len(original) == len(qa) == 81
        and set(pub) == set(original) == {key(r) for r in qa}
    ):
        raise ValueError("Missing or duplicate predictions")
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "comparisons.csv").open("x", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(
            "survey item group all all_lo all_hi n published published_lo published_hi".split()
        )
        for row in qa:
            k = key(row)
            w.writerow(
                [
                    *k,
                    *[original[k][col] for col in ("all", "all_lo", "all_hi", "n")],
                    *pub[k],
                ]
            )
    with (args.output / "comparators.csv").open("x", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(["file", "bytes", "sha256"])
        for path in [
            args.predictions,
            *[args.reports / f"data{i}.csv" for i in (24, 25, 26)],
        ]:
            w.writerow(
                [
                    path.name,
                    path.stat().st_size,
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                ]
            )


if __name__ == "__main__":
    main()
