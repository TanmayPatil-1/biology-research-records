"""Assert packaged aggregates/census match README headlines. Offline; no downloads."""
import csv, collections, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg = list(csv.DictReader(open(os.path.join(ROOT, "results/aggregates.csv"))))
cen = list(csv.DictReader(open(os.path.join(ROOT, "results/census.csv"))))
def get(c, a, d):
    r = [x for x in agg if x["cycle"] == c and x["age"] == a and x["definition"] == d]
    assert len(r) == 1, (c, a, d)
    return float(r[0]["pct_or_pp"]), float(r[0]["se"]), int(r[0]["n"])
def close(x, y, tol=0.005): assert abs(x - y) <= tol, (x, y)
# census
counts = collections.Counter(r["code"] for r in cen)
assert len(cen) == 22 and counts == {"naive": 9, "acknowledged-only": 3, "harmonised": 7, "unstated": 3}, counts
close(9 / 19 * 100, 47.4, 0.05); close(9 / 22 * 100, 40.9, 0.05)
# key estimates (age 20+)
for args, pct, se in [(("2011-12","20+","pre_GK"),6.99,0.72),(("2013-14","20+","pre_GK"),6.71,0.49),
 (("2013-14","20+","plus_GKO"),8.06,0.62),(("2017-18","20+","pre_GK"),7.44,0.60),
 (("2017-18","20+","plus_GKO"),9.30,0.73),(("2017-18","20+","emph_or_still_bronch"),3.83,0.49),
 (("2017-18","20+","O_only"),4.51,0.56),(("2017-Mar2020","20+","comb_P"),8.64,0.52),
 (("2021-23","20+","comb_P"),5.62,0.49)]:
    p, s, n = get(*args); close(p, pct); close(s, se)
# paired gaps
for cyc, gap, se in [("2013-14",1.31,0.21),("2017-18",1.80,0.24)]:
    p, s, n = get(cyc,"20+","paired_plus_minus_pre_pp"); close(p,gap); close(s,se)
# splices (descriptive, period-confounded)
for age, diff, se in [("20+",-3.68,0.88),("40+",-4.61,1.18)]:
    a = get("2017-18",age,"plus_GKO"); b = get("2021-23",age,"comb_P")
    close(b[0]-a[0], diff); close(math.hypot(a[1],b[1]), se)
print("HEADLINE ASSERTS PASS: census 22 (9/3/7/3, naive 47.4% classifiable); paired +1.31/+1.80pp; splice -3.68pp (SE 0.88), 40+ -4.61pp")
