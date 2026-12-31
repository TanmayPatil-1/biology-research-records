"""Negative controls. Each alters a temporary aggregate copy, leaving the originals untouched."""

import contextlib, io, shutil, unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from collect import HERE, read, write
from verify import replay


class Checks(unittest.TestCase):
    def perturb(self, filename, field, change, error):
        with TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            path = Path(d)
            scratch = path / "data"
            shutil.copytree(HERE / "frozen", scratch)
            file = scratch / (filename + ".csv")
            rows = read(file)
            target = next(r for r in rows if r["year"] == "2025")
            target[field] = change(target)
            write(file, rows)
            with self.assertRaisesRegex(ValueError, error):
                replay(scratch, HERE.parent / "brfss" / "age_results", path / "out")

    def test_us_is_not_uw(self):
        self.perturb(
            "national",
            "brfss_us_pct",
            lambda r: r["brfss_uw_pct"],
            "Median recomputation",
        )

    def test_us_is_not_program_national(self):
        self.perturb(
            "national",
            "dnpao_us_pct",
            lambda r: r["brfss_us_pct"],
            "Alternative estimators",
        )

    def test_n_is_not_case_count(self):
        self.perturb("areas", "dnpao_n", lambda r: r["n_obese"], "BMI category counts")

    def test_age_totals(self):
        self.perturb(
            "age", "dnpao_n", lambda r: str(int(r["dnpao_n"]) + 1), "Age coverage"
        )


if __name__ == "__main__":
    unittest.main()
