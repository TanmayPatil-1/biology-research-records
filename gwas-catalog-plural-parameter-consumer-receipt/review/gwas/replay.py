"""Run the pinned caller through anchor selection. No downstream biological analysis."""

from build_patches import SCRIPT, load_src, variants, module
from collect import PublicCache, TRAITS, P, S, write
from hashlib import sha256
from pathlib import Path
import argparse


class SelectionComplete(Exception):
    pass


def run_one(src, path, user, b):
    m = module(src, path)
    orig = m.build_anchors
    fetch = m.gwas_iter_associations
    state = {}
    requests = []

    def retrieve(q, max_rows):
        result = fetch(q, max_rows)
        requests.append((q, len(result)))
        return result

    def select(inputs, payload, warnings, limitations):
        anchors = orig(inputs, payload, warnings, limitations)
        if limitations:
            raise RuntimeError(str(limitations)[:360])
        state["label"] = payload["anchor_label"]
        state["efo"] = payload["efo_id"] or ""
        state["anchors"] = [i["rsid"] for i in anchors]
        state["default_seed_count"] = len(inputs.get("seed_rsids", []))
        raise SelectionComplete

    m.safe_get_json = b.get
    m.gwas_iter_associations = retrieve
    m.fetch_gwas_study_metadata = lambda *args: {}
    m.resolve_anchor_coordinates = lambda *args: None
    m.build_anchors = select
    try:
        m.map_locus_to_gene(user)
    except SelectionComplete:
        pass
    else:
        raise AssertionError("unexpected downstream execution")
    assert len(state["anchors"]) == len(set(state["anchors"]))
    ids = [(q, n) for q, n in requests if "efo_id" in q]
    assert len(ids) == 1, ids
    query, count = ids[0]
    key = S if S in query else P
    state.update(
        id_requested=query["efo_id"],
        parameter=key,
        parameter_value=query[key],
        id_path_rows=count,
        text_path_rows=sum(n for q, n in requests if "efo_trait" in q),
        unique_selected=len(state["anchors"]),
    )
    return state


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--offline", action="store_true")
    a = p.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    b = PublicCache(a.cache, a.offline)
    scripts = variants(load_src(a.root))
    rows = []
    contrasts = []
    for term, idx in TRAITS.items():
        inputs = {
            "name": {"trait_query": term},
            "id": {"efo_id": idx},
            "name_and_id": {"trait_query": term, "efo_id": idx},
            "compact_id": {"efo_id": idx.replace("_", ":")},
        }
        for shape, v in inputs.items():
            comparison = {}
            for variant, code in scripts.items():
                data = run_one(code, a.root / SCRIPT, v, b)
                keys = data.pop("anchors")
                comparison[variant] = keys
                data["set_sha256"] = sha256(
                    ("\n".join(sorted(keys)) + "\n").encode()
                ).hexdigest()
                data["order_sha256"] = sha256(
                    ("\n".join(keys) + "\n").encode()
                ).hexdigest()
                rows.append(dict(term=term, input=shape, variant=variant, **data))
            for start, end in [
                ("upstream", "wire"),
                ("exact", "combined"),
                ("upstream", "exact"),
                ("upstream", "combined"),
            ]:
                u, vv = comparison[start], comparison[end]
                left = set(u)
                right = set(vv)
                contrast = dict(
                    term=term,
                    input=shape,
                    start=start,
                    end=end,
                    before=len(u),
                    after=len(vv),
                    retained=len(left & right),
                    left_only=len(left - right),
                    right_only=len(right - left),
                    identical_order=int(u == vv),
                )
                contrasts.append(contrast)
                print(
                    term,
                    shape,
                    start,
                    end,
                    len(left - right),
                    len(right - left),
                    flush=True,
                )
            write(a.out / "anchor_runs.csv", rows)
            write(a.out / "anchor_contrasts.csv", contrasts)
            write(a.out / "anchor_sources.csv", list(b.refs.values()))


if __name__ == "__main__":
    main()
