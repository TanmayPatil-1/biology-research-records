"""Rebuild paired rule comparisons from CDC public releases and a fixed SEER reference.

Run python quality.py --refresh --out NEW or --inputs DIR. Writes aggregate results only.
"""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from urllib.request import urlopen, Request

from lxml import html
import numpy as np
import pandas as pd
from scipy.stats import t

ROOT = Path(__file__).resolve().parent
CYCLES = {"D": 2005, "F": 2009, "J": 2017}
FREQ = ["500","1K1","2K","4K","3K","6K","8K","1K2"]


def check(value, msg):
    if not value:
        raise ValueError(msg)


def access(inputs):
    with (ROOT/"sources.csv").open() as f:
        spec = {r["file"]:r for r in csv.DictReader(f) if r["category"] == "replay"}

    def get(name):
        row = spec[name]
        if inputs:
            raw = (inputs/name).read_bytes()
        else:
            check(row["url"].startswith(("https://wwwn.cdc.gov/", "https://seer.cancer.gov/")),
                  "unexpected archive host")
            for i in range(3):
                try:
                    with urlopen(Request(row["url"], headers={"User-Agent": "PublicSurveyReview/1.0"}),
                                 timeout=40) as response:
                        raw = response.read()
                    break
                except OSError:
                    if i == 2:
                        raise
        check(hashlib.sha256(raw).hexdigest() == row["sha256"], "source changed: "+name)
        return raw
    return get


def standard(raw):
    dom = html.fromstring(raw)
    tables = [tab for tab in dom.xpath("//table") if "2000 U.S. Standard Population"
              in " ".join(tab.text_content().split())]
    check(len(tables)==1, "SEER U.S. reference table")
    rows = [[" ".join(cell.text_content().split()) for cell in row] for row in tables[0].xpath(".//tr")]
    check("2000 U.S. Standard Population" in rows[0][2], "SEER reference header")
    counts = {r[0]:int(r[2].replace(",","")) for r in rows[1:] if len(r)>=3 and
              r[0] in ("70-74 years","75-79 years","80-84 years","85+ years")}
    check(list(counts.values()) == [8725574,7414559,4900234,4259173], "age reference changed")
    return np.array([counts["70-74 years"], counts["75-79 years"],
                     counts["80-84 years"]+counts["85+ years"]])


def frame(tag, raw):
    def load(stem):
        key = ("P_"+stem if tag == "P" else stem+"_"+tag) + ".xpt"
        return pd.read_sas(io.BytesIO(raw(key)),format="xport")
    d = load("AUX").merge(load("DEMO"),on="SEQN",validate="one_to_one")
    d = d[d.RIDAGEYR>=20].copy().reset_index(drop=True)
    check(((d.RIDAGEYR>=70) == (tag in ("D","F","J","P"))).all(), "cycle ages")
    check((d.RIDSTATR==2).all(), "MEC status")
    return d


def measurements(d, prefix):
    columns = ["AUX"+prefix+("5C" if prefix=="R" and f=="500" else f)+e
               for f in FREQ for e in ["R","L"]]
    data = d[columns].to_numpy().reshape(-1,8,2)
    check((numeric(data) | np.isnan(data) | np.isin(data,[666,888])).all(), "unexpected code")
    return data


def numeric(a):
    return (a >= -10) & (a <= 120)


def prior(tag,d,u):
    four = numeric(u[:,:4]).all(axis=(1,2))
    hf = numeric(u[:,5:7]).all(axis=(1,2))
    return dict(release=tag, adult_n=len(d), pta4_n=four.sum(), invalid_6_or_8=(four&~hf).sum())


def definitions(d,u,r):
    complete = d.AUAEXSTS.to_numpy()==1
    normal = ((d.AUXOTSPL==1) & (d.AUXROTSP==1)).to_numpy()
    contra = d[["AUX"+ear+"O"+a for ear in "LR" for a in ["EXC","IMC","ABN"]]].eq(1).any(axis=1).to_numpy()
    collapse = d[["AUXLOCOL","AUXROCOL"]].eq(1).any(axis=1).to_numpy()
    # The second 1 kHz read in AUXU is separate from an AUXR crossover retest.
    agreement = np.abs(u[:,1]-u[:,7])
    both = numeric(u[:,[1,7]]).all(axis=(1,2))
    consistency10 = both & (agreement<=10).all(axis=1)
    consistency5 = both & (agreement<10).all(axis=1)
    retest_both = numeric(r[:,1]) & numeric(r[:,7])
    retest_gap = np.abs(r[:,1]-r[:,7])
    retest_ok = (~retest_both | (retest_gap<10)).all(axis=1)
    protocol = complete & consistency10
    strict = complete & consistency5 & retest_ok
    ordinary = np.where(numeric(r),r,u)
    # A recorded sentinel on a retest now supersedes a numeric first read.
    recorded = np.where(np.isnan(r),u,r)
    # An asymmetry flag is a measurement sensitivity screen. It does not prove
    # that a retest was necessary, feasible, performed or omitted.
    high = u[:,:4] - u[:,:4,::-1]
    flagged = (high >= np.array([25,25,40,40])[None,:,None]) & numeric(u[:,:4]) & numeric(u[:,:4,::-1])
    unconfirmed = (flagged & ~numeric(r[:,:4])).any(axis=(1,2))
    mean1k = u.copy()
    mean1k[:,1] = (u[:,1]+u[:,7])/2
    status = np.ones(len(d),dtype=bool)
    primary4 = numeric(u[:,:4]).all(axis=(1,2))
    ue = complete & primary4
    audit = dict(complete_with_pta4=ue.sum(), over_10_or_missing=(ue & ~consistency10).sum(),
                 exactly_10=(ue & consistency10 & ~consistency5).sum(),
                 any_auxr=(ue & ~np.isnan(r).all(axis=(1,2))).sum(),
                 insert_contra_flag=(ue & contra).sum(), collapse_flag=(ue & collapse).sum(),
                 asymmetric_4=(ue & flagged.any(axis=(1,2))).sum(),
                 unresolved_4=(ue & unconfirmed).sum())
    rules = {
        "reconstruct": (status,u),
        "exam_complete": (complete,u),
        "protocol10": (protocol,u),
        "strict_repeat": (complete & consistency5,u),
        "strict_1k_mean": (complete & consistency5,mean1k),
        "prefer_numeric_retest": (protocol,ordinary),
        "strict": (strict,recorded),
        "strict_no_contra": (strict & ~contra,recorded),
        "strict_no_collapse": (strict & ~collapse,recorded),
        "strict_normal_ears": (strict & normal,recorded),
        "strict_normal_confirmed": (strict & normal & ~unconfirmed,recorded),
        "strict_normal_no_trigger": (strict & normal & ~flagged.any(axis=(1,2)),recorded),
        "outside_666_ok": (status,u),
        "strict_outside_666_ok": (strict,recorded),
        "reported_666_as126": (status,np.where(u==666,126,u))
    }
    for rule,(elig,a) in rules.items():
        usable = numeric(a)
        if rule.endswith("_666_ok"):
            usable[:,4:7] |= (a[:,4:7]==666)
        if rule == "reported_666_as126":
            usable |= (a==126)
        seven = elig & usable[:,:7].all(axis=(1,2))
        four = elig & usable[:,:4].all(axis=(1,2))
        # One event definition on the shared four-frequency support.
        event = (a[:,:4].sum(axis=1)>=80).all(axis=1)
        check((~seven|four).all(), "eligibility nesting")
        outside666 = (a[:,4:7]==666).any(axis=(1,2))
        eight666 = (a[:,6]==666).any(axis=1)
        yield rule,seven,four,event,audit,outside666,eight666


class Survey:
    def __init__(self, d, counts):
        # SDMVSTRA and SDMVPSU supply masked design units. Include zero domains.
        self.w = d.WTMEC2YR.to_numpy()
        check((self.w>0).all(), "weights")
        self.ref = counts/counts.sum()
        self.age = np.digitize(d.RIDAGEYR,[75,80])
        self.male = d.RIAGENDR.to_numpy()==1
        self.idx, ids = pd.factorize(pd.MultiIndex.from_frame(d[["SDMVSTRA","SDMVPSU"]]))
        _,self.s = np.unique(ids.get_level_values(0),return_inverse=True)
        self.m = np.bincount(self.s)
        check(self.m.min()>=2,"singleton stratum")
        self.df = len(ids)-len(self.m)

    def score(self,u):
        q = np.bincount(self.idx,weights=u)
        means = np.bincount(self.s,weights=q)/self.m
        return (q-means[self.s])*np.sqrt(self.m[self.s]/(self.m[self.s]-1))

    def ratio(self,mask,case):
        w = self.w*mask
        check(w.sum()>0,"empty age cell")
        p = np.average(case,weights=w)
        return p,self.score(w*(case-p)/w.sum())

    def estimate(self,mask,case,adjust):
        if not adjust:
            return self.ratio(mask,case)
        values,scores = zip(*(self.ratio(mask & (self.age==i),case) for i in range(3)))
        return self.ref@values,self.ref@np.stack(scores)


def interval(change,variance,df):
    se = np.sqrt(variance)
    half = t.ppf(.975,df)*se
    return dict(delta_pp=change*100,se_pp=se*100,low=100*(change-half),high=100*(change+half))


def calculate(raw):
    counts = standard(raw("std19.htm"))
    output = {k:[] for k in ["rules","contrasts","sex","quality_counts","prior","standard","age_cells"]}
    for age,n in zip(["70-74","75-79","80+"],counts):
        output["standard"].append(dict(age=age,year_2000_n=n,weight=n/counts.sum()))
    records = {}
    for tag,y in CYCLES.items():
        d = frame(tag,raw)
        u,r = measurements(d,"U"),measurements(d,"R")
        survey = Survey(d,counts)
        for rule,seven,four,case,audit,outside666,eight666 in definitions(d,u,r):
            if rule in ("reconstruct","strict","outside_666_ok","strict_normal_no_trigger"):
                labels = ["70-74","75-79","80+"]
                pairs = []
                for j in range(3):
                    b = survey.age==j
                    p,v = survey.ratio(seven&b,case)
                    q,u4 = survey.ratio(four&b,case)
                    pairs.append((p,q,u4-v))
                scores = np.stack([s for p,q,s in pairs])
                cov = scores@scores.T
                for j,(p,q,s) in enumerate(pairs):
                    b = survey.age==j
                    output["age_cells"].append(dict(start=y,rule=rule,age=labels[j],
                        n7=(seven&b).sum(), n4=(four&b).sum(), W7=survey.w[seven&b].sum(),
                        W4=survey.w[four&b].sum(), rate7=p*100, rate4=q*100,
                        cov70=cov[j,0], cov75=cov[j,1], cov80=cov[j,2]))
            if rule == "reconstruct":
                output["quality_counts"].append(dict(start=y,**audit))
            for adj in (False,True):
                meta = dict(start=y,rule=rule,age_adjusted=int(adj))
                p,s = survey.estimate(seven,case,adj)
                q,v = survey.estimate(four,case,adj)
                records[rule,adj,y] = p,q,s,v,survey.df
                output["rules"].append(dict(**meta,n7=seven.sum(),n4=four.sum(),
                    added_cases=((four&~seven)&case).sum(),added=(four&~seven).sum(),
                    added_with_666=(four&~seven&outside666).sum(),
                    added_with_8k666=(four&~seven&eight666).sum(),
                    rate7=100*p,rate4=100*q,df=survey.df,
                    **interval(q-p,(v-s)@(v-s),survey.df)))
                if rule in ("reconstruct","strict","strict_normal_confirmed","strict_outside_666_ok"):
                    gap = []
                    for mask in (seven,four):
                        e,x = survey.estimate(mask&survey.male,case,adj)
                        f,z = survey.estimate(mask&~survey.male,case,adj)
                        gap.append((e-f,x-z))
                    (g,u7),(h,u4) = gap
                    output["sex"].append(dict(**meta,gap7_pp=100*g,gap4_pp=100*h,
                        **interval(h-g,(u4-u7)@(u4-u7),survey.df)))
    for (rule,adj,y),(p,q,s,v,df) in records.items():
        if y==2017:
            continue
        a,b,x,z,dl = records[rule,adj,2017]
        # Each contrast is paired within release. Calendar cycles are disjoint.
        changed = (b-a)-(q-p)
        variance = (z-x)@(z-x)+(v-s)@(v-s)
        output["contrasts"].append(dict(start=y,end=2017,rule=rule,age_adjusted=int(adj),
            change7_pp=100*(a-p),change4_pp=100*(b-q),df=df+dl,**interval(changed,variance,df+dl)))
    # Reproduce the closest prior work's unweighted eligibility counts. P overlaps J.
    for tag in ["G","I","P"]:
        d = frame(tag,raw)
        output["prior"].append(prior(tag,d,measurements(d,"U")))
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--refresh",action="store_true")
    source.add_argument("--inputs",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    results=calculate(access(args.inputs))
    args.out.mkdir(exist_ok=True,parents=True)
    for name,rows in results.items():
        with (args.out/(name+".csv")).open("w",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k:format(q,".11g") if isinstance(q,(float,np.floating)) else q
                                 for k,q in row.items()})
    print("PASS public-source hashes, age support, nested eligibility, masked design and weights.")


if __name__ == "__main__":
    main()
