"""Offline contract tests on pinned source. Pass --root <openai/plugins checkout>."""

from argparse import ArgumentParser
from pathlib import Path
import sys, unittest, subprocess, tempfile
from unittest.mock import Mock, patch
from build_patches import SCRIPT, load_src, variants, module

ROOT = Path(__file__).resolve().parent


def get(variant="combined"):
    return module(PATCHES[variant], UPSTREAM / SCRIPT)


def catalog(rows, page=0, total=1):
    return {
        "page": {"number": page, "totalPages": total},
        "_embedded": {
            "efo_traits": [
                {"efo_id": ident, "efo_trait": label} for ident, label in rows
            ]
        },
    }


def requests_for(data, variant="combined"):
    m = get(variant)
    calls = []
    m.gwas_iter_associations = (
        lambda params, **kw: calls.append((params, kw["max_rows"])) or []
    )
    m.fetch_gwas_study_metadata = lambda *args: {}
    m.resolve_anchor_coordinates = lambda *args: None
    m.build_anchors(data, {"efo_id": "DEMO_2"}, [], [])
    return calls


class Consumer(unittest.TestCase):
    def setUp(self):
        h = patch(
            "requests.sessions.Session.request",
            side_effect=AssertionError("offline test attempted a network call"),
        )
        h.start()
        self.addCleanup(h.stop)

    def test_default_true(self):
        self.assertEqual(
            requests_for({}, "wire"),
            [({"efo_id": "DEMO_2", "show_child_trait": True}, 1200)],
        )

    def test_prior_plural(self):
        self.assertEqual(
            requests_for({}, "upstream"),
            [({"efo_id": "DEMO_2", "show_child_traits": True}, 1200)],
        )

    def test_public_false_is_preserved(self):
        self.assertEqual(
            requests_for({"show_child_traits": False}),
            [({"efo_id": "DEMO_2", "show_child_trait": False}, 1200)],
        )

    def test_explicit_has_priority_and_name_budget_preserved(self):
        self.assertEqual(
            requests_for({"efo_id": "DEMO_1", "trait_query": "sample"}),
            [
                ({"efo_id": "DEMO_1", "show_child_trait": True}, 600),
                ({"efo_trait": "sample"}, 600),
            ],
        )

    def test_explicit_compact(self):
        self.assertEqual(requests_for({"efo_id": "DEMO:10"})[0][0]["efo_id"], "DEMO_10")

    def test_untouched_noncompact(self):
        self.assertEqual(
            requests_for({"efo_id": "https://example.org/test"})[0][0]["efo_id"],
            "https://example.org/test",
        )

    def test_unique_equal_label_not_first(self):
        m = get()

        def lookup(url, params):
            if url.endswith("/efo-traits"):
                return catalog([("DEMO_3", "Sample")])
            self.assertEqual(params["local"], "false")
            return {
                "response": {
                    "docs": [
                        {"short_form": "DEMO_4", "label": "particular sample"},
                        {"short_form": "DEMO_3", "label": "sample"},
                    ]
                }
            }

        m.safe_get_json = lookup
        self.assertEqual(m.resolve_efo("sample", [], [])["efo_id"], "DEMO_3")

    def test_missing_ols_match_falls_back(self):
        m = get()
        m.safe_get_json = Mock(
            side_effect=[
                {"response": {"docs": [{"short_form": "DEMO_5"}]}},
                catalog([("DEMO_3", "sample")]),
            ]
        )
        w = []
        l = []
        self.assertIsNone(m.resolve_efo("sample", w, l)["efo_id"])
        self.assertTrue(w)
        self.assertFalse(l)

    def test_ambiguous_catalog(self):
        m = get()
        m.safe_get_json = Mock(
            return_value=catalog([("DEMO_4", "Sample"), ("DEMO_3", "sample")])
        )
        self.assertIsNone(m.catalog_exact_id("sample"))

    def test_pagination_and_truncation(self):
        m = get()
        m.safe_get_json = Mock(
            side_effect=[catalog([], 0, 2), catalog([("DEMO_2", "sample")], 1, 2)]
        )
        self.assertEqual(m.catalog_exact_id("sample"), "DEMO_2")
        m.safe_get_json = Mock(
            side_effect=[catalog([("DEMO_2", "sample")], i, 7) for i in range(5)]
        )
        self.assertIsNone(m.catalog_exact_id("sample"))
        self.assertEqual(m.safe_get_json.call_count, 5)

    def test_patches_apply_independently_or_together(self):
        for variant, files in [
            ("wire", ["wire"]),
            ("exact", ["exact-label"]),
            ("combined", ["wire", "exact-label"]),
            ("combined", ["exact-label", "wire"]),
        ]:
            with self.subTest(
                variant=variant, files=files
            ), tempfile.TemporaryDirectory() as tmp:
                f = Path(tmp) / SCRIPT
                f.parent.mkdir(parents=True)
                f.write_text(PATCHES["upstream"])
                for file in files:
                    subprocess.run(
                        ["git", "apply", str(ROOT / (file + ".patch"))],
                        cwd=tmp,
                        check=True,
                        capture_output=True,
                    )
                self.assertEqual(f.read_text(), PATCHES[variant])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    args, rest = parser.parse_known_args()
    UPSTREAM = args.root
    PATCHES = variants(load_src(UPSTREAM))
    unittest.main(argv=[sys.argv[0]] + rest)
