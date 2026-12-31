"""Offline replay of a 2025 FDA cohort and three separately dated VA records."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from datetime import date
from pathlib import Path
import re
from statistics import median

ROOT = Path(__file__).resolve().parent
EV = ROOT / "evidence"
MISSING = "No decision in archive"
NOT = "Not Added"
PA = "Added with prior authorization"
UNRESTRICTED = "Added without prior authorization"
CFU = "Criteria for use"
CONTROL = "Single component only"
GAP = "2025-09"
CUTOFF = "2026-10"
QLEX = "PEMBROLIZUMAB/BERAHYALURONIDASE ALFA-PMPH"
QLEX_SHORT = "PEMBROLIZUM/BERAHYALURONIDASE ALFA-PMPH"
QUALIFIED = {"Brinsupri", "Imaavy", "Rhapsido"}


def read(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, records):
    path = Path(path)
    path.parent.mkdir(exist_ok=True, parents=True)
    rows = list(records)
    if not rows:
        raise ValueError(f"Empty table {path}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def month_index(iso):
    return 12 * int(iso[:4]) + int(iso[5:7])


def compact(s):
    return re.sub("[^A-Z0-9]", "", s.upper())


def ingredients(inn):
    return inn.upper().replace(" AND ", "/")


def fda_ingredients(active):
    # Compare the novel list's named active moieties to the Products file's salts.
    return "/".join(
        re.sub(
            r" (ADIPATE|HYDROCHLORIDE|MESYLATE|POTASSIUM|SODIUM|TOSYLATE)$",
            "",
            s.strip().upper(),
        )
        for s in active.split(";")
    )


def fda_form(raw, brand):
    if raw == "VIAL;SINGLE-DOSE" and brand == "Emrelis":
        # 761384s000 label, page 1 explicitly describes an IV injection.
        return "injection"
    if raw in {
        "INJECTABLE; IV (INFUSION)",
        "POWDER;INTRAVENOUS",
        "SOLUTION;SUBCUTANEOUS",
        "INJECTABLE;INTRAVENOUS",
        "INJECTABLE;INJECTION",
        "INJECTION;SOLUTION",
        "INJECTABLE;SUBCUTANEOUS",
        "SOLUTION; INJECTION",
        "INJECTION",
    }:
        return "injection"
    return {
        "CAPSULE;ORAL": "capsule",
        "TABLET;ORAL": "tablet",
        "TABLET, FOR SUSPENSION;ORAL": "suspension tablet",
        "CAPSULE, TABLET;ORAL": "co-pack",
        "SOLUTION/DROPS;OPHTHALMIC": "eye drops",
        "CREAM;TOPICAL": "cream",
        "POWDER;ORAL": "oral powder",
        "FOR SOLUTION;ORAL": "oral preparation for solution",
        "FOR SUSPENSION;ORAL": "oral preparation for suspension",
        "SPRAY;NASAL": "nasal spray",
    }[raw]


def va_form(text):
    # Dosage form categories only. No inference of device or injection route.
    for pat, label in [
        (r"\b(?:CO-PACK )?KIT\b", "co-pack"),
        (r"\bTAB,SUSP,ORAL\b", "suspension tablet"),
        (r"\bTAB(?:,ORAL)?(?:,UD)?$", "tablet"),
        (r"\bCAP(?:,ORAL|,UD)?(?: DOSE PACK)?$", "capsule"),
        (r"\bSOLN,OPH\b", "eye drops"),
        (r"\bSOLN,SPRAY,NASAL\b", "nasal spray"),
        (r"\bCREAM,TOP\b", "cream"),
        (r"\b(?:PWDR|POWDER),ORAL\b", "oral powder"),
        (r"\bPWDR,RENST-ORAL\b", "oral preparation for solution"),
        (r"\bGRNL,RCNST-ORAL\b", "oral preparation for suspension"),
        (r"\b(?:INJ|AUTOINJECTOR)\b", "injection"),
    ]:
        if re.search(pat, text.strip().upper()):
            return label
    return "unknown"


def classify(inn, forms, generic, description, workbook):
    key = ingredients(inn)
    found = generic.upper().strip()
    if (
        workbook in {"products", "ndc"}
        and found == QLEX_SHORT
        and all(i in description.upper() for i in QLEX.split("/"))
    ):
        found = QLEX
    if found != key:
        return "single component" if found in key.split("/") else "other name"
    if va_form(description) not in forms:
        return "different or unknown form"
    return "match"


def timing(added, issue):
    if not added or not issue:
        return ""
    if added[:7] < issue:
        return "earlier month"
    if added[:7] > issue:
        return "later month"
    return "same month"


def reconstruct(ev=EV):
    cohort = read(ev / "fda_novel.csv")
    products = read(ev / "fda_products.csv")
    mentions = read(ev / "newsletter_lines.csv")
    candidates = read(ev / "va_candidates.csv")
    issues = {r["issue"] for r in read(ev / "issues.csv")}
    records = []
    decisions = []
    for row in cohort:
        brand = row["brand"]
        approval = row["approval"]
        key = ingredients(row["ingredients"])
        fda = [x for x in products if x["brand"] == brand]
        if not fda or min(x["original_date"] for x in fda) != approval:
            raise ValueError(f"FDA date mismatch {brand}")
        if any(fda_ingredients(x["active"]) != key for x in fda):
            raise ValueError(f"FDA ingredient mismatch {brand}")
        eligible = [x for x in fda if x["original_date"] == approval]
        forms = {fda_form(x["form"], brand) for x in eligible}
        actions = sorted(
            (
                x
                for x in mentions
                if x["brand"] == brand
                and x["role"] in {NOT, PA, UNRESTRICTED, "Removed"}
            ),
            key=lambda x: x["issue"],
        )
        issue = actions[0]["issue"] if actions else ""
        action = actions[0]["role"] if actions else MISSING
        lag = month_index(issue) - month_index(approval) if issue else ""
        if issue and (issue not in issues or lag < 0):
            raise ValueError(f"Date mismatch {brand}")
        relevant = []
        for x in candidates:
            if x["brand"] != brand:
                continue
            decision = classify(
                row["ingredients"], forms, x["generic"], x["description"], x["workbook"]
            )
            decisions.append(
                {**x, "form_group": va_form(x["description"]), "comparison": decision}
            )
            if decision == "match":
                relevant.append(x)
        rows = [x for x in relevant if x["workbook"] == "products"]
        active = [x for x in rows if x["status"] == "ACTIVE"]
        roster = [x for x in relevant if x["workbook"] == "formulary"]
        changes = [x for x in relevant if x["workbook"] == "changes"]
        nf = sorted({x["nf"] for x in active})
        if nf and nf != ["Y" if roster else "N"]:
            raise ValueError(f"Conflicting VA fields {brand}")
        earliest = min((x["add"] for x in rows), default="")
        current = min((x["add"] for x in active), default="")
        days = (
            (date.fromisoformat(current) - date.fromisoformat(approval)).days
            if current
            else ""
        )
        if earliest and (earliest < approval or current[:7] > CUTOFF):
            raise ValueError(f"PPS chronology {brand}")
        records.append(
            {
                **row,
                "forms": "|".join(sorted(forms)),
                "newsletter_action": action,
                "first_issue": issue,
                "lag_months": lag,
                "action_count": len(actions),
                "active_rows": len(active),
                "nf_indicator": "|".join(nf),
                "earliest_active_pps": current,
                "days_to_active_row_add": days,
                "active_vs_issue": timing(current, issue),
                "earliest_any_pps": earliest,
                "any_vs_issue": timing(earliest, issue),
                "formulary_rows": "|".join(x["row"] for x in roster),
                "restriction": "|".join(x["restriction"] for x in roster),
                "changes_rows": len(changes),
            }
        )
    return records, decisions


def compare_muse(records, ev=EV):
    reference = read(ev / "muse_reference.csv")
    index = {r["drug"].rsplit(" (", 1)[0].strip().lower(): r for r in reference}
    if len(reference) != len(index) or len(records) != len(index):
        raise ValueError("Cohort size differs")
    for r in records:
        m = index[r["brand"].lower()]
        drug = (
            r["brand"]
            + " ("
            + (
                "no brand"
                if r["brand"] == r["ingredients"]
                else ingredients(r["ingredients"]).lower()
            )
            + ")"
        )
        observed = (
            drug,
            r["approval"],
            r["newsletter_action"],
            r["first_issue"],
            str(r["lag_months"]),
        )
        expected = tuple(
            m[k]
            for k in (
                "drug",
                "fda_approval",
                "va_decision_by_2026_10",
                "newsletter_month",
                "lag_months",
            )
        )
        if observed != expected:
            raise ValueError(f"Muse comparison differs {observed} vs {expected}")
    return len(reference)


def bounds(records):
    # Hypothetical gap entries have no joint capacity constraint. Each eligible
    # row can separately contribute 0 or 1. No other unlisted month is posited.
    at_risk = [
        r for r in records if month_index(CUTOFF) - month_index(r["approval"]) >= 12
    ]
    known = [r for r in at_risk if r["first_issue"] and r["lag_months"] <= 12]
    early = [r for r in known if r["lag_months"] < 12]
    scenarios = []
    for name, same, repeat, pps in [
        ("archive only", False, False, False),
        ("unlisted only, no same month", False, False, False),
        ("unlisted only, same month allowed", True, False, False),
        ("earlier actions allowed, no same month", False, True, False),
        ("same month and earlier actions", True, True, False),
        ("retained PPS prerequisite (illustrative)", True, True, True),
    ]:
        extra = []
        if name != "archive only":
            for r in at_risk:
                if r in known or (r["first_issue"] and not repeat):
                    continue
                age = month_index(GAP) - month_index(r["approval"])
                if not (0 if same else 1) <= age <= 12:
                    continue
                if pps and (
                    not r["earliest_any_pps"] or r["earliest_any_pps"][:7] > GAP
                ):
                    continue
                extra.append(r)
        scenarios.append(
            {
                "scenario": name,
                "denominator": len(at_risk),
                "month_min": len(known),
                "month_max": len(known) + len(extra),
                "day_min_if_inside_issue_month": len(early),
                "day_max_if_inside_issue_month": len(known) + len(extra),
                "extra_unlisted": sum(not r["first_issue"] for r in extra),
                "extra_late": sum(bool(r["first_issue"]) for r in extra),
                "extra_names": "|".join(r["brand"] for r in extra),
            }
        )
    return scenarios


def trade_key(brand):
    # Catalog trade names drop 'Co-Pack' or append a device descriptor.
    return compact(re.sub(r" (AUTOINJECTOR|PEN|CO-PACK)$", "", brand.upper()))


def crosscheck_ndc(records, decisions, ev=EV):
    # The NDC file is a DIFFERENT November snapshot. No imputation to October.
    rows = []
    index = {r["brand"]: r for r in records}
    oct_active = {
        (r["brand"], r["description"]): r
        for r in decisions
        if r["workbook"] == "products"
        and r["comparison"] == "match"
        and r["status"] == "ACTIVE"
    }
    for x in read(ev / "ndc_candidates.csv"):
        r = index[x["brand"]]
        forms = set(r["forms"].split("|"))
        result = classify(
            r["ingredients"], forms, x["generic"], x["description"], "ndc"
        )
        if result == "match" and trade_key(x["trade"]) != trade_key(x["brand"]):
            raise ValueError(f"NDC trade-name mismatch {x['ndc']}")
        if result == "match" and va_form(x["form"]) not in forms:
            raise ValueError(f"NDC dosage mismatch {x['ndc']}")
        if result == "match" and (x["product_inactivated"] or x["code_inactivated"]):
            result = "dated inactivation"
        previous = oct_active.get((r["brand"], x["description"]))
        if previous and previous["nf"] != x["nf"]:
            raise ValueError(f"Indicator changed {x['ndc']}")
        rows.append(
            {
                **x,
                "comparison": result,
                "october_active_row": previous["row"] if previous else "",
            }
        )
    linked = {
        x["october_active_row"]
        for x in rows
        if x["comparison"] == "match" and x["october_active_row"]
    }
    if linked != {r["row"] for r in oct_active.values()}:
        raise ValueError("Missing October product linkage")
    return rows


def overview(records, ndc):
    def summarize(name, group):
        matched = [r for r in group if r["active_rows"]]
        days = [r["days_to_active_row_add"] for r in matched]
        brands = {r["brand"] for r in group}
        followup = [
            r for r in ndc if r["comparison"] == "match" and r["brand"] in brands
        ]
        return {
            "group": name,
            "products": len(group),
            "active_match": len(matched),
            "active_rows": sum(r["active_rows"] for r in matched),
            "nf_y": sum(r["nf_indicator"] == "Y" for r in group),
            "nf_n": sum(r["nf_indicator"] == "N" for r in group),
            "formulary_match": sum(bool(r["formulary_rows"]) for r in group),
            "median_days_to_active_row_add_if_matched": median(days) if days else "",
            "range_days": f"{min(days)}-{max(days)}" if days else "",
            "active_add_within_30_days": sum(0 <= x <= 30 for x in days),
            "november_ndc_products": len({x["brand"] for x in followup}),
            "november_ndc_codes": len({x["ndc"] for x in followup}),
        }

    return [
        summarize(k, [r for r in records if r["newsletter_action"] == k])
        for k in [PA, NOT, UNRESTRICTED, MISSING]
    ] + [summarize("All", records)]


def outputs(ev=EV):
    records, decisions = reconstruct(ev)
    n = compare_muse(records, ev)
    issues = read(ev / "issues.csv")
    late = sum(r["created"][:7] > r["issue"] for r in issues)
    decided = [r for r in records if r["first_issue"]]

    def med(rows):
        return median(r["lag_months"] for r in rows)

    print(
        f"{n} FDA approvals compared to Muse. All names, approval dates, actions, issue months and month differences agree."
    )
    print(
        f"{len(issues)} issues. {late} PDFs with creation metadata later than the label month."
    )
    print(
        f'{len(decided)} actions. Median month difference {med(decided)}. Excluding Qlex {med([r for r in decided if r["brand"]!="Keytruda Qlex"])}. Excluding three indication-qualified entries {med([r for r in decided if r["brand"]not in QUALIFIED])}.'
    )
    print(
        "PPS add vs issue using active rows",
        dict(Counter(r["active_vs_issue"] for r in decided)),
    )
    print(
        "PPS add vs issue using all retained rows",
        dict(Counter(r["any_vs_issue"] for r in decided)),
    )
    ndc = crosscheck_ndc(records, decisions, ev)
    return {
        "cohort.csv": records,
        "va_matches.csv": decisions,
        "scenarios.csv": bounds(records),
        "summary.csv": overview(records, ndc),
        "ndc_matches.csv": ndc,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        help="Write regenerated tables to a new output directory. Otherwise check archived tables.",
    )
    args = parser.parse_args()
    data = outputs()
    if args.out:
        args.out.mkdir(exist_ok=False, parents=True)
    for filename, rows in data.items():
        if args.out:
            write(args.out / filename, rows)
        elif read(ROOT / filename) != [
            {k: str(v) for k, v in row.items()} for row in rows
        ]:
            raise ValueError(f"Output drift {filename}")
    print("Tables written." if args.out else "Five derived tables verified.")


if __name__ == "__main__":
    main()
