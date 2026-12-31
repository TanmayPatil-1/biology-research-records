"""Produce jurisdiction-level totals from the pinned BRFSS and Census inputs."""

import argparse, csv, hashlib, zipfile
from decimal import Decimal, localcontext
from pathlib import Path
import pandas as pd

STATES = set(range(1, 57)) - {3, 7, 14, 43, 52}
ALL = STATES | {66, 72}
FILE = Path(__file__).resolve().parent


def check(test, msg):
    if not test:
        raise ValueError(msg)


def pin(path):
    with (FILE / "sources.csv").open() as f:
        spec = next(x for x in csv.DictReader(f) if x["name"] == path.name)
    with path.open("rb") as f:
        h = hashlib.file_digest(f, "sha256").hexdigest()
    check(h == spec["sha256"] and path.stat().st_size == int(spec["bytes"]), path.name)


def load(archive):
    cols = ["_STATE", "_LLCPWT", "MEDCOST", "MENTHLTH", "_MENT14D"]
    with zipfile.ZipFile(archive) as z:
        match = [x for x in z.namelist() if x.strip() == "LLCP2020.XPT"]
        check(len(match) == 1, "archive")
        with z.open(match[0]) as f:
            with pd.read_sas(f, format="xport", chunksize=30000) as parts:
                return pd.concat(
                    [x.loc[:, cols].copy() for x in parts], ignore_index=True
                )


def census(path):
    d = pd.read_csv(path, encoding="latin-1")
    cells = d[
        (d.SUMLEV == 40)
        & (d.SEX == 0)
        & (d.ORIGIN == 0)
        & d.AGE.between(18, 85)
        & d.STATE.isin(STATES)
    ]
    check(
        len(cells) == 51 * 6 * 68
        and set(cells.RACE) == set(range(1, 7))
        and not cells.duplicated(["STATE", "AGE", "RACE"]).any(),
        "Census cell support",
    )
    return cells.groupby("STATE").POPESTIMATE2020.sum().to_dict()


def totals(frame, adult):
    check(
        len(frame) == 401958 and set(frame._STATE) == ALL and (frame._LLCPWT > 0).all(),
        "survey design",
    )
    # Independently reconstruct the CDC three-level mental health variable.
    category = frame.MENTHLTH.map(
        lambda x: 1 if x == 88 else 2 if 1 <= x <= 13 else 3 if 14 <= x <= 30 else 9
    )
    check((category == frame._MENT14D).all(), "derived mental distress classification")
    check(
        category.value_counts().to_dict() == {1: 255707, 2: 89979, 3: 48343, 9: 7929},
        "CDC _MENT14D",
    )
    check(
        frame.MEDCOST.value_counts().to_dict() == {1: 34568, 2: 366252, 7: 909, 9: 226}
        and frame.MEDCOST.isna().sum() == 3,
        "CDC MEDCOST",
    )
    for code, d in frame.groupby("_STATE"):
        # Exact sum of decoded finite binary64 weights. All denominators are powers of two.
        ratios = [x.as_integer_ratio() for x in d._LLCPWT]
        den = max(k for _, k in ratios)
        scaled = [n * (den // k) for n, k in ratios]

        def weight(mask=None):
            total = (
                sum(scaled)
                if mask is None
                else sum(w for w, keep in zip(scaled, mask) if keep)
            )
            with localcontext() as ctx:
                ctx.prec = 90
                return format(Decimal(total) / Decimal(den), "f")

        for item, valid, event in [
            ("cost", d.MEDCOST.isin([1, 2]), d.MEDCOST == 1),
            (
                "distress",
                d.MENTHLTH.between(1, 30) | (d.MENTHLTH == 88),
                d.MENTHLTH.between(14, 30),
            ),
        ]:
            yield [
                int(code),
                item,
                len(d),
                valid.sum(),
                event.sum(),
                weight(),
                weight(valid),
                weight(event),
                adult.get(code, ""),
            ]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "raw", type=Path, help="Folder with 2020.zip and sc-est2024-alldata6.csv"
    )
    p.add_argument("output", type=Path, help="Fresh file for jurisdiction totals")
    args = p.parse_args()
    zipfile_path = args.raw / "2020.zip"
    census_path = args.raw / "sc-est2024-alldata6.csv"
    for f in [zipfile_path, census_path]:
        pin(f)
    data = list(totals(load(zipfile_path), census(census_path)))
    with args.output.open("x", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            "fips item n valid_n event_n total_w valid_w event_w census_adults".split()
        )
        w.writerows(data)
    print("Validated both item codings and wrote", len(data), "jurisdiction totals.")


if __name__ == "__main__":
    main()
