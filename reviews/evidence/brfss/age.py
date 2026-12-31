"""Paired, age-standardized BRFSS comparisons. Only aggregate results leave memory."""

import argparse, csv, hashlib, zipfile, urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
from replay import ROOT, digest, copy_and_check
from contextlib import ExitStack

PAIRS = ((2018, 2019), (2019, 2020), (2024, 2025))
STATES = set(range(1, 57)) - {3, 7, 14, 43, 52}
MEASURES = ("obesity", "copd", "fair_poor_health", "diabetes", "diabetes_inclusive")
AGE = {
    "crude": np.zeros(6, dtype=int),
    "fixed6": np.arange(6),
    "fixed3": np.array([0, 0, 0, 1, 1, 2]),
}


def load(row, cache, refresh):
    y = int(row["year"])
    f = cache / f"{y}.zip"
    if not f.is_file() and refresh:
        with urllib.request.urlopen(row["url"], timeout=180) as src:
            copy_and_check(src, f, row["archive_bytes"], row["archive_sha256"])
    if (
        f.stat().st_size != int(row["archive_bytes"])
        or digest(f) != row["archive_sha256"]
    ):
        raise ValueError(f"Archive changed for {y}")
    with ExitStack() as stack:
        z = stack.enter_context(zipfile.ZipFile(f))
        if (
            len(z.infolist()) != 1
            or repr(z.infolist()[0].filename) != row["member_repr"]
        ):
            raise ValueError("Unexpected transport filename")
        with z.open(z.infolist()[0]) as member:
            if hashlib.file_digest(member, "sha256").hexdigest() != row["xpt_sha256"]:
                raise ValueError("Unexpected input digest")
        src = stack.enter_context(z.open(z.infolist()[0]))
        reader = stack.enter_context(pd.read_sas(src, format="xport", chunksize=30000))
        copd = {
            2018: "CHCCOPD1",
            2019: "CHCCOPD2",
            2020: "CHCCOPD2",
            2024: "CHCCOPD3",
            2025: "CHCCOPD3",
        }[y]
        diabetes = "DIABETE3" if y == 2018 else "DIABETE4"
        names = [
            "_STATE",
            "_STSTR",
            "_PSU",
            "_LLCPWT",
            "_AGE_G",
            "_BMI5CAT",
            copd,
            "_RFHLTH",
            diabetes,
        ]
        d = pd.concat([r[names].copy() for r in reader], ignore_index=True)
    n = len(d)
    d = d.loc[d._STATE.isin(STATES)].reset_index(drop=True)
    assert (
        d._AGE_G.isin(range(1, 7)).all()
        and d._LLCPWT.gt(0).all()
        and not d[names[:5]].isna().any().any()
    )
    assert d.groupby("_STSTR")._STATE.nunique().max() == 1

    def event(k, valid, yes):
        return np.where(d[k].isin(valid), d[k].eq(yes), np.nan)

    x = d[names[:5]].copy()
    x.columns = ["state", "strat", "psu", "weight", "band"]
    x["obesity"] = event("_BMI5CAT", [1, 2, 3, 4], 4)
    x["copd"] = event(copd, [1, 2], 1)
    x["fair_poor_health"] = event("_RFHLTH", [1, 2], 2)
    x["diabetes"] = event(diabetes, [1, 3], 1)
    x["diabetes_inclusive"] = event(diabetes, [1, 2, 3, 4], 1)
    assert all(x[m].notna().any() for m in MEASURES)
    g = x.groupby(["strat", "psu"], sort=False).ngroup().to_numpy()
    h = x.groupby(["strat", "psu"], sort=False).strat.first().to_numpy()
    h = pd.factorize(h)[0]
    count = np.bincount(h)
    miss = sorted(STATES - set(x.state.astype(int)))
    info = dict(
        year=y,
        n_raw=n,
        n_50dc=len(x),
        jurisdictions=x.state.nunique(),
        absent=" ".join(map(str, miss)),
        psus=len(h),
        strata=len(count),
        singletons=(count == 1).sum(),
        copd=copd,
        diabetes=diabetes,
    )
    print(y, "usable", len(x), "absent", miss, flush=True)
    return x, g, h, count, info


def estimate(ages, case, valid, weight, in_frame, target):
    w = weight * valid * in_frame
    den = np.bincount(ages, weights=w)
    num = np.bincount(ages, weights=w * case)
    if (den <= 0).any() or len(den) != len(target):
        raise ValueError("Empty age domain")
    p = num / den
    # Contributions include all PSUs, zero outside this domain.
    v = w * (case - p[ages]) * target[ages] / den[ages]
    assert abs(v.sum()) < 1e-10
    return 100 * target.dot(p), 100 * v


def var(v, g, h, count):
    u = np.bincount(g, weights=v)
    mean = np.bincount(h, weights=u) / count
    many = count[h] > 1
    nh = count[h][many]
    main = np.sum(nh / (nh - 1) * ((u[many] - mean[h[many]]) ** 2))
    return main, main + np.sum(u[~many] ** 2)


def study(inputs, out):
    frame = {y: set(d[0].state.astype(int)) for y, d in inputs.items()}
    ref = inputs[2024][0]
    ref = ref.loc[ref.state.isin(frame[2024] & frame[2025])]
    ageweight = ref.groupby("band").weight.sum().values
    ageweight /= ageweight.sum()
    assert len(ageweight) == 6
    rows = []
    cells = []
    summaries = []
    support = []
    for y, (d, g, h, count, info) in inputs.items():
        support.append(info)
        for m in MEASURES:
            valid = d[m].notna()
            temp = pd.DataFrame(
                dict(
                    state=d.state.astype(int),
                    age=d.band.astype(int),
                    n=valid.astype(int),
                    population=d.weight,
                    denominator=d.weight * valid,
                    positive=d.weight * d[m].fillna(0),
                )
            )
            q = temp.groupby(["state", "age"]).sum().reset_index()
            q["year"] = y
            q["measure"] = m
            # State-level sums are kept in memory. Publish only common vs noncommon groups by age.
            for a, b in PAIRS:
                if y not in (a, b):
                    continue
                common = frame[a] & frame[b]
                q["common"] = q.state.isin(common).astype(int)
                pooled = q.groupby(["common", "age"], as_index=False)[
                    ["n", "population", "denominator", "positive"]
                ].sum()
                pooled["year"] = y
                pooled["pair"] = f"{a}-{b}"
                pooled["measure"] = m
                cells.append(pooled)
    for a, b in PAIRS:
        common = frame[a] & frame[b]
        for m in MEASURES:
            for scheme, map_ in AGE.items():
                target = np.bincount(map_, weights=ageweight)
                levels = []
                variances = []
                adjusted = []
                for y in [a, b]:
                    d, g, h, count, _ = inputs[y]
                    w = d.weight.to_numpy()
                    age = map_[d.band.to_numpy(dtype=int) - 1]
                    valid = d[m].notna().to_numpy()
                    cases = d[m].fillna(0).to_numpy()
                    full, uf = estimate(
                        age, cases, valid, w, np.ones(len(w), dtype=bool), target
                    )
                    pair, up = estimate(
                        age, cases, valid, w, d.state.isin(common).to_numpy(), target
                    )
                    levels.append([full, pair, full - pair])
                    va = np.array([var(u, g, h, count) for u in (uf, up, uf - up)])
                    variances.append(va[:, 0])
                    adjusted.append(va[:, 1])
                    if full == pair:
                        assert np.allclose(uf, up)
                    summaries.append(
                        dict(
                            pair=f"{a}-{b}",
                            year=y,
                            measure=m,
                            scheme=scheme,
                            available=full,
                            common=pair,
                            v_available=va[0, 0],
                            v_common=va[1, 0],
                            v_contrast=va[2, 0],
                            v_contrast_sensitivity=va[2, 1],
                        )
                    )
                tr = np.subtract(levels[1], levels[0])
                se = np.sqrt(np.sum(variances, axis=0))
                sensitivity = np.sqrt(np.sum(adjusted, axis=0))
                r = dict(
                    pair=f"{a}-{b}",
                    measure=m,
                    scheme=scheme,
                    common_n=len(common),
                    lost=" ".join(map(str, sorted(frame[a] - common))),
                    returned=" ".join(map(str, sorted(frame[b] - common))),
                )
                for i, k in enumerate(["available", "common", "contrast"]):
                    value = tr[i]
                    r[k + "_pp"] = value
                    r[k + "_se"] = se[i]
                    r[k + "_lo"] = value - 1.96 * se[i]
                    r[k + "_hi"] = value + 1.96 * se[i]
                    r[k + "_singleton_se"] = sensitivity[i]
                r["sign_flip_005"] = bool(
                    (tr[0] * tr[1] < 0) and np.all(np.abs(tr[:2]) > 0.05)
                )
                rows.append(r)
    out.mkdir(parents=True, exist_ok=False)
    for key, ds in dict(
        coverage=support,
        reference=[dict(age=i + 1, weight=x) for i, x in enumerate(ageweight)],
        cells=pd.concat(cells),
        annual=summaries,
        comparisons=rows,
    ).items():
        pd.DataFrame(ds).to_csv(out / (key + ".csv"), index=False, float_format="%.13g")
    print(
        "Wrote", len(rows), "paired comparisons and", len(summaries), "annual summaries"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cache", type=Path, help="Archive folder outside the repository")
    ap.add_argument("out", type=Path, help="New aggregate output folder")
    ap.add_argument(
        "--refresh", action="store_true", help="Download missing archives from CDC"
    )
    args = ap.parse_args()
    if args.cache.resolve().is_relative_to(ROOT):
        ap.error("Use scratch storage outside this folder")
    args.cache.mkdir(parents=True, exist_ok=True)
    annual = list(csv.DictReader((ROOT / "extension_sources.csv").open()))
    assert [int(x["year"]) for x in annual] == [2018, 2019, 2020, 2024, 2025]
    study({int(r["year"]): load(r, args.cache, args.refresh) for r in annual}, args.out)


if __name__ == "__main__":
    main()
