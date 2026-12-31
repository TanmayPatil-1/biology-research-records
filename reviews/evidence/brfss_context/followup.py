"""Second stage. Check the publications indicated by the citation and date screens."""

import argparse, datetime
from pathlib import Path
from bibliog import get, save

QUESTIONS = [
    (
        "Q10",
        "retained jurisdictions in prior waves",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("restricted to states" OR "excluded states" OR "consistent set of states" OR "excluding states") AND ("missing data" OR "not participate") AND obesity AND TITLE_ABS:trend*',
    ),
    (
        "Q11",
        "recent prevalence estimates",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("2025 public dataset" OR "2025 BRFSS data" OR "2025 BRFSS survey" OR "2025 BRFSS dataset") AND FIRST_PDATE:[2025-01-01 TO 2026-12-31]',
    ),
    (
        "Q12",
        "comparable survey methods",
        '(TITLE_ABS:BRFSS OR TITLE_ABS:"Behavioral Risk Factor Surveillance System") AND (TITLE_ABS:"merging states" OR TITLE_ABS:"pooling states" OR TITLE_ABS:"aggregating state" OR TITLE_ABS:"nationally representative estimates" OR TITLE_ABS:"state participation")',
    ),
    (
        "Q13",
        "two CDC products",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("median of reporting states" OR "median of reporting areas" OR "median of all states") AND obesity AND ("national estimate" OR "nationwide estimate" OR "nationally representative")',
    ),
    (
        "Q14",
        "state-complete sensitivity",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("states that participated in all" OR "states participating in all" OR "states that reported in all" OR "states reporting in all" OR "states with data in all years") AND TITLE_ABS:obesity',
    ),
    (
        "Q15",
        "geographic missingness in earlier waves",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("Kentucky and Pennsylvania" OR "missing Tennessee") AND ("sensitivity analysis" OR "sensitivity analyses") AND (TITLE_ABS:trend* OR TITLE_ABS:obesity) AND FIRST_PDATE:[2024-01-01 TO 2026-12-31]',
    ),
    (
        "Q16",
        "two national location codes",
        '(BRFSS OR "Behavioral Risk Factor Surveillance System") AND ("US median" OR "national median" OR "state median" OR "median of states") AND ("Nutrition Physical Activity and Obesity" OR "DNPAO") AND obesity',
    ),
]
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    folder = args.out
    folder.mkdir(exist_ok=True, parents=True)
    date = datetime.datetime.now(datetime.timezone.utc).date()
    notes = []
    extras = []
    for code, label, q in QUESTIONS:
        url, h, n, rows = get(q, size=20)
        print(code, n, flush=True)
        notes.append((code, label, date, n, len(rows), url, h))
        for i, r in enumerate(rows, 1):
            extras.append(
                [code, i]
                + [
                    str(r.get(k, ""))
                    for k in ["source", "id", "pmcid", "doi", "pubYear", "title"]
                ]
            )
    save(
        folder / "extra_queries.csv",
        ["id", "purpose", "query_date_utc", "total", "returned", "url", "raw_sha256"],
        notes,
    )
    save(
        folder / "extra_hits.csv",
        ["id", "position", "source", "identifier", "pmcid", "doi", "year", "title"],
        extras,
    )
