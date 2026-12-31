"""Alternative complete-exam implementation using labeled per-ear columns, no record output."""
import argparse
import io
from pathlib import Path

import numpy as np
import pandas as pd

from quality import ROOT, access


def direct(tag,raw):
    def tab(k):
        b=raw(f"{k}_{tag}.xpt")
        return pd.read_sas(io.BytesIO(b),format="xport").set_index("SEQN")

    demo,aux=tab("DEMO"),tab("AUX")
    d=demo[(demo.RIDAGEYR>=70)&(demo.RIDSTATR==2)].join(aux.filter(regex="^AU"))
    allowed=d.AUAEXSTS.eq(1)
    valid4=allowed.copy()
    valid7=allowed.copy()
    case=pd.Series(True,index=d.index)
    no_response=pd.Series(False,index=d.index)
    for side in ["L","R"]:
        u,v=d["AUXU1K1"+side],d["AUXU1K2"+side]
        allowed &= u.between(-10,120) & v.between(-10,120) & ((u-v).abs()<=5)
        a,b=d["AUXR1K1"+side],d["AUXR1K2"+side]
        pair=a.between(-10,120)&b.between(-10,120)
        allowed &= (~pair) | ((a-b).abs()<=5)
        total=0
        for freq in ["1K1","500","2K","4K","3K","6K","8K"]:
            v=d["AUXR"+("5C" if freq=="500" else freq)+side].fillna(d["AUXU"+freq+side])
            good=v.between(-10,120)
            valid7 &= good
            if freq in ["1K1","500","2K","4K"]:
                valid4 &= good
                total=total+v
            else:
                no_response |= v.eq(666)
        case &= total.ge(80)
    valid4 &= allowed
    valid7 &= allowed
    if not (valid4&~valid7).equals(valid4&no_response):
        raise ValueError("Outside 666 does not account for the entire contrast")
    result=[]
    for fixed in [False,True]:
        parts = ([(70,74,8725574),(75,79,7414559),(80,100,9159407)]
                 if fixed else [(70,100,1)])
        rates=[]
        scores=[]
        for domain in (valid7,valid4):
            mean=0
            score=pd.Series(0.,index=d.index)
            for low,high,total in parts:
                ref=total/sum(p[2] for p in parts)
                w=d.WTMEC2YR.where(domain & d.RIDAGEYR.between(low,high),0)
                w=w/w.sum()
                estimate=w[case].sum()
                mean+=ref*estimate
                score+=ref*w*(case.astype(float)-estimate)
            rates.append(mean*100)
            scores.append(score)
        cl=(scores[1]-scores[0]).groupby([d.SDMVSTRA,d.SDMVPSU]).sum()
        se=100*np.sqrt(sum(len(z)*z.var(ddof=1) for _,z in cl.groupby(level=0)))
        result.append([valid7.sum(),valid4.sum(),(valid4&~valid7&case).sum(),*rates,se])
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--refresh",action="store_true")
    group.add_argument("--inputs",type=Path)
    args=parser.parse_args()
    raw=access(args.inputs)
    rows=pd.read_csv(ROOT/"results"/"rules.csv")
    for tag,y in zip("DFJ",[2005,2009,2017]):
        tab=rows[(rows.rule=="strict")&(rows.start==y)].sort_values("age_adjusted")
        target=tab[["n7","n4","added_cases","rate7","rate4","se_pp"]].values
        np.testing.assert_allclose(direct(tag,raw),target,rtol=1e-8)
    print("PASS second raw implementation of all six strict estimates, exclusions and paired SEs.")


if __name__=="__main__":
    main()
