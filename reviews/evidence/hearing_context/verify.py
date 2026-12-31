"""Check what the Wang supplement implies, optionally replaying public P files."""

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent


def read(file):
    with (HERE / file).open(newline="") as inp:
        return list(csv.DictReader(inp))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def recover(n, pct):
    # Conditional on one-place rounding of an unweighted share, enumerate counts.
    candidates = [
        i
        for i in range(n + 1)
        if (Decimal(i) * 100 / n).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        == Decimal(pct)
    ]
    check(len(candidates) == 1, "The rounded percentage does not fix a unique count")
    return candidates[0]


def bridge():
    observed = {r["age"]: r for r in read("diagnostic.csv")}
    for r in read("supplement.csv"):
        n = int(r["s2_valid_n"])
        normal = int(r["s3_normal_n"])
        absent = recover(n, r["s2_missing_pct"])
        absent_normal = recover(normal, r["s3_missing_pct"])
        actual = observed[r["age"]]
        expected = {
            "four_n": n,
            "six_n": n - absent,
            "four_gt25": n - normal,
            "six_gt25": n - normal - absent + absent_normal,
        }
        for key, value in expected.items():
            check(int(actual[key]) == value, "Inconsistent supplement reconstruction")
    total = observed["70+"]
    for key in total:
        if key != "age":
            check(
                int(total[key]) == sum(int(observed[k][key]) for k in ("70-79", "80+")),
                "Totals mismatch",
            )
    check(int(total["four_n"]) - int(total["six_n"]) == 284, "Missing denominator")
    for label in ("gt25", "ge35"):
        a, b = int(total["four_" + label]), int(total["six_" + label])
        n, m = int(total["four_n"]), int(total["six_n"])
        print(
            label,
            f"{a}/{n} vs {b}/{m}, difference {100*(a/n-b/m):+.4f} unweighted points",
        )
    return observed


def inputs(name, folder):
    r = next(r for r in read("sources.csv") if r["file"] == name)
    if folder is None:
        with urlopen(r["url"], timeout=90) as f:
            data = f.read()
    else:
        data = (folder / name).read_bytes()
    check(sha256(data).hexdigest() == r["sha256"], "Digest changed for " + name)
    return BytesIO(data)


def replay(folder):
    import pandas as pd

    d = pd.read_sas(inputs("P_DEMO.xpt", folder), format="xport")
    a = pd.read_sas(inputs("P_AUX.xpt", folder), format="xport")
    frame = d.loc[d.RIDAGEYR >= 70, ["SEQN", "RIDAGEYR"]].merge(
        a, on="SEQN", validate="one_to_one"
    )
    freq = ("500", "1K1", "2K", "4K")

    def available(fs):
        cols = ["AUXU" + f + ear for f in fs for ear in "LR"]
        return frame[cols].apply(lambda x: x.between(-10, 120)).all(axis=1)

    four = available(freq)
    six = four & available(("6K", "8K"))
    seven = six & available(("3K",))
    check(seven.equals(six), "Additional restriction at 3 kHz changed this cohort")
    byear = [
        frame[["AUXU" + f + side for f in freq]].mean(axis=1, skipna=False)
        for side in "LR"
    ]
    better = pd.concat(byear, axis=1).min(axis=1, skipna=False)
    data = []
    for label, mask in (
        ("70-79", frame.RIDAGEYR < 80),
        ("80+", frame.RIDAGEYR >= 80),
        ("70+", frame.RIDAGEYR >= 70),
    ):
        row = dict(age=label)
        for key, eligible in (("four", four), ("six", six)):
            row[key + "_n"] = str(int((mask & eligible).sum()))
            row[key + "_gt25"] = str(int((mask & eligible & (better > 25)).sum()))
            row[key + "_ge35"] = str(int((mask & eligible & (better >= 35)).sum()))
        data.append(row)
    return data


def search_checks():
    queries = read("queries.csv")
    matches = read("matches.csv")
    check(len({r["id"] for r in matches}) == len(matches) == 328, "Key count changed")
    for q in queries:
        check(
            int(q["hits"])
            == int(q["returned"])
            == sum(q["id"] in r["queries"].split() for r in matches),
            "Search count changed",
        )
    mo = [r for r in matches if {"citmo", "open_citmo"} & set(r["queries"].split())]
    check(len(mo) == 27, "Combined Mo citation keys")
    print("16 literature query tallies, 328 keys and 27 Mo citation keys reconcile.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    opt = p.add_mutually_exclusive_group()
    opt.add_argument("--inputs", type=Path)
    opt.add_argument("--refresh", action="store_true")
    args = p.parse_args()
    bridge()
    search_checks()
    if args.inputs or args.refresh:
        check(
            replay(args.inputs) == read("diagnostic.csv"), "P file comparison changed"
        )
        print(
            "Both public XPT digests and all three aggregate rows agree. Adding 3 kHz changes no eligibility in this replay."
        )
