"""Predict before loading any AHR outcomes. Save only aggregate estimates."""

from pathlib import Path
import argparse, sys, hashlib, zipfile
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "brfss_holdout"))
from extract import counts, ITEMS, require, read, save, pin, GROUPS, US, EXTRA, mean_ci

FIELDS = dict(ITEMS, _BMI5CAT="Obesity")
ALIASES = {
    2020: {"MEDCOST": "MEDCOST1", "CHCCOPD2": "CHCCOPD3"},
    2021: {"HAVARTH5": "HAVARTH4"},
    2022: {},
}
DROP = {2020: {78}, 2021: {12}, 2022: set()}


def load(folder, y):
    path = folder / f"{y}.zip"
    meta = "brfss/extension_sources.csv" if y == 2020 else "brfss/sources.csv"
    row = next(r for r in read(HERE.parent / meta) if r["year"] == str(y))
    pin(path, row["archive_sha256"])
    fields = ["_STATE", "_STSTR", "_PSU", "_LLCPWT", "_SEX", *FIELDS]
    with zipfile.ZipFile(path) as z:
        (member,) = z.infolist()
        require(repr(member.filename) == row["member_repr"], "XPT basename")
        with z.open(member) as f:
            require(
                hashlib.file_digest(f, "sha256").hexdigest() == row["xpt_sha256"],
                "XPT checksum",
            )
        with z.open(member) as f, pd.read_sas(
            f, format="xport", chunksize=36000
        ) as blocks:
            data = pd.concat(
                [
                    b.rename(columns=ALIASES[y], copy=False)[fields].copy()
                    for b in blocks
                ],
                ignore_index=True,
            )
    require(
        data.columns.is_unique and set(data._STATE) == (set(US) | set(EXTRA)) - DROP[y],
        "fields and coverage",
    )
    require(
        data[fields[:5]].notna().all().all()
        and data._LLCPWT.gt(0).all()
        and data._SEX.isin([1, 2]).all(),
        "survey fields",
    )
    require(data.groupby("_STSTR")._STATE.nunique().max() == 1, "strata")
    return data


def predict(folder, dest):
    national = []
    local = []
    for y in range(2020, 2023):
        d = load(folder, y)
        full = set(d._STATE.astype(int))
        base = full & set(US)
        print(
            y,
            "records",
            len(d),
            "jurisdictions",
            len(full),
            "territories",
            sorted(full - base),
            flush=True,
        )
        for field, sex, group, m in counts(d, items=FIELDS, variables=["_SEX"]):
            r = dict(year=y, field=field, group=group)
            for name, frame in [
                ("all", full),
                ("state_dc", base),
                ("no_gu", full - {66}),
                ("no_pr", full - {72}),
                ("no_vi", full - {78}),
            ]:
                n, c, w, a, se, lo, hi = mean_ci(m, frame)
                if name == "all":
                    r.update(n=n, cases=c, weight=f"{w:.5f}", se=f"{se:.9f}")
                for suffix, val in zip(["", "_lo", "_hi"], [a, lo, hi], strict=True):
                    r[name + suffix] = f"{val:.8f}"
            national.append(r)
            local.append(
                dict(
                    year=y,
                    field=field,
                    group=group,
                    **{
                        US[s]: f"{mean_ci(m,{s})[3]:.7f}" if s in base else ""
                        for s in US
                    },
                )
            )
    dest.mkdir(exist_ok=True, parents=True)
    for name, rows in [("estimates", national), ("local", local)]:
        path = dest / (name + ".csv")
        save(path, rows, list(rows[0]))
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path.name)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for k in ("raw", "output"):
        p.add_argument(k, type=Path)
    args = p.parse_args()
    predict(args.raw, args.output)
