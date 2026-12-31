"""Calculate a fixed-reference change using public BRFSS and Census data."""

import argparse, csv, sys, urllib.request, zipfile
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "brfss"))
from replay import digest, copy_and_check

POPU = "https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/state/asrh/sc-est2024-alldata6.csv"
PSHA = "0e82431e3869554aff9541fcf00c22a8defc2af3c66fb0ec6bae094f23749230"
STATES = set(range(1, 57)) - {3, 7, 14, 43, 52}
TRANSITION = {6, 28, 32, 47}
GROUPS = {
    "three": [0, 0, 0, 1, 1, 2],
    "all": [0, 0, 0, 0, 0, 0],
    "six": [0, 1, 2, 3, 4, 5],
}


def archives():
    records = {}
    for name in ["sources", "extension_sources"]:
        with open(HERE.parent / "brfss" / (name + ".csv")) as f:
            for r in csv.DictReader(f):
                y = int(r["year"])
                assert y not in records or records[y] == r
                records[y] = r
    assert sorted(records) == list(range(2018, 2026))
    return records


def population(cache, refresh=False):
    f = cache / POPU.split("/")[-1]
    if not f.exists() and refresh:
        with urllib.request.urlopen(POPU, timeout=160) as r:
            copy_and_check(r, f, 12740674, PSHA)
    if digest(f) != PSHA:
        raise ValueError("Census source changed")
    data = pd.read_csv(f, encoding="latin1")
    z = data.loc[
        (data.SUMLEV == 40)
        & (data.SEX == 0)
        & (data.ORIGIN == 0)
        & data.STATE.isin(STATES)
        & data.AGE.between(18, 85)
    ].copy()
    assert set(z.RACE) == set(range(1, 7)) and len(z) == 51 * 68 * 6
    assert not z.duplicated(["STATE", "RACE", "AGE"]).any()
    z["band"] = np.digitize(z.AGE, [25, 35, 45, 55, 65])
    return z.groupby(["STATE", "band"]).POPESTIMATE2024.sum()


def read_bmi(cache, year, spec, refresh):
    f = cache / f"{year}.zip"
    if not f.exists() and refresh:
        with urllib.request.urlopen(spec["url"], timeout=180) as r:
            copy_and_check(r, f, spec["archive_bytes"], spec["archive_sha256"])
    if digest(f) != spec["archive_sha256"]:
        raise ValueError("Archive changed")
    with zipfile.ZipFile(f) as z:
        assert (
            len(z.infolist()) == 1
            and repr(z.infolist()[0].filename) == spec["member_repr"]
        )
        frames = []
        with z.open(z.infolist()[0]) as src, pd.read_sas(
            src, format="xport", chunksize=45000
        ) as reader:
            for part in reader:
                use = part["_STATE"].isin(STATES if year >= 2024 else TRANSITION)
                frames.append(
                    part.loc[
                        use,
                        ["_STATE", "_STSTR", "_PSU", "_AGE_G", "_LLCPWT", "_BMI5CAT"],
                    ]
                )
    d = pd.concat(frames, ignore_index=True)
    d.columns = ["state", "strata", "psu", "age", "weight", "bmi"]
    assert d.age.isin(range(1, 7)).all() and (d.weight > 0).all()
    d.state = d.state.astype(int)
    # The calculation allows unavailable earlier pairs. Never carry a rate across years.
    actual = set(d.state)
    if year >= 2024:
        assert actual == STATES - ({47} if year == 2024 else {6, 28, 32})
    print(year, "jurisdictions", len(actual), "records in scope", len(d), flush=True)
    return d


def stats(d, pop, mode, y):
    # Calculate one survey-weighted rate per state and reference age group.
    lookup = np.array(GROUPS[mode])
    p = pop.groupby(
        [pop.index.get_level_values(0), lookup[pop.index.get_level_values(1)]]
    ).sum()
    w = d.weight.to_numpy() * d.bmi.isin([1, 2, 3, 4]).to_numpy()
    case = (d.bmi.to_numpy() == 4).astype(float)
    cell = pd.MultiIndex.from_arrays([d.state, lookup[d.age.to_numpy(dtype=int) - 1]])
    ix, keys = pd.factorize(cell)
    den = np.bincount(ix, weights=w)
    num = np.bincount(ix, weights=w * case)
    sample_n = np.bincount(ix, weights=(w > 0).astype(int)).astype(int)
    assert len(den) == d.state.nunique() * (max(lookup) + 1) and np.min(den) > 0
    rate = num / den
    ref = p.reindex(keys).to_numpy()
    assert np.all(ref > 0)
    if y < 2024:
        keep = np.ones(len(rate), dtype=bool)
    else:
        keep = ~keys.get_level_values(0).isin(TRANSITION)
    # Variance of weighted total of rates, as a contribution to the stated frame.
    scale = (
        p.sum() if y >= 2024 else p[p.index.get_level_values(0).isin(TRANSITION)].sum()
    )
    v = 100 * keep[ix] * ref[ix] / scale * w * (case - rate[ix]) / den[ix]
    assert abs(v.sum()) < 1e-9
    pu = (
        pd.DataFrame(dict(h=d.strata, k=d.psu, v=v))
        .groupby(["h", "k"], as_index=False)
        .v.sum()
    )
    # A singleton's within-stratum variance is undefined. The main estimate omits it.
    st = pu.groupby("h").v.agg(["size", "var", "sum"])
    var = (st["size"] * st["var"]).sum()
    one = (st.loc[st["size"] == 1, "sum"] ** 2).sum()
    total = 100 * ref[keep].dot(rate[keep]) / scale
    affected = ~keep if y >= 2024 else keep
    obs = 100 * ref[affected].dot(rate[affected]) / scale
    row = dict(
        year=y,
        mode=mode,
        states=d.state.nunique(),
        min_valid_n=sample_n.min(),
        cells_under_50=int((sample_n < 50).sum()),
        cells=len(ref),
        contribution=total,
        variance=var,
        singleton_increment=one,
        switch_observed=obs,
    )
    # Small samples only contribute to large aggregates. No cell-level data released.
    return row


def contrast(store, pop):
    annual = []
    summary = []
    history = []
    m = pop[pop.index.get_level_values(0).isin(TRANSITION)].sum() / pop.sum()
    exitpop = pop[pop.index.get_level_values(0).isin([6, 28, 32])].sum() / pop.sum()
    for mode, rows in store.items():
        annual.extend(rows.values())
        a, b = rows[2024], rows[2025]
        base = b["contribution"] - a["contribution"]
        se = (a["variance"] + b["variance"]) ** 0.5
        observed = base + b["switch_observed"] - a["switch_observed"]
        rec = dict(
            mode=mode,
            reference_adults=pop.sum(),
            missing_share=m,
            common_only_pp=base / (1 - m),
            common_contribution=base,
            contribution_se=se,
            contribution_low=base - 1.96 * se,
            contribution_high=base + 1.96 * se,
            needed_pp=-base / m,
            needed_low=(-base - 1.96 * se) / m,
            needed_high=(-base + 1.96 * se) / m,
            worst_low=observed - 100 * (m - exitpop),
            worst_high=observed + 100 * exitpop,
        )
        summary.append(rec)
        for y in range(2018, 2023):
            l, r = rows.get(y), rows.get(y + 1)
            if l and r and l["states"] == r["states"] == 4:
                ch = r["contribution"] - l["contribution"]
                s = (l["variance"] + r["variance"]) ** 0.5
                history.append(
                    dict(
                        mode=mode,
                        start=y,
                        end=y + 1,
                        earlier=l["contribution"],
                        later=r["contribution"],
                        change=ch,
                        se=s,
                        low=ch - 1.96 * s,
                        high=ch + 1.96 * s,
                    )
                )
    return annual, summary, history


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument(
        "--refresh", action="store_true", help="Fetch missing public sources"
    )
    args = parser.parse_args()
    if args.cache.resolve().is_relative_to(HERE):
        parser.error("Use a scratch directory outside this folder")
    args.cache.mkdir(exist_ok=True, parents=True)
    pop = population(args.cache, args.refresh)
    store = {g: {} for g in GROUPS}
    for y, r in sorted(archives().items()):
        d = read_bmi(args.cache, y, r, args.refresh)
        for mode in GROUPS:
            store[mode][y] = stats(d, pop, mode, y)
    annual, summary, history = contrast(store, pop)
    args.out.mkdir(parents=True, exist_ok=False)
    for name, rows in [("annual", annual), ("summary", summary), ("history", history)]:
        pd.DataFrame(rows).to_csv(
            args.out / (name + ".csv"), index=False, float_format="%.12g"
        )
    pop.reset_index().to_csv(args.out / "reference.csv", index=False)


if __name__ == "__main__":
    main()
