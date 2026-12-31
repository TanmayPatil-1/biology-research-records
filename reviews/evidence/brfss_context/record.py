"""Provenance receipts for primary evidence consulted in the review."""

import argparse, datetime, hashlib
from pathlib import Path
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
from bibliog import save

sources = [
    (
        "2013 national reweighting",
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC5109644.1/PMC5109644.1.xml",
    ),
    (
        "2017-2021 pooling and medians",
        "https://www.cdc.gov/mmwr/volumes/72/wr/mm7245a1.htm",
    ),
    (
        "BRFSS 2019-2023 cholesterol trend",
        "https://www.cdc.gov/pcd/issues/2026/25_0214.htm",
    ),
    (
        "AHR missing-state notice",
        "https://www.americashealthrankings.org/about/methodology/measures-selection-and-changes",
    ),
    (
        "CDC obesity methods",
        "https://www.cdc.gov/dnpao-data-trends-maps/database/definitions.html",
    ),
    (
        "CDC limitations",
        "https://www.cdc.gov/dnpao-data-trends-maps/database/limitations-risks.html",
    ),
]
sources += [
    (f"{kind} {y}", f"https://www.cdc.gov/brfss/annual_data/{y}/pdf/{kind}_{y}-508.pdf")
    for y in (2024, 2025)
    for kind in ("Compare", "Overview")
]


def pull(pair):
    label, u = pair
    with urlopen(u, timeout=14) as f:
        b = f.read()
    print(label, len(b), flush=True)
    return (
        label,
        datetime.datetime.now(datetime.timezone.utc).date(),
        u,
        hashlib.sha256(b).hexdigest(),
        len(b),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    out = p.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(3) as a:
        rows = list(a.map(pull, sources))
    save(
        out / "primary.csv",
        ["reference", "retrieved_utc", "url", "sha256", "bytes"],
        rows,
    )
