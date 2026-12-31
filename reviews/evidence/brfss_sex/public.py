"""Read the public CDC aggregates, codebooks and annual report CSVs locally."""

from pathlib import Path
import re, csv, zipfile, hashlib, argparse
from lxml import html

ROOT = Path(__file__).resolve().parent


def check(v, msg):
    if not v:
        raise ValueError(msg)


def read(path, encoding="utf8"):
    with path.open(encoding=encoding, newline="") as f:
        yield from csv.DictReader(f)


def write(path, rows):
    with path.open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def definitions(f, y):
    with zipfile.ZipFile(f) as z:
        (ent,) = z.infolist()
        text = " ".join(" ".join(html.fromstring(z.read(ent)).itertext()).split())

    def section(k):
        return text.split("Variable Name: " + k + " ")[1].split("Label:")[0]

    out = dict(year=y)
    for key, col in [("_SEX", "calculated"), ("SEXVAR", "recorded")]:
        b = section(key)
        for label in ["Male", "Female"]:
            n = re.search(label + r".*?(\d{3},\d{3})", b).group(1)
            out[label.lower() + "_" + col + "_n"] = int(n.replace(",", ""))
    bmi = section("_BMI5CAT")
    check("4 Obese" in bmi and "3000 <= _BMI5 < 9999" in bmi, "BMI cut point")
    m = re.search(r"4 Obese.*?(\d{3},\d{3}).*?BLANK.*?(\d{2},\d{3})", bmi)
    out.update(cases=int(m[1].replace(",", "")), missing_bmi=int(m[2].replace(",", "")))
    return out


def collect(folder, out):
    out.mkdir(exist_ok=True, parents=True)
    for t in read(ROOT / "sources.csv"):
        path = folder / t["file"]
        check(
            hashlib.sha256(path.read_bytes()).hexdigest() == t["sha256"],
            path.name + " changed",
        )
    ahr = {}
    for r in read(ROOT.parent / "brfss_ahr" / "sources.csv"):
        if r["role"] != "input" or not r["filename"].startswith("data"):
            continue
        file = folder / r["filename"]
        check(
            hashlib.sha256(file.read_bytes()).hexdigest() == r["sha256"],
            "report digest",
        )
        for x in read(file, "cp1252"):
            names = {
                "Obesity": "Total",
                "Obesity - Male": "Male",
                "Obesity - Female": "Female",
            }
            if x["Measure"] not in names:
                continue
            y = int(x["Data Year(s)"])
            check(
                x["Report"] == str(y + 1) + " Annual"
                and r["filename"] == f"data{y-1999}.csv",
                "report date",
            )
            check("Behavioral Risk Factor Surveillance System" in x["Source"], "source")
            k = (y, "US" if x["State"] == "ALL" else x["State"], names[x["Measure"]])
            check(k not in ahr, "duplicate AHR row")
            ahr[k] = tuple(
                "" if x[c] in ("NULL", "") else x[c]
                for c in ("Value", "LowerCI", "UpperCI")
            )
    check(len(ahr) == 468, "AHR coverage")
    cd = {}
    for x in read(folder / "cdc.csv"):
        y = int(x["yearstart"])
        check(
            x["yearstart"] == x["yearend"]
            and x["questionid"] == "Q036"
            and x["data_value_type"] == "Value",
            "CDC measure",
        )
        check(
            x["question"]
            == "Percent of adults aged 18 years and older who have obesity",
            "CDC definition",
        )
        label = x["stratification1"]
        check(
            x["stratificationid1"]
            == {"Total": "OVERALL", "Female": "FEMALE", "Male": "MALE"}[label],
            "CDC stratum",
        )
        k = (y, x["locationabbr"], label)
        check(
            (k[1] == "US") == (x["locationdesc"] == "National") and k not in cd,
            "CDC geography",
        )
        cd[k] = tuple(
            x[c]
            for c in (
                "data_value",
                "low_confidence_limit",
                "high_confidence_limit",
                "sample_size",
            )
        )
    check(len(cd) == 495 and set(ahr) <= set(cd), "CDC coverage")
    comparison = []
    for key, (value, lo, hi, n) in sorted(cd.items()):
        y, state, group = key
        pct, a, b = ahr.get(key, ("", "", ""))
        if key in ahr:
            check(bool(value) == bool(pct), "coverage differs")
        if key in ahr and value:
            check(
                bool(a) == bool(b) == (state != "US" or group != "Total"),
                "AHR interval",
            )
        comparison.append(
            dict(
                survey=y,
                edition=y + 1,
                area=state,
                group=group,
                ahr=pct,
                ahr_low=a,
                ahr_high=b,
                cdc=value,
                cdc_low=lo,
                cdc_high=hi,
                cdc_n=n,
            )
        )
    write(out / "published.csv", comparison)
    write(
        out / "books.csv",
        [definitions(folder / f"book{y}.zip", y) for y in range(2023, 2026)],
    )
    print(
        "PASS three AHR editions, 468 exact labels, 495 CDC rows, geography, question and archive hashes."
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    collect(args.inputs, args.out)
