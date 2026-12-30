#!/usr/bin/env python3
"""Assert packaged headlines match README. Aggregates only."""
import csv, json, pathlib
root = pathlib.Path(__file__).parent.parent
agg = {r["measure"]: r for r in csv.DictReader(open(root / "results/aggregates.csv"))}
res = json.loads((root / "results/results.json").read_text())
census = list(csv.DictReader(open(root / "results/census.csv")))
assert len(census) == 26, len(census)
assert float(agg["mandate_eligible_ca_cohort"]["share_percent"]) == 18.3
assert round(165 / 903 * 100, 1) == 18.3
assert float(agg["insurer_inaccurately_reported_no_fp_coverage"]["share_percent"]) == 28.2
assert round(42 / 149 * 100, 1) == 28.2
assert res["observed_ca"]["misreporting_is_not_denial"] is True
assert res["eligibility_is_not_coverage"] is True
for key, val in [("modeled_mandate_state_indiv_group_no_medicaid", 27.0),
                 ("modeled_group_only", 19.1),
                 ("modeled_medicaid_inclusive", 48.7),
                 ("modeled_ca_population", 25.7)]:
    assert float(agg[key]["share_percent"]) == val, key
assert abs((0.578 * 0.33 + 0.079) - 0.270) < 0.001
readme = (root / "README.md").read_text()
for needle in ["165 of 903", "42 of 149", "28.2%", "18.3%", "Preliminary",
               "not** a wrongful-denial", "Eligibility is"]:
    assert needle in readme, needle
alt = (root / "figures/fig1_alt-text.txt").read_text()
assert "18.3 percent" in alt and "not peer-reviewed" in alt
print("HEADLINES_OK census=26 eligible=165/903=18.3% misreported=42/149=28.2% model=27.0% national~14%")
