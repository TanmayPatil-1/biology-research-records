"""Deterministic audit of the Croatian CMM budget tables. Python standard library only."""

from __future__ import annotations

import argparse
import csv
from fractions import Fraction as F
from math import floor, ceil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "inputs"
YEARS = ("2022", "2023", "2024")
PERIODS = (*YEARS, "total")
HALF = F(1, 2)
CENT = F(1, 100)
SCALES = {
    "base": F(1),
    "plus5": F("1.05"),
    "minus5": F(".95"),
    "minus20": F(".8"),
    "minus40": F(".6"),
}
GROUPS = ("D", "C")


def read(p):
    with p.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def formatted(x, digits=2):
    # Rounding is exact and ties round away from zero.
    scaled = abs(F(x)) * 10**digits
    n = floor(scaled + HALF)
    sign = "-" if x < 0 and n else ""
    return sign + (
        str(n) if digits == 0 else f"{n//10**digits}.{n%10**digits:0{digits}d}"
    )


def rounds(x, target, places=0):
    return F(formatted(x, places)) == F(target)


def check(condition, msg):
    if not condition:
        raise ValueError(msg)


def intersect(intervals):
    lo, hi = zip(*intervals)
    a, b = max(lo), min(hi)
    check(a < b, "Inconsistent intervals")
    return a, b


def rounded_ratio(n, d, half=HALF):
    return (n - half) / (d + HALF), (n + half) / (d - HALF)


def compatible(x, y):
    return max(x[0], y[0]) < min(x[1], y[1])


def key(r):
    return r["event"] + "/" + r["group"]


def rate(r):
    return F(r["T5_incidence_1000"]) / 1000 * F(r["T5_unadjusted_pct"]) / 100 * F("0.9")


def service_rate(r):
    return F(r["T4_avoided"]) / F(r["T4_encounters"])


core = {(r["item"], r["period"]): F(r["value"]) for r in read(DATA / "core.csv")}
events = read(DATA / "events.csv")
services = read(DATA / "services.csv")
weights = {x["candidate"]: F(x["weight"]) for x in read(DATA / "tariffs.csv")}
bases = {x["source"][:7]: F(x["base_HRK"]) for x in read(DATA / "bases.csv")}


def v(item, period="total"):
    return core[item, period]


def n(group, period="total"):
    if period == "total":
        return sum(n(group, y) for y in YEARS)
    return v(group + "_enrolled", period)


RISK = {key(r): rate(r) for r in events}
DUPLICATE = ("stroke", "fatal_MI")
REPRICE = ("nonfatal_MI", "angina", "revascularization")


def incidence_pattern(r):
    if r["event"] in DUPLICATE:
        return RISK[r["event"] + "/D"]
    return rate(r)


def event_price(r):
    return F(r["T6_total"])


def identified():
    rows = []
    for r in events:
        # No reliance on service utilization, uptake, a hidden exchange rate or
        # precise group counts. T11/T12 share an event count under this model.
        price_ranges = []
        risk_ranges = []
        for y in PERIODS:
            cost = F(r["T11_" + y])
            count = F(r["T12_" + y])
            subjects = n(r["group"], y)
            price_ranges.append(rounded_ratio(cost, count))
            # Annual populations can each be rounded by 0.5. The summed bound is 1.5.
            radius = F("1.5") if y == "total" else HALF
            risk_ranges.append(
                (
                    (count - HALF) / (subjects + radius),
                    (count + HALF) / (subjects - radius),
                )
            )
        pl, ph = intersect(price_ranges)
        rl, rh = intersect(risk_ranges)
        price = event_price(r)
        rr = F(r["T5_absolute"])
        rows.append(
            {
                "event_group": key(r),
                "T6_total": formatted(price),
                "T11_over_T12_min": formatted(pl, 6),
                "T11_over_T12_max": formatted(ph, 6),
                "price_possible": str(
                    compatible((pl, ph), (price - CENT / 2, price + CENT / 2))
                ),
                "T5_absolute": formatted(rr, 5),
                "T12_over_T2_min": formatted(rl, 8),
                "T12_over_T2_max": formatted(rh, 8),
                "rate_possible": str(
                    compatible((rl, rh), (rr - F(".000005"), rr + F(".000005")))
                ),
                "direct_expected_events": formatted(n(r["group"]) * rate(r), 6),
                "direct_expected_eur": formatted(n(r["group"]) * rate(r) * price, 6),
            }
        )
    return rows


def direct():
    return sum(n(r["group"]) * rate(r) * event_price(r) for r in events)


def scenarios():
    cost = v("cost")
    service = v("service")
    published = v("event")
    own = direct()
    patient_years = n("all")
    net = cost - service - own
    out = []

    def row(label, clinical=own, other=service, spend=cost):
        diff = spend - other - clinical
        out.append(
            {
                "scenario": label,
                "direct_cost": formatted(spend),
                "service_savings": formatted(other),
                "event_savings": formatted(clinical),
                "net_cost": formatted(diff),
                "net_per_patient_year": formatted(diff / patient_years, 4),
            }
        )

    row("published_table_totals", published)
    row("T5_group_rates_T6_totals")
    row(
        "T12_printed_totals_T6_prices",
        sum(F(r["T12_total"]) * event_price(r) for r in events),
    )
    row(
        "T5_displayed_absolute_risk",
        sum(F(r["T5_absolute"]) * n(r["group"]) * event_price(r) for r in events),
    )
    row(
        "T5_displayed_adjusted_percent",
        sum(
            F(r["T5_adjusted_pct"])
            * F(r["T5_incidence_1000"])
            * n(r["group"])
            * event_price(r)
            / 100000
            for r in events
        ),
    )
    for label, rate_fn, price_fn in [
        ("duplicated_rates_only", incidence_pattern, event_price),
        (
            "repeated_fatal_price_only",
            rate,
            lambda r: F("864.79") if r["event"] in REPRICE else event_price(r),
        ),
        (
            "both_patterns_printed_precision",
            incidence_pattern,
            lambda r: F("864.79") if r["event"] in REPRICE else event_price(r),
        ),
    ]:
        row(label, sum(n(r["group"]) * rate_fn(r) * price_fn(r) for r in events))
    # A rectangular uncertainty set permits all input rounding errors to
    # reinforce each other. Totals are counted once.
    for step, label in [
        (-1, "maximum_net_under_T5_T6_rounding"),
        (1, "minimum_net_under_T5_T6_rounding"),
    ]:
        event = sum(
            (n(r["group"]) + step * F("1.5"))
            * (F(r["T5_absolute"]) + step * F("0.000005"))
            * (event_price(r) + step * F(".005"))
            for r in events
        )
        row(label, event, service + step * HALF, cost - step * HALF)
    row(
        "T4_counts_and_prices_two_visits",
        own,
        2 * patient_years * sum(service_rate(r) * F(r["T4_price"]) for r in services),
    )
    row(
        "T4_displayed_rates_two_visits",
        own,
        2 * patient_years * sum(F(r["T4_rate"]) * F(r["T4_price"]) for r in services),
    )
    row("exclude_work_days", own, service - F(services[2]["T10_total"]))
    training = sum(v("training", y) for y in YEARS)
    row("add_training_once", spend=cost + training)
    row(
        "T3_labour_plus_training_literally",
        spend=sum(v("labour", y) for y in YEARS) + training + v("medication"),
    )
    row(
        "whole_staff_and_initial_training",
        spend=v("medication")
        + v("salary", "annual")
        * sum(ceil(n("all", y) * 2 / v("capacity", "annual")) for y in YEARS)
        + v("training_rate", "text")
        * ceil(n("all", YEARS[-1]) * 2 / v("capacity", "annual")),
    )
    row(
        "daily_0.10_exact_365_days",
        spend=v("labour_reported") + v("daily_drug", "text") * 365 * patient_years,
    )
    row(
        "annual_37.47_exact",
        spend=v("labour_reported") + v("annual_drug", "text") * patient_years,
    )
    row(
        "one_extra_medication_day_2024",
        spend=cost + v("annual_drug", "text") / 365 * n("all", "2024"),
    )
    row(
        "three_year_discount_5pct_all_flows",
        sum(
            sum(n(r["group"], y) * rate(r) * event_price(r) for r in events)
            / F("1.05") ** j
            for j, y in enumerate(YEARS)
        ),
        sum(v("service", y) / F("1.05") ** j for j, y in enumerate(YEARS)),
        sum(v("cost", y) / F("1.05") ** j for j, y in enumerate(YEARS)),
    )
    for name, m in SCALES.items():
        if name != "base":
            row("both_benefits_" + name, own * m, service * m)
    for pct in (80, 90):
        m = F(pct, 100)
        row(f"event_effect_{pct}pct", own * m)
        row(
            f"medication_and_benefits_{pct}pct_fixed_labour",
            own * m,
            service * m,
            v("labour_reported") + m * v("medication"),
        )
        row(f"all_flows_{pct}pct", own * m, service * m, cost * m)
    device = sum(n(r["group"]) * rate(r) * F(r["T6_device"]) for r in events)
    rehab = sum(
        n(r["group"]) * rate(r) * F(r["T6_rehab"])
        for r in events
        if r["event"] != "fatal_MI"
    )
    fatal = sum(
        n(r["group"]) * rate(r) * F(r["T6_rehab"])
        for r in events
        if r["event"] == "fatal_MI"
    )
    row("rehab_also_on_fatal_MI", own + fatal)
    row("omit_nonfatal_rehab_proxy", own - rehab)
    row("device_component_half", own - device / 2)
    row("omit_device_component", own - device)
    row("inpatient_only", own - rehab - device)
    thresholds = {
        "both_savings_retained": cost / (service + own),
        "event_effect_retained": (cost - service) / own,
        "device_component_retained": 1 + net / device,
        "rehab_component_retained": 1 + net / rehab,
        "medication_and_benefits_retained_fixed_labour": v("labour_reported")
        / (service + own - v("medication")),
        "annual_medication_per_patient_year": (service + own - v("labour_reported"))
        / patient_years,
    }
    return out, thresholds


def annual():
    rows = []
    for y in YEARS:
        spend = v("cost", y)
        service = v("service", y)
        clinical = sum(n(r["group"], y) * rate(r) * event_price(r) for r in events)
        rows.append(
            {
                "year": y,
                "enrolled": str(n("all", y)),
                "inferred_visits_per_year_from_labour": formatted(
                    v("labour_reported", y)
                    * v("capacity", "annual")
                    / v("salary", "annual")
                    / n("all", y),
                    6,
                ),
                "T3_labour_minus_training": formatted(
                    v("labour", y) - v("training", y)
                ),
                "T9_labour_and_training": str(v("labour_reported", y)),
                "published_table_net": formatted(spend - service - v("event", y)),
                "stated_inputs_net": formatted(spend - service - clinical),
            }
        )
    return rows


def tariff_interval():
    all_prices = []
    for r in events[::2]:
        for k, p in [(r["event"], F(r["T6_inpatient"])), ("device", F(r["T6_device"]))]:
            if p:
                all_prices.append(
                    ((p - CENT / 2) / weights[k], (p + CENT / 2) / weights[k])
                )
    return intersect(all_prices)


def results():
    import witness

    rev = witness.replay()
    table, thresholds = scenarios()
    lo, hi = tariff_interval()
    thresholds.update(
        {
            "T6_common_multiplier_low": lo,
            "T6_common_multiplier_high": hi,
            **rev.pop("thresholds"),
        }
    )
    return {
        "annual.csv": annual(),
        "diagnostics.csv": identified(),
        "scenarios.csv": table,
        "thresholds.csv": [
            {"quantity": k, "value": formatted(x, 9)} for k, x in thresholds.items()
        ],
        **rev,
    }


def write(p, rows):
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--out",
        type=Path,
        help="Write tables to a new directory. Defaults to checking the archived tables.",
    )
    args = p.parse_args()
    results_by_file = results()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
    for name, rows in results_by_file.items():
        if args.out:
            write(args.out / name, rows)
        else:
            check(read(ROOT / "results" / name) == rows, f"Drift in {name}")
    print("Tables verified" if not args.out else "Tables regenerated")
    print("Conditional net EUR", formatted(v("cost") - v("service") - direct()))
    print(
        "Narrative minus table savings EUR",
        formatted(v("text_savings", "text") - v("event") - v("service")),
    )


if __name__ == "__main__":
    main()
