#!/usr/bin/env python3
"""Offline assertions: staged aggregates/census match README headlines."""
import csv, json, pathlib
R=pathlib.Path(__file__).resolve().parent.parent
agg=list(csv.DictReader(open(R/"results/aggregates.csv")))
assert [r["tinnitus_pct"] for r in agg]==["16.55","15.95","17.97","8.26","23.06","16.93"], agg
assert agg[1]["n_respondents_AUQ191_yes_no"]=="4766" and agg[5]["n_respondents_AUQ191_yes_no"]=="5810"
assert round(23.06-15.95,2)==7.11
cen=list(csv.DictReader(open(R/"results/census.csv")))
codes=[r["code"] for r in cen]
assert sum(c.startswith("naive") for c in codes)==15, codes
assert codes.count("unclassifiable")==1 and codes.count("harmonised-broad")==5
res=json.load(open(R/"results/results.json")); assert res["census"]["broad_naive_pct"]==75.0 and res["score_30"]==21
readme=(R/"README.md").read_text()
for needle in ["17/18","17/23","7.11","cancellation","Preliminary","cancellation"]:
    assert needle.lower() in readme.lower(), needle
print("HEADLINES_OK naive=17/18 broad=17/23 fake_trend=+7.11pp")
