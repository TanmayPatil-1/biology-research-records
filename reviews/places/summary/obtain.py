"""Fetch ordinary public summaries, minimally projected. Cache outside this directory."""

from pathlib import Path
from argparse import ArgumentParser
from urllib.request import urlopen, Request
from urllib.parse import urlencode
import hashlib, csv, concurrent.futures, json, io, time

DATA = {
    "census": "4ai3-zynv 373s-ayzu nw2y-v4gm em5e-5hvn ai6z-tcin cwsq-ngmh",
    "county": "dv4u-3x3q pqpp-u99h duw2-7jbt h3ej-a9ec fu4u-a9bh swc5-untb",
    "places": "q8xq-ygsk q8ig-wwk9 epbn-9bv3 krqc-563j sd8v-uq83 eav7-hnsx",
}


def request(url, dest):
    if not dest.exists():
        for retry in range(3):
            try:
                with urlopen(
                    Request(
                        url, headers={"User-Agent": "PublicHealthDataSummaryReview/1.0"}
                    ),
                    timeout=160,
                ) as res:
                    b = res.read()
                assert b and b"<html" not in b[:300].lower()
                dest.write_bytes(b)
                break
            except OSError as exc:
                if getattr(exc, "code", 0) in (400, 403, 429) or retry == 2:
                    raise
                time.sleep(retry + 2)
    return dest.read_bytes()


def source(arg):
    cache, k, y, did = arg
    schema = "https://data.cdc.gov/api/views/" + did + ".json"
    sk = cache / (did + "_schema.json")
    s = request(schema, sk)
    cols = {x["fieldName"] for x in json.loads(s)["columns"]}
    use = ["year", "stateabbr", "locationname", "data_value"]
    if k == "census":
        use += ["countyname", "countyfips"]
    if len(set(use) - cols):
        return dict(
            level=k,
            release=y,
            dataset=did,
            missing=" ".join(sorted(set(use) - cols)),
            schema=schema,
            schema_sha256=hashlib.sha256(s).hexdigest(),
            file="",
            bytes="",
            sha256="",
            url="",
        )
    if "locationid" in cols:
        use += ["locationid"]
    p = {
        "$select": ",".join(use),
        "$where": "measureid='ACCESS2' AND datavaluetypeid='CrdPrv'",
        "$limit": 110000,
        "$order": "stateabbr,"
        + ("locationid" if "locationid" in cols else "locationname"),
    }
    url = f"https://data.cdc.gov/resource/{did}.csv?" + urlencode(p)
    name = f"{k}{y}.csv"
    b = request(url, cache / name)
    count = len(list(csv.DictReader(io.StringIO(b.decode("utf-8-sig")))))
    print(k, y, count, flush=True)
    assert 0 < count < 110000
    return dict(
        level=k,
        release=y,
        dataset=did,
        missing="",
        schema=schema,
        schema_sha256=hashlib.sha256(s).hexdigest(),
        file=name,
        bytes=len(b),
        sha256=hashlib.sha256(b).hexdigest(),
        url=url,
    )


def write(path, rows):
    with path.open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)


def main():
    ap = ArgumentParser()
    ap.add_argument("--cache", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    for folder in (a.out, a.cache):
        folder.mkdir(exist_ok=True, parents=True)
    tasks = [
        (a.cache, k, y, v)
        for k, src in DATA.items()
        for y, v in enumerate(src.split(), 2020)
    ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(source, tasks))
    write(a.out / "sources.csv", rows)
    for r in rows:
        if r["missing"]:
            print("Missing fields", r["dataset"], r["missing"])


if __name__ == "__main__":
    main()
