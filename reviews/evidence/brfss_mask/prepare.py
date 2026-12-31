"""Stream historical public BRFSS files. Only aggregate review moments are exported."""

from pathlib import Path
import argparse, csv, hashlib, zipfile

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parent / "brfss_fixed" / "results" / "reference.csv"
REFERENCE_HASH = "125dbbf8929906b8816a62c95dd352863ce1ca98b49d6fb7a89b4fef86c6c91c"
SWITCH = {6, 28, 32, 47}
STATE = set(range(1, 57)) - {3, 7, 14, 43, 52}
VARS = ["_STATE", "_STSTR", "_PSU", "_AGE_G", "_LLCPWT", "_BMI5CAT"]


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def lookup():
    require(sha(REFERENCE) == REFERENCE_HASH, "reference CSV changed")
    table = pd.read_csv(REFERENCE)
    cells = np.zeros(57 * 3)
    band = np.array([0, 0, 0, 1, 1, 2])
    for r in table.itertuples(index=False):
        cells[int(r.STATE) * 3 + band[r.band]] += r.POPESTIMATE2024
    require(cells.sum() == 266978268 and (cells > 0).sum() == 153, "reference totals")
    return cells


def frame(cache, spec):
    year = int(spec["year"])
    p = cache / f"{year}.zip"
    require(sha(p) == spec["archive_sha256"], "archive checksum " + str(year))
    with zipfile.ZipFile(p) as f:
        member = f.infolist()
        require(
            len(member) == 1 and repr(member[0].filename) == spec["member_repr"],
            "archive member",
        )
        with f.open(member[0]) as x, pd.read_sas(
            x, format="xport", chunksize=25000
        ) as blocks:
            data = pd.concat(
                (b.loc[b["_STATE"].isin(STATE), VARS] for b in blocks),
                ignore_index=True,
            )
    require(
        data[VARS[:-1]].notna().all().all()
        and (data._LLCPWT > 0).all()
        and data._AGE_G.isin(range(1, 7)).all(),
        "design or weights",
    )
    require(
        data.groupby("_STSTR")["_STATE"].nunique().max() == 1, "stratum crossing state"
    )
    return data


def states(raw, ref):
    # Retain invalid responses for variance estimation with zero numerator and denominator.
    state = raw["_STATE"].to_numpy(dtype=int)
    age = raw["_AGE_G"].to_numpy(dtype=int)
    k = 3 * state + np.array([0, 0, 0, 1, 1, 2])[age - 1]
    bmi = raw["_BMI5CAT"].to_numpy()
    w = raw["_LLCPWT"].to_numpy() * np.isin(bmi, [1, 2, 3, 4])
    pos = w * (bmi == 4)
    n = np.bincount(k, weights=w > 0, minlength=len(ref))
    d = np.bincount(k, weights=w, minlength=len(ref))
    v = np.bincount(k, weights=pos, minlength=len(ref))
    require(np.count_nonzero(n) == 3 * len(np.unique(state)), "missing age cell")
    r = np.divide(v, d, out=np.zeros_like(d), where=d > 0)
    q = ref[k] * (pos - r[k] * w) / d[k]
    y = pd.DataFrame(dict(st=state, h=raw["_STSTR"], psu=raw["_PSU"], P=pos, D=w, Q=q))
    tot = y.groupby(["st", "h", "psu"], sort=False)[["P", "D", "Q"]].sum()
    require(abs(tot.Q.sum()) < 0.0001, "linearization balance")
    strata = tot.groupby(level=["st", "h"])
    size = strata.P.transform("size")
    centered = tot - strata.transform("mean")
    single = size == 1
    moments = pd.DataFrame(index=tot.index)
    for x, z in [("P", "P"), ("P", "D"), ("D", "D"), ("Q", "Q")]:
        moments[x + z] = centered[x] * centered[z] * size / np.maximum(size - 1, 1)
        moments["one_" + x + z] = tot[x] * tot[z] * single
    moments["singleton"] = single.astype(int)
    by = moments.groupby(level="st").sum()
    out = {}
    for s in np.unique(state):
        g = slice(3 * s, 3 * s + 3)
        out[int(s)] = dict(
            valid=int(n[g].sum()),
            min_cell=int(n[g].min()),
            P=v[g].sum(),
            D=d[g].sum(),
            F=np.dot(r[g], ref[g]),
            W=int(ref[g].sum()),
            **by.loc[s].to_dict(),
        )
    return out


def aggregate(a, idx):
    return {
        key: (min if key == "min_cell" else sum)(a[s][key] for s in sorted(idx))
        for key in a[min(idx)]
    }


def save(path, rows):
    with path.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow(
                {
                    k: format(v, ".15g") if isinstance(v, float) else v
                    for k, v in r.items()
                }
            )


def main(cache, dest):
    ref = lookup()
    with (HERE / "sources.csv").open(newline="") as f:
        specs = list(csv.DictReader(f))
    require([int(r["year"]) for r in specs] == list(range(2018, 2024)), "years")
    annual = {}
    for rec in specs:
        y = int(rec["year"])
        annual[y] = states(frame(cache, rec), ref)
        print(y, len(annual[y]), "jurisdictions", flush=True)
    moments = []
    coverage = []
    for y in range(2018, 2023):
        panel = set(annual[y]) & set(annual[y + 1])
        eligible = SWITCH <= panel and len(panel) >= 40
        coverage.append(
            dict(
                start=y,
                end=y + 1,
                reference_n=len(panel),
                outside=" ".join(f"{s:02d}" for s in sorted(STATE - panel)),
                eligible=int(eligible),
            )
        )
        if not eligible:
            continue
        for year in (y, y + 1):
            for tag, idx in [
                ("other", panel - SWITCH),
                ("three", {6, 28, 32}),
                ("tn", {47}),
            ]:
                moments.append(
                    dict(
                        start=y,
                        year=year,
                        group=tag,
                        jurisdictions=len(idx),
                        **aggregate(annual[year], idx),
                    )
                )
    dest.mkdir(exist_ok=True, parents=True)
    save(dest / "coverage.csv", coverage)
    save(dest / "moments.csv", moments)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    main(a.raw, a.out)
