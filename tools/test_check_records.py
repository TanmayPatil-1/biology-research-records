"""Offline regression tests for the record index checker."""

import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import check_records as audit


class IndexTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.modes = {}
        self.problems = []
        self.add("one/README.md", "test")
        self.add("one/reproduce.py", 'raise RuntimeError("never execute the analysis")')

    def add(self, name, text, mode="100644"):
        p = self.root / name
        p.parent.mkdir(exist_ok=True, parents=True)
        p.write_text(text, encoding="utf8")
        self.modes[name] = mode

    def scan(self):
        return list(audit.launchers(self.root, self.modes, ["one"], self.problems))

    def test_records_section_and_duplicate(self):
        s = "# Test\n\n## Records\n\n- **[one](one/)**\n"
        self.assertEqual(
            audit.records(s + "\n## Other\n- **[other](other/)**"), ["one"]
        )
        with self.assertRaises(ValueError):
            audit.records(s + "- **[one](one/)**")

    def test_python_only_is_parsed_without_execution(self):
        self.assertEqual(self.scan(), [("one", "python3 reproduce.py")])
        self.assertFalse(self.problems)

    def test_shell_has_priority_and_runs_no_commands(self):
        self.add("one/reproduce.sh", "#!/bin/bash\nexit 12\n", "100755")
        self.assertEqual(self.scan(), [("one", "bash reproduce.sh")])
        self.assertFalse(self.problems)

    def test_bad_python(self):
        self.add("one/reproduce.py", "if :")
        self.scan()
        self.assertTrue(self.problems)

    def test_mode_and_syntax(self):
        self.add("one/reproduce.sh", "if\n")
        self.scan()
        self.assertEqual(len(self.problems), 2)

    def test_missing_entry_and_unlisted_folder(self):
        self.modes.pop("one/reproduce.py")
        self.add("two/README.md", "other")
        self.assertFalse(self.scan())
        self.assertEqual(len(self.problems), 2)

    def test_modified_missing_extra_and_duplicate_manifest_paths(self):
        entries = [
            hashlib.sha256((self.root / n).read_bytes()).hexdigest() + "  " + n
            for n in self.modes
        ]
        self.add(audit.MANIFEST, "\n".join(entries))
        self.assertEqual(audit.check_manifest(self.root, self.modes, self.problems), 2)
        self.assertFalse(self.problems)
        self.add("one/README.md", "different")
        self.add(
            audit.MANIFEST, "\n".join([entries[0], entries[0], "0" * 64 + "  other"])
        )
        audit.check_manifest(self.root, self.modes, self.problems)
        self.assertEqual(len(self.problems), 4)


if __name__ == "__main__":
    unittest.main()
