"""Check the local bibliography and optional archived responses without networking."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import parse_qs, urldefrag, urlsplit

HERE = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def inspect(files=None):
    with (HERE / "sources.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    text = (HERE / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"\]\(([^)]+)\)", text)
    documents = {urldefrag(u).url for u in links if u.startswith("https://")}
    require(len(rows) == len({r["id"] for r in rows}) == 24, "source count")
    require(documents == {r["url"] for r in rows if r["kind"] != "query"}, "links")
    require(len(documents) == 18 and "#page=105" in text, "publication links")
    hits = []
    checked = 0
    for r in rows:
        key, kind = r["id"], r["kind"]
        require(r["retrieved_utc"] == "2026-12-31" and bool(r["locator"]), key)
        require(int(r["bytes"]) > 0 and re.fullmatch("[0-9a-f]{64}", r["sha256"]), key)
        url = urlsplit(r["url"])
        require(url.scheme == "https", key)
        ids = r["returned_source_ids"].split()
        if kind == "query":
            require(url.hostname == "www.ebi.ac.uk", key)
            args = parse_qs(url.query)
            require(args["query"] and args["format"] == ["json"], key)
            hits.extend(ids)
        else:
            require(kind in ("html", "pdf") and not ids, key)
        if files is not None:
            suffix = "json" if kind == "query" else kind
            p = files / f"{key}.{suffix}"
            if p.exists():
                raw = p.read_bytes()
                require(len(raw) == int(r["bytes"]), key)
                require(hashlib.sha256(raw).hexdigest() == r["sha256"], key)
                if kind == "query":
                    reply = json.loads(raw)
                    actual = [
                        v["source"] + ":" + v["id"]
                        for v in reply["resultList"]["result"]
                    ]
                    require(actual == ids and reply["hitCount"] == len(ids), key)
                checked += 1
    require(len(hits) == 13 and len(set(hits)) == 12, "query results")
    print("18 cited documents, 6 queries, 13 records, 12 unique source IDs.")
    if files is not None:
        require(checked > 0, "no archived responses present")
        print("Optional response bytes matched", checked, "of", len(rows))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", type=Path)
    inspect(ap.parse_args().files)
