"""Assert README headlines against committed aggregates."""
import csv, os, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {r["measure"]: r for r in csv.DictReader(open(os.path.join(BASE, "results", "headline.csv")))}
checks = [("ra_label_pct_known_status_adults", 4.13),
          ("broad_dmard_pct_ra_labelled", 10.31),
          ("dmard_confirmed_core_pct_known_status_adults", 0.43)]
ok = True
for k, want in checks:
    got = float(rows[k]["estimate_pct"]); good = abs(got - want) <= 0.01; ok &= good
    print(f"{k}: got {got:.2f}, README {want:.2f} -> {'MATCH' if good else 'MISMATCH'}")
print("MATCH" if ok else "MISMATCH"); sys.exit(0 if ok else 1)
