"""Assert README headlines against committed aggregates."""
import csv, os, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {r["cycle"]: r for r in csv.DictReader(open(os.path.join(BASE, "results", "headline.csv")))}
checks = [("2021-23", 17.87), ("2005-06", 3.93), ("1999-00", 12.40)]
ok = True
for cyc, want in checks:
    got = float(rows[cyc]["pir_missing_pct_interview_weighted"])
    good = abs(got - want) <= 0.01; ok &= good
    print(f"{cyc}: got {got:.2f}, README {want:.2f} -> {'MATCH' if good else 'MISMATCH'}")
print("MATCH" if ok else "MISMATCH"); sys.exit(0 if ok else 1)
