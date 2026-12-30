#!/usr/bin/env python3
"""DailyMed SPL XML check for the hand sample: boxed-warning section
(LOINC 34066-1) contains 'probable dementia'? Also captures SPL
published/effective dates + version to test effective_time confusion.
DailyMed is openFDA's upstream SPL source: validates field pipeline,
not label content vs FDA approval letters. Sample file is read from
results/validation_sample.csv (written by code/01_census.py)."""
import csv, re, urllib.request, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); PKG=os.path.dirname(HERE)
src=os.path.join(PKG,"results","validation_sample.csv")
rows=list(csv.DictReader(open(src))); out=[]
for r in rows:
    url=f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{r['set_id']}.xml"
    try:
        with urllib.request.urlopen(url,timeout=60) as resp:
            xml=resp.read().decode("utf-8","ignore")
    except Exception as e:
        out.append({**r,"dailymed_status":f"fetch_error:{e}","dailymed_boxed_dementia":"",
                    "agree":"","spl_effective":"","spl_version":""}); continue
    secs=re.findall(r'code="34066-1".*?</section>',xml,re.S)
    boxed=re.sub(r"<[^>]+>"," "," ".join(secs)).lower()
    has="probable dementia" in boxed
    eff=re.search(r'<effectiveTime value="(\d{8})"',xml)
    ver=re.search(r'<versionNumber value="(\d+)"',xml)
    out.append({**r,"dailymed_status":f"ok_sections={len(secs)}",
                "dailymed_boxed_dementia":has,
                "agree":str(has).lower()==r["marker_old_box"].lower(),
                "spl_effective":eff.group(1) if eff else "",
                "spl_version":ver.group(1) if ver else ""})
    print(r["idx"],r["brand"][:36],"marker",r["marker_old_box"],"dailymed",has,
          "eff_openfda",r["effective_time"],"eff_spl",out[-1]["spl_effective"])
dst=os.path.join(PKG,"results","validation_dailymed.csv")
with open(dst,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
agree=sum(1 for x in out if x.get("agree") is True)
eff_match=sum(1 for x in out if x["spl_effective"]==x["effective_time"])
print(json.dumps({"n":len(out),"agree":agree,"spl_effective_matches_openfda":eff_match}))
