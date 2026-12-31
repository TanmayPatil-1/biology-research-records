"""Subset AHR Annual CSVs to chosen measures and check 2021 Annual PDF fields."""

from pathlib import Path
import argparse, csv, subprocess, sys, re, hashlib
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "brfss_holdout"))
from extract import pin, require, read, save, GROUPS, STATES, ITEMS, tenth

NAMES = dict(ITEMS, _BMI5CAT="Obesity")
NAT = {2022: "US", 2023: "ALL"}


def pdf(root, sources):
    p = root / "r2021.pdf"
    pin(p, next(r for r in sources if r["role"] == "pdf")["sha256"])
    pages = (
        subprocess.check_output(["pdftotext", "-layout", str(p), "-"])
        .decode()
        .split("\f")
    )
    cases = {
        "MEDCOST1": "Avoided Care Due to Cost",
        "GENHLTH": "High Health Status",
        "MENTHLTH": "Frequent Mental Distress",
    }
    for r in read(HERE / "narrative.csv"):
        h = pages[int(r["headline_page"]) - 1]
        g = pages[int(r["group_page"]) - 1]
        require(
            cases[r["field"]] in " ".join(h.split())
            and r["headline"] + "%" in h
            and "2020" in h,
            r,
        )
        for label in ["Female", "Male"]:
            require(
                re.search(
                    r"\b" + label + r"s\s*\(" + re.escape(r[label]) + r"%\)", g, re.I
                ),
                r,
            )
    print("Checked printed headlines and paired subgroup values in the 2021 PDF")


def main(folder, dest, check_pdf):
    sources = read(HERE / "sources.csv")
    if check_pdf:
        pdf(folder, sources)
    local = {
        (int(r["year"]), r["field"], r["group"]): r for r in read(HERE / "local.csv")
    }
    outcomes = []
    miss = []
    eligible = []
    for r in read(HERE / "narrative.csv"):
        for g in GROUPS.values():
            name = r["field"]
            display = r["headline" if g == "Total" else g]
            outcomes.append(
                dict(
                    year=2020,
                    field=name,
                    group=g,
                    page=r["headline_page" if g == "Total" else "group_page"],
                    reported=display,
                    lo="",
                    hi="",
                    median="",
                    local_n="",
                    local_ok="",
                )
            )
    for field in NAMES:
        eligible.append(
            dict(
                survey=2020,
                field=field,
                status=(
                    "PDF pair"
                    if any(r["field"] == field for r in outcomes)
                    else "no paired figures located"
                ),
            )
        )
    for edition, national in NAT.items():
        inputp = folder / ("data" + str(edition - 2000) + ".csv")
        pin(
            inputp,
            next(
                s["sha256"]
                for s in sources
                if s["role"] == "csv" and int(s["edition"]) == edition
            ),
        )
        with inputp.open(encoding="cp1252", newline="") as f:
            rows = [
                r[:10]
                for r in csv.reader(f)
                if len(r) >= 10
                and r[0] == f"{edition} Annual"
                and "Behavioral Risk Factor Surveillance System" in r[8]
                and r[9] == str(edition - 1)
            ]
        keys = {(r[1], r[2]) for r in rows}
        for field, name in NAMES.items():
            labels = {g: name + (" - " + g if j else "") for j, g in GROUPS.items()}
            ok = all((label, national) in keys for label in labels.values())
            eligible.append(
                dict(
                    survey=edition - 1,
                    field=field,
                    status="CSV" if ok else "missing label",
                )
            )
            if not ok:
                continue
            for g, label in labels.items():
                chosen = [r for r in rows if r[1] == label]
                picked = {r[2]: r for r in chosen}
                require(
                    len(chosen) == len(picked)
                    and national in picked
                    and set(picked).issubset({national, *STATES}),
                    [edition, label, len(picked)],
                )
                us = picked.pop(national)
                require(us[3] not in ("", "NULL"), "empty primary")
                block = local[edition - 1, field, g]
                state = []
                hits = 0
                for area, row in picked.items():
                    if row[3] in ("", "NULL"):
                        continue
                    observed = D(row[3])
                    state.append(observed)
                    result = block[area]
                    matches = result != "" and tenth(result) == observed
                    hits += matches
                    if not matches:
                        miss.append(
                            dict(
                                year=edition - 1,
                                field=field,
                                group=g,
                                area=area,
                                reported=observed,
                                predicted=result,
                            )
                        )
                outcomes.append(
                    dict(
                        year=edition - 1,
                        field=field,
                        group=g,
                        page="",
                        reported=us[3],
                        lo=us[6] if us[6] not in ("NULL", "") else "",
                        hi=us[7] if us[7] not in ("NULL", "") else "",
                        median=median(state),
                        local_n=len(state),
                        local_ok=hits,
                    )
                )
    dest.mkdir(parents=True, exist_ok=True)
    save(dest / "outcomes.csv", outcomes, list(outcomes[0]))
    save(dest / "coverage.csv", eligible, list(eligible[0]))
    save(
        dest / "discrepancies.csv",
        miss,
        ["year", "field", "group", "area", "reported", "predicted"],
    )
    print(len(outcomes), "public rows,", len(miss), "local discrepancies")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("reports", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("--check-pdf", action="store_true")
    a = p.parse_args()
    main(a.reports, a.dest, a.check_pdf)
