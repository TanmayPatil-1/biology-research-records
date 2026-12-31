"""Post hoc range screens using only the seven local files in the hearing audit."""

import argparse
import csv
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hearing_quality"))
from quality import (
    CYCLES,
    Survey,
    access,
    check,
    definitions,
    frame,
    interval,
    measurements,
    numeric,
    standard,
)


def tails(year, source, ear, x):
    v = x[numeric(x)]
    return dict(
        start=year,
        source=source,
        ear=ear,
        people=len(x),
        numeric=len(v),
        no_response=int((x == 666).sum()),
        could_not_obtain=int((x == 888).sum()),
        blank=int(np.isnan(x).sum()),
        max_db=int(v.max()),
        below80=int((v < 80).sum()),
        **{"at" + str(k): int((v == k).sum()) for k in range(80, 111, 5)}
    )


def profiles(y, d, u, r, w, results):
    for col, x in [("original", u), ("retest", r)]:
        for j, side in enumerate(["right", "left"]):
            results["tails"].append(tails(y, col, side, x[:, 6, j]))
    manual, auto, mixed = [(d.AUAMODE == i).to_numpy() for i in [1, 2, 3]]
    initial = u[:, 6]
    over = (numeric(initial) & (initial > 90)).any(axis=1)
    no = (initial == 666).any(axis=1)
    for mode, mask in [
        ("manual", manual),
        ("automatic", auto),
        ("mixed", mixed),
        ("missing", ~(manual | auto | mixed)),
    ]:
        results["mode"].append(
            dict(
                start=y,
                mode=mode,
                n=int(mask.sum()),
                any_original_above90_n=int((mask & over).sum()),
                any_original_666_n=int((mask & no).sum()),
            )
        )
    recorded = np.where(np.isnan(r), u, r)
    for rule, seven, four, overall, *_ in definitions(d, u, r):
        if rule not in ("strict", "reconstruct"):
            continue
        a = u if rule == "reconstruct" else recorded
        maxima = [int(x[numeric(x)].max()) for x in a[four, :7].transpose(1, 0, 2)]
        above = (numeric(a[:, 6]) & (a[:, 6] > 90)).any(axis=1)
        results["support"].append(
            dict(
                start=y,
                rule=rule,
                n4=int(four.sum()),
                n7=int(seven.sum()),
                any_8k_666_n=int((four & (a[:, 6] == 666).any(axis=1)).sum()),
                any_8k_above90_n=int((four & above).sum()),
                **dict(
                    zip(
                        [
                            "max_500",
                            "max_1k",
                            "max_2k",
                            "max_4k",
                            "max_3k",
                            "max_6k",
                            "max_8k",
                        ],
                        maxima,
                    )
                )
            )
        )
        pta = np.full(len(d), np.nan)
        pta[four] = a[four, :4].mean(axis=1).min(axis=1)
        check(np.array_equal(overall & four, pta >= 20), "PTA")
        yield rule, (a, seven, four, pta, maxima, w)


def screens(common):
    yield "unchanged", np.full(7, 120)
    for cap in range(80, 111, 5):
        yield "only_8k_" + str(cap), np.array([120] * 6 + [cap])
    yield "unused_100_100_90", np.array([120] * 4 + [100, 100, 90])
    yield "all_100_except_8k_90", np.array([100] * 6 + [90])
    yield "unused_common_observed", np.array([120] * 4 + list(common[4:]))


def summarize(a, b, x, z, df):
    res = dict(
        value7=a * 100,
        value4=b * 100,
        df=df,
        var7=10000 * (x @ x),
        var4=10000 * (z @ z),
        cov74=10000 * (x @ z),
    )
    res.update(interval(b - a, (z - x) @ (z - x), df))
    return res


def run(raw):
    ref = standard(raw("std19.htm"))
    result = {
        k: [] for k in ["tails", "mode", "support", "screens", "levels", "changes"]
    }
    panels = {}
    for tag, y in CYCLES.items():
        d = frame(tag, raw)
        u, r = measurements(d, "U"), measurements(d, "R")
        for rule, v in profiles(y, d, u, r, Survey(d, ref), result):
            panels[rule, y] = v
    for rule in ("strict", "reconstruct"):
        common = np.min([panels[rule, y][4] for y in CYCLES.values()], axis=0)
        base = {}
        for screen, caps in screens(common):
            # Exclude a profile with any over-limit entry in the required subset.
            # No value is replaced, including a no-response code.
            estimates = {}
            for y in CYCLES.values():
                a, seven, four, pta, _, survey = panels[rule, y]
                ok = (a[:, :7] <= caps[None, :, None]).all(axis=2)
                f = four & ok[:, :4].all(axis=1)
                s = seven & ok.all(axis=1)
                check(not (s & ~f).any(), "nesting")
                if screen != "all_100_except_8k_90":
                    check(np.array_equal(f, four), "four-frequency denominator")
                row = dict(
                    rule=rule,
                    screen=screen,
                    start=y,
                    n7=int(s.sum()),
                    n4=int(f.sum()),
                    excluded7=int((seven & ~s).sum()),
                    excluded4=int((four & ~f).sum()),
                    limit_3k=caps[4],
                    limit_6k=caps[5],
                    limit_8k=caps[6],
                    limit_pta=caps[0],
                )
                for cutoff in (20, 35):
                    case = pta >= cutoff
                    row["excluded7_ge" + str(cutoff)] = int((seven & ~s & case).sum())
                    for fixed in (0, 1):
                        meta = dict(
                            rule=rule,
                            screen=screen,
                            cutoff_db=cutoff,
                            age_adjusted=fixed,
                        )
                        p, x = survey.estimate(s, case, fixed)
                        q, z = survey.estimate(f, case, fixed)
                        result["levels"].append(
                            dict(**meta, start=y, **summarize(p, q, x, z, survey.df))
                        )
                        estimates[cutoff, fixed, y] = p, q, x, z, survey.df
                result["screens"].append(row)
            for cutoff in (20, 35):
                for fixed in (0, 1):
                    p, q, x, z, df = estimates[cutoff, fixed, 2005]
                    u, v, h, k, enddf = estimates[cutoff, fixed, 2017]
                    x7 = np.r_[-x, h]
                    x4 = np.r_[-z, k]
                    a, b = u - p, v - q
                    row = summarize(a, b, x7, x4, df + enddf)
                    if screen == "unchanged":
                        base[cutoff, fixed] = a, b, x7, x4
                    a0, b0, u0, v0 = base[cutoff, fixed]
                    diff = (x4 - x7) - (v0 - u0)
                    sensitivity = interval((b - a) - (b0 - a0), diff @ diff, df + enddf)
                    row.update(
                        {
                            "vs_unchanged_" + name: val
                            for name, val in sensitivity.items()
                        }
                    )
                    row.update(
                        change7_se=np.sqrt(x7 @ x7) * 100,
                        change4_se=np.sqrt(x4 @ x4) * 100,
                    )
                    result["changes"].append(
                        dict(
                            rule=rule,
                            screen=screen,
                            cutoff_db=cutoff,
                            age_adjusted=fixed,
                            **row
                        )
                    )
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    for name, rows in run(access(args.inputs)).items():
        with (args.out / (name + ".csv")).open("w", newline="") as f:
            out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            out.writeheader()
            for r in rows:
                out.writerow(
                    {
                        k: (
                            format(v, ".11f")
                            if isinstance(v, (np.floating, float))
                            else v
                        )
                        for k, v in r.items()
                    }
                )
    print(
        "PASS public input pins, nested eligibility, unchanged outcome-frequency sample where required."
    )
