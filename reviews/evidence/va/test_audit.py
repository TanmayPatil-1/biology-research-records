"""Offline regression and negative controls. Python standard library only."""

import calendar
from collections import Counter
from datetime import date
from statistics import median
import unittest

import audit as a


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.va = a.reconstruct()
        cls.ndc = a.crosscheck_ndc(cls.rows, cls.va)
        cls.brands = {r["brand"]: r for r in cls.rows}
        cls.actions = [r for r in cls.rows if r["first_issue"]]
        cls.unlisted = [r for r in cls.rows if not r["first_issue"]]

    def test_fda_and_muse_reference(self):
        self.assertEqual(len(self.brands), 46)
        self.assertEqual(a.compare_muse(self.rows), 46)
        self.assertEqual(len(a.read(a.EV / "fda_products.csv")), 68)
        self.assertEqual(self.brands["Gomekli"]["forms"], "capsule|suspension tablet")
        with self.assertRaises(ValueError):
            a.compare_muse([dict(self.rows[0], first_issue="2025-04")] + self.rows[1:])

    def test_source_archive(self):
        issues = a.read(a.EV / "issues.csv")
        months = {f"2025-{m:02}" for m in range(1, 13)} | {
            f"2026-{m:02}" for m in range(1, 11)
        }
        self.assertEqual(months - {r["issue"] for r in issues}, {"2025-09"})
        self.assertEqual(
            [int(r["number"]) for r in issues], list(range(1, 12)) + list(range(1, 11))
        )
        self.assertEqual(sum(r["created"][:7] > r["issue"] for r in issues), 19)
        self.assertEqual(issues[-1]["created"][:10], "2026-11-30")
        self.assertEqual(len(a.read(a.ROOT / "sources.csv")), 34)

    def test_newsletter_counts_and_medians(self):
        self.assertEqual(
            Counter(r["newsletter_action"] for r in self.rows),
            {a.PA: 4, a.NOT: 24, a.MISSING: 18},
        )
        self.assertTrue(all(r["action_count"] == 1 for r in self.actions))
        lags = [r["lag_months"] for r in self.actions]
        self.assertEqual((min(lags), median(lags), max(lags)), (3, 8.5, 17))
        self.assertEqual(
            [
                sum(x <= 6 for x in lags),
                sum(7 <= x <= 12 for x in lags),
                sum(x > 12 for x in lags),
            ],
            [10, 11, 7],
        )
        self.assertEqual(
            median(
                r["lag_months"] for r in self.actions if r["brand"] not in a.QUALIFIED
            ),
            10,
        )
        self.assertEqual(
            median(
                r["lag_months"] for r in self.actions if r["brand"] != "Keytruda Qlex"
            ),
            9,
        )
        self.assertEqual(sum(r["approval"][:7] < "2025-07" for r in self.actions), 12)
        self.assertEqual(sum(r["approval"][:7] > "2025-10" for r in self.actions), 5)

    def test_criteria_entries_are_not_actions(self):
        lines = a.read(a.EV / "newsletter_lines.csv")
        self.assertEqual(len(lines), 30)
        self.assertEqual(
            [(r["issue"], r["role"]) for r in lines if r["brand"] == "Journavx"],
            [("2025-05", a.NOT), ("2026-06", a.CFU)],
        )
        self.assertEqual(
            [r["role"] for r in lines if r["brand"] == "Keytruda Qlex"],
            [a.PA, a.CONTROL],
        )

    def test_primary_snapshot(self):
        self.assertEqual(
            [r["brand"] for r in self.rows if not r["active_rows"]],
            ["penpulimab-kcqx", "Zegfrovy"],
        )
        self.assertEqual(sum(r["active_rows"] for r in self.rows), 59)
        self.assertEqual(sum(r["active_rows"] for r in self.unlisted), 23)
        self.assertEqual(
            Counter(r["nf_indicator"] for r in self.unlisted), {"N": 16, "": 2}
        )
        self.assertFalse(any(r["formulary_rows"] for r in self.unlisted))
        self.assertEqual(sum(r["changes_rows"] for r in self.rows), 0)
        for r in self.rows:
            self.assertEqual(r["newsletter_action"] == a.PA, r["restriction"] == "PA-F")
            self.assertEqual(r["nf_indicator"] == "Y", bool(r["formulary_rows"]))
        days = [r["days_to_active_row_add"] for r in self.unlisted if r["active_rows"]]
        self.assertEqual(
            (min(days), median(days), max(days), sum(d <= 30 for d in days)),
            (10, 18, 281, 12),
        )

    def test_ingredients_and_form_negative_controls(self):
        co = self.brands["Avmapki Fakzynja Co-Pack"]
        self.assertEqual(
            (co["active_rows"], co["nf_indicator"], co["formulary_rows"]),
            (1, "Y", "186"),
        )
        self.assertEqual(
            {r["row"] for r in self.va if r["comparison"] == "single component"},
            {"2754", "10730", "24473", "24474", "1462"},
        )
        self.assertEqual(
            a.classify(
                co["ingredients"], {"co-pack"}, "AVUTOMETINIB", "CAP,ORAL", "products"
            ),
            "single component",
        )
        self.assertEqual(
            a.classify(
                co["ingredients"],
                {"co-pack"},
                "AVUTOMETINIB/DEFACTINIB",
                "TAB",
                "products",
            ),
            "different or unknown form",
        )
        self.assertEqual(
            a.classify(
                "mirdametinib", {"capsule"}, "MIRDAMETINIB", "TAB,SUSP,ORAL", "products"
            ),
            "different or unknown form",
        )
        self.assertEqual(
            a.classify("suzetrigine", {"tablet"}, "SUZETRIGINE", "TAB,OPH", "products"),
            "different or unknown form",
        )
        q = self.brands["Keytruda Qlex"]
        self.assertEqual(
            (q["earliest_active_pps"], q["formulary_rows"]), ("2025-10-02", "1463")
        )
        self.assertNotEqual(
            a.classify(
                q["ingredients"],
                {"injection"},
                a.QLEX_SHORT,
                "PEMBROLIZUMAB INJ",
                "products",
            ),
            "match",
        )

    def test_pps_chronology(self):
        self.assertEqual(
            [
                r["brand"]
                for r in self.actions
                if r["active_vs_issue"] != "earlier month"
            ],
            ["Vizz"],
        )
        self.assertTrue(all(r["any_vs_issue"] == "earlier month" for r in self.actions))
        v = self.brands["Vizz"]
        self.assertEqual(
            [v[k] for k in ["earliest_any_pps", "first_issue", "earliest_active_pps"]],
            ["2025-08-14", "2025-10", "2026-08-10"],
        )
        self.assertEqual(
            [
                r["brand"]
                for r in self.rows
                if r["earliest_any_pps"] != r["earliest_active_pps"]
            ],
            ["Vizz"],
        )

    def test_ndc_negative_controls(self):
        self.assertEqual(
            Counter(x["comparison"] for x in self.ndc),
            {"match": 95, "single component": 5, "dated inactivation": 2},
        )
        linked = [x for x in self.ndc if x["comparison"] == "match"]
        self.assertEqual(len({x["ndc"] for x in linked}), 95)
        self.assertEqual(len({x["brand"] for x in linked}), 45)
        self.assertEqual(
            len({x["october_active_row"] for x in linked if x["october_active_row"]}),
            59,
        )
        self.assertEqual(
            {x["ndc"] for x in linked if not x["october_active_row"]},
            {"84694-0101-01", "84694-0102-01"},
        )
        self.assertEqual(
            {x["trade"] for x in linked if not x["october_active_row"]}, {"ZEGFROVY"}
        )
        self.assertEqual(
            {x["trade"] for x in self.ndc if x["comparison"] == "dated inactivation"},
            {"EKTERLY"},
        )
        self.assertEqual(
            {x["trade"] for x in self.ndc if x["comparison"] == "single component"},
            {"KEYTRUDA", "FAKZYNJA", "AVMAPKI"},
        )
        absent = [x for x in linked if not self.brands[x["brand"]]["first_issue"]]
        self.assertEqual(
            (len(absent), len({r["brand"] for r in absent}), {x["nf"] for x in absent}),
            (39, 17, {"N"}),
        )

    def test_date_interval_independently(self):
        eligible = [r for r in self.rows if r["approval"] < "2025-11-01"]
        definite = possible = observed = 0
        ambiguous = []
        for r in eligible:
            if not r["first_issue"]:
                continue
            observed += 1
            day = date.fromisoformat(r["approval"]).replace(year=2026)
            y, m = map(int, r["first_issue"].split("-"))
            start = date(y, m, 1)
            end = date(y, m, calendar.monthrange(y, m)[1])
            definite += end <= day
            possible += start <= day
            if start <= day < end:
                ambiguous.append(r["brand"])
        self.assertEqual(
            (len(eligible), observed, definite, possible), (34, 23, 14, 16)
        )
        self.assertEqual(ambiguous, ["Lynozyfic", "Dawnzera"])

    def test_hypothetical_scenarios(self):
        rows = a.bounds(self.rows)
        self.assertEqual([r["month_max"] for r in rows], [16, 26, 27, 33, 34, 29])
        self.assertTrue(
            all(
                r["month_min"] == 16 and r["day_min_if_inside_issue_month"] == 14
                for r in rows
            )
        )
        self.assertEqual(
            set(rows[2]["extra_names"].split("|"))
            - set(rows[1]["extra_names"].split("|")),
            {"Forzinity"},
        )
        self.assertEqual([rows[-1]["extra_unlisted"], rows[-1]["extra_late"]], [7, 6])


if __name__ == "__main__":
    unittest.main()
