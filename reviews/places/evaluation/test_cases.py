"""Check source provenance, the paired questions, and scalar-only false passes."""

import csv
import unittest
from decimal import Decimal, InvalidOperation

from build import HERE, KEYS, examples, load_sources


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def accepts(expected, actual):
    """Check an already normalized trace. Missing provenance cannot earn a pass."""
    if not all(expected[k] == actual.get(k) for k in KEYS):
        return False
    try:
        value = Decimal(str(actual.get("value")))
    except InvalidOperation:
        return False
    return value.is_finite() and value == Decimal(expected["value"])


class Cases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = read("expected.csv")

    def test_oracle_and_pairs(self):
        self.assertEqual(self.cases, list(examples(load_sources())))
        self.assertEqual(len({r["question"] for r in self.cases}), 8)
        for crude, adjusted in zip(self.cases[::2], self.cases[1::2]):
            self.assertEqual(crude["datavaluetypeid"], "CrdPrv")
            self.assertEqual(adjusted["datavaluetypeid"], "AgeAdjPrv")
            for key in KEYS[:-1]:
                self.assertEqual(crude[key], adjusted[key])
            self.assertNotEqual(crude["value"], adjusted["value"])

    def test_both_export_formats(self):
        for path, question, answer in (
            ("mcp-data-check.csv", "question", "expected_answer"),
            ("phoenix.csv", "query", "responses"),
        ):
            self.assertEqual(
                [(r[question], r[answer]) for r in read(path)],
                [(r["question"], r["answer"]) for r in self.cases],
            )

    def test_crossed_cases(self):
        for i, reference in enumerate(self.cases):
            for j, candidate in enumerate(self.cases):
                self.assertEqual(accepts(reference, candidate), i == j)

    def test_same_number_different_answer(self):
        county, village = [r for r in self.cases if r["value"] == "5.8"]
        self.assertEqual((county["locationid"], county["datavaluetypeid"]), ("36059", "AgeAdjPrv"))
        self.assertEqual((village["locationid"], village["datavaluetypeid"]), ("3649506", "CrdPrv"))
        self.assertFalse(accepts(county, village))
        self.assertFalse(accepts(village, county))

    def test_missing_or_invalid_fields(self):
        for row in self.cases:
            self.assertTrue(accepts(row, dict(row, value=row["value"] + "0")))
            for field in (*KEYS, "value"):
                self.assertFalse(accepts(row, {k: v for k, v in row.items() if k != field}))
                self.assertFalse(accepts(row, {**row, field: "999"}))
            for invalid in ("", None, "NaN", "inf", "unknown"):
                self.assertFalse(accepts(row, dict(row, value=invalid)))


if __name__ == "__main__":
    unittest.main()
