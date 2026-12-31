"""Verify transmitted-count arithmetic, reproducibility receipts and reported differences offline."""

from pathlib import Path
from decimal import Decimal as D
import csv, hashlib

ROOT = Path(__file__).resolve().parent


def rows(k):
    with (ROOT / (k + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def index(k, fields):
    data = rows(k)
    keyed = {tuple(r[c] for c in fields.split()): r for r in data}
    assert len(keyed) == len(data), k
    return keyed


def verify():
    term_key = "term resource"
    counts = index("catalog_counts", term_key)
    membership = index("membership", term_key)
    sets = index("set_comparison", "term query")
    assert len(counts) == len(membership) == 4 and len(sets) == 6
    pages = index("page_repeat", "term resource requested_page_size parameter")
    assert len(pages) == 20
    for key, m in membership.items():
        c = counts[key]
        p, s, i, a, b, n = [
            int(m[q])
            for q in (
                "n_plural",
                "n_singular",
                "intersection",
                "singular_only",
                "plural_only",
                "net",
            )
        ]
        assert (
            c["omitted"]
            == c["plural_true"]
            == c["plural_false"]
            == c["singular_false"]
            == c["plural_lowercase"]
            == c["name_only"]
            == str(p)
        )
        assert c["singular_true"] == c["singular_lowercase"] == str(s)
        assert (
            s == i + a
            and p == i + b
            and n == s - p == a - b
            and m["plural_omitted_symdiff"] == "0"
        )
        assert abs(float(m["missing_pct"]) - 100 * a / s) < 0.00051
        size = "300" if key[1] == "associations" else "137"
        for name, num in [("show_child_trait", s), ("show_child_traits", p)]:
            u = pages[key + ("200", name)]
            v = pages[key + (size, name)]
            assert u["count"] == v["count"] == str(num)
            assert u["sorted_IDs_sha256"] == v["sorted_IDs_sha256"]
        assert (
            pages[key + (size, "omitted")]["sorted_IDs_sha256"]
            == pages[key + ("200", "show_child_traits")]["sorted_IDs_sha256"]
        )
        if key[1] == "associations":
            for q in ["plural", "free_text"]:
                r = sets[(key[0], q)]
                assert r["paginated"] == r["unique_ids"] == str(p)
                assert r["missing_from_singular"] == str(a) and r[
                    "outside_singular"
                ] == str(b)
                assert r["same_order_as_plural"] == "1"
    names = index("anchor_runs", "term input variant")
    contrasts = index("anchor_contrasts", "term input start end")
    assert len(names) == 32 and len(contrasts) == 32
    for (t, k, first, end), c in contrasts.items():
        u, v = names[t, k, first], names[t, k, end]
        assert (
            int(c["retained"]) + int(c["left_only"])
            == int(u["unique_selected"])
            == int(c["before"])
        )
        assert (
            int(c["retained"]) + int(c["right_only"])
            == int(v["unique_selected"])
            == int(c["after"])
        )
        assert (u["set_sha256"] == v["set_sha256"]) == (
            c["left_only"] == c["right_only"] == "0"
        )
        assert (u["order_sha256"] == v["order_sha256"]) == (c["identical_order"] == "1")
    for t in ["asthma", "breast cancer"]:
        for version in ["upstream", "wire"]:
            r = names[t, "name", version]
            assert (
                r["id_path_rows"] == "0"
                and r["text_path_rows"] == "600"
                and r["unique_selected"] == "25"
            )
        assert contrasts[t, "name", "upstream", "wire"]["left_only"] == "0"
        assert contrasts[t, "name", "upstream", "combined"]["left_only"] == (
            "0" if t == "asthma" else "6"
        )
        assert contrasts[t, "id", "upstream", "wire"]["left_only"] == (
            "0" if t == "asthma" else "8"
        )
    assert len(rows("cap")) == 4
    for r in rows("cap"):
        t = r["term"]
        shape = r["input"]
        assert (
            r["spelling_only_default"]
            == contrasts[t, shape, "upstream", "wire"]["left_only"]
        )
        assert int(r["spelling_only_full"]) == (5 if t == "asthma" else 17)
    reference = ROOT.parent / "consumer_qa/selection.csv"
    with reference.open(encoding="utf8", newline="") as f:
        qa = list(csv.DictReader(f))
    assert len(qa) == len(rows("cap_order")) == 12
    for a in rows("cap_order"):
        assert sum(a.items() <= b.items() for b in qa) == 1
    for z in rows("documentation"):
        assert (int(z["singular"]), int(z["plural"])) == (
            (2, 0) if z["kind"] == "schema" else (0, 2)
        )
    forms = rows("identifier_forms")
    assert len(forms) == 8
    for z in forms:
        if z["representation"] == "compact":
            assert z["show_child_trait"] == z["show_child_traits"] == "0"
        elif z["choice"] == "catalog_match":
            assert (
                z["show_child_trait"]
                == counts[z["term"], "associations"]["singular_true"]
            )
    urls = {}
    for file in ["catalog", "membership", "anchor", "identifier"]:
        for row in rows(file + "_sources"):
            z = row["url"]
            assert z.startswith("https://www.ebi.ac.uk/") and len(row["sha256"]) == 64
            assert urls.setdefault(z, row["sha256"]) == row["sha256"]
    print(
        "PASS | 4 endpoint comparisons | 20 paginated ID sets | 32 mapper runs | 4 cap checks |",
        len(urls),
        "response receipts",
    )


if __name__ == "__main__":
    verify()
