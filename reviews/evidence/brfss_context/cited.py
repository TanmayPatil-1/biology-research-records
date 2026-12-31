"""Review titles of OpenAlex records citing Iachan et al. and retain only routing metadata."""

import datetime, hashlib, json, re
from urllib.request import urlopen
from urllib.parse import urlencode
from pathlib import Path
import argparse
from bibliog import save

TITLE = r"BRFSS|(?:behaviou?ral )?risk factor surveillance|obes(?:e|ity)|body mass index|overweight|weighting|pool(?:ed|ing)|aggregation|national estimates?|representativeness|multi[- ]?state|state-level|nationwide"


def screen(folder):
    folder.mkdir(exist_ok=True, parents=True)
    url = "https://api.openalex.org/works?" + urlencode(
        {
            "filter": "cites:W2557225437",
            "per-page": 200,
            "select": "id,doi,title,publication_year",
        }
    )
    with urlopen(url, timeout=22) as stream:
        data = stream.read()
    raw = json.loads(data)
    n = raw["meta"]["count"]
    rows = raw["results"]
    ids = [
        (
            r["id"].rsplit("/", 1)[-1],
            r["publication_year"],
            r.get("doi") or "",
            r["title"] or "",
        )
        for r in rows
    ]
    keep = [row for row in ids if re.search(TITLE, row[-1], re.I)]
    save(folder / "citations.csv", ["openalex", "year", "doi", "title"], sorted(keep))
    save(
        folder / "chain.csv",
        [
            "query_date_utc",
            "total",
            "returned",
            "title_filter_count",
            "url",
            "raw_sha256",
        ],
        [
            (
                datetime.datetime.now(datetime.timezone.utc).date(),
                n,
                len(ids),
                len(keep),
                url,
                hashlib.sha256(data).hexdigest(),
            )
        ],
    )
    print(n, len(ids), len(keep))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    screen(p.parse_args().out)
