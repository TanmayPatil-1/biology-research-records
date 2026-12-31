"""Compute two historical omissions offline, preserving within-wave covariance."""

from pathlib import Path
import csv, argparse, statistics
from math import sqrt
from collections import defaultdict

HERE = Path(__file__).resolve().parent
ALL = ("other", "tn", "three")
OTHER = ("other",)
BOTH = {
    "forward": (("other", "three"), ("other", "tn")),
    "reverse": (("other", "tn"), ("other", "three")),
}
MODES = {"pooled": ("P", "D"), "fixed": ("F", "W")}


def save(path, rows):
    with path.open("x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(
                {
                    k: format(x, ".9f") if isinstance(x, float) else x
                    for k, x in row.items()
                }
            )


def blocks(path):
    data = defaultdict(lambda: defaultdict(dict))
    with path.open(newline="") as f:
        for r in csv.DictReader(f):
            start, year, group = int(r.pop("start")), int(r.pop("year")), r.pop("group")
            if group in data[start][year]:
                raise ValueError("duplicate")
            data[start][year][group] = {k: float(v) for k, v in r.items()}
    return data


def ratio(wave, subset, mode):
    a, b = MODES[mode]
    n = sum(wave[s][a] for s in subset)
    d = sum(wave[s][b] for s in subset)
    return 100 * n / d, (100 / d, -100 * n / (d * d))


def contrast(wave, subset, mode, baseline=()):
    value, v = ratio(wave, subset, mode)
    ref, w = ratio(wave, baseline, mode) if baseline else (0, (0, 0))
    # Subtract gradients before testing against the variance of the group moments.
    var = inc = 0
    for g, z in wave.items():
        if g not in subset and g not in baseline:
            continue
        a, b = [v[j] * (g in subset) - w[j] * (g in baseline) for j in (0, 1)]

        def quadratic(p):
            if mode == "pooled":
                return (
                    a * a * z[p + "PP"] + 2 * a * b * z[p + "PD"] + b * b * z[p + "DD"]
                )
            return a * a * z[p + "QQ"]

        var += quadratic("")
        inc += quadratic("one_")
    return value - ref, var, inc


def check_size(years, order, mode, direction, start, r):
    # Post hoc benchmark. Keep the hidden data out of the plug-in calculation.
    first, second = MODES[mode]
    visible = [{g: w[g] for g in keep} for w, keep in zip(years, order)]
    diag = dict(start=start, end=start + 1, method=mode, mask=direction)
    for i, label in enumerate(("start", "end")):
        (missing,) = set(ALL) - set(order[i])
        a = ratio(visible[i], order[i], mode)[0]
        frozen = {**visible[i], missing: visible[1 - i][missing]}
        plug = a - ratio(frozen, ALL, mode)[0]
        # Reveal the hidden cell only for scoring and exact decomposition.
        hidden = years[i][missing]
        share = hidden[second] / sum(t[second] for t in years[i].values())
        own = 100 * hidden[first] / hidden[second]
        diag[label + "_omitted"] = missing
        diag[label + "_share"] = share
        diag[label + "_hidden_pct"] = own
        diag[label + "_retained_pct"] = a
        diag[label + "_offset_pp"] = share * (a - own)
        diag[label + "_plug_offset_pp"] = plug
    diag["actual_error_pp"] = diag["end_offset_pp"] - diag["start_offset_pp"]
    if abs(diag["actual_error_pp"] - r["available_error_pp"]) > 1e-8:
        raise ValueError("identity")
    diag["plug_error_pp"] = diag["end_plug_offset_pp"] - diag["start_plug_offset_pp"]
    diag["residual_pp"] = diag["actual_error_pp"] - diag["plug_error_pp"]
    diag["opposite_sign"] = int(r["available_pp"] * r["reference_pp"] < 0)
    return diag


def analyse(src, dest):
    data = blocks(src)
    rows = []
    stats = []
    diagnostics = []
    for mode in MODES:
        for direction, order in BOTH.items():
            batch = []
            for start, views in sorted(data.items()):
                if sorted(views) != [start, start + 1]:
                    raise ValueError("year pair")
                years = [views[start], views[start + 1]]
                # Only masked contributions enter the estimates, the comparator is used for scoring.
                sets = {
                    "available": order,
                    "common": (OTHER, OTHER),
                    "reference": (ALL, ALL),
                }
                r = dict(start=start, end=start + 1, method=mode, mask=direction)
                for name, left, right in [
                    ("available", "available", None),
                    ("common", "common", None),
                    ("reference", "reference", None),
                    ("available_error", "available", "reference"),
                    ("common_error", "common", "reference"),
                    ("available_minus_common", "available", "common"),
                ]:
                    early, late = [
                        contrast(
                            w, sets[left][k], mode, sets[right][k] if right else ()
                        )
                        for k, w in enumerate(years)
                    ]
                    r[name + "_pp"] = late[0] - early[0]
                    r[name + "_se"] = sqrt(early[1] + late[1])
                    if name.endswith("error"):
                        r[name + "_se_extra"] = sqrt(sum(early[1:]) + sum(late[1:]))
                batch.append(r)
                diagnostics.append(check_size(years, order, mode, direction, start, r))
            rows += batch
            for path in ("available", "common"):
                errors = [r[path + "_error_pp"] for r in batch]
                summary = dict(
                    method=mode,
                    mask=direction,
                    estimate=path,
                    pairs=len(errors),
                    positive=sum(v > 0 for v in errors),
                    low=min(errors),
                    high=max(errors),
                    median_signed_pp=statistics.median(errors),
                    median_absolute_pp=statistics.median(map(abs, errors)),
                )
                stats.append(summary)
    dest.mkdir(parents=True, exist_ok=True)
    save(dest / "results.csv", rows)
    save(dest / "summary.csv", stats)
    save(dest / "mechanism.csv", diagnostics)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--moments", type=Path, default=HERE / "moments.csv")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    analyse(a.moments, a.out)
