"""Check GWAS Catalog query semantics, read-only over public HTTPS.
Use --cache outside the deliverables directory. Outputs are counts and URL receipts.
"""

from pathlib import Path
from hashlib import sha256
import json, csv, argparse, time
import requests

API = "https://www.ebi.ac.uk/gwas/rest/api/v2/"
OLS = "https://www.ebi.ac.uk/ols4/api/"
TRAITS = {"asthma": "MONDO_0004979", "breast cancer": "MONDO_0007254"}
S = "show_child_trait"
P = "show_child_traits"


class PublicCache:
    def __init__(self, path, offline=False):
        self.path = Path(path)
        self.path.mkdir(exist_ok=True, parents=True)
        self.refs = {}
        self.offline = offline

    def get(self, url, params=None, timeout=60):
        assert url.startswith((API, OLS))
        literal = requests.Request("GET", url, params=params).prepare().url
        name = sha256(literal.encode()).hexdigest() + ".json"
        p = self.path / name
        if not p.is_file():
            if self.offline:
                raise ValueError("missing response " + literal)
            for i in range(3):
                try:
                    response = requests.get(
                        url, params=params, timeout=max(timeout, 65)
                    )
                    if response.status_code in (403, 429):
                        raise RuntimeError(
                            "Stop due to HTTP " + str(response.status_code)
                        )
                    response.raise_for_status()
                    response.json()
                    p.write_bytes(response.content)
                    time.sleep(0.25)
                    break
                except (requests.HTTPError, requests.ConnectionError, requests.Timeout):
                    if i >= 2:
                        raise
                    time.sleep(i + 1)
        b = p.read_bytes()
        self.refs[literal] = {
            "url": literal,
            "bytes": len(b),
            "sha256": sha256(b).hexdigest(),
        }
        return json.loads(b)

    def catalog(self, resource, params):
        return self.get(API + resource, params=params)

    def page(self, query, page):
        return self.catalog("associations", dict(**query, size=200, page=page))

    def all_ids(self, query):
        page = 0
        values = []
        expected = None
        while True:
            response = self.page(query, page)
            info = response["page"]
            if expected is None:
                expected = info["totalElements"]
            assert (
                info["totalElements"] == expected
                and info["number"] == page
                and info["size"] == 200
            )
            entries = response.get("_embedded", {}).get("associations", [])
            values.extend([str(r["association_id"]) for r in entries])
            page += 1
            if page >= info["totalPages"]:
                break
        assert len(values) == expected, (query, expected, len(values))
        return values


def write(p, rows):
    with p.open("w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--offline", action="store_true")
    a = p.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    b = PublicCache(a.cache, a.offline)
    meta = b.catalog("metadata", {})
    print(
        "EBI releases", meta["data_release_date"], meta["api_release_date"], flush=True
    )
    totals = []
    sets = []
    for term, idx in TRAITS.items():
        response = b.catalog("efo-traits", dict(efo_trait=term))
        assert response["page"]["totalPages"] == 1
        exact = [
            r["efo_id"]
            for r in response["_embedded"]["efo_traits"]
            if r["efo_trait"].lower() == term
        ]
        assert exact == [idx], exact
        for route in ["associations", "studies"]:
            probes = {
                "omitted": {},
                "plural_true": {P: True},
                "singular_true": {S: True},
                "plural_false": {P: False},
                "singular_false": {S: False},
                "singular_lowercase": {S: "true"},
                "plural_lowercase": {P: "true"},
            }
            counts = {"term": term, "resource": route, "exact_id": idx}
            for key, q in probes.items():
                response = b.catalog(route, {"efo_id": idx, **q, "size": 1, "page": 0})
                counts[key] = response["page"]["totalElements"]
            counts["name_only"] = b.catalog(
                route, {"efo_trait": term, "size": 1, "page": 0}
            )["page"]["totalElements"]
            totals.append(counts)
            print(counts, flush=True)
            write(a.out / "catalog_counts.csv", totals)
        data = {}
        for name, q in [
            ("plural", {"efo_id": idx, P: True}),
            ("singular", {"efo_id": idx, S: True}),
            ("free_text", {"efo_trait": term}),
        ]:
            values = b.all_ids(q)
            data[name] = values
            print(term, name, len(values), len(set(values)), flush=True)
        narrow, wide, text = [set(data[k]) for k in ("plural", "singular", "free_text")]
        for k, t in [("plural", narrow), ("free_text", text), ("singular", wide)]:
            sets.append(
                dict(
                    term=term,
                    query=k,
                    paginated=len(data[k]),
                    unique_ids=len(t),
                    missing_from_singular=len(wide - t),
                    outside_singular=len(t - wide),
                    difference_from_plural=len(narrow ^ t),
                    same_order_as_plural=int(data[k] == data["plural"]),
                )
            )
        write(a.out / "set_comparison.csv", sets)
        write(a.out / "catalog_sources.csv", list(b.refs.values()))


if __name__ == "__main__":
    main()
