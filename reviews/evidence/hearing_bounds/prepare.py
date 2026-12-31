"""Read public sources into memory. Write only age-by-status aggregates for adults 70+."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd
from lxml import html

ROOT = Path(__file__).resolve().parent


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def read_raw(source):
    with (ROOT/"sources.csv").open() as handle:
        files = {r["file"]:r for r in csv.DictReader(handle) if r["category"]=="replay"}

    def read(key):
        src = files[key]
        if source is not None:
            payload = (source/key).read_bytes()
        else:
            check(src["url"].startswith(("https://wwwn.cdc.gov/","https://seer.cancer.gov/")), "host")
            for attempt in range(3):
                try:
                    with urlopen(Request(src["url"],headers={"User-Agent":"SurveyBounds/1.0"}),
                                 timeout=40) as response:
                        payload=response.read()
                    break
                except OSError:
                    if attempt==2:
                        raise
        check(hashlib.sha256(payload).hexdigest()==src["sha256"], f"Changed bytes for {key}")
        return payload
    return read


def standard(raw):
    tree=html.fromstring(raw("std19.htm"))
    [table]=[tab for tab in tree.xpath("//table") if "2000 U.S. Standard Population"
             in " ".join(tab.text_content().split())]
    counts={"70-74":0, "75-79":0, "80+":0}
    for row in table.xpath(".//tr"):
        key=row[0].text_content().split()[0]
        if key in ["70-74","75-79","80-84","85+"]:
            counts[key if key in counts else "80+"]+=int(row[2].text_content().replace(",",""))
    check(list(counts.values())==[8725574,7414559,9159407],"SEER P25-1130")
    return counts


def survey(raw,tag,year,reference):
    def load(name):
        return pd.read_sas(io.BytesIO(raw(f"{name}_{tag}.xpt")),format="xport").set_index("SEQN")
    demo=load("DEMO")
    # Start from demographics, independently of the audiogram and its completeness.
    population=demo[(demo.RIDSTATR==2)&(demo.RIDAGEYR>=70)]
    d=population.join(load("AUX").filter(regex="^(AUAEXSTS|AUXU|AUXR)"),
                      how="left",validate="one_to_one")
    check(len(d)==len(population) and d.WTMEC2YR.gt(0).all(),"MEC frame")
    check(d.AUAEXSTS.isin([1,2,3]).all(),"Missing or unmatched component status")
    status=d.AUAEXSTS.to_numpy()
    age=d.RIDAGEYR.to_numpy()
    weight=d.WTMEC2YR.to_numpy()
    def cube(prefix):
        columns=[]
        for f in ("500","1K1","2K","4K","1K2","3K","6K","8K"):
            name="5C" if prefix=="R" and f=="500" else f
            columns.extend(["AUX"+prefix+name+ear for ear in "RL"])
        return d[columns].to_numpy().reshape(-1,8,2)

    def valid(x):
        return (x>=-10)&(x<=120)
    u,r=cube("U"),cube("R")
    for matrix in (u,r):
        check((np.isnan(matrix)|np.isin(matrix,[666,888])|valid(matrix)).all(),"unexpected code")
    repeat=valid(u[:,1]) & valid(u[:,4]) & (abs(u[:,1]-u[:,4])<10)
    two_insert=valid(r[:,1]) & valid(r[:,4])
    repeat &= (~two_insert) | (abs(r[:,1]-r[:,4])<10)
    manual = valid(u[:,1]) & valid(u[:,4]) & (abs(u[:,1]-u[:,4])<=10)
    manual &= (~two_insert) | (abs(r[:,1]-r[:,4])<=10)
    # A recorded retest supersedes the first measurement, including no-response codes.
    a=np.where(np.isnan(r),u,r)
    measured=valid(a[:,:4]).all(axis=1)
    numeric4=measured.all(axis=1)
    # Never average sentinels. Evaluate the outcome only for measured ears passing QC.
    ears=repeat & measured
    totals=np.full_like(ears,np.nan,dtype=float)
    totals[ears]=a[:,:4].transpose(0,2,1)[ears].sum(axis=1)
    yes=(totals>=80).all(axis=1)
    negative=(totals<80).any(axis=1)
    strict_no=repeat.all(axis=1)&negative
    check(((yes|strict_no) == ears.all(axis=1)).all(), "one-sided classified noncase")
    classified=yes|strict_no
    extra_no=negative & ~strict_no
    relaxed=(manual & measured).all(axis=1)
    new_relaxed=relaxed & ~classified
    added_yes=np.zeros(len(d),dtype=bool)
    added_yes[new_relaxed]=(a[new_relaxed,:4].sum(axis=1)>=80).all(axis=1)
    check((~classified|relaxed).all(), "relaxed must retain all classified")
    numeric7=classified & valid(a[:,5:]).all(axis=(1,2))
    check(not (classified & (status==3)).any(),"classified absent exams")
    for j,age_band in enumerate(reference):
        for code,group in [(1,"complete"),(2,"partial"),(3,"not_done")]:
            selected=(status==code)&(np.digitize(age,[75,80])==j)
            check(selected.sum()>=10,"small status-age bin")
            row=dict(start=year,age=age_band,reference=reference[age_band],status=group)
            for key,mask in [("total",selected),("seven",numeric7),("positive",yes),
                             ("negative",strict_no),("extra_negative",extra_no),
                             ("numeric4",numeric4),("manual_positive",yes|added_yes),
                             ("manual_negative",relaxed&~(yes|added_yes))]:
                row[key+"_n"]=int((selected&mask).sum())
                row[key+"_wt"]=round(float(weight[selected&mask].sum()), 4)
            yield row


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--inputs",type=Path)
    group.add_argument("--refresh",action="store_true")
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    raw=read_raw(args.inputs)
    counts=standard(raw)
    rows=[r for tag,year in zip("DFJ",[2005,2009,2017]) for r in survey(raw,tag,year,counts)]
    with args.out.open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS source hashes, age reference, MEC denominator and masked outcome checks.")


if __name__=="__main__":
    main()
