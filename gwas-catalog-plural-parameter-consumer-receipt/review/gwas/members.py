"""Directly count the missing records, check omitted-vs-plural, vary page sizes."""

from collect import PublicCache, TRAITS, P, S, write, sha256, Path, argparse


def digest(values):
    return sha256(("\n".join(sorted(values)) + "\n").encode("utf-8")).hexdigest()


def keys(cache, route, idx, field, size):
    key = {"associations": "association_id", "studies": "accession_id"}[route]
    rows = {}
    offset = 0
    total = None
    while True:
        params = {"efo_id": idx}
        if field:
            params[field] = True
        params.update(size=size, page=offset)
        data = cache.catalog(route, params)
        page = data["page"]
        if total is None:
            total = page["totalElements"]
        assert page["totalElements"] == total and page["number"] == offset
        for row in data["_embedded"][route]:
            rid = str(row[key])
            assert rid not in rows and rid != "None"
            found = lambda k: idx in (x["efo_id"] for x in (row.get(k) or []))
            rows[rid] = (found("efo_traits"), found("bg_efo_traits"))
        offset += 1
        if offset >= page["totalPages"]:
            break
    assert len(rows) == total
    return rows


def run(b, path):
    summary = []
    files = []
    for term, idx in TRAITS.items():
        for route in ["studies", "associations"]:
            ref = {}
            for size in ([200, 137] if route == "studies" else [200, 300]):
                records = {}
                for f in ([P, S, None] if size != 200 else [P, S]):
                    r = keys(b, route, idx, f, size)
                    print(term, route, size, f, len(r), flush=True)
                    files.append(
                        dict(
                            term=term,
                            resource=route,
                            requested_page_size=size,
                            parameter=f or "omitted",
                            count=len(r),
                            sorted_IDs_sha256=digest(r),
                        )
                    )
                    if f in ref:
                        assert ref[f] == r, "page-size discrepancy"
                    ref[f] = r
                    records[f] = r
                if size == 200:
                    continue
                n = set(ref[P])
                w = set(ref[S])
                o = set(ref[None])
                a = n - w
                z = w - n
                summary.append(
                    dict(
                        term=term,
                        resource=route,
                        n_plural=len(n),
                        n_singular=len(w),
                        intersection=len(w & n),
                        singular_only=len(z),
                        plural_only=len(a),
                        net=len(w) - len(n),
                        plural_omitted_symdiff=len(n ^ o),
                        singular_only_with_primary_ID=sum(ref[S][i][0] for i in z),
                        plural_only_with_primary_ID=sum(ref[P][i][0] for i in a),
                        plural_only_with_background_ID=sum(ref[P][i][1] for i in a),
                        plural_only_neither=sum(not any(ref[P][i]) for i in a),
                        missing_pct=round(100 * len(z) / len(w), 3),
                        singular_only_sha256=digest(z),
                        plural_only_sha256=digest(a),
                    )
                )
                write(path / "membership.csv", summary)
                write(path / "page_repeat.csv", files)
                write(path / "membership_sources.csv", list(b.refs.values()))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--offline", action="store_true")
    a = p.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    run(PublicCache(a.cache, a.offline), a.out)
