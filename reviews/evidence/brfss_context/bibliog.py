"""Dated, nonexhaustive bibliographic screen. Only publication metadata are retained."""

from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
import argparse, csv, json, hashlib, time, datetime

BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
SURVEY = '(TITLE_ABS:BRFSS OR TITLE_ABS:"Behavioral Risk Factor Surveillance System")'
RECENT = "FIRST_PDATE:[2025-01-01 TO 2026-12-31]"
INDEX = [
    ("Q01", "index source", "PMCID:PMC5109644"),
    (
        "Q02",
        "specific state pattern",
        RECENT
        + ' AND (BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("California Mississippi and Nevada" OR "California Mississippi Nevada")',
    ),
    (
        "Q03",
        "missing jurisdictions",
        SURVEY
        + ' AND (TITLE_ABS:"missing states" OR TITLE_ABS:"missing state data" OR TITLE_ABS:"nonparticipating states" OR TITLE_ABS:"non-participating states" OR TITLE_ABS:"state nonresponse" OR TITLE_ABS:"state non-response")',
    ),
    (
        "Q04",
        "national weighting",
        SURVEY
        + ' AND (TITLE_ABS:"national weighting" OR TITLE_ABS:"national weights" OR TITLE_ABS:"national reweighting" OR TITLE_ABS:"stacking approach" OR TITLE_ABS:"pooled national estimates")',
    ),
    (
        "Q05",
        "US vs state median",
        SURVEY
        + ' AND (TITLE_ABS:"state median" OR TITLE_ABS:"median of states" OR TITLE_ABS:"median of state estimates" OR TITLE_ABS:"median of state prevalences" OR TITLE_ABS:"state-level median") AND (TITLE_ABS:national OR TITLE_ABS:obesity)',
    ),
    (
        "Q06",
        "state panel stability",
        SURVEY
        + ' AND (TITLE_ABS:"balanced panel" OR TITLE_ABS:"same states" OR TITLE_ABS:"common states" OR TITLE_ABS:"consistently reporting states") AND (TITLE_ABS:obesity OR TITLE_ABS:prevalence)',
    ),
    (
        "Q07",
        "two-year obesity trend",
        SURVEY
        + " AND TITLE_ABS:2024 AND TITLE_ABS:2025 AND TITLE_ABS:obesity AND "
        + RECENT,
    ),
    (
        "Q08",
        "recent full text",
        RECENT
        + ' AND ("2025 BRFSS" OR "2025 Behavioral Risk Factor Surveillance System") AND obesity',
    ),
    (
        "Q09",
        "median vs weighting",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("state median" OR "median of state estimates" OR "median across states") AND ("pooled estimate" OR "pooled estimates" OR "stacked weights" OR "pooled BRFSS") AND obesity',
    ),
]


def get(query, size=25):
    url = (
        BASE
        + "?"
        + urlencode(dict(query=query, format="json", pageSize=size, resultType="lite"))
    )
    with urlopen(url, timeout=25) as f:
        b = f.read()
    result = json.loads(b)
    return (
        url,
        hashlib.sha256(b).hexdigest(),
        result["hitCount"],
        result["resultList"]["result"],
    )


def save(path, cols, rows):
    with path.open("x", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)


def run(folder, date):
    folder.mkdir(exist_ok=True, parents=True)
    outputs = []
    logs = []
    for code, label, q in INDEX:
        url, h, n, rows = get(q)
        print(code, label, n, flush=True)
        logs.append((code, label, date, n, len(rows), url, h))
        for i, r in enumerate(rows, 1):
            outputs.append(
                [code, i]
                + [
                    str(r.get(k, ""))
                    for k in ["source", "id", "pmcid", "doi", "pubYear", "title"]
                ]
            )
        time.sleep(0.25)
    save(
        folder / "queries.csv",
        ["id", "purpose", "query_date_utc", "total", "returned", "url", "raw_sha256"],
        logs,
    )
    save(
        folder / "hits.csv",
        ["id", "position", "source", "identifier", "pmcid", "doi", "year", "title"],
        outputs,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    run(a.out, datetime.datetime.now(datetime.timezone.utc).date())
