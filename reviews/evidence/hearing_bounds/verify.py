"""Offline check using independent corner enumeration, without importing bounds.py."""
import argparse
import csv
import itertools
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent
REF=dict(zip(["70-74","75-79","80+"],[8725574,7414559,9159407]))
CHECK={
    "2005": (827,661,87,79,619,584,514,667,7,35),
    "2009": (1058,852,127,79,804,759,642,874,5,43),
    "2017": (961,707,184,70,657,523,476,782,32,18)
}


def read(path):
    with path.open() as src:
        return list(csv.DictReader(src))


def close(a,b):
    if not math.isclose(float(a),float(b),abs_tol=0.0000001,rel_tol=0):
        raise ValueError(f"Expected {a}, found {b}")


def scenarios(data,year,target,mix,rule):
    byage={key:[0.,0.,0.] for key in REF}
    for row in data:
        if row["start"]!=year:
            continue
        key, s=row["age"],row["status"]
        close(row["reference"],REF[key])
        if (target=="complete" and s!="complete") or (target=="complete_or_partial" and s=="not_done"):
            continue
        a=byage[key]
        a[0]+=float(row["total_wt"])
        if target=="all_mec_complete_evidence" and s!="complete":
            continue
        prefix="manual_" if rule=="le10" else ""
        a[1]+=float(row[prefix+"positive_wt"])
        a[2]+=float(row[prefix+"negative_wt"])
        if rule=="ear":
            a[2]+=float(row["extra_negative_wt"])
    total=sum(x[0] for x in byage.values())
    values=[]
    for flags in itertools.product((0,1),repeat=3):
        p=0
        for (age,(w,yes,no)),flag in zip(byage.items(),flags):
            if not (w>0 and 0<=yes<=w-no+1e-7):
                raise ValueError("Invalid partition")
            scale=1/total if mix=="crude" else REF[age]/sum(REF.values())/w
            p+=scale*(yes+flag*(w-yes-no))
        values.append(100*p)
    return values


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder",type=Path,default=ROOT)
    folder=parser.parse_args().folder
    data=read(folder/"aggregate.csv")
    rows=read(folder/"bounds.csv")
    changes=read(folder/"changes.csv")
    flow=read(folder/"completion.csv")
    tips=read(folder/"tipping.csv")
    for found,want in zip(map(len,(data,rows,changes,flow,tips)),(27,24,24,9,2)):
        close(found,want)
    for year,want in CHECK.items():
        g={r["status"]:r for r in flow if r["start"]==year}
        c,p,n=[g[s] for s in ("complete","partial","not_done")]
        a={r["target"]:r for r in rows if r["start"]==year and r["mix"]=="crude"}
        z=a["complete"]
        found=(a["all_mec"]["denominator_n"],c["n"],p["n"],n["n"],c["classified_n"],
               z["seven_n"],z["positive_n"],a["all_mec"]["classified_n"],
               c["missing_numeric_n"],c["failed_qc_numeric_n"])
        if tuple(map(int,found))!=want:
            raise ValueError(year)
        close(sum(float(r["share_mec_pct"]) for r in g.values()),100)
        close(sum(float(r["classified_share_mec_pct"]) for r in g.values()),
              100-float(a["all_mec"]["unresolved_pct"]))
    print("PASS three cycle totals, status shares, quality and numeric exclusions.")
    for row in rows:
        y,t,m=row["start"],row["target"],row["mix"]
        close(int(row["classified_n"])+int(row["unresolved_n"]),row["denominator_n"])
        close(float(row["upper"])-float(row["lower"]),row["unresolved_pct"])
        for rule,l,u in [("main","lower","upper"),("ear","lower","ear_only_upper"),
                         ("le10","le10_lower","le10_upper")]:
            xs=scenarios(data,y,t,m,rule)
            close(min(xs),row[l])
            close(max(xs),row[u])
    print("PASS all 72 cycle intervals by eight binary age assignments each.")
    for row in changes:
        t,m=row["target"],row["mix"]
        for rule,prefix in [("main",""),("ear","ear_only_"),("le10","le10_")]:
            a,b=[scenarios(data,row[key],t,m,rule) for key in ("start","end")]
            diffs=[late-early for late in b for early in a]
            close(min(diffs),row[prefix+"lower_pp"])
            close(max(diffs),row[prefix+"upper_pp"])
    print("PASS all 72 change intervals by 64 corner assignments per comparison.")
    for tip in tips:
        a,b=[scenarios(data,y,"all_mec",tip["mix"],"main") for y in ("2005","2017")]
        if not max(a)-min(a)>max(b)-min(b)>min(a)-min(b)>0:
            raise ValueError("Tipping conditions changed.")
        close(min(b)+(max(b)-min(b))*float(tip["necessary_q1_minus_q0_pp"])/100,min(a))
        close(min(a)+(max(a)-min(a))*float(tip["max_possible_q0_pct"])/100,max(b))
        close((max(a)-min(a))/(max(b)-min(b)),tip["slope"])
    print("PASS both necessary reversal inequalities at the continuous boundary.")


if __name__=="__main__":
    main()
