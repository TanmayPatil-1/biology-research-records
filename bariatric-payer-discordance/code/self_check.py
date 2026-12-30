"""Self-check rebuilt aggregates against the committed headline numbers."""
import json, os, sys
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(HERE, "..", "results", "meta.json")))
# Committed headline (medium definition, NHANES 2021-23, insured known payer).
EXPECTED = {
    "headline_medium_insured_discordant_M": 33.26,
    "headline_medium_insured_recommend_tier_M": 20.64,
    "headline_medium_insured_consider_tier_M": 12.63,
    "medicare_discordant_M": 12.15,
    "medicare_template_eligible_M": 8.73,
}
ok = True
for k, v in EXPECTED.items():
    got = meta[k]
    match = abs(got - v) <= 0.05
    ok &= match
    print(k, "expected", v, "got", got, "MATCH" if match else "MISMATCH")
df = pd.read_csv(os.path.join(HERE, "..", "results", "headline_medium_tiered.csv"))
ins = df[df.group == "insured_known_payer"].iloc[0]
tier_sum = ins.discordant_recommend_tier_M + ins.discordant_consider_tier_M
print("tier sum vs total", round(tier_sum, 2), ins.discordant_total_M)
ok &= abs(tier_sum - ins.discordant_total_M) <= 0.05
print("MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
