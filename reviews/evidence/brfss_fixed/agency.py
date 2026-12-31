"""Check a public age-by-state implementation against the separate raw survey replay."""

from decimal import Decimal as D, ROUND_HALF_UP
import csv, hashlib, io, urllib.request, urllib.parse, argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://data.cdc.gov/resource/hn4x-zwk7.csv?" + urllib.parse.urlencode(
    {
        "$select": "yearstart,locationabbr,locationid,locationdesc,questionid,data_value,sample_size,data_value_footnote,low_confidence_limit,high_confidence_limit,stratificationcategory1,stratification1,stratificationid1",
        "$where": "yearstart in (2024,2025) and questionid='Q036' and age_years is not null",
        "$order": "yearstart,locationabbr,stratificationid1",
        "$limit": 2000,
    }
)
SHA = "42c359638a97a3f0fec1be19dd65454ea9d0ba909bf6cf8ffdf535ff0a5c1c26"
AGES = ["18 - 24", "25 - 34", "35 - 44", "45 - 54", "55 - 64", "65 or older"]


def read_api(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("CDC age endpoint bytes changed, review before use")
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    assert len(rows) == 660
    return [
        dict(
            year=int(r["yearstart"]),
            state=int(r["locationid"]),
            code=r["locationabbr"],
            band=AGES.index(r["stratification1"]),
            n=r["sample_size"],
            percent=r["data_value"],
        )
        for r in rows
        if int(r["locationid"]) <= 56
    ]


def raw_check(records, cache):
    import fixed

    ds = fixed.archives()
    rows = []
    for y in [2024, 2025]:
        d = fixed.read_bmi(cache, y, ds[y], False)
        valid = d[d.bmi.isin([1, 2, 3, 4])].copy()
        valid["positive"] = valid.weight * (valid.bmi == 4)
        g = valid.groupby(["state", "age"])
        n = g.size().to_dict()
        rate = (100 * g.positive.sum() / g.weight.sum()).to_dict()
        expected = {
            (r["state"], r["band"] + 1)
            for r in records
            if r["year"] == y and r["percent"]
        }
        assert set(n) == expected
        gaps = []
        two_step = 0
        for r in records:
            if r["year"] != y or not r["percent"]:
                continue
            k = (r["state"], r["band"] + 1)
            assert n[k] == int(r["n"])
            gap = rate[k] - float(r["percent"])
            gaps.append(gap)
            r["estimated"] = format(rate[k], ".11f")
            two_step += D(r["estimated"]).quantize(
                D(".01"), rounding=ROUND_HALF_UP
            ).quantize(D(".1"), rounding=ROUND_HALF_UP) == D(r["percent"])
        rows.append(
            dict(
                year=y,
                compared_cells=len(gaps),
                exact_counts=len(gaps),
                within_half_unit=sum(abs(x) <= 0.05000001 for x in gaps),
                max_absolute_gap_pp="%.9f" % max(map(abs, gaps)),
                total_valid=len(valid),
                two_stage_matches=two_step,
            )
        )
    return rows


def write(dest, rows):
    with dest.open("w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--local", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--cache", type=Path)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    if args.local:
        raw = args.local.read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=90) as r:
            raw = r.read()
    records = read_api(raw)
    assert len(records) == 612
    write(args.out / "published_age.csv", records)
    write(
        args.out / "source.csv", [dict(retrieved_utc="2026-12-31", sha256=SHA, url=URL)]
    )
    if args.cache:
        rows = raw_check(records, args.cache)
        write(args.out / "check.csv", rows)
        write(
            args.out / "raw_rates.csv",
            [
                dict(
                    year=r["year"],
                    code=r["code"],
                    band=r["band"],
                    estimated=r["estimated"],
                )
                for r in records
                if r.get("estimated")
            ],
        )
        print(rows)


if __name__ == "__main__":
    main()
