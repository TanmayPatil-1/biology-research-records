"""Independent decimal replay of retained moments with an explicit covariance formula."""

from pathlib import Path
from decimal import Decimal as D
from statistics import median
from collections import defaultdict
import csv, argparse

BASE = Path(__file__).resolve().parent
FULL = {"three", "tn", "other"}
FIXED = {"other"}
TOL = D("1e-8")


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def require(ok, issue):
    if not ok:
        raise ValueError(issue)


def close(a, b, issue):
    require(abs(D(a) - D(b)) < TOL, (issue, a, b))


def pct(year, subset, kind):
    first, second = ("P", "D") if kind == "pooled" else ("F", "W")
    den = sum(year[k][second] for k in subset)
    return sum(year[k][first] for k in subset) / den, den


def covariance(year, a, b, kind, extra):
    pa, da = pct(year, a, kind)
    pb, db = pct(year, b, kind)

    def total(label):
        return sum(year[k][label] + extra * year[k]["one_" + label] for k in a & b)

    v = (
        total("PP") - (pa + pb) * total("PD") + pa * pb * total("DD")
        if kind == "pooled"
        else total("QQ")
    )
    return v * 10000 / (da * db)


def test(folder, linked):
    frames = {int(r["start"]): r for r in read(folder / "coverage.csv")}
    require(sorted(frames) == list(range(2018, 2023)), "years")
    raw = read(folder / "moments.csv")
    require(
        len(raw) == 30 and all(r["eligible"] == "1" for r in frames.values()),
        "eligibility",
    )
    years = defaultdict(dict)
    for z in raw:
        g = z.pop("group")
        s = int(z.pop("start"))
        y = int(z.pop("year"))
        require(y in (s, s + 1) and g in FULL, "year or group")
        m = {k: D(v) for k, v in z.items()}
        years[s, y][g] = m
        require(0 < m["P"] < m["D"] and 0 < m["F"] < m["W"], "weighted totals")
        require(m["min_cell"] > 0 and m["valid"] >= m["min_cell"], "observed data")
    for (s, y), wave in years.items():
        n = int(frames[s]["reference_n"])
        require(
            sum(int(r["jurisdictions"]) for r in wave.values()) == n and n >= 40,
            "common frame",
        )
        require(wave["three"]["W"] + wave["tn"]["W"] == 41505398, "Census switch count")
        require(
            wave["three"]["jurisdictions"] == 3 and wave["tn"]["jurisdictions"] == 1,
            "switch groups",
        )
    print(
        "Five eligible pairs. Smallest valid state and age group",
        min(r["min_cell"] for w in years.values() for r in w.values()),
    )
    results = read(folder / "results.csv")
    require(len(results) == 20, "expected 20 rows")
    errors = defaultdict(list)
    seen = set()
    for row in results:
        s = int(row["start"])
        kind = row["method"]
        order = row["mask"]
        require((s, kind, order) not in seen and int(row["end"]) == s + 1, "duplicate")
        seen.add((s, kind, order))
        omitted = ["tn", "three"] if order == "forward" else ["three", "tn"]
        avail = [FULL - {x} for x in omitted]
        contrasts = {
            "reference": ([FULL] * 2, None),
            "common": ([FIXED] * 2, None),
            "available": (avail, None),
            "available_error": (avail, [FULL] * 2),
            "common_error": ([FIXED] * 2, [FULL] * 2),
            "available_minus_common": (avail, [FIXED] * 2),
        }
        for name, (aa, bb) in contrasts.items():
            for extra in ([False, True] if name.endswith("_error") else [False]):
                var = D(0)
                rate = D(0)
                for i in (0, 1):
                    yr = years[s, s + i]
                    a = aa[i]
                    direction = (2 * i - 1) * 100
                    rate += direction * pct(yr, a, kind)[0]
                    var += covariance(yr, a, a, kind, extra)
                    if bb:
                        b = bb[i]
                        rate -= direction * pct(yr, b, kind)[0]
                        var += covariance(yr, b, b, kind, extra) - 2 * covariance(
                            yr, a, b, kind, extra
                        )
                close(rate, row[name + "_pp"], name)
                close(
                    var.sqrt(),
                    row[name + ("_se_extra" if extra else "_se")],
                    name + " SE",
                )
            if name.endswith("_error"):
                errors[kind, order, name.split("_")[0]].append(rate)
    print(
        "Decimal rates and covariance checks passed for 20 rows, including both singleton choices."
    )
    summaries = read(folder / "summary.csv")
    require(len(summaries) == len(errors) == 8, "summary dimensions")
    for row in summaries:
        v = errors[row["method"], row["mask"], row["estimate"]]
        require(
            len(v) == int(row["pairs"]) == 5
            and int(row["positive"]) == sum(t > 0 for t in v),
            "count",
        )
        close(min(v), row["low"], "min")
        close(max(v), row["high"], "max")
        close(sorted(v)[2], row["median_signed_pp"], "median")
        close(
            sorted(map(abs, v))[2], row["median_absolute_pp"], "median absolute error"
        )
    print("Eight distributions of historical signed errors checked.")
    mechanism = read(folder / "mechanism.csv")
    require(len(mechanism) == 20, "decomposition dimensions")
    for z, r in zip(mechanism, results):
        require(
            all(z[k] == r[k] for k in ("start", "end", "method", "mask")), "row order"
        )
        s = int(z["start"])
        kind = z["method"]
        expected = ["tn", "three"] if z["mask"] == "forward" else ["three", "tn"]
        exact = plug = D(0)
        for i, prefix in enumerate(("start_", "end_")):
            group = expected[i]
            observed = FULL - {group}
            require(z[prefix + "omitted"] == group, "omitted geography")
            year = years[s, s + i]
            actual, mass = pct(year, {group}, kind)
            known, den = pct(year, observed, kind)
            full, total = pct(year, FULL, kind)
            earlier_or_later, prior_mass = pct(years[s, s + 1 - i], {group}, kind)
            predicted = (
                100 * (known - earlier_or_later) * prior_mass / (den + prior_mass)
            )
            offset = 100 * (known - full)
            close(100 * actual, z[prefix + "hidden_pct"], "hidden")
            close(100 * known, z[prefix + "retained_pct"], "retained")
            close(mass / total, z[prefix + "share"], "share")
            close(offset, z[prefix + "offset_pp"], "actual offset")
            close(predicted, z[prefix + "plug_offset_pp"], "plug offset")
            exact += (2 * i - 1) * offset
            plug += (2 * i - 1) * predicted
        close(exact, z["actual_error_pp"], "actual error")
        close(exact, r["available_error_pp"], "actual error check")
        close(plug, z["plug_error_pp"], "plug-in error")
        close(exact - plug, z["residual_pp"], "residual")
        require(
            int(z["opposite_sign"])
            == int(D(r["reference_pp"]) * D(r["available_pp"]) < 0),
            "sign",
        )
        if kind == "fixed":
            common_weight = pct(years[s, s], FIXED, kind)[1]
            close(
                D(r["available_pp"]) - plug,
                D(r["common_pp"]) * common_weight / total,
                "zero change in four states",
            )
    print("All 20 exact decompositions and visible-only plug-in checks passed.")
    for kind in ("pooled", "fixed"):
        for direction in ("forward", "reverse"):
            which = [
                i
                for i, r in enumerate(results)
                if (r["method"], r["mask"]) == (kind, direction)
            ]
            selected = [mechanism[i] for i in which]
            abs_res = [abs(D(r["residual_pp"])) for r in selected]
            same = sum(
                D(r["actual_error_pp"]) * D(r["plug_error_pp"]) > 0 for r in selected
            )
            flips = sum(int(r["opposite_sign"]) for r in selected)
            closer = sum(
                abs(D(results[i]["common_error_pp"]))
                < abs(D(results[i]["available_error_pp"]))
                for i in which
            )
            print(
                kind,
                direction,
                "of five pairs, common closer",
                closer,
                "available sign flips",
                flips,
                "plug-in error signs correct",
                same,
                "median / max absolute residual (pp)",
                median(abs_res),
                max(abs_res),
            )
    if linked:
        controls = [
            h
            for h in read(BASE.parent / "brfss_fixed/results/history.csv")
            if h["mode"] == "three"
        ]
        require(
            sorted(int(h["start"]) for h in controls) == sorted(frames),
            "four-state contrasts",
        )
        for h in controls:
            s = int(h["start"])
            switch = {"tn", "three"}
            x, y = years[s, s], years[s, s + 1]
            delta = 100 * (pct(y, switch, "fixed")[0] - pct(x, switch, "fixed")[0])
            var = sum(covariance(a, switch, switch, "fixed", False) for a in (x, y))
            close(delta, h["change"], "switch")
            close(var.sqrt(), h["se"], "switch SE")
        checks = [
            h
            for h in read(BASE.parent / "brfss/age_results/comparisons.csv")
            if h["measure"] == "obesity"
            and h["scheme"] == "crude"
            and h["pair"] in ("2018-2019", "2019-2020")
        ]
        require(len(checks) == 2, "controls")
        for h in checks:
            r = next(
                r
                for r in results
                if r["start"] == h["pair"][:4] and r["method"] == "pooled"
            )
            close(r["reference_pp"], h["common_pp"], "unmasked")
            close(r["reference_se"], h["common_se"], "unmasked SE")
        print(
            "Matched five four-state changes and two unmasked changes with SEs in sibling analyses."
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", type=Path, default=BASE)
    ap.add_argument("--linked", action="store_true")
    a = ap.parse_args()
    test(a.folder, a.linked)
