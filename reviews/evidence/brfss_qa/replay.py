"""BRFSS national ratio estimates and stratified Taylor limits, independently coded."""

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
import hashlib
from pathlib import Path
import zipfile
import numpy as np
import pandas as pd

ITEMS = (
    "HAVARTH4",
    "MEDCOST1",
    "CHCKDNY2",
    "ADDEPEV3",
    "CHCCOPD3",
    "EXERANY2",
    "GENHLTH",
    "MENTHLTH",
    "PHYSHLTH",
)
BASE = ("_PSU", "_STSTR", "_LLCPWT", "_SEX")
GROUPS = {"Overall": None, "Female": 2, "Male": 1}


def tenth(value):
    return str(Decimal(str(value)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def read(path):
    with zipfile.ZipFile(path) as z:
        members = [f for f in z.namelist() if f.strip().lower().endswith(".xpt")]
        if len(members) != 1:
            raise ValueError("Expected one XPT")
        with z.open(members[0]) as stream:
            with pd.read_sas(stream, format="xport", chunksize=40000) as blocks:
                return pd.concat(
                    [block.loc[:, list(BASE + ITEMS)].copy() for block in blocks],
                    ignore_index=True,
                )


def masks(item, x):
    if item in ("MENTHLTH", "PHYSHLTH"):
        return ((x >= 1) & (x <= 30)) | (x == 88), (x >= 14) & (x <= 30)
    if item == "GENHLTH":
        return (x >= 1) & (x <= 5), (x == 1) | (x == 2)
    return (x == 1) | (x == 2), x == (2 if item == "EXERANY2" else 1)


def calculate(yr, df):
    w = df["_LLCPWT"].to_numpy()
    if df[["_PSU", "_STSTR"]].isna().any().any() or not np.all(
        np.isfinite(w) & (w > 0)
    ):
        raise ValueError("Check design codes or weights")
    # Count all PSUs in each stratum before masking any outcome or sex.
    clusters = df.groupby(["_STSTR", "_PSU"], sort=False).ngroup().to_numpy()
    strata = pd.factorize(df["_STSTR"])[0]
    by_cluster = np.empty(clusters.max() + 1, dtype=int)
    by_cluster[clusters] = strata
    n = np.bincount(by_cluster)
    correction = np.divide(n, n - 1, where=n > 1, out=np.zeros(len(n)))
    for item in ITEMS:
        valid, positive = masks(item, df[item].to_numpy())
        for group, code in GROUPS.items():
            mask = valid if code is None else valid & (df["_SEX"].to_numpy() == code)
            dw = np.where(mask, w, 0.0)
            total = dw.sum()
            p = dw[positive].sum() / total
            # Linearize the ratio, sum within PSU, then center within stratum.
            u = np.bincount(clusters, weights=dw * (positive - p) / total)
            center = np.bincount(by_cluster, weights=u) / n
            deviations = u - center[by_cluster]
            se = np.sqrt(np.sum(correction[by_cluster] * deviations**2))
            values = [100 * p, 100 * (p - 1.96 * se), 100 * (p + 1.96 * se)]
            yield [
                yr,
                item,
                group,
                mask.sum(),
                *[format(v, ".15g") for v in values],
                *[tenth(v) for v in values],
            ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "raw", type=Path, help="Folder with 2023.zip, 2024.zip and 2025.zip"
    )
    parser.add_argument(
        "output", type=Path, help="Empty destination for national.csv and inputs.csv"
    )
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    with (args.output / "national.csv").open("x", newline="") as output, (
        args.output / "inputs.csv"
    ).open("x", newline="") as inputs:
        writer = csv.writer(output, lineterminator="\n")
        source = csv.writer(inputs, lineterminator="\n")
        writer.writerow(
            "survey item group valid_n rate lo hi rate_1d lo_1d hi_1d".split()
        )
        source.writerow("file bytes sha256 n strata psus singletons".split())
        for yr in [2023, 2024, 2025]:
            path = args.raw / f"{yr}.zip"
            with path.open("rb") as fp:
                digest = hashlib.file_digest(fp, "sha256").hexdigest()
            print("Reading", yr, flush=True)
            df = read(path)
            counts = df.groupby("_STSTR")["_PSU"].nunique()
            source.writerow(
                [
                    path.name,
                    path.stat().st_size,
                    digest,
                    len(df),
                    len(counts),
                    counts.sum(),
                    (counts == 1).sum(),
                ]
            )
            writer.writerows(calculate(yr, df))
            output.flush()
            print("Finished", yr, flush=True)


if __name__ == "__main__":
    main()
