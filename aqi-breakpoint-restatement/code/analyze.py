#!/usr/bin/env python3
"""H7 independent rerun + sensitivities for PM2.5 AQI breakpoint restatement.
Aggregates only. Inputs in $AQI_DATA (default /tmp/aqi-data):
 daily_88101_{2019,2023}.zip  (required)
 daily_88502_{2019,2023}.zip  (optional sensitivity)
 daily_{44201,81102,42602}_{2019,2023}.zip (optional four-pollutant variant; CO 42101 + SO2 42401 omitted by design)
 co-est2019-alldata.csv, co-est2023-alldata.csv (Census, optional pop-weight)
Outputs results/results.json + results/table.csv next to package root.
"""
import zipfile, csv, io, os, json, collections, math, statistics

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("AQI_DATA", "/tmp/aqi-data")
OUT = os.path.join(BASE, "..", "results"); os.makedirs(OUT, exist_ok=True)
CATS = ["Good","Moderate","USG","Unhealthy","VeryUnhealthy","Hazardous"]
OLD_B = [12.0,35.4,55.4,150.4,250.4,math.inf]
NEW_B = [9.0,35.4,55.4,125.4,225.4,math.inf]
OLD_BPS=[(0,12.0,0,50),(12.1,35.4,51,100),(35.5,55.4,101,150),(55.5,150.4,151,200),(150.5,250.4,201,300),(250.5,350.4,301,400),(350.5,500.4,401,500)]
NEW_BPS=[(0,9.0,0,50),(9.1,35.4,51,100),(35.5,55.4,101,150),(55.5,125.4,151,200),(125.5,225.4,201,300),(225.5,325.4,301,500)]

def trunc(c): return math.floor(c*10+1e-9)/10
def cat(c,bounds):
    c=trunc(c)
    for i,b in enumerate(bounds):
        if c<=b: return i
    return 5
def aqi_pm(c,bps):
    c=trunc(c)
    for lo,hi,ilo,ihi in bps:
        if c<=hi: return round((ihi-ilo)/(hi-lo)*(c-lo)+ilo)
    return 500
def cat_of_aqi(a):
    return 0 if a<=50 else 1 if a<=100 else 2 if a<=150 else 3 if a<=200 else 4 if a<=300 else 5

def read_pm(year, param):
    """Return (monitor concs, county-day max conc dict, aqi validation counts)."""
    path=os.path.join(DATA,f"daily_{param}_{year}.zip")
    if not os.path.exists(path): return None
    try: z=zipfile.ZipFile(path); name=z.namelist()[0]
    except zipfile.BadZipFile: print("SKIP incomplete",path); return None
    mon=[]; county={}; val=[0,0,0]  # n, within1 old, within1 new
    with z.open(name) as f:
        for row in csv.DictReader(io.TextIOWrapper(f,encoding="utf-8",errors="replace")):
            if param=="88101" and row["Pollutant Standard"]!="PM25 24-hour 2012": continue
            if param=="88502" and row["Sample Duration"] not in ("24 HOUR","24-HR BLK AVG"): continue
            if row["Event Type"]=="Excluded": continue
            try: c=float(row["Arithmetic Mean"])
            except (ValueError,TypeError): continue
            if c<0: continue
            mon.append(c)
            k=(row["State Code"],row["County Code"],row["Date Local"])
            if k not in county or c>county[k][0]: county[k]=(c,row["State Name"])
            if row["AQI"]:
                val[0]+=1
                val[1]+=abs(aqi_pm(c,OLD_BPS)-float(row["AQI"]))<=1
                val[2]+=abs(aqi_pm(c,NEW_BPS)-float(row["AQI"]))<=1
    return mon,county,val

def read_other_aqi(year,param):
    """County-day max file-AQI for a non-PM2.5 pollutant (breakpoints unchanged 2024).
    Ozone: only 8-hr standard rows; others: any row with AQI, max per county-day."""
    path=os.path.join(DATA,f"daily_{param}_{year}.zip")
    if not os.path.exists(path): return None
    try: z=zipfile.ZipFile(path); name=z.namelist()[0]
    except zipfile.BadZipFile: print("SKIP incomplete",path); return None
    county={}
    with z.open(name) as f:
        for row in csv.DictReader(io.TextIOWrapper(f,encoding="utf-8",errors="replace")):
            if row["Event Type"]=="Excluded": continue
            if param=="44201" and "8-hour" not in row["Pollutant Standard"] and "8 Hour" not in row["Pollutant Standard"]: continue
            if not row["AQI"]: continue
            try: a=float(row["AQI"])
            except ValueError: continue
            k=(row["State Code"],row["County Code"],row["Date Local"])
            if k not in county or a>county[k]: county[k]=a
    return county

def load_pop(year):
    fn = "co-est2019-alldata.csv" if year==2019 else "co-est2023-alldata.csv"
    col = "POPESTIMATE2019" if year==2019 else "POPESTIMATE2023"
    path=os.path.join(DATA,fn)
    if not os.path.exists(path): return {}
    pop={}
    with open(path,encoding="latin-1") as f:
        for row in csv.DictReader(f):
            if row["SUMLEV"]!="050": continue
            try: pop[(row["STATE"].zfill(2),row["COUNTY"].zfill(3))]=int(row[col])
            except (ValueError,KeyError): pass
    return pop

def tab(vals):
    mig=collections.Counter(); oc=collections.Counter(); nc=collections.Counter()
    for c in vals:
        o,n=cat(c,OLD_B),cat(c,NEW_B); mig[(o,n)]+=1; oc[o]+=1; nc[n]+=1
    tot=len(vals); ch=sum(v for (o,n),v in mig.items() if o!=n)
    return {"n":tot,"changed":ch,"changed_pct":round(100*ch/tot,2),
      "old":{CATS[i]:oc[i] for i in range(6)},"new":{CATS[i]:nc[i] for i in range(6)},
      "good_share_old_pct":round(100*oc[0]/tot,2),"good_share_new_pct":round(100*nc[0]/tot,2),
      "moderate_inflation_x":round(nc[1]/oc[1],3) if oc[1] else None,
      "migration":{f"{CATS[o]}->{CATS[n]}":v for (o,n),v in sorted(mig.items()) if o!=n}}

results={}
for year in (2019,2023):
    mon,county,val = read_pm(year,"88101")
    pop = load_pop(year)
    r={"monitor_days":tab(mon),"county_days_max_monitor":tab([v[0] for v in county.values()]),
       "aqi_field_validation":{"n":val[0],"within1_old_pct":round(100*val[1]/val[0],3),
                               "within1_new_pct":round(100*val[2]/val[0],3)}}
    # counties >=300 days
    byco=collections.defaultdict(lambda:[0,0])
    for (sc,cc,d),(c,st) in county.items():
        byco[(sc,cc)][0]+=1; byco[(sc,cc)][1]+=cat(c,OLD_B)!=cat(c,NEW_B)
    full=[ch for n,ch in byco.values() if n>=300]
    r["counties_ge300"]={"n":len(full),"median_changed":statistics.median(full),
        "p90_changed":sorted(full)[int(.9*len(full))],"max_changed":max(full),
        "share_ge30_pct":round(100*sum(x>=30 for x in full)/len(full),1)}
    # population weighting (monitored counties; whole county pop assigned county max-monitor category)
    if pop:
        tot_pd=ch_pd=gm_pd=0; matched=0; counties_seen=set()
        for (sc,cc,d),(c,st) in county.items():
            p=pop.get((sc,cc))
            if p is None: continue
            matched+=1; counties_seen.add((sc,cc)); tot_pd+=p
            if cat(c,OLD_B)!=cat(c,NEW_B): ch_pd+=p
            if cat(c,OLD_B)==0 and cat(c,NEW_B)==1: gm_pd+=p
        r["population_weighted"]={"county_days_matched":matched,"counties":len(counties_seen),
          "person_days_total":tot_pd,"person_days_changed":ch_pd,
          "changed_pct_popweighted":round(100*ch_pd/tot_pd,2),
          "person_days_good_to_moderate":gm_pd,
          "monitored_county_population":sum(pop[k] for k in counties_seen if k in pop)}
    # 88502 sensitivity: combined county-day max over 88101+88502
    other=read_pm(year,"88502")
    if other:
        _,county2,_=other
        comb=dict(county)
        for k,v in county2.items():
            if k not in comb or v[0]>comb[k][0]: comb[k]=v
        r["county_days_88101_plus_88502"]=tab([v[0] for v in comb.values()])
        r["county_days_88502_only"]=tab([v[0] for v in county2.values()])
    # four-pollutant overall-AQI variant (CO/SO2 omitted)
    others={}
    for param in ("44201","81102","42602"):  # CO/SO2 omitted even if files present
        o=read_other_aqi(year,param)
        if o: others[param]=o
    if others:
        keys=set(county)
        for o in others.values(): keys|=set(o)
        mig=collections.Counter(); n=0; pm_only_changed_but_overall_same=0
        for k in keys:
            other_aqi=max([o[k] for o in others.values() if k in o],default=None)
            if k in county:
                c=county[k][0]
                old_a=max(aqi_pm(c,OLD_BPS),other_aqi or 0); new_a=max(aqi_pm(c,NEW_BPS),other_aqi or 0)
            else:
                old_a=new_a=other_aqi
            o,nn=cat_of_aqi(old_a),cat_of_aqi(new_a); mig[(o,nn)]+=1; n+=1
            if k in county and cat(county[k][0],OLD_B)!=cat(county[k][0],NEW_B) and o==nn:
                pm_only_changed_but_overall_same+=1
        ch=sum(v for (o,nn),v in mig.items() if o!=nn)
        # restricted denominator: county-days with PM2.5 monitor (comparable to PM-only headline)
        mig2=collections.Counter()
        for k,(c,st) in county.items():
            other_aqi=max([o[k] for o in others.values() if k in o],default=None)
            mig2[(cat_of_aqi(max(aqi_pm(c,OLD_BPS),other_aqi or 0)),
                  cat_of_aqi(max(aqi_pm(c,NEW_BPS),other_aqi or 0)))]+=1
        ch2=sum(v for (o,nn),v in mig2.items() if o!=nn)
        r["all_pollutant_overall_aqi"]={"pollutants_included":["PM2.5 88101"]+sorted(others),
          "county_days_any_pollutant":n,"changed":ch,"changed_pct":round(100*ch/n,2),
          "restricted_to_pm_county_days":{"n":len(county),"changed":ch2,
            "changed_pct":round(100*ch2/len(county),2),
            "migration":{f"{CATS[o]}->{CATS[nn]}":v for (o,nn),v in sorted(mig2.items()) if o!=nn}},
          "migration":{f"{CATS[o]}->{CATS[nn]}":v for (o,nn),v in sorted(mig.items()) if o!=nn},
          "pm_changed_but_overall_unchanged":pm_only_changed_but_overall_same}
    results[str(year)]=r
    print(year,json.dumps(r,indent=1)[:3000])

with open(os.path.join(OUT,"results.json"),"w") as f: json.dump(results,f,indent=1)
with open(os.path.join(OUT,"table.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","unit","n","changed","changed_pct"])
    for y,r in results.items():
        for unit in ("monitor_days","county_days_max_monitor","county_days_88101_plus_88502"):
            if unit in r: w.writerow([y,unit,r[unit]["n"],r[unit]["changed"],r[unit]["changed_pct"]])
        if "population_weighted" in r:
            p=r["population_weighted"]; w.writerow([y,"person_days_popweighted",p["person_days_total"],p["person_days_changed"],p["changed_pct_popweighted"]])
        if "all_pollutant_overall_aqi" in r:
            a=r["all_pollutant_overall_aqi"]
            rp=a["restricted_to_pm_county_days"]; w.writerow([y,"all_pollutant_pm_county_days",rp["n"],rp["changed"],rp["changed_pct"]])
            w.writerow([y,"all_pollutant_any_pollutant_county_days",a["county_days_any_pollutant"],a["changed"],a["changed_pct"]])
print("wrote",OUT)
