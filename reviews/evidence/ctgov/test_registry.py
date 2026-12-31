"""Synthetic and aggregate tests. No trial-level data required."""

import itertools, datetime as dt, unittest, json, csv
from pathlib import Path
from statistics import mean
from date_check import group, summarize
from ipd_text import analyse

ROOT = Path(__file__).resolve().parent


def read(path):
    with (ROOT / path).open() as f:
        return list(csv.DictReader(f))


class Audit(unittest.TestCase):
    def test_contact_text(self):
        self.assertTrue(
            analyse({"timeFrame": "Contact: demo+test@example.org"})["time_frame"]
        )
        self.assertTrue(
            analyse({"accessCriteria": "See HTTPS://example.org/requests."})["criteria"]
        )
        self.assertTrue(analyse({"description": "10.1234/demo"})["extended"])
        self.assertFalse(analyse({"description": "10.1234/demo"})["either"])
        self.assertFalse(
            analyse({"description": "email upon reasonable request"})["either"]
        )
        self.assertFalse(analyse({"url": "https://example.org"})["either"])

    def test_ipd_counts(self):
        rows = read("ipd/ipd_text.csv")
        d = {
            (r["period"], r["stratum"]): {
                k: int(v) for k, v in r.items() if v.isnumeric()
            }
            for r in rows
        }
        for r in d.values():
            self.assertEqual(r["email"] + r["http"] - r["both"], r["either"])
            self.assertEqual(r["remaining"] + r["either"], r["neither"])
            self.assertLessEqual(r["either"], r["extended"])
            self.assertLessEqual(r["extended"], r["neither"])
        for era in ["through_2020", "2021_to_2023"]:
            for left, right in [
                ("industry", "other_or_unknown"),
                ("results_posted", "no_results"),
            ]:
                for key, v in d[era, "any"].items():
                    self.assertEqual(d[era, left][key] + d[era, right][key], v)
        for v in json.loads((ROOT / "appendix/ipd.json").read_text()):
            a = d["through_2020" if v["totalCount"] == 9867 else "2021_to_2023", "any"]
            self.assertEqual(v["totalCount"], a["total"])
            self.assertEqual(a["total"] - v["cells"]["avail_or_url"]["n"], a["neither"])

    def test_permutation(self):
        days = [(2, 2), (9, 2), (9, 16), (16, 9)]
        x = [dt.date(2022, 1, a) for a, b in days]
        y = [dt.date(2022, 3, b) for a, b in days]
        expected = mean(
            sum(a.day == b.day for a, b in zip(x, p)) for p in itertools.permutations(y)
        )
        for mode in ["pooled", "month_pair", "calendar_layout", "weekdays"]:
            self.assertEqual(group(list(zip(x, y)), mode)["expected_matches"], expected)

    def test_risk_set(self):
        d = dt.date
        a = [
            (d(2022, 1, 1), d(2022, 1, 1)),
            (d(2022, 2, 1), d(2022, 3, 1)),
            (d(2022, 2, 2), d(2022, 3, 2)),
        ]
        r, rows = summarize(a)
        self.assertEqual(
            (
                r["both_first_all"],
                r["both_day_1"],
                r["same_calendar_month"],
                r["equal_day_later_month"],
            ),
            (2, 1, 1, 2),
        )

    def test_duration(self):
        d = json.loads((ROOT / "dates/summary.json").read_text())
        rows = read("dates/calendar_baselines.csv")
        self.assertEqual(d["typed"], d["incomplete"] + d["day_precision_nonnegative"])
        self.assertEqual(len(rows), 12)
        for r in rows:
            n = int(r["n"])
            matched = int(r["equal_days"])
            self.assertEqual(int(r["singleton_rows"]) + int(r["in_strata_ge2"]), n)
            self.assertAlmostEqual(
                float(r["excess_pp"]),
                100 * (matched - float(r["expected_matches"])) / n,
                delta=0.000051,
            )
            if r["subset"] == "later_month":
                self.assertEqual(
                    n + d["same_calendar_month"], d["day_precision_nonnegative"]
                )
                self.assertEqual(matched, d["equal_day_later_month"])
            if r["subset"] == "neither_first":
                self.assertEqual(matched + d["both_day_1"], d["equal_day_later_month"])

    def test_pinned_digest(self):
        import hashlib

        rows = read("appendix/verification.csv")
        for f, key in [("dmc", "dmc-field-validity"), ("ipd", "ipd-unresolved")]:
            val = json.loads((ROOT / f"appendix/{f}.json").read_text())
            if f == "dmc":
                val = val["appendix_a"]
                val.pop("snapshot_utc")
            digest = hashlib.sha256(
                json.dumps(val, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            self.assertEqual(
                next(r["canonical_sha256"] for r in rows if r["record"] == key), digest
            )


if __name__ == "__main__":
    unittest.main()
