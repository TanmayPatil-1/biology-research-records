#!/usr/bin/env python3
"""Product-code standardization of the Jan-1 death-coded share.

OpenFDA count/total endpoints only; aggregates only. Strata = union of
top product codes (Jan-1 top30, non-Jan-1 top30, death-coded top20 each)
plus a remainder stratum. A multi-code record is counted in each stratum
it carries. Writes results/product_code_standardization.csv and prints
crude / standardized death-coded shares both directions + SMR + MH OR.
"""
import csv, json, pathlib, time, urllib.error, urllib.parse, urllib.request

BASE = "https://api.fda.gov/device/event.json"
OUT = pathlib.Path(__file__).resolve().parent.parent / "results"
YEARS = range(2015, 2026)
JAN1 = "(" + " OR ".join(f"date_of_event:{y}0101" for y in YEARS) + ")"
NONJAN = "date_of_event:[20150101 TO 20251231] " + " ".join(
    f"AND NOT date_of_event:{y}0101" for y in YEARS)

def get(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    for a in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                d = json.load(r)
            time.sleep(0.12)
            return d
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if a == 3:
                raise
            time.sleep(2 * (a + 1))
        except Exception:
            if a == 3:
                raise
            time.sleep(2 * (a + 1))

def total(search):
    d = get({"limit": 1, "search": search})
    return 0 if d is None else d["meta"]["results"]["total"]

def death_total(search):
    d = get({"search": search, "count": "event_type.exact", "limit": 100})
    if d is None:
        return 0, 0
    m = {x["term"]: x["count"] for x in d["results"]}
    return m.get("Death", 0), sum(m.values())

def top_codes(search, n):
    d = get({"search": search, "count": "device.device_report_product_code.exact",
             "limit": 100})
    rows = [(x["term"], x["count"]) for x in d["results"] if x["term"]]
    return {k for k, _ in sorted(rows, key=lambda x: -x[1])[:n]}

codes = set()
codes |= top_codes(JAN1, 30)
codes |= top_codes(NONJAN, 30)
codes |= top_codes(JAN1 + ' AND event_type:"Death"', 20)
codes |= top_codes(NONJAN + ' AND event_type:"Death"', 20)
rows = []
for code in sorted(codes):
    jd, jt = death_total(f"{JAN1} AND device.device_report_product_code:{code}")
    nd, nt = death_total(f"{NONJAN} AND device.device_report_product_code:{code}")
    rows.append(dict(product_code=code,
                     jan1_reports=total(f"{JAN1} AND device.device_report_product_code:{code}"),
                     jan1_typed=jt, jan1_deaths=jd,
                     nonjan_reports=total(f"{NONJAN} AND device.device_report_product_code:{code}"),
                     nonjan_typed=nt, nonjan_deaths=nd))
    print(rows[-1])
jd_all, jt_all = death_total(JAN1)
nd_all, nt_all = death_total(NONJAN)
rows.append(dict(product_code="REMAINDER", jan1_reports="",
                 jan1_typed=jt_all - sum(r["jan1_typed"] for r in rows),
                 jan1_deaths=jd_all - sum(r["jan1_deaths"] for r in rows),
                 nonjan_reports="",
                 nonjan_typed=nt_all - sum(r["nonjan_typed"] for r in rows),
                 nonjan_deaths=nd_all - sum(r["nonjan_deaths"] for r in rows)))
OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "product_code_standardization.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)

def share(d, t):
    return d / t if t else 0

crude_j, crude_n = share(jd_all, jt_all), share(nd_all, nt_all)
std_j = sum((r["nonjan_typed"] / nt_all) * share(r["jan1_deaths"], r["jan1_typed"]) for r in rows)
exp_j = sum(r["jan1_typed"] * share(r["nonjan_deaths"], r["nonjan_typed"]) for r in rows)
num = den = 0.0
for r in rows:
    a = r["jan1_deaths"]; b = r["jan1_typed"] - a
    c = r["nonjan_deaths"]; d = r["nonjan_typed"] - c; n = a + b + c + d
    num += a * d / n; den += b * c / n
print(json.dumps({
    "crude_jan1_pct": 100 * crude_j, "crude_nonjan_pct": 100 * crude_n,
    "crude_ratio": crude_j / crude_n,
    "std_jan1_at_nonjan_mix_pct": 100 * std_j,
    "std_ratio_vs_crude_nonjan": std_j / crude_n,
    "expected_jan1_deaths_at_nonjan_rates": exp_j,
    "observed_jan1_deaths": jd_all, "smr": jd_all / exp_j,
    "mantel_haenszel_or": num / den}, indent=1))
