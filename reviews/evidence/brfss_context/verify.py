"""Check links, search expressions, counts, and IDs offline. No network needed."""

from pathlib import Path
from urllib.parse import parse_qs, urlparse
import csv, re
from collections import Counter
from bibliog import INDEX
from followup import QUESTIONS
from cited import TITLE
from record import sources

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def main():
    queries = read("queries") + read("extra_queries")
    hits = read("hits") + read("extra_hits")
    names = {k: q for k, topic, q in INDEX + QUESTIONS}
    counts = Counter(r["id"] for r in hits)
    check(set(counts) <= set(names) and len(names) == len(queries) == 16, "queries")
    for r in queries:
        code = r["id"]
        check(
            parse_qs(urlparse(r["url"]).query)["query"] == [names[code]],
            code + " expression",
        )
        check(int(r["total"]) == int(r["returned"]) == counts[code], code + " count")
        check(
            [int(t["position"]) for t in hits if t["id"] == code]
            == list(range(1, counts[code] + 1)),
            code + " order",
        )
    unique = {(r["source"], r["identifier"]) for r in hits}
    check((len(hits), len(unique)) == (33, 32), "Europe PMC totals")
    print("Europe PMC | 16 queries, 33 result rows, 32 unique source/identifier pairs")
    x = read("chain")[0]
    short = read("citations")
    check(
        int(x["returned"]) == int(x["total"]) == 106
        and len(short) == int(x["title_filter_count"]) == 31,
        "chain",
    )
    check(all(re.search(TITLE, s["title"], re.I) for s in short), "title")
    print("OpenAlex | 106 results, 31 retained by title filter")
    docs = read("primary")
    pdfs = read("cdc")
    check([(d["reference"], d["url"]) for d in docs] == sources, "primary references")
    for item in pdfs:
        matching = [r for r in docs if r["url"] == item["url"]]
        check(len(matching) == 1 and matching[0]["sha256"] == item["sha256"], "CDC PDF")
    print("Primary sources | 10 references, four CDC PDFs matched on two retrievals")


if __name__ == "__main__":
    main()
