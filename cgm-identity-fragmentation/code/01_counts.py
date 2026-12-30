#!/usr/bin/env python3
"""Reproduce CGM identity-fragmentation counts — openFDA device/event aggregate queries.
Aggregate counts only. Reporting-system audit; NOT incidence/safety."""
import urllib.request, urllib.parse, urllib.error, json, time, pathlib
import os
OUT = pathlib.Path(os.environ.get("OPENBIOLOGY_SCRATCH","/tmp/cgm-identity-fragmentation"))
OUT.mkdir(parents=True,exist_ok=True)
urls=[]
def get(params):
    url="https://api.fda.gov/device/event.json?"+urllib.parse.urlencode(params)
    urls.append(url)
    for a in range(3):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"openbiology-cgm-rerun/1.0"})
            with urllib.request.urlopen(req,timeout=90) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            if a==2: raise
            time.sleep(3*(a+1))
def total(s):
    d=get({"search":s,"limit":1}); return 0 if d is None else d["meta"]["results"]["total"]
def cnt(s,f,lim=100):
    d=get({"search":s,"count":f,"limit":lim}); return [] if d is None else d["results"]

P="date_received:[20230101 TO 20261231]"
Q=P+' AND device.device_report_product_code:"QBJ"'
d=get({"search":Q,"limit":1})
R={"snapshot_last_updated":d["meta"].get("last_updated"),"queried_utc":"2026-12-30"}
R["totals"]={
 "QBJ":total(Q),
 "exact_upper_MONITOR_all":total(P+' AND device.generic_name.exact:"CONTINUOUS GLUCOSE MONITOR"'),
 "QBJ_and_exact_upper":total(Q+' AND device.generic_name.exact:"CONTINUOUS GLUCOSE MONITOR"'),
 "phrase_MONITOR_all":total(P+' AND device.generic_name:"CONTINUOUS GLUCOSE MONITOR"'),
 "QBJ_and_phrase":total(Q+' AND device.generic_name:"CONTINUOUS GLUCOSE MONITOR"'),
 "exact_title_Monitor_all":total(P+' AND device.generic_name.exact:"Continuous Glucose Monitor"'),
 "exact_upper_MONITORING_SYSTEM_all":total(P+' AND device.generic_name.exact:"CONTINUOUS GLUCOSE MONITORING SYSTEM"'),
}
t=R["totals"]; t["missed"]=t["QBJ"]-t["QBJ_and_exact_upper"]
t["capture"]=t["QBJ_and_exact_upper"]/t["QBJ"]; t["outside_QBJ"]=t["exact_upper_MONITOR_all"]-t["QBJ_and_exact_upper"]

R["yearly"]={}
for y in range(2023,2027):
    b=f"date_received:[{y}0101 TO {y}1231]"
    q=total(b+' AND device.device_report_product_code:"QBJ"')
    both=total(b+' AND device.device_report_product_code:"QBJ" AND device.generic_name.exact:"CONTINUOUS GLUCOSE MONITOR"')
    R["yearly"][str(y)]={"QBJ":q,"QBJ_and_exact_upper":both,"capture":both/q if q else None}

R["qbj_generic_exact"]=cnt(Q,"device.generic_name.exact",100)
R["qbj_generic_sum_top100"]=sum(x["count"] for x in R["qbj_generic_exact"])
R["qbj_brand_exact"]=cnt(Q,"device.brand_name.exact",100)
R["qbj_brand_sum_top100"]=sum(x["count"] for x in R["qbj_brand_exact"])
R["qbj_manufacturer_exact"]=cnt(Q,"device.manufacturer_d_name.exact",100)
R["qbj_openfda_device_name"]=cnt(Q,"device.openfda.device_name.exact",10)
R["qbj_report_source"]=cnt(Q,"report_source_code.exact",10)
R["qbj_type_of_report"]=cnt(Q,"type_of_report.exact",10)

gen={x["term"]:x["count"] for x in R["qbj_generic_exact"]}; den=R["qbj_generic_sum_top100"]
ladder=[("exact uppercase MONITOR only",["CONTINUOUS GLUCOSE MONITOR"]),
 ("case-insensitive MONITOR",["CONTINUOUS GLUCOSE MONITOR","Continuous Glucose Monitor"]),
 ("+ MONITORING SYSTEM, case-insensitive",["CONTINUOUS GLUCOSE MONITOR","Continuous Glucose Monitor","CONTINUOUS GLUCOSE MONITORING SYSTEM","Continuous Glucose Monitoring System"]),
 ("+ Integrated/Flash variants, case-insensitive",["CONTINUOUS GLUCOSE MONITOR","Continuous Glucose Monitor","CONTINUOUS GLUCOSE MONITORING SYSTEM","Continuous Glucose Monitoring System","Integrated Continuous Glucose Monitoring System, Factory Calibrated","INTEGRATED CONTINUOUS GLUCOSE MONITORING SYSTEM, FACTORY CALIBRATED","Flash Glucose Monitoring System","FLASH GLUCOSE MONITORING SYSTEM"]),
 ("+ misspelling CONTINUOS",["CONTINUOUS GLUCOSE MONITOR","Continuous Glucose Monitor","CONTINUOUS GLUCOSE MONITORING SYSTEM","Continuous Glucose Monitoring System","Integrated Continuous Glucose Monitoring System, Factory Calibrated","INTEGRATED CONTINUOUS GLUCOSE MONITORING SYSTEM, FACTORY CALIBRATED","Flash Glucose Monitoring System","FLASH GLUCOSE MONITORING SYSTEM","CONTINUOS GLUCOSE MONITORING SYSTEM"])]
R["ladder"]=[{"strategy":n,"terms":ts,"device_entries":sum(gen.get(x,0) for x in ts),
              "share":sum(gen.get(x,0) for x in ts)/den} for n,ts in ladder]

# 2026 partial-year / backfill checks
R["monthly_2026_QBJ"]={str(m):total(f'date_received:[2026{m:02d}01 TO 2026{m:02d}31] AND device.device_report_product_code:"QBJ"') for m in range(1,13)}
R["monthly_2025_QBJ"]={str(m):total(f'date_received:[2025{m:02d}01 TO 2025{m:02d}31] AND device.device_report_product_code:"QBJ"') for m in range(1,13)}
R["dec2026_QBJ"]=R["monthly_2026_QBJ"]["12"]
R["event_year_of_2026_receipts"]={str(y):total(f'date_received:[20260101 TO 20261231] AND date_of_event:[{y}0101 TO {y}1231] AND device.device_report_product_code:"QBJ"') for y in range(2019,2027)}
# title-case emergence by year (device entries within QBJ)
R["generic_by_year"]={str(y):cnt(f'date_received:[{y}0101 TO {y}1231] AND device.device_report_product_code:"QBJ"',"device.generic_name.exact",15) for y in range(2023,2027)}
R["manufacturer_by_year_top5"]={str(y):cnt(f'date_received:[{y}0101 TO {y}1231] AND device.device_report_product_code:"QBJ"',"device.manufacturer_d_name.exact",5) for y in range(2023,2027)}
# adjacent codes
R["adjacent"]={}
for c in ["QBJ","QLG","PQF","MDS","SAF","SBA","QHJ","PHV"]:
    s=P+f' AND device.device_report_product_code:"{c}"'
    R["adjacent"][c]={"reports":total(s),"top_generic":cnt(s,"device.generic_name.exact",5),
                      "openfda_device_name":cnt(s,"device.openfda.device_name.exact",3)}
R["codes_for_exact_upper"]=cnt(P+' AND device.generic_name.exact:"CONTINUOUS GLUCOSE MONITOR"',"device.device_report_product_code.exact",25)
# dedupe structure
R["structure"]={
 "type_initial":total(Q+' AND type_of_report:"Initial submission"'),
 "type_followup":total(Q+' AND type_of_report:"Followup"'),
 "type_both":total(Q+' AND type_of_report:"Initial submission" AND type_of_report:"Followup"'),
 "summary_Y":total(Q+' AND summary_report_flag:"Y"'),
 "summary_N":total(Q+' AND summary_report_flag:"N"'),
 "event_Malfunction":total(Q+' AND event_type:"Malfunction"'),
 "event_Injury":total(Q+' AND event_type:"Injury"'),
 "event_Death":total(Q+' AND event_type:"Death"'),
 "event_Other":total(Q+' AND event_type:"Other"'),
}
R["query_urls"]=urls
(OUT/"independent_results.json").write_text(json.dumps(R,indent=1))
print(json.dumps({k:R[k] for k in ["snapshot_last_updated","totals","yearly","ladder","monthly_2026_QBJ","event_year_of_2026_receipts","structure"]},indent=1))
print("generic top9",R["qbj_generic_exact"][:9],"sum100",R["qbj_generic_sum_top100"])
print("brand top12",R["qbj_brand_exact"][:12],"sum100",R["qbj_brand_sum_top100"])
print("mfr top8",R["qbj_manufacturer_exact"][:8])
print("openfda name",R["qbj_openfda_device_name"],"source",R["qbj_report_source"],"type",R["qbj_type_of_report"])
print("adjacent",{c:v["reports"] for c,v in R["adjacent"].items()})
print("queries",len(urls))

# Compare headline vs frozen aggregates (drift = snapshot moved: warning, not failure)
frozen_path = pathlib.Path(__file__).parent.parent/"results"/"aggregates.json"
if frozen_path.exists():
    F=json.loads(frozen_path.read_text())
    drift=[]
    for k in ["QBJ","QBJ_and_exact_upper","missed"]:
        if F["totals"][k]!=R["totals"][k]: drift.append(f"{k}: frozen {F['totals'][k]} vs live {R['totals'][k]}")
    if F["snapshot_last_updated"]!=R["snapshot_last_updated"]:
        drift.append(f"snapshot: frozen {F['snapshot_last_updated']} vs live {R['snapshot_last_updated']}")
    print("DRIFT_WARNING: "+"; ".join(drift) if drift else "MATCH: headline counts identical to frozen aggregates")
print("fresh counts written to", OUT/"independent_results.json")
