"""Join the public survey files in memory and export aggregate statistics only."""

import argparse
import csv
import hashlib
import io
from pathlib import Path

import numpy as np
import pandas as pd
from lxml import html

HERE = Path(__file__).resolve().parent


def check(test, msg):
    if not test:
        raise ValueError(msg)


def dump(path, records):
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def inputs(folder):
    with (HERE / "sources.csv").open() as source:
        pins = {r["file"]: r for r in csv.DictReader(source) if r["role"] == "rebuild"}

    def read(name):
        data = (folder / name).read_bytes()
        check(hashlib.sha256(data).hexdigest() == pins[name]["sha256"], name)
        return data

    return read


def standard(read):
    page = html.fromstring(read("std19.htm"))
    (table,) = [
        t
        for t in page.xpath("//table")
        if "2000 U.S. Standard Population" in " ".join(t.text_content().split())
    ]
    counts = {k: 0 for k in ["70-74", "75-79", "80+"]}
    for r in table.xpath(".//tr"):
        key = r[0].text_content().split()[0]
        if key in ("70-74", "75-79", "80-84", "85+"):
            band = key if key in counts else "80+"
            counts[band] += int(r[2].text_content().replace(",", ""))
    check(list(counts.values()) == [8725574, 7414559, 9159407], "age reference")
    return counts


def load(read, tag):
    def xpt(name):
        file = name + "_" + tag + ".xpt"
        return pd.read_sas(io.BytesIO(read(file)), format="xport").set_index(
            "SEQN", verify_integrity=True
        )

    q = "AUQ054" if tag == "J" else "AUQ131"
    a = xpt("DEMO").query("RIDAGEYR >= 70 and RIDSTATR == 2")
    a = a.join(xpt("AUQ")[[q]], validate="1:1").join(
        xpt("AUX").filter(regex="^(AUAEXSTS|AUXU|AUXR)"), validate="1:1"
    )
    check(a.WTMEC2YR.gt(0).all() and a.AUAEXSTS.isin([1, 2, 3]).all(), "frame")
    # All 70+ examinees have a response between 1 and 6 in these frozen inputs.
    # Never classify missing as favorable or as trouble on different releases.
    check(
        a[q].isin([1, 2, 3, 4, 5, 6]).all(),
        "unexpected missing rating, require new unrestricted stratum",
    )
    a["rating"] = np.where(a[q].isin([1, 2]), "good_or_excellent", "trouble_or_deaf")
    a["band"] = np.select(
        [a.RIDAGEYR < 75, a.RIDAGEYR < 80], ["70-74", "75-79"], default="80+"
    )
    a["broad"] = np.where(a.RIDAGEYR < 80, "70-79", "80+")
    valid = lambda x: x.between(-10, 120)
    known = pd.Series(True, index=a.index)
    case = pd.Series(True, index=a.index)
    for ear in "LR":

        def get(prefix, freq):
            if prefix == "R" and freq == "500":
                freq = "5C"
            v = a["AUX" + prefix + freq + ear]
            check((valid(v) | v.isna() | v.isin([666, 888])).all(), "threshold")
            return v

        u, v = get("U", "1K1"), get("U", "1K2")
        i, j = get("R", "1K1"), get("R", "1K2")
        known &= valid(u) & valid(v) & (abs(u - v) < 10)
        known &= ~(valid(i) & valid(j) & (abs(i - j) >= 10))
        total = 0.0
        for f in ["500", "1K1", "2K", "4K"]:
            value = get("R", f).fillna(get("U", f))
            known &= valid(value)
            total += value.where(valid(value))
        case &= total >= 80
    check(not (known & (a.AUAEXSTS == 3)).any(), "known outcome for absent component")
    a["known"], a["case"] = known, (case & known)
    return a


def weights(group, condition):
    return float(group.loc[condition, "WTMEC2YR"].sum())


def output(year, a, ref):
    for (band, rating), s in a.groupby(["band", "rating"], sort=True):
        check(len(s) >= 30, "unstable public denominator")
        yield dict(
            start=year,
            age=band,
            reference=ref[band],
            rating=rating,
            total_n=len(s),
            classified_n=int(s.known.sum()),
            case_n=int(s.case.sum()),
            total_wt=round(float(s.WTMEC2YR.sum()), 4),
            classified_wt=round(weights(s, s.known), 4),
            case_wt=round(weights(s, s.case), 4),
            not_done_wt=round(weights(s, s.AUAEXSTS == 3), 4),
        )


def heldout(year, a):
    for model, by in [("age_only", ["broad"]), ("age_rating", ["broad", "rating"])]:
        unknown = ~a.known
        classified_partial = (a.AUAEXSTS == 2) & ~unknown
        all_w = weights(a, classified_partial)
        observed = predicted = total_w = 0.0
        supported = 0
        train_n = []
        expected = []
        for key, s in a.groupby(by):
            train = (s.AUAEXSTS == 1) & s.known
            test = (s.AUAEXSTS == 2) & s.known
            check(not (train & test).any(), "overlapping training and holdout")
            train_n.append(int(train.sum()))
            if int(train.sum()) < 30:
                continue
            p = weights(s, s.case & train) / weights(s, train)
            held = weights(s, test)
            supported += int(test.sum())
            observed += weights(s, test & s.case)
            predicted += held * p
            total_w += held
            expected.append((held, p))
        check(total_w > 0 and supported >= 30, "insufficient supported holdout")

        # Minimal common gap needed to cover the weighted held-out aggregate.
        def covers(d):
            low = sum(w * max(0, p - d) for w, p in expected)
            high = sum(w * min(1, p + d) for w, p in expected)
            return low <= observed <= high

        low, high = 0.0, 1.0
        for _ in range(65):
            mid = (low + high) / 2
            if covers(mid):
                high = mid
            else:
                low = mid
        yield dict(
            start=year,
            model=model,
            classified_partial_n=int(classified_partial.sum()),
            supported_n=supported,
            coverage_pct=round(100 * total_w / all_w, 7),
            min_train_n=min(train_n),
            observed_pct=round(100 * observed / total_w, 7),
            predicted_pct=round(100 * predicted / total_w, 7),
            residual_pp=round(100 * (observed - predicted) / total_w, 7),
            min_cap_for_pooled_pp=round(100 * high, 7),
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    read = inputs(args.inputs)
    ref = standard(read)
    summaries = []
    partial = []
    for year, tag in [(2005, "D"), (2009, "F"), (2017, "J")]:
        a = load(read, tag)
        summaries.extend(output(year, a, ref))
        partial.extend(heldout(year, a))
    dump(args.out / "aggregates.csv", summaries)
    dump(args.out / "holdout.csv", partial)
    print(
        "PASS inputs, interview linkage, audiometry screen and disjoint holdout groups."
    )


if __name__ == "__main__":
    main()
