"""Build national predictions from public files. Do not retain survey records."""

import argparse, csv, hashlib, zipfile
from pathlib import Path
from statistics import median
from decimal import Decimal as D, ROUND_HALF_UP
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STATES = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
US = dict(zip(sorted(set(range(1, 57)) - {3, 7, 14, 43, 52}), STATES, strict=True))
EXTRA = {66: "GU", 72: "PR", 78: "VI"}
GROUPS = {0: "Total", 1: "Male", 2: "Female"}
ITEMS = {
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
MISSING = {2023: {21, 42}, 2024: {47}, 2025: {6, 28, 32, 78}}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def pin(path, digest):
    with path.open("rb") as f:
        require(hashlib.file_digest(f, "sha256").hexdigest() == digest, path.name)


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(dest, rows, fields):
    with dest.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def tenth(v):
    return D(str(v)).quantize(D(".1"), rounding=ROUND_HALF_UP)


def reports(folder):
    answer = {}
    for row in read(HERE.parent / "brfss_ahr/sources.csv"):
        if row["role"] != "input" or row["filename"] not in {
            "data24.csv",
            "data25.csv",
            "data26.csv",
        }:
            continue
        path = folder / row["filename"]
        pin(path, row["sha256"])
        year = 2000 + int(path.stem[-2:]) - 1
        names = {
            name + (" - " + g if j else ""): (code, g)
            for code, name in ITEMS.items()
            for j, g in GROUPS.items()
        }
        with path.open(newline="", encoding="cp1252") as f:
            for r in csv.DictReader(f):
                if (
                    r["Measure"] not in names
                    or "Behavioral Risk Factor Surveillance System" not in r["Source"]
                    or r["Data Year(s)"] != str(year)
                ):
                    continue
                require(r["Report"] == f"{year+1} Annual", "year mismatch")
                k = (year, *names[r["Measure"]], r["State"])
                require(
                    k not in answer and (k[-1] == "ALL" or k[-1] in STATES),
                    "duplicate or unexpected state",
                )
                answer[k] = tuple(
                    None if r[f] in ("NULL", "") else D(r[f])
                    for f in ["Value", "LowerCI", "UpperCI"]
                )
    require(len(answer) == 3 * len(ITEMS) * len(GROUPS) * 52, "missing report rows")
    return answer


def raw(folder, year):
    src = next(
        r for r in read(HERE.parent / "brfss/sources.csv") if r["year"] == str(year)
    )
    p = folder / f"{year}.zip"
    pin(p, src["archive_sha256"])
    use = ["_STATE", "_STSTR", "_PSU", "_SEX", "SEXVAR", "_LLCPWT", *ITEMS]
    with zipfile.ZipFile(p) as z:
        (entry,) = z.infolist()
        require(repr(entry.filename) == src["member_repr"], "raw archive member")
        with z.open(entry) as f:
            require(
                hashlib.file_digest(f, "sha256").hexdigest() == src["xpt_sha256"],
                "transport data changed",
            )
        with z.open(entry) as f, pd.read_sas(
            f, format="xport", chunksize=30000
        ) as chunk:
            data = pd.concat([piece[use].copy() for piece in chunk], ignore_index=True)
    require(set(data["_STATE"]) == (set(US) | set(EXTRA)) - MISSING[year], "coverage")
    require(
        data[use[:6]].notna().all().all() and data["_LLCPWT"].gt(0).all(),
        "positive weight and design inputs",
    )
    require(data[["_SEX", "SEXVAR"]].isin([1, 2]).all().all(), "sex coding")
    require(data.groupby("_STSTR")._STATE.nunique().max() == 1, "state overlap")
    return data


def outcome(data, field):
    a = data[field].to_numpy()
    if field in ("PHYSHLTH", "MENTHLTH"):
        valid = ((a >= 1) & (a <= 30)) | (a == 88)
        pos = (a >= 14) & (a <= 30)
    elif field == "_BMI5CAT":
        valid = (a >= 1) & (a <= 4)
        pos = a == 4
    elif field == "GENHLTH":
        valid = (a >= 1) & (a <= 5)
        pos = (a == 1) | (a == 2)
    else:
        valid = (a == 1) | (a == 2)
        pos = a == (2 if field == "EXERANY2" else 1)
    require(
        (valid | np.isin(a, [7, 9, 77, 99]) | np.isnan(a)).all(),
        "unexpected response " + field,
    )
    require(not (pos & ~valid).any(), "positive not valid")
    return valid, pos


def counts(data, items=ITEMS, variables=("_SEX", "SEXVAR")):
    # Reduce to design moments per jurisdiction. PSU identity is local to a stratum.
    state = data["_STATE"].to_numpy(dtype=int)
    unit = data.groupby(["_STSTR", "_PSU"], sort=False).ngroup().to_numpy()
    order = ~pd.Series(unit).duplicated().to_numpy()
    require(np.array_equal(unit[order], np.arange(order.sum())), "PSU groups")
    level = pd.factorize(data["_STSTR"].to_numpy()[order])[0]
    mult = np.bincount(level)[level]
    factor = mult / np.maximum(mult - 1, 1)

    def sums(vec):
        a = np.bincount(unit, weights=vec)
        return a - (np.bincount(level, weights=a) / np.bincount(level))[level]

    def by_state(x):
        return np.bincount(state[order], weights=x, minlength=79)

    w = data["_LLCPWT"].to_numpy()
    for field in items:
        valid, pos = outcome(data, field)
        for sex in variables:
            for j, group in GROUPS.items():
                if not j and sex == "SEXVAR":
                    continue
                in_group = (data[sex].to_numpy() == j) if j else True
                wt = w * (valid & in_group)
                event = wt * pos
                s, t = sums(wt), sums(event)
                yield field, sex, group, np.vstack(
                    [
                        np.bincount(state, weights=v, minlength=79)
                        for v in [wt > 0, event > 0, wt, event]
                    ]
                    + [by_state(factor * v) for v in (s * s, s * t, t * t)]
                )


def mean_ci(mat, frame):
    n, c, d, x, vdd, vdx, vxx = mat[:, sorted(frame)].sum(axis=1)
    require(n > 0 and n >= c and d > 0, "denominators")
    p = x / d
    se = np.sqrt(vxx - 2 * p * vdx + p * p * vdd) * 100 / d
    require(np.isfinite(se) and se > 0, "variance")
    return (int(n), int(c), d, 100 * p, se, 100 * p - 1.96 * se, 100 * p + 1.96 * se)


def calculate(folder, reports_at, out):
    actual = reports(reports_at)
    outputs = []
    bad = []
    for y in [2023, 2024, 2025]:
        d = raw(folder, y)
        print(y, "records", len(d), flush=True)
        full = set(d["_STATE"].astype(int))
        base = full.intersection(US)
        frames = {
            "all": full,
            "state_dc": base,
            "states": base - {11},
            "no_gu": full - {66},
            "no_pr": full - {72},
            "no_vi": full - {78},
        }
        for field, sex, g, m in counts(d):
            us, lo, hi = actual[y, field, g, "ALL"]
            require(
                (g == "Total") == (lo is None and hi is None) and us is not None,
                "missing national cells",
            )
            seen = []
            nmatch = 0
            for k, state in US.items():
                printed = actual[y, field, g, state][0]
                if k not in base:
                    require(printed is None, "coverage " + state)
                    continue
                if printed is None:
                    require(
                        (y, field, g, state) == (2025, "CHCCOPD3", "Male", "DC"),
                        "unexpected suppression",
                    )
                    continue
                point = mean_ci(m, {k})[3]
                seen.append(printed)
                nmatch += tenth(point) == printed
                if tenth(point) != printed:
                    bad.append(
                        dict(
                            year=y,
                            field=field,
                            group=g,
                            sex=sex,
                            state=state,
                            published=printed,
                            replay=f"{point:.8f}",
                        )
                    )
            r = dict(
                year=y,
                field=field,
                measure=ITEMS[field],
                group=g,
                sex=sex,
                reported=us,
                lower=lo,
                upper=hi,
                median=median(seen),
                local_valid=len(seen),
                local_match=nmatch,
            )
            for label, frame in frames.items():
                n, c, den, mean, se, l, h = mean_ci(m, frame)
                if label == "all":
                    r.update(n=n, cases=c, weight=f"{den:.6f}", se=f"{se:.10f}")
                for suffix, v in zip(("", "_lo", "_hi"), (mean, l, h)):
                    r[label + suffix] = f"{v:.9f}"
            outputs.append(r)
    out.mkdir(parents=True, exist_ok=True)
    save(out / "predictions.csv", outputs, list(outputs[0]))
    save(
        out / "discrepancies.csv",
        bad,
        ["year", "field", "group", "sex", "state", "published", "replay"],
    )
    print("Predicted", len(outputs), "series. Local diagnostic rows", len(bad))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for field in ["raw", "reports", "out"]:
        ap.add_argument(field, type=Path)
    a = ap.parse_args()
    calculate(a.raw, a.reports, a.out)
