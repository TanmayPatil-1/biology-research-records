"""Offline checks covering data integrity, falsifiers and alternative interpretations."""

import unittest
from collections import Counter
from fractions import Fraction as F
from decimal import Decimal
import audit as a
import witness as w


class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = a.results()
        cls.scenarios = {
            x["scenario"]: F(x["net_cost"]) for x in cls.report["scenarios.csv"]
        }

    def test_replay(self):
        for name, rows in self.report.items():
            self.assertEqual(rows, a.read(a.ROOT / "results" / name), name)
        self.assertEqual(len(a.read(a.ROOT / "sources.csv")), 21)

    def test_population_and_totals(self):
        self.assertEqual((a.n("D"), a.n("C"), a.n("all")), (43424, 94884, 138308))
        for y in a.YEARS:
            self.assertEqual(a.n("all", y), a.n("D", y) + a.n("C", y))
        self.assertEqual(
            a.v("text_savings", "text") - a.v("event") - a.v("service"), F("30671.60")
        )
        self.assertEqual(a.v("cost") - a.v("service") - a.v("event"), 92868)
        self.assertEqual(a.v("cost") - a.v("text_savings", "text"), F("62196.40"))
        self.assertEqual(a.v("net", "base"), 92869)
        self.assertEqual(
            sum(F(x["published_table_net"]) for x in self.report["annual.csv"]), 92869
        )
        self.assertTrue(
            all(F(row["stated_inputs_net"]) < 0 for row in self.report["annual.csv"])
        )

    def test_independent_decimal_reconstruction(self):
        # Different implementation, disease-group totals, same published inputs.
        price = list(
            map(
                Decimal,
                ["4832.19", "3135.45", "864.79", "2982.20", "2303.51", "2237.83"],
            )
        )
        arr = list(map(Decimal, [".36", ".315", ".18", ".18", ".18", ".18"]))
        d = list(map(Decimal, ["23.86", "14.6", "18", "27.8", "21.6", "3.85"]))
        c = list(map(Decimal, ["9.7", "7.7", "8.7", "13", "14.6", "3.85"]))
        cash = sum(
            (43424 * x + 94884 * y) * p * r / 1000
            for x, y, p, r in zip(d, c, price, arr)
        )
        self.assertEqual(cash, Decimal("7489327.157606916"))
        self.assertEqual(F(cash), a.direct())
        self.assertEqual(self.scenarios["T5_group_rates_T6_totals"], F("-786632.16"))
        self.assertEqual(
            self.scenarios["T12_printed_totals_T6_prices"], F("-1567623.54")
        )

    def test_rounding_intervals(self):
        observed = self.report["diagnostics.csv"]
        self.assertEqual(
            [x["event_group"] for x in observed if x["rate_possible"] == "False"],
            ["stroke/C", "fatal_MI/C"],
        )
        mismatch = [x for x in observed if x["price_possible"] == "False"]
        self.assertEqual(
            {x["event_group"] for x in mismatch},
            {e + "/" + g for e in a.REPRICE for g in a.GROUPS},
        )
        # The six intervals accept the same price, even though the printed
        # inpatient-only prices would already exceed each interval.
        for x in mismatch:
            self.assertLess(F(x["T11_over_T12_min"]), F("864.79"))
            self.assertGreater(F(x["T11_over_T12_max"]), F("864.79"))
            self.assertLess(F(x["T11_over_T12_max"]), F("1061.83"))
        self.assertLess(self.scenarios["maximum_net_under_T5_T6_rounding"], 0)
        self.assertLess(
            self.scenarios["minimum_net_under_T5_T6_rounding"],
            self.scenarios["T5_group_rates_T6_totals"],
        )

    def test_witness_all_entries(self):
        rows = self.report["witness.csv"]
        self.assertEqual(
            Counter(x["table"] for x in rows),
            {"2": 18, "3": 9, "9": 12, "10": 36, "11": 52, "12": 52, "13": 10},
        )
        self.assertEqual(
            len(set((x["table"], x["item"], x["period"]) for x in rows)), len(rows)
        )
        self.assertTrue(all(x["printed"] == x["rounded"] for x in rows))
        self.assertEqual(
            [x["printed"] for x in rows if x["table"] == "13" and x["item"] == "net"],
            ["92869", "-294986", "480723", "1644287", "3195706"],
        )

    def test_cent_grid_and_late_cells(self):
        counts, units, params, bounds = w.calibrate()
        self.assertEqual(
            counts, {"D": F("204339.56"), "C": F("446494.35"), "all": F("650833.91")}
        )
        self.assertEqual(
            [int(units[x["service"]] * 750) for x in a.services],
            [7800, 14199, 35394, 6074, 40600, 90100, 15000, 12015],
        )
        checks = w.withheld(bounds)
        self.assertEqual(len(checks), 48)
        self.assertEqual(
            sum(x["forced_given_assumptions"] == "True" for x in checks), 44
        )
        for x in checks:
            self.assertLess(F(x["low"]), F(x["printed"]) + F(".5"))
            self.assertGreater(F(x["high"]), F(x["printed"]) - F(".5"))

    def test_counterexample_to_one_euro_argument(self):
        test = w.replay(perturb=True)
        differences = [
            (r["table"], r["item"], r["period"], r["rounded"])
            for r in test
            if r["printed"] != r["rounded"]
        ]
        self.assertEqual(differences, [("13", "net", "base", "92868")])

    def test_tariff_scale_not_unique(self):
        low, high = a.tariff_interval()
        self.assertLess(low, F(8210) / F("7.5"))
        self.assertGreater(high, F(8210) / F("7.5"))
        self.assertEqual(F(8210) / F("7.5"), F("8456.30") / F("7.725"))
        self.assertGreater(F("8456.30") / F("7.5"), high)
        rows = self.report["tariff_stress.csv"]
        self.assertEqual(
            (rows[0]["net_cost"], rows[1]["net_cost"]), ("92868.51", "-58136.67")
        )
        self.assertEqual(rows[4]["net_cost"], "-786630.84")

    def test_training_and_medication(self):
        for y in a.YEARS:
            self.assertTrue(
                a.rounds(
                    a.v("labour", y) - a.v("training", y), a.v("labour_reported", y)
                )
            )
            self.assertTrue(
                a.rounds(
                    a.v("medication", y) / a.n("all", y), a.v("annual_drug", "text"), 2
                )
            )
        self.assertEqual(sum(a.v("training", y) for y in a.YEARS), F("8230.40"))
        self.assertLess(self.scenarios["T3_labour_plus_training_literally"], 0)
        self.assertLess(self.scenarios["daily_0.10_exact_365_days"], 0)

    def test_sensitivity_tables(self):
        for tag, m in a.SCALES.items():
            for r in a.events:
                self.assertTrue(a.rounds(a.rate(r) * m, r["T8_" + tag], 5))
            actual = [F(row["T7_" + tag]) for row in a.services]
            expected = [
                F(a.formatted(a.service_rate(row) * m, 3)) for row in a.services
            ]
            if tag == "plus5":
                self.assertNotEqual(actual, expected)
                self.assertEqual(actual, expected[1:] + [expected[1]])
            else:
                self.assertEqual(actual, expected)
        self.assertTrue(
            self.scenarios["both_benefits_minus5"]
            < 0
            < self.scenarios["both_benefits_minus20"]
        )

    def test_model_dependence(self):
        for k in [
            "exclude_work_days",
            "all_flows_80pct",
            "three_year_discount_5pct_all_flows",
            "event_effect_90pct",
        ]:
            self.assertLess(self.scenarios[k], 0, k)
        for k in [
            "event_effect_80pct",
            "repeated_fatal_price_only",
            "inpatient_only",
            "omit_nonfatal_rehab_proxy",
            "device_component_half",
        ]:
            self.assertGreater(self.scenarios[k], 0, k)
        self.assertEqual(a.formatted(F("-0.5"), 0), "-1")
        self.assertEqual(a.formatted(F("0.5"), 0), "1")


if __name__ == "__main__":
    unittest.main()
