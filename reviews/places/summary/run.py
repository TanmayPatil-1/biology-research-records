"""Run actual area statistics on every historical ACCESS2 county name and FIPS group."""

from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from argparse import ArgumentParser
from decimal import Decimal
from statistics import StatisticsError
import csv, sys, json
from obtain import write

ROOT = Path(__file__).resolve().parent
SRC_SHA = "082dba116c7a5170dd77e9dbe375038fd981b2341e959b746a079c1388d66f5c"


def num(x):
    a = Decimal(str(x)) * 100
    b = int(a.to_integral_value())
    if abs(a - b) > Decimal("0.000001"):
        raise ValueError("precision")
    return b


def evaluate(fn, records, patched):
    vals = sorted(num(r["data_value"]) for r in records if r["data_value"] != "")
    n = len(vals)
    low = vals[(n - 1) // 2] if n else 0
    high = vals[n // 2] if n else 0
    computed = (low + high) // 2
    assert (low + high) % 2 == 0
    try:
        raw = fn(records)
    except StatisticsError:
        assert not patched and n == 1
        return dict(
            n=n,
            status="singleton_error",
            low=low,
            high=high,
            exact=computed,
            reported=None,
            abs_gap=None,
            quartile_outside=None,
        )
    if not n:
        assert "error" in raw
        return dict(
            n=n,
            status="empty",
            low=None,
            high=None,
            exact=None,
            reported=None,
            abs_gap=None,
            quartile_outside=None,
        )
    assert raw["count"] == n
    v = num(raw["median"]["value"])
    out = num(raw["q1"]) < vals[0] or num(raw["q3"]) > vals[-1]
    if patched:
        assert v == computed, (n, low, high, v)
        if low != high:
            assert raw["median"]["location"] is None
            assert [num(r["value"]) for r in raw["median"]["middle_observations"]] == [
                low,
                high,
            ]
        else:
            assert raw["median"]["location"]
    else:
        assert v in (low, high)
        assert abs(computed - v) == (high - low) // 2
    return dict(
        n=n,
        status="ok",
        low=low,
        high=high,
        exact=computed,
        reported=v,
        abs_gap=abs(computed - v),
        quartile_outside=int(out),
    )


def get_grouped(rows, level):
    buckets = defaultdict(list)
    for r in rows:
        if r["stateabbr"] == "US":
            continue
        key = r[level] if level in ("countyname", "countyfips") else ""
        buckets[(r["stateabbr"], key)].append(r)
    return buckets


def analyze(cache, project, out, patched=False):
    sys.path.insert(0, str(project.resolve() / "src"))
    from places import utils

    assert Path(utils.__file__).resolve() == project.resolve() / "src/places/utils.py"
    if not patched:
        assert sha256(Path(utils.__file__).read_bytes()).hexdigest() == SRC_SHA
    results = []
    details = []
    examples = []
    for ref in csv.DictReader((ROOT / "sources.csv").open()):
        level = ref["level"]
        year = int(ref["release"])
        if ref["missing"]:
            raise ValueError(ref)
        src = cache / ref["file"]
        assert sha256(src.read_bytes()).hexdigest() == ref["sha256"], src.name
        cols = {
            i["fieldName"]
            for i in json.loads(
                (cache / (ref["dataset"] + "_schema.json")).read_bytes()
            )["columns"]
        }
        assert {
            "locationname",
            "data_value",
            "low_confidence_limit",
            "high_confidence_limit",
            "totalpopulation",
        } <= cols
        with src.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        assert len(rows) < 110000 and set(r["year"] for r in rows) == {str(year - 2)}
        release = utils.get_release_for_year("ACCESS2", str(year - 2))
        assert release == "places_release_" + str(year) and ref[
            "dataset"
        ] in utils.get_endpoint_for_geo(level, release)
        if level == "census":
            assert len(rows) == len(set(r["locationid"] for r in rows))
            assert all(
                r["locationid"].startswith(r["countyfips"])
                and len(r["countyfips"]) == 5
                for r in rows
            )
        for col in (["countyname", "countyfips"] if level == "census" else ["state"]):
            grouped = get_grouped(rows, col)
            lst = []
            base = dict(level=level, grouping=col, release=year)
            for (state, name), rs in sorted(grouped.items()):
                codes = sorted(set(r.get("countyfips", "") for r in rs))
                data = evaluate(utils.compute_summary_stats, rs, patched)
                record = dict(
                    **base,
                    state=state,
                    key=name,
                    county_codes="|".join(codes),
                    pooled=int(len(codes) > 1),
                    **data
                )
                lst.append(record)
            details += lst
            done = [r for r in lst if r["status"] == "ok"]
            ok = [r for r in done if r["abs_gap"]]
            largest = sorted(done, key=lambda r: -r["abs_gap"])[0]
            examples.append(largest)
            record = dict(
                **base,
                groups=len(lst),
                valid=sum(i["n"] for i in lst),
                pooled=sum(i["pooled"] for i in lst),
                no_values=sum(i["n"] == 0 for i in lst),
                singleton_n=sum(i["n"] == 1 for i in lst),
                singleton_errors=sum(i["status"] == "singleton_error" for i in lst),
                returned=len(done),
                even_n=sum(i["n"] % 2 == 0 for i in done),
                different=len(ok),
                diff_nonpooled=sum(1 - i["pooled"] for i in ok),
                gt_0_1=sum(i["abs_gap"] > 10 for i in ok),
                ge_0_5=sum(i["abs_gap"] >= 50 for i in ok),
                ge_1=sum(i["abs_gap"] >= 100 for i in ok),
                max_pp=largest["abs_gap"] / 100,
                quartile_outside=sum(i["quartile_outside"] for i in done)
            )
            results.append(record)
            print(
                year,
                level,
                col,
                record["groups"],
                record["different"],
                record["singleton_errors"],
                record["max_pp"],
                flush=True,
            )
    out.mkdir(exist_ok=True, parents=True)
    write(out / "overall.csv", results)
    write(out / "examples.csv", examples)
    write(out / "groups_centi_pp.csv", details)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    for k in ("cache", "out", "project"):
        p.add_argument("--" + k, type=Path, required=True)
    p.add_argument("--patched", action="store_true")
    a = p.parse_args()
    analyze(a.cache, a.project, a.out, a.patched)
