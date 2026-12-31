"""Standard-library controls for index interpretation. No network or patient data."""

import tempfile
import unittest
from pathlib import Path

from audit_indexes import split_count
from check_index import inspect, local


class IndexTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)

    def write(self, path, payload=b""):
        dest = self.path / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(payload)

    def test_indexed_subset_can_omit_component_headers(self):
        for name in ("root", "part1", "part2", "spare"):
            self.write(name + ".hea")
        self.write("RECORDS", b"root\r\n")
        self.assertEqual(local(self.path), {"rows": 1, "distinct": 1})

    def test_nested_duplicate_basenames_are_distinct(self):
        self.write("RECORDS", b"left/\nright/\n")
        for name in ("left", "right"):
            self.write(f"{name}/RECORDS", b"run")
            self.write(f"{name}/run.hea")
        self.assertEqual(local(self.path), {"rows": 2, "distinct": 2})

    def test_nested_and_flat_path_can_refer_to_same_record(self):
        self.write("RECORDS", b"left/\nleft/run")
        self.write("left/RECORDS", b"run\n")
        self.write("left/run.hea")
        self.assertEqual(local(self.path)["repeats"], 1)

    def test_unreachable_child_is_not_a_missing_header(self):
        self.write("RECORDS", b"left/\n")
        self.write("left/run.hea")
        with self.assertRaisesRegex(ValueError, "Child index"):
            local(self.path)

    def test_no_wfdb_headers_means_out_of_scope(self):
        self.write("RECORDS", b"file.edf")
        self.write("file.edf")
        with self.assertRaisesRegex(ValueError, "scope"):
            local(self.path)

    def test_do_not_trim_blank_lines_or_silent_spaces(self):
        self.write("RECORDS", b"run\nrun \n\n")
        self.write("run.hea")
        counts = local(self.path)
        self.assertEqual((counts["empty"], counts["no_header"]), (1, 1))

    def test_extension_decoys_are_not_header_keys(self):
        self.assertEqual(
            inspect(["old/run"], {"new/run.hea", "old/run.dat"})["no_header"], 1
        )

    def test_relative_prefix_is_a_spelling_finding(self):
        results = inspect(
            ["./sub/item", "sample.v2", "part/./run"],
            {"sub/item.hea", "sample.v2.hea", "part/run.hea"},
        )
        self.assertEqual(results["dot_names"], 2)
        self.assertEqual(results["no_header"], 0)

    def test_order_specific_shuffle_demo(self):
        keys = list(range(15351))
        self.assertEqual(split_count([n for n in keys for _ in range(2)]), 4911)
        self.assertEqual(split_count(keys * 2), 4935)


if __name__ == "__main__":
    unittest.main()
