"""Repeat the bibliography screen. The live indexes can change. Save only keys and search tags."""

import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.request import urlopen

from verify import read, check

KEYWORDS = re.compile(
    r"PTA4|35\s?dB|trend.? in .*hearing|(?:no.?response|unmeasurable|incomplete|missing|absent|complete.case).{0,24}(?:hearing|audiometric|threshold|audiogram)|(?:audiometric|threshold|audiogram).{0,24}(?:no.?response|unmeasurable|incomplete|missing|absent)|(?:hearing|threshold).{0,48}trend",
    re.I,
)
INCLUDE = {"citmo", "obroad", "qdt", "ceiling", "range", "q666"}


def records(cache):
    registry = {}
    for q in read("queries.csv"):
        tag = q["id"]
        if cache is not None:
            blob = (cache / (tag + ".json")).read_bytes()
        else:
            check(
                q["url"].startswith(
                    (
                        "https://www.ebi.ac.uk/europepmc/",
                        "https://api.openalex.org/works?",
                    )
                ),
                "Unrecognized source",
            )
            with urlopen(q["url"], timeout=60) as response:
                blob = response.read()
        data = json.loads(blob)
        if q["index"] == "OpenAlex":
            rows = data["results"]
            total = data["meta"]["count"]
        else:
            rows = data["resultList"]["result"]
            total = data["hitCount"]
        print(
            tag,
            len(rows),
            "returned of",
            total,
            (
                "digest unchanged"
                if sha256(blob).hexdigest() == q["sha256"]
                else "digest differs"
            ),
        )
        for a in rows:
            surrogate = (
                a["id"] if q["index"] == "OpenAlex" else a["source"] + "/" + a["id"]
            )
            key = (a.get("doi") or surrogate).lower().replace("https://doi.org/", "")
            item = registry.setdefault(key, dict(queries=[], title="", abstract=""))
            item["title"] = a.get("title") or ""
            item["abstract"] += a.get("abstractText") or ""
            item["queries"].append(tag)
    for key, item in sorted(registry.items()):
        q = item["queries"]
        flag = bool(
            INCLUDE.intersection(q)
            or any(i.startswith("open_cit") for i in q)
            or KEYWORDS.search(item["title"] + " " + item["abstract"])
        )
        yield dict(id=key, queries=" ".join(q), focus=int(flag))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    opts = p.add_mutually_exclusive_group(required=True)
    opts.add_argument("--refresh", action="store_true")
    opts.add_argument("--inputs", type=Path)
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    with args.out.open("x", newline="") as f:
        writer = csv.DictWriter(f, ["id", "queries", "focus"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(records(args.inputs))
