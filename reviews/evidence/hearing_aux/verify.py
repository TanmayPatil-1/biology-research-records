"""Standard-library audit of the sensitivity tables from the released aggregates."""

import argparse
import csv
from decimal import Decimal as D
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONE = D(1)
ZERO = D(0)
H = D(100)


def same(a, b, tolerance="0.00000005"):
    if abs(D(a) - D(b)) > D(tolerance):
        raise ValueError((a, b))


def read(folder, name):
    with (folder / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def profile(data, y, key):
    mix, model, scope = key
    rows = [r for r in data if r["start"] == y]
    groups = defaultdict(list)
    for r in rows:
        k = r["age"]
        if mix == "broad" and k != "80+":
            k = "70-79"
        groups[k, r["rating"] if model == "age_rating" else "any"].append(r)

    def total(field, s):
        return sum(D(r[field]) for r in s)

    out = {}
    for (age, rating), g in groups.items():
        if mix == "fixed_2000":
            ref = {"70-74": 8725574, "75-79": 7414559, "80+": 9159407}
            weight = (
                D(ref[age])
                / sum(ref.values())
                / total("total_wt", [r for r in rows if r["age"] == age])
            )
        else:
            weight = ONE / total("total_wt", rows)
        n = total("classified_n", g)
        if n < 30:
            raise ValueError("support changed")
        train = total("classified_wt", g)
        case = total("case_wt", g)
        open_weight = total("not_done_wt", g) if scope == "not_done_free" else ZERO
        restricted = total("total_wt", g) - train - open_weight
        out[age, rating] = (
            n,
            case / train,
            case * weight,
            restricted * weight,
            open_weight * weight,
        )
    # Breakpoints at zero and one identify the complete upper/lower functions.
    pos = sum(a[2] for a in out.values())
    free = sum(a[4] for a in out.values())
    missing = sum(a[3] for a in out.values())
    pred = sum(a[1] * a[3] for a in out.values())

    def lower(d):
        return pos + sum(g[3] * (g[1] - d) for g in out.values() if g[1] > d)

    def upper(d):
        return (
            pos
            + missing
            + free
            - sum(g[3] * (1 - g[1] - d) for g in out.values() if g[1] + d < 1)
        )

    return out, free, missing, pred, lower, upper


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=BASE)
    parser.add_argument(
        "--reference",
        type=Path,
        help="Optional hearing_bounds aggregate.csv for source-alignment checks.",
    )
    args = parser.parse_args()
    get = lambda name: read(args.folder, name)
    data = get("aggregates")
    inputs = [
        ("2005", 827, 667, 555),
        ("2009", 1058, 874, 696),
        ("2017", 961, 782, 576),
    ]
    for y, n, k, e in inputs:
        group = [r for r in data if r["start"] == y]
        for name, val in [("total_n", n), ("classified_n", k), ("case_n", e)]:
            same(sum(int(r[name]) for r in group), val)
    print(
        "PASS 2,846 examined people and 2,323 classified outcomes across 18 age-rating aggregates."
    )
    if args.reference:
        with args.reference.open() as f:
            ref = list(csv.DictReader(f))
        for y, *_ in inputs:
            for age in ["70-74", "75-79", "80+"]:
                filt = lambda r: r["start"] == y and r["age"] == age
                g = [r for r in data if filt(r)]
                b = [r for r in ref if filt(r)]
                s = lambda v, k: sum(D(r[k]) for r in v)
                same(s(g, "reference"), 2 * D(b[0]["reference"]))
                same(
                    s(g, "not_done_wt"),
                    s([r for r in b if r["status"] == "not_done"], "total_wt"),
                    "0.0004",
                )
                for suffix in ("_wt", "_n"):
                    same(s(g, "total" + suffix), s(b, "total" + suffix), "0.0004")
                    same(
                        s(g, "classified" + suffix),
                        s(b, "positive" + suffix) + s(b, "negative" + suffix),
                        "0.0005",
                    )
                    same(s(g, "case" + suffix), s(b, "positive" + suffix), "0.0004")
        print(
            "PASS all nine age-by-cycle totals against the separate hearing_bounds extraction."
        )
    key = lambda r: (r["mix"], r["model"], r["rule"])
    c = get("cycles")
    profiles = {}
    for r in c:
        z = profile(data, r["start"], key(r))
        groups, free, missing, pred, lo, hi = z
        same(r["min_classified_n"], min(g[0] for g in groups.values()))
        same(r["restricted_weight_pct"], H * missing)
        same(r["free_weight_pct"], H * free)
        same(r["cap0_risk_in_restricted_pct"], H * pred / missing)
        same(r["cap0_lower_pct"], H * lo(ZERO))
        same(r["cap0_upper_pct"], H * hi(ZERO))
        profiles[key(r), r["start"]] = z
    for r in get("primary_groups"):
        groups, _, m, *_ = profiles[
            ("broad", "age_rating", "all_unknowns_capped"), r["start"]
        ]
        n, p, a, w, f = groups[r["age"], r["rating"]]
        same(r["classified_n"], n)
        same(r["classified_loss_pct"], H * p)
        same(r["unresolved_pct_of_all_weight"], H * w)
        same(r["share_of_unresolved_weight_pct"], H * w / m)
    print("PASS 36 cycle summaries and 12 broad age-rating profiles.")
    same(len(get("ratings")), 9)
    for r in get("ratings"):
        year = r["start"]
        g = [
            a
            for a in data
            if a["start"] == year
            and (r["age"] == "70+" or (r["age"] == "80+") == (a["age"] == "80+"))
        ]
        den = lambda key: sum(D(x[key]) for x in g)
        fav = lambda key: sum(
            D(x[key]) for x in g if x["rating"] == "good_or_excellent"
        )
        x = 1 - fav("classified_wt") / den("classified_wt")
        y = 1 - (fav("total_wt") - fav("classified_wt")) / (
            den("total_wt") - den("classified_wt")
        )
        same(r["classified_n"], den("classified_n"))
        same(r["unresolved_n"], den("total_n") - den("classified_n"))
        same(r["trouble_classified_pct"], H * x)
        same(r["trouble_unresolved_pct"], H * y)
        same(r["unresolved_minus_classified_pp"], H * (y - x))
    print("PASS nine within-cycle interview contrasts by complement.")
    # Independent arithmetic from the survey variance components, with no
    # third-party libraries. Full PSU verification requires the public files.
    design = get("interview_design")
    same(len(design), 18)
    d = {(r["start"], r["contrast"]): r for r in design}
    same(len(d), 18)
    for r in get("ratings"):
        raw = d[r["start"], r["age"]]
        for f in ("unresolved", "classified"):
            same(raw[f + "_pct"], r["trouble_" + f + "_pct"])
            same(raw[f + "_n"], r[f + "_n"])
    for r in design:
        yr = r["start"]
        df = D(16 if yr == "2009" else 15)
        k = D("2.119905299" if yr == "2009" else "2.131449546")
        same(r["strata"], 15)
        same(D(r["psus"]) - D(r["strata"]), df)
        same(r["df"], df)
        same(r["critical_975"], k)
        v = D(r["var_unresolved"]) + D(r["var_classified"]) - 2 * D(r["covariance"])
        se = v.sqrt()
        same(r["se_pp"], se)
        delta = D(r["unresolved_pct"]) - D(r["classified_pct"])
        same(r["difference_pp"], delta)
        same(r["lower_pp"], delta - k * se)
        same(r["upper_pp"], delta + k * se)
        if abs(se - D(r["delete_one_se_pp"])) > D(".2"):
            raise ValueError("inspect jackknife and Taylor disagreement")
    for y, *_ in inputs:
        for metric in [
            "unresolved_n",
            "classified_n",
            "trouble_unresolved_n",
            "trouble_classified_n",
        ]:
            whole = d[y, "70+"][metric]
            same(whole, D(d[y, "70-79"][metric]) + D(d[y, "80+"][metric]))
            pieces = D(d[y, "complete"][metric]) + D(d[y, "partial"][metric])
            if "unresolved" in metric:
                pieces += D(d[y, "not_done_vs_all_classified"][metric])
            else:
                same(whole, d[y, "not_done_vs_all_classified"][metric])
            same(whole, pieces)
    print(
        "PASS 18 interview contrasts, denominator identities, covariance, SE and 95% interval arithmetic."
    )

    changes = get("change")
    thresholds = get("thresholds")
    edge = get("untested")
    for count, records in [
        (18, data),
        (36, c),
        (108, changes),
        (12, thresholds),
        (30, edge),
        (6, get("holdout")),
        (12, get("primary_groups")),
    ]:
        same(len(records), count)
    for r in thresholds:
        left, right = [profiles[key(r), year] for year in ("2005", "2017")]
        largest = lambda d: right[-1](d) - left[-2](d)
        smallest = lambda d: right[-2](d) - left[-1](d)
        same(r["cap0_change_high_pp"], H * largest(ZERO))
        same(r["cap0_change_low_pp"], H * smallest(ZERO))
        for a in changes:
            if key(a) == key(r):
                d = D(a["cap_pp"]) / H
                same(a["change_low_pp"], H * smallest(d))
                same(a["change_high_pp"], H * largest(d))
        knots = (
            {ZERO, ONE}
            | {g[1] for g in left[0].values()}
            | {1 - g[1] for g in right[0].values()}
        )
        # Exact linear interpolation on the segment where the sign changes.
        b = min(k for k in knots if largest(k) >= 0)
        a = max(k for k in knots if k < b)
        root = a - (b - a) * largest(a) / (largest(b) - largest(a))
        same(H * root, r["min_cap_pp"])
        same(H * largest(root), ZERO)
        for label, z in [("early", left), ("late", right)]:
            overall = z[-2](root) if label == "early" else z[-1](root)
            field = (
                "early_lower_at_tip_pct"
                if label == "early"
                else "late_upper_at_tip_pct"
            )
            same(r[field], H * overall)
            same(
                r["unknown_" + label + "_risk_at_tip_pct"],
                H * (overall - z[-2](ONE)) / (z[1] + z[2]),
            )
        if r["rule"] == "not_done_free":
            for a in edge:
                if (a["mix"], a["model"]) != key(r)[:2]:
                    continue
                gain = largest(D(a["cap_for_rest_pp"]) / H)
                same(a["max_change_pp"], H * gain)
                same(a["reversal_possible"], int(gain >= 0))
                if gain >= 0:
                    # Intersect the zero-change line with the two sides of
                    # the feasible unit square. Check the minimum difference.
                    x, y = left[1], right[1]
                    q0 = gain / x
                    q1 = 1 - gain / y
                    if not 0 <= q0 <= 1 or not 0 <= q1 <= 1:
                        raise ValueError("unreachable edge")
                    same(a["max_untested_early_pct"], H * q0)
                    same(a["min_untested_late_pct"], H * q1)
                    same(a["min_increase_untested_pp"], H * min(q1, 1 - q0))
    print(
        "PASS 108 change ranges, 12 tipping thresholds by knot interpolation and 30 not-done checks."
    )
    for r in get("holdout"):
        same(r["classified_partial_n"], r["supported_n"])
        same(r["coverage_pct"], 100)
        same(
            r["residual_pp"], D(r["observed_pct"]) - D(r["predicted_pct"]), "0.0000002"
        )
        if abs(D(r["residual_pp"])) > D(r["min_cap_for_pooled_pp"]):
            raise ValueError("cap inconsistent with residual")
    print(
        "PASS holdout coverage and error arithmetic. Rebuild from public files for the full holdout."
    )


if __name__ == "__main__":
    main()
