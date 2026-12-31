"""Compare compact IDs with Catalog-form IDs independently of the public request option."""

from collect import PublicCache, TRAITS, P, S, write
from pathlib import Path
from argparse import ArgumentParser
import csv


def run(cache, dest, offline):
    api = PublicCache(cache, offline)
    with (dest / "anchor_runs.csv").open() as f:
        auto = {
            r["term"]: r["efo"]
            for r in csv.DictReader(f)
            if r["variant"] == "upstream" and r["input"] == "name"
        }
    results = []
    for term, identifier in TRAITS.items():
        for origin, idx in [
            ("local_ols", auto[term].replace(":", "_")),
            ("catalog_match", identifier),
        ]:
            for form, key in [("compact", idx.replace("_", ":")), ("short", idx)]:
                d = {
                    "term": term,
                    "choice": origin,
                    "representation": form,
                    "efo_id": key,
                }
                for flag in (P, S):
                    resp = api.page({"efo_id": key, flag: True}, 0)
                    d[flag] = resp["page"]["totalElements"]
                results.append(d)
    write(dest / "identifier_forms.csv", results)
    write(dest / "identifier_sources.csv", list(api.refs.values()))


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--offline", action="store_true")
    a = p.parse_args()
    run(a.cache, a.out, a.offline)
