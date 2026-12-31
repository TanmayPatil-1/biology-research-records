"""Separate XPT reader, explicit bilateral cutoffs, and full-design jackknife."""

import argparse
from collections import defaultdict
from math import sqrt, fsum
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hearing_qa"))
import jackknife as jk


def sample(folder, year, rule):
    tag = jk.YEARS[year]
    demos = jk.records(folder, "DEMO_" + tag + ".xpt", jk.demo)
    exams = jk.records(folder, "AUX_" + tag + ".xpt", jk.thresholds)
    design = defaultdict(set)
    records = []
    for ident, d in demos.items():
        if d["RIDSTATR"] != 2:
            continue
        h, j = int(d["SDMVSTRA"]), int(d["SDMVPSU"])
        design[h].add(j)
        age = d["RIDAGEYR"]
        if age < 70:
            continue
        raw = exams[ident]
        if rule == "strict" and jk.classify(raw) is None:
            continue

        def ears(f):
            for side in "RL":
                a = raw["AUXU" + f + side]
                b = raw["AUXR" + ("5C" if f == "500" else f) + side]
                yield b if rule == "strict" and b is not None else a

        values = [tuple(ears(f)) for f in jk.FREQ[:7]]
        if not all(jk.valid(x) for row in values[:4] for x in row):
            continue
        thresholds = [max(row) if all(map(jk.valid, row)) else 999 for row in values]
        lower_sum = min(sum(x) for x in zip(*values[:4]))
        band = "70-74" if age < 75 else "75-79" if age < 80 else "80+"
        records.append(
            (
                jk.Unit(h, j, band, d["WTMEC2YR"], None),
                lower_sum,
                thresholds,
                values[4:],
            )
        )
    return design, records


def settings(samples):
    yield "unchanged", (120, 120, 120, 120)
    for d in range(80, 111, 5):
        yield "only_8k_" + str(d), (120, 120, 120, d)
    yield "unused_100_100_90", (120, 100, 100, 90)
    yield "all_100_except_8k_90", (100, 100, 100, 90)
    common = []
    for i in range(3):
        common.append(
            min(
                max(x for _, _, _, vals in records for x in vals[i] if jk.valid(x))
                for design, records in samples.values()
            )
        )
    yield "unused_common_observed", (120, *common)


def estimates(sample, caps):
    design, people = sample
    clusters = {
        (h, j): [0.0] * 18 for h, parts in design.items() for j in sorted(parts)
    }
    n7 = n4 = 0
    for u, total, top, _ in people:
        if max(top[:4]) > caps[0]:
            continue
        passes = all(x <= lim for x, lim in zip(top[4:], caps[1:]))
        n4 += 1
        n7 += passes
        k = list(jk.AGE).index(u.band)
        a = clusters[u.stratum, u.cluster]
        for m in ([0, 1] if passes else [1]):
            i = 6 * k + 3 * m
            a[i] += u.weight
            if total >= 80:
                a[i + 1] += u.weight
            if total >= 140:
                a[i + 2] += u.weight

    def vecsum(vectors):
        return [fsum(x) for x in zip(*vectors)]

    def stats(s):
        ans = {}
        for c, idx in [(20, 1), (35, 2)]:
            crude = []
            fixed = []
            for m in (0, 1):
                offsets = [6 * k + 3 * m for k in range(3)]
                crude.append(
                    100
                    * fsum(s[i + idx] for i in offsets)
                    / fsum(s[i] for i in offsets)
                )
                fixed.append(
                    100
                    * fsum(
                        n * s[i + idx] / s[i] for i, n in zip(offsets, jk.AGE.values())
                    )
                    / sum(jk.AGE.values())
                )
            for label, r in [(0, crude), (1, fixed)]:
                ans[c, label] = (r[0], r[1], r[1] - r[0])
        return ans

    full = vecsum(list(clusters.values()))
    center = stats(full)
    reps = []
    for h, parts in sorted(design.items()):
        m = len(parts)
        subtotal = vecsum([clusters[h, j] for j in sorted(parts)])
        for j in sorted(parts):
            step = [(v - m * z) / (m - 1) for v, z in zip(subtotal, clusters[h, j])]
            eval_at = lambda a: stats([v + a * z for v, z in zip(full, step)])
            reps.append(((m - 1) / m, eval_at(1), eval_at(0.0001), eval_at(-0.0001)))
    return center, reps, n7, n4


def run(folder):
    for rule in ("strict", "reconstruct"):
        samples = {y: sample(folder, y, rule) for y in jk.YEARS}
        for key, caps in settings(samples):
            cohorts = {y: estimates(data, caps) for y, data in samples.items()}
            if key == "unchanged":
                base = cohorts
            for cutoff, adj in cohorts[2017][0]:
                ix = (cutoff, adj)
                sig = []
                comp = []
                slopes = []
                slopes_vs = []
                counts = {}
                change7 = change4 = diff = 0.0
                for year, sign in [(2005, -1), (2009, 0), (2017, 1)]:
                    point, reps, n7, n4 = cohorts[year]
                    counts["n7_" + str(year)] = n7
                    counts["n4_" + str(year)] = n4
                    ref, original, *_ = base[year]
                    a, b, d = point[ix]
                    change7 += sign * a
                    change4 += sign * b
                    diff += sign * (d - ref[ix][2])
                    if sign:
                        for (f, r, pos, neg), (_, r0, plus, minus) in zip(
                            reps, original
                        ):
                            delta = r[ix][2] - d
                            relative = delta - (r0[ix][2] - ref[ix][2])
                            deriv = (pos[ix][2] - neg[ix][2]) / 0.0002
                            rel = deriv - (plus[ix][2] - minus[ix][2]) / 0.0002
                            sig.append(f * delta**2)
                            comp.append(f * relative**2)
                            slopes.append(f * deriv**2)
                            slopes_vs.append(f * rel**2)
                yield dict(
                    rule=rule,
                    screen=key,
                    cutoff_db=cutoff,
                    age_adjusted=adj,
                    **counts,
                    change7=change7,
                    change4=change4,
                    paired=change4 - change7,
                    se_jackknife=sqrt(fsum(sig)),
                    se_derivative=sqrt(fsum(slopes)),
                    vs_unchanged=diff,
                    vs_unchanged_se_jackknife=sqrt(fsum(comp)),
                    vs_unchanged_se_derivative=sqrt(fsum(slopes_vs))
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    rows = list(run(args.inputs))
    jk.write(args.out / "jackknife.csv", rows)
    print("PASS alternate XPT reader and full-domain PSU deletion calculations.")
