"""Replay the cap analysis on the real caller. Public cached replies only."""

from argparse import ArgumentParser
from pathlib import Path
from hashlib import sha256
from build_patches import variants, load_src, SCRIPT
from collect import PublicCache, TRAITS, write
from replay import run_one


def run(root, cache, out):
    replies = PublicCache(cache, offline=True)
    codes = variants(load_src(root))
    rows = []
    ordering = []
    for term, ident in TRAITS.items():
        for shape, inp in [
            ("id", dict(efo_id=ident)),
            ("name_and_id", dict(trait_query=term, efo_id=ident)),
        ]:
            sets = {}
            for cap in ((1200, 10000) if shape == "id" else (1000, 1200, 1600, 10000)):
                z = dict(
                    term=term,
                    input=shape,
                    per_route_cap=(
                        "all" if cap == 10000 else cap // (1 if shape == "id" else 2)
                    ),
                )
                for variant, field in [("upstream", "plural"), ("wire", "singular")]:
                    d = run_one(
                        codes[variant],
                        root / SCRIPT,
                        dict(**inp, max_anchor_associations=cap),
                        replies,
                    )
                    ids = set(d["anchors"])
                    assert len(ids) == 25
                    sets[variant, cap] = ids
                    z[field + "_order_sha256"] = sha256(
                        ("\n".join(d["anchors"]) + "\n").encode()
                    ).hexdigest()
                    z[field + "_rows"] = d["id_path_rows"]
                    z["text_rows"] = d["text_path_rows"]
                    if cap == 10000:
                        expected = {
                            "asthma": (3236, 4150),
                            "breast cancer": (719, 3141),
                        }[term]
                        assert d["id_path_rows"] == expected[variant == "wire"]
                        assert d["text_path_rows"] == (
                            expected[0] if shape == "name_and_id" else 0
                        )
                z["replaced"] = len(sets["wire", cap] - sets["upstream", cap])
                ordering.append(z)
            rows.append(
                dict(
                    term=term,
                    input=shape,
                    spelling_only_default=len(
                        sets["wire", 1200] - sets["upstream", 1200]
                    ),
                    spelling_only_full=len(
                        sets["wire", 10000] - sets["upstream", 10000]
                    ),
                    cap_only_plural=len(
                        sets["upstream", 10000] - sets["upstream", 1200]
                    ),
                    cap_only_singular=len(sets["wire", 10000] - sets["wire", 1200]),
                )
            )
    write(out / "cap.csv", rows)
    write(out / "cap_order.csv", ordering)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    for key in ("root", "cache", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    a = p.parse_args()
    run(a.root, a.cache, a.out)
