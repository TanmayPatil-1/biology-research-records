"""One nonunique precision witness, calibrated retrospectively. No workbook assumed."""

from __future__ import annotations
from fractions import Fraction as F
from math import ceil, floor
from audit import (
    CENT,
    HALF,
    YEARS,
    PERIODS,
    GROUPS,
    SCALES,
    REPRICE,
    events,
    services,
    weights,
    bases,
    v,
    rate,
    incidence_pattern,
    key,
    service_rate,
    check,
    rounds,
    formatted,
    intersect,
)

GRID = F("7.5")
BASE = bases["2020_02"]
CAP = v("capacity", "annual")
SALARY = v("salary", "annual")
TRAIN = v("training_rate", "text")
DRUG = F(".77") * 365 / GRID
GROWTH = {y: F("1.01") ** i for i, y in enumerate(YEARS)}
UPTAKE = {y: GROWTH[y] * v("uptake_pct", y) / 100 for y in YEARS}
UPTAKE["total"] = sum(UPTAKE.values())


def charge(r):
    return (
        BASE
        / GRID
        * (weights[r["event"]] + (weights["device"] if r["event"] == "HF" else 0))
    )


def followup(r):
    return F(0) if r["event"] == "fatal_MI" else F(r["T6_rehab"])


def charge_pattern(r):
    return BASE / GRID * weights["fatal_MI"] if r["event"] in REPRICE else charge(r)


def followup_pattern(r):
    return F(0) if r["event"] in REPRICE else followup(r)


def price_pattern(r):
    return charge_pattern(r) + followup_pattern(r)


def bound(target, factor):
    return ((target - HALF) / factor, (target + HALF) / factor)


def calibrate():
    # This is a retrospective constraint check. The two patterns, grid and
    # tie-breakers were chosen after seeing all results. No independence claim.
    limits = {k: [] for k in ("all", *GROUPS)}
    for y in YEARS[:2]:
        for g in limits:
            limits[g].extend(
                [
                    bound(v(g + "_eligible", y), GROWTH[y]),
                    bound(v(g + "_enrolled", y), UPTAKE[y]),
                ]
            )
        for tag, unit in [
            ("labour_reported", 2 * SALARY / CAP),
            ("medication", DRUG),
            ("cost", 2 * SALARY / CAP + DRUG),
        ]:
            limits["all"].append(bound(v(tag, y), UPTAKE[y] * unit))
        for r in events:
            limits[r["group"]].append(
                bound(
                    F(r["T11_" + y]),
                    UPTAKE[y] * incidence_pattern(r) * price_pattern(r),
                )
            )
    d0, d1 = intersect(limits["D"])
    c0, c1 = intersect(limits["C"])
    t0, t1 = intersect(limits["all"])
    # Project the rectangle intersected with the strip t0 < D+C < t1.
    d0, d1 = max(d0, t0 - c1), min(d1, t1 - c0)
    c0, c1 = max(c0, t0 - d1), min(c1, t1 - d0)
    t0, t1 = max(t0, d0 + c0), min(t1, d1 + c1)
    d = ceil(d0 * 100) * CENT
    c = floor(min(t1 - d, c1) * 100) * CENT
    check(
        d0 <= d < d1 and c0 <= c < c1 and t0 <= d + c < t1,
        "No feasible selected counts",
    )
    bounds = {"D": (d0, d1), "C": (c0, c1), "all": (t0, t1)}
    counts = {"D": d, "C": c, "all": d + c}
    params = [
        {
            "parameter": "eligible_" + k,
            "lower": formatted(b[0], 9),
            "upper": formatted(b[1], 9),
            "chosen": formatted(counts[k], 9),
        }
        for k, b in bounds.items()
    ]
    unit = {}
    for r in services:
        x = F(r["T4_price"])
        limits = [(x - CENT / 2, x + CENT / 2)]
        for y in YEARS[:2]:
            limits.append(
                bound(F(r["T10_" + y]), 2 * service_rate(r) * UPTAKE[y] * (d + c))
            )
        low, high = intersect(limits)
        a = ceil(low * GRID * 100)
        b = ceil(high * GRID * 100) - 1
        check(a <= b, "No grid price")
        price = F((a + b) // 2, 100) / GRID
        unit[r["service"]] = price
        params.append(
            {
                "parameter": "service_EUR_" + r["service"],
                "lower": formatted(low, 9),
                "upper": formatted(high, 9),
                "chosen": formatted(price, 9),
            }
        )
    return counts, unit, params, bounds


def withheld(bounds):
    # Test the 2024 and three-year T11 and T12 group cells over the full
    # admissible count intervals. No selected-point precision is needed.
    rows = []
    for r in events:
        for y in ("2024", "total"):
            for tab, price in [("T11", price_pattern(r)), ("T12", 1)]:
                k = UPTAKE[y] * incidence_pattern(r) * price
                lo, hi = [x * k for x in bounds[r["group"]]]
                published = F(r[tab + "_" + y])
                rows.append(
                    {
                        "table": tab,
                        "group": key(r),
                        "period": y,
                        "printed": str(published),
                        "low": formatted(lo, 8),
                        "high": formatted(hi, 8),
                        "forced_given_assumptions": str(
                            lo >= published - HALF and hi <= published + HALF
                        ),
                    }
                )
    return rows


def replay(perturb=False):
    counts, units, params, bounds = calibrate()
    if perturb:
        counts["D"] += F("0.002")
        counts["all"] += F("0.002")
    rows = []

    def record(tab, item, period, value, published, digits=0):
        if not (perturb and (tab, item, period) == (13, "net", "base")):
            check(
                rounds(value, published, digits),
                f"{tab} {item} {period} {value} versus {published}",
            )
        rows.append(
            {
                "table": str(tab),
                "item": item,
                "period": period,
                "printed": formatted(published, digits),
                "unrounded_or_grid_value": formatted(value, 9),
                "rounded": formatted(value, digits),
                "absolute_residual": formatted(abs(value - F(published)), 9),
            }
        )

    check(
        rounds(DRUG, v("annual_drug", "text"), 2)
        and rounds(DRUG / 365, v("daily_drug", "text"), 2),
        "Medication precision",
    )
    for r in services:
        check(rounds(units[r["service"]], r["T4_price"], 2), "Table 4")
    for r in events:
        for actual, label in [
            (weights[r["event"]] * BASE / GRID, "T6_inpatient"),
            (charge(r) + followup(r), "T6_total"),
        ]:
            check(rounds(actual, r[label], 2), label)
        if r["event"] == "HF":
            check(rounds(weights["device"] * BASE / GRID, r["T6_device"], 2), "Device")
        for tag, m in SCALES.items():
            check(rounds(rate(r) * m, r["T8_" + tag], 5), "Table 8 absolute risk")
    previous = 0
    for y in PERIODS:
        people = {g: q * UPTAKE[y] for g, q in counts.items()}
        staff = people["all"] * 2 / CAP
        if y != "total":
            for g, q in counts.items():
                record(2, g + "_eligible", y, q * GROWTH[y], v(g + "_eligible", y))
                record(2, g + "_enrolled", y, people[g], v(g + "_enrolled", y))
            train = (staff - previous) * TRAIN
            previous = staff
            record(3, "pharmacists", y, staff, v("pharmacists", y))
            for tag, x in [("training", train), ("labour", staff * SALARY + train)]:
                record(3, tag, y, F(formatted(x * GRID, 0)) / GRID, v(tag, y), 2)
        cost = staff * SALARY + people["all"] * DRUG
        for tag, x in [
            ("labour_reported", staff * SALARY),
            ("medication", people["all"] * DRUG),
            ("cost", cost),
        ]:
            record(9, tag, y, x, v(tag, y))
        services_total = 0
        for r in services:
            val = people["all"] * 2 * service_rate(r) * units[r["service"]]
            record(10, r["service"], y, val, F(r["T10_" + y]))
            services_total += val
        record(10, "all", y, services_total, v("service", y))
        event_eur = event_count = 0
        for r in events:
            quantity = people[r["group"]] * incidence_pattern(r)
            euros = quantity * price_pattern(r)
            record(11, key(r), y, euros, F(r["T11_" + y]))
            record(12, key(r), y, quantity, F(r["T12_" + y]))
            event_eur += euros
            event_count += quantity
        record(11, "all", y, event_eur, v("event", y))
        record(12, "all", y, event_count, v("events", y))
    for tag, m in SCALES.items():
        net = cost - m * (services_total + event_eur)
        record(13, "net", tag, net, v("net", tag))
        record(
            13,
            "per_patient",
            tag,
            net / people["all"],
            v("per_patient", tag),
            2 if tag == "base" else 0,
        )
    if perturb:
        return rows
    # An observationally indistinguishable variant through Table 12.
    variant = replay(perturb=True)
    differences = [
        (x, y) for x, y in zip(rows, variant) if x["rounded"] != y["rounded"]
    ]
    check(
        len(differences) == 1 and differences[0][1]["rounded"] == "92868",
        "Rounding control",
    )
    controls = [
        {
            "eligible_D": formatted(counts["D"] + delta, 3),
            "eligible_C": formatted(counts["C"], 3),
            "base_net": r["unrounded_or_grid_value"],
            "rounded": r["rounded"],
            "other_188_cells_agree": "True",
        }
        for delta, r in zip([0, F(".002")], differences[0])
    ]
    # A separate stress test varies only tariff-weighted components. The
    # official series is not a forecast or a full rebasing of all inputs.
    prices = []
    thresholds = {}
    for mode, rt, tariff, fixed in [
        ("replication", incidence_pattern, charge_pattern, followup_pattern),
        ("stated", rate, charge, followup),
    ]:
        total_charge = sum(people[r["group"]] * rt(r) * tariff(r) for r in events)
        fixed_charges = sum(people[r["group"]] * rt(r) * fixed(r) for r in events)
        thresholds[mode + "_tariff_factor_at_break_even"] = (
            cost - services_total - fixed_charges
        ) / total_charge
        for year, base in list(bases.items())[1:]:
            variable = base / BASE * total_charge
            prices.append(
                {
                    "model": mode,
                    "base_source": year,
                    "HRK_base": formatted(base),
                    "fixed_costs_less_service": formatted(cost - services_total),
                    "tariff_part": formatted(variable),
                    "rehab_part": formatted(fixed_charges),
                    "net_cost": formatted(
                        cost - services_total - variable - fixed_charges
                    ),
                }
            )
    return {
        "rounding_control.csv": controls,
        "calibration.csv": params,
        "witness.csv": rows,
        "late_cells.csv": withheld(bounds),
        "tariff_stress.csv": prices,
        "thresholds": thresholds,
    }
