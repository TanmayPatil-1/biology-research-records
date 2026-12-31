"""Build the five interactive exhibits offline from reviewed aggregate CSV files."""

import csv, json, hashlib, sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def rows(folder, filename):
    src = ROOT / folder / (filename + ".csv")
    if not src.exists() and folder.startswith("brfss"):
        src = ROOT / "new" / folder / (filename + ".csv")
    with src.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def payload():
    areas = []
    source = "places/summary/results"
    for r in rows(source, "by_name_2025"):
        v = lambda k: Decimal(r[k])
        assert v("midpoint") == v("after") == (v("lower") + v("upper")) / 2
        if int(r["tracts"]) == 1:
            assert r["before"] == "singleton error"
        else:
            assert v("before") in (v("lower"), v("upper"))
            assert v("abs_gap_pp") == abs(v("before") - v("midpoint"))
        areas.append(
            [
                r["county"],
                r["state"],
                r["fips"],
                int(r["tracts"]),
                float(r["lower"]),
                float(r["upper"]),
                None if int(r["tracts"]) == 1 else float(r["before"]),
            ]
        )
    assert sum(r[3] for r in areas) == 78815 and len(areas) == 2950
    assert sum(r[-1] is None for r in areas) == 225
    assert sum(r[-1] is not None and r[4] != r[5] for r in areas) == 1229
    geo = [r for r in rows(source, "disambiguated") if r["release"] == "2025"]
    assert len(geo) == 12
    grades = rows("hearing_severity", "grades")
    src = rows("hearing_severity", "changes")
    selected = {"all": "20", "ge35": "35"}
    observed = []
    contrasts = []
    for r in grades:
        if r["grade"] not in selected:
            continue
        observed.append(
            dict(
                r, cutoff_db=selected[r["grade"]], rate7=r["value7"], rate4=r["value4"]
            )
        )
    for r in src:
        if r["grade"] not in selected:
            continue
        contrasts.append(
            dict(
                r,
                cutoff_db=selected[r["grade"]],
                change7_pp=r["value7"],
                change4_pp=r["value4"],
            )
        )
    assert len(contrasts) == 12 and len(observed) == 36
    caps = [
        r
        for r in rows("hearing_device", "changes")
        if r["rule"] == "strict"
        and (r["screen"].startswith("only_8k_") or r["screen"] == "unchanged")
    ]
    assert len(caps) == 32
    survey = [
        r for r in rows("brfss/age_results", "comparisons") if r["pair"] == "2024-2025"
    ]
    missing = rows("brfss_fixed/results", "summary")
    assert len(survey) == 15 and len(missing) == 3
    hb = [
        r
        for r in rows("hearing_bounds", "bounds")
        if r["target"] in ("complete", "complete_or_partial", "all_mec")
    ]
    assert len(hb) == 18
    costs = {r["scenario"]: r for r in rows("cmm/results", "scenarios")}
    allow = (
        "T5_group_rates_T6_totals",
        "device_component_half",
        "published_table_totals",
        "both_benefits_minus20",
        "omit_nonfatal_rehab_proxy",
        "inpatient_only",
        "T12_printed_totals_T6_prices",
        "exclude_work_days",
    )
    keep = {key: costs[key] for key in allow}
    for r in keep.values():
        net = (
            Decimal(r["direct_cost"])
            - Decimal(r["service_savings"])
            - Decimal(r["event_savings"])
        )
        assert abs(net - Decimal(r["net_cost"])) <= Decimal("0.01")
    pairdata = rows("brfss_pairs", "comparison")
    versions = rows("brfss_benchmarks", "headlines")
    names = {r["field"]: r["measure"] for r in versions}
    fields = [
        "CHCKDNY2",
        "MEDCOST1",
        "GENHLTH",
        "ADDEPEV3",
        "HAVARTH4",
        "CHCCOPD3",
        "EXERANY2",
        "MENTHLTH",
        "PHYSHLTH",
    ]
    assert len(versions) == 45 and len(pairdata) == 42 and set(fields) == set(names)
    assert (
        sum(
            (float(z[g]) > float(z["headline"])) != (float(z[g]) > float(z["pool"]))
            for z in versions
            for g in ["male", "female"]
        )
        == 8
    )
    for row in pairdata:
        v = float(row["valid_m"])
        assert (
            abs(v * float(row["rate"]) / 100 - float(row["pct_times_valid_m"])) < 1e-6
        )
        assert int(row["valid_fits"]) == (
            float(row["n_low_m"]) <= v <= float(row["n_high_m"])
        )
    return dict(
        checks=pairdata,
        pageNo={r["field"]: r["page_rate"] for r in rows("brfss_pairs", "figures")},
        versions=versions,
        benchLabels={k: names[k] for k in fields},
        areas=areas,
        geo=geo,
        observed=observed,
        contrasts=contrasts,
        bounds=hb,
        costs=keep,
        caps=caps,
        survey=survey,
        missing=missing,
    )


def build():
    text = (HERE / "template.html").read_text(encoding="utf-8")
    assert text.count("_INSERT_JSON_") == 1
    return text.replace(
        "_INSERT_JSON_",
        json.dumps(payload(), ensure_ascii=True, separators=(",", ":")).replace(
            "<", r"\u003c"
        ),
    ).encode("utf-8")


if __name__ == "__main__":
    result = build()
    target = ROOT / "Research_explorer.html"
    if sys.argv[1:] == ["--check"]:
        if target.read_bytes() != result:
            raise SystemExit("Aggregate inputs and saved explorer differ")
        print("Matched interactive report", hashlib.sha256(result).hexdigest())
    elif len(sys.argv) <= 2:
        dest = Path(sys.argv[1]) if len(sys.argv) > 1 else target
        dest.write_bytes(result)
        print("Built", dest.name, hashlib.sha256(result).hexdigest())
    else:
        raise SystemExit("Usage: python make.py [--check | output.html]")
