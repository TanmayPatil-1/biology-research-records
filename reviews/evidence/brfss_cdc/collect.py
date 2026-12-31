"""Replay three read-only public CDC aggregate extracts from frozen query URLs."""

import argparse
import csv
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
YEARS = (2018, 2019, 2020, 2024, 2025)
TERRITORIES = {"GU", "PR", "VI"}
NATIONAL = {"UW", "US"}


def check(ok, label):
    if not ok:
        raise ValueError(label)


def read(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        out = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def obtain(folder, refresh):
    folder.mkdir(exist_ok=True, parents=True)
    for r in read(HERE / "sources.csv")[:3]:
        file = folder / r["file"]
        if refresh:
            check(not file.exists(), "Use a new scratch folder")
            check(
                r["url"].startswith("https://data.cdc.gov/resource/"),
                "Unrecognized query host",
            )
            with urlopen(r["url"], timeout=120) as f:
                data = f.read(500000)
            file.write_bytes(data)
        check(
            sha256(file.read_bytes()).hexdigest() == r["sha256"],
            "Changed source for " + file.name,
        )


def extract(folder, out):
    dc = read(folder / "d5.csv")
    pr = read(folder / "p5.csv")
    ag = read(folder / "dage.csv")
    check((len(dc), len(pr), len(ag)) == (275, 1084, 30), "Unexpected source coverage")
    by_br = {}
    for r in pr:
        check(
            r["questionid"] == "_BMI5CAT"
            and r["breakoutid"] == "BO1"
            and r["data_value_type"] == "Crude Prevalence",
            "BRFSS query drift",
        )
        y = int(r["year"])
        code = r["locationabbr"]
        rows = by_br.setdefault((y, code), {})
        rid = r["responseid"]
        check(rid not in rows, "Duplicate BRFSS cell")
        if rid == "RESP039":
            check(r["response"].startswith("Obese"), "Obesity category changed")
            if code in NATIONAL:
                check(
                    "median" in r["locationdesc"].lower()
                    and ("territories" in r["locationdesc"].lower()) == (code == "US"),
                    "Median geography drift",
                )
        rows[rid] = r
    areas = []
    national = []
    for r in dc:
        check(
            r["questionid"] == "Q036"
            and r["stratification1"] == "Total"
            and r["yearstart"] == r["yearend"]
            and r["question"]
            == "Percent of adults aged 18 years and older who have obesity",
            "DNPAO query drift",
        )
        y = int(r["yearstart"])
        code = r["locationabbr"]
        if code == "US":
            check(r["locationdesc"] == "National", "National label changed")
            uw = by_br[y, "UW"]["RESP039"]
            us = by_br[y, "US"]["RESP039"]
            national.append(
                dict(
                    year=y,
                    dnpao_us_pct=r["data_value"],
                    dnpao_us_n=r["sample_size"],
                    dnpao_low=r["low_confidence_limit"],
                    dnpao_high=r["high_confidence_limit"],
                    brfss_uw_pct=uw["data_value"],
                    uw_areas=uw["sample_size"],
                    brfss_us_pct=us["data_value"],
                    us_areas=us["sample_size"],
                )
            )
            continue
        if not r["data_value"]:
            check(
                not r["sample_size"]
                and (y, code) not in by_br
                and "not available" in r["data_value_footnote"],
                "Unexpected blank",
            )
            continue
        rows = by_br[y, code]
        check(len(rows) == 4, "Missing BMI class")
        nums = [int(rows[f"RESP0{i}"]["sample_size"]) for i in range(39, 43)]
        areas.append(
            dict(
                year=y,
                code=code,
                dnpao_n=int(r["sample_size"]),
                dnpao_pct=r["data_value"],
                brfss_pct=rows["RESP039"]["data_value"],
                n_obese=nums[0],
                n_overweight=nums[1],
                n_normal=nums[2],
                n_underweight=nums[3],
            )
        )
    check(
        {(r["year"], r["code"]) for r in areas}
        == {k for k in by_br if k[1] not in NATIONAL},
        "Jurisdictions differ",
    )
    ages = []
    labels = [
        "AGEYR1824",
        "AGEYR2534",
        "AGEYR3544",
        "AGEYR4554",
        "AGEYR5564",
        "AGEYR65PLUS",
    ]
    for r in ag:
        check(
            r["questionid"] == "Q036"
            and r["locationabbr"] == "US"
            and r["yearstart"] == r["yearend"]
            and r["stratificationcategory1"] == "Age (years)",
            "Age selection changed",
        )
        ages.append(
            dict(
                year=r["yearstart"],
                age=labels.index(r["stratificationid1"]) + 1,
                band=r["stratification1"],
                dnpao_n=r["sample_size"],
                dnpao_pct=r["data_value"],
            )
        )
    out.mkdir(exist_ok=True, parents=True)
    write(out / "areas.csv", areas)
    write(out / "national.csv", national)
    write(out / "age.csv", ages)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    p.add_argument("--refresh", action="store_true")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    obtain(args.inputs, args.refresh)
    extract(args.inputs, args.out)
