"""Offline integrity and completeness checks. Contextual classifications require source review."""

from pathlib import Path
import csv, hashlib
from urllib.parse import urlparse
from scan import MEASURES, MARKER

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def check(test, msg):
    if not test:
        raise ValueError(msg)


def key(r):
    return (r["name"], int(r["pdf_page"]))


def verify():
    if (ROOT / "SHA256SUMS").exists():
        for line in (ROOT / "SHA256SUMS").read_text().splitlines():
            sha, name = line.split("  ")
            check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == sha, name)
    src = read("sources")
    pp = read("pages")
    disposition = read("exclusions")
    check(
        len(src)
        == len({r["sha256"] for r in src})
        == len({r["name"] for r in src})
        == 12,
        "unique inputs",
    )
    check(
        all(
            urlparse(r["url"]).hostname == "assets.americashealthrankings.org"
            for r in src
        ),
        "source domain",
    )
    check(all(r["retrieved_utc"] == "2026-12-31" for r in src), "retrieval dates")
    expected = {
        (r["name"], i): r["edition"]
        for r in src
        for i in range(1, int(r["review_pages"]) + 1)
    }
    check(
        len(pp) == len(expected) and {key(r): r["edition"] for r in pp} == expected,
        "coverage",
    )
    check(
        {k for r in pp for k in r["measure_leads"].split()} == set(MEASURES),
        "measure leads",
    )
    check(
        all(
            MARKER.search(s)
            for s in ["4 million", "125,000 adults", "12,345,000", "12.4M"]
        ),
        "count marker",
    )
    leads = [r for r in pp if int(r["layout_markers"]) or int(r["raw_markers"])]
    check(
        len(disposition) == len(leads) == len({key(r) for r in disposition})
        and {key(r) for r in disposition} == {key(r) for r in leads},
        "unreviewed marker page",
    )
    check(
        all(
            t["topic_of_count_or_marker"] and t["eligible_pairs"] == "0"
            for t in disposition
        ),
        "recorded exclusions",
    )
    print(
        "PASS 12 unique source records, complete page index, all ten measure labels represented."
    )
    for y, counts in [
        ("2024", (27, 3, 2)),
        ("2025", (73, 13, 4)),
        ("2026", (67, 6, 1)),
    ]:
        box = [r for r in leads if r["edition"] == y]
        observed = (
            sum(r["edition"] == y for r in pp),
            len(box),
            sum(bool(r["measure_leads"]) for r in box),
        )
        check(observed == counts, "edition totals")
        print(
            y,
            counts[0],
            "pages,",
            counts[1],
            "with count markers,",
            counts[2],
            "also with measure leads.",
        )
    print(
        "PASS all 22 marked pages have an exclusion reason. Zero eligible pairs recorded. Source classification requires manual review."
    )


if __name__ == "__main__":
    verify()
