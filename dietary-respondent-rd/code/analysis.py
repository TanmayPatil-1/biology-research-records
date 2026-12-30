"""Dietary respondent RD: download public NHANES XPTs to scratch, estimate RD jumps.
Writes results/headline_results.csv beside package root; asserts headline MATCH."""
import urllib.request, sys
import pandas as pd, numpy as np, os, json
DATA=os.environ.get("NHANES_SCRATCH") or os.path.join(os.path.dirname(__file__),"..","scratch")
os.makedirs(DATA,exist_ok=True)
def fetch(year,name):
    dest=os.path.join(DATA,name)
    if not os.path.exists(dest):
        req=urllib.request.Request(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}",headers={"User-Agent":"Mozilla/5.0"})
        open(dest,"wb").write(urllib.request.urlopen(req,timeout=180).read())
    return dest
CYC=[("D",2005),("E",2007),("F",2009),("G",2011),("H",2013),("I",2015),("J",2017),("L",2021)]
frames=[]
for c,yr in CYC:
    demo=pd.read_sas(fetch(yr,f"DEMO_{c}.xpt"))
    dr=pd.read_sas(fetch(yr,f"DR1TOT_{c}.xpt"))
    bmx=pd.read_sas(fetch(yr,f"BMX_{c}.xpt"))
    keep_demo=["SEQN","RIAGENDR","RIDAGEYR","RIDAGEMN","INDFMPIR","SDMVSTRA","SDMVPSU"]+(["RIDAGEEX"] if "RIDAGEEX" in demo else [])
    drcols=[c for c in ["SEQN","WTDRD1","DR1DRSTZ","DR1DAY","DR1MNRSP","DR1HELPD","DR1MRESP","DR1HELP","DR1TNUMF","DR1TKCAL","DR1TPROT","DR1TSUGR","DR1TTFAT","DR1TFIBE","DR1TSODI","DR1TCAFF"] if c in dr]
    d=demo[keep_demo].merge(dr[drcols],on="SEQN",how="inner").merge(bmx[["SEQN","BMXWT","BMXHT","BMXBMI"]],on="SEQN",how="left")
    d["cycle"]=c; d["year"]=yr
    # respondent harmonization per spec
    mresp = d["DR1MNRSP"] if "DR1MNRSP" in d else d["DR1MRESP"]
    helpv = d["DR1HELPD"] if "DR1HELPD" in d else d["DR1HELP"]
    d["MRESP"]=mresp; d["HELP"]=helpv
    pre = yr<2015
    d["main_self"]=(mresp==1).astype(float)
    helpv=helpv.where(~helpv.isin([77,99]))
    d["help_none"]=np.where(helpv.isna(),np.nan,(helpv==(13 if pre else 12)).astype(float))
    d["help_parent"]=np.where(helpv.isna(),np.nan,helpv.isin([2,3] if pre else [4]).astype(float))
    d["help_self"]=np.where(helpv.isna(),np.nan,(helpv==1).astype(float))
    frames.append(d)
    print(c,yr,"merged",len(d),"demo cols ageex","RIDAGEEX" in demo,
          "mresp var","DR1MNRSP" if "DR1MNRSP" in dr else "DR1MRESP",
          "help var","DR1HELPD" if "DR1HELPD" in dr else "DR1HELP",
          "HELP codes",sorted(helpv.dropna().unique())[:20])
df=pd.concat(frames,ignore_index=True)
if "RIDAGEEX" not in df: df["RIDAGEEX"]=np.nan
df=df[(df.DR1DRSTZ==1)&(df.WTDRD1>0)].copy()
print("reliable pooled",len(df), df.groupby("cycle").size().to_dict())
df["female"]=(df.RIAGENDR==2).astype(float)
df["weekend"]=df.DR1DAY.isin([1,7]).astype(float)
df["sugar_pct"]=100*4*df.DR1TSUGR/df.DR1TKCAL
df["prot_pct"]=100*4*df.DR1TPROT/df.DR1TKCAL
df["fat_pct"]=100*9*df.DR1TTFAT/df.DR1TKCAL
df["kcal_kg"]=df.DR1TKCAL/df.BMXWT
df["any_caff"]=(df.DR1TCAFF>0).astype(float)
df["strata"]=df.cycle.astype(str)+"_"+df.SDMVSTRA.astype(str)

def rd(sub,xvar,cut,bw,y,donut=0,inclusive=True):
    s=sub.dropna(subset=[xvar,y,"WTDRD1"]).copy()
    xc=s[xvar]-cut
    m=(xc.abs()<=bw) if inclusive else (xc.abs()<bw)
    if donut: m &= (xc.abs()>=donut)
    s=s[m]; xc=(s[xvar]-cut).values.astype(float)
    tr=(xc>=0).astype(float)
    X=np.column_stack([np.ones(len(s)),tr,xc,tr*xc]); w=s.WTDRD1.values.astype(float); yv=s[y].values.astype(float)
    XtW=X.T*w; bread=np.linalg.inv(XtW@X); beta=bread@(XtW@yv); e=yv-X@beta
    scores=X*(w*e)[:,None]
    meat=np.zeros((4,4))
    tmp=pd.DataFrame(scores); tmp["h"]=s.strata.values; tmp["psu"]=s.SDMVPSU.values
    for h,g in tmp.groupby("h"):
        t=g.groupby("psu")[[0,1,2,3]].sum().values; nh=len(t)
        if nh<2: continue
        dev=t-t.mean(0); meat+=nh/(nh-1)*(dev.T@dev)
    V=bread@meat@bread; se=np.sqrt(np.diag(V))
    return dict(n=len(s),jump=float(beta[1]),se=float(se[1]),t=float(beta[1]/se[1]))

out={}
def show(label,sub,x,cut,bw,ys,**kw):
    print("\n==",label)
    for y in ys:
        r=rd(sub,x,cut,bw,y,**kw); out[f"{label}|{y}"]=r
        print(f"{y:12s} n={r['n']:5d} jump={r['jump']:+.4f} se={r['se']:.4f} t={r['t']:+.2f}")

months=df[df.cycle.isin(list("DEF"))]
OUTS=["main_self","help_none","help_parent","help_self","DR1TKCAL","DR1TNUMF","DR1TSUGR","sugar_pct","DR1TFIBE","DR1TSODI","DR1TCAFF","prot_pct","fat_pct","kcal_kg","BMXHT","BMXBMI","BMXWT","female","weekend","INDFMPIR"]
show("Months 2005-10 exam 144 bw24",months,"RIDAGEEX",144,24,OUTS)
show("Months 2005-10 screening 144 bw24",months,"RIDAGEMN",144,24,["help_none","help_parent","DR1TKCAL","DR1TNUMF"])
show("Months 2005-10 exam 108 bw24",months,"RIDAGEEX",108,24,["help_none","DR1TKCAL","DR1TNUMF"])
show("Months 2005-10 exam 72 bw24",months,"RIDAGEEX",72,24,["help_none","DR1TKCAL","DR1TNUMF","sugar_pct","weekend","INDFMPIR"])
for bw in [12,36]:
    show(f"Months exam 144 bw{bw}",months,"RIDAGEEX",144,bw,["help_none","DR1TKCAL","DR1TNUMF"])
show("Months exam 144 bw24 donut>=2",months,"RIDAGEEX",144,24,["DR1TKCAL","DR1TNUMF"],donut=2)
show("Months exam 144 bw24 donut>=3",months,"RIDAGEEX",144,24,["DR1TKCAL","DR1TNUMF"],donut=3)
show("Months exam 144 bw24 donut>=4",months,"RIDAGEEX",144,24,["DR1TKCAL","DR1TNUMF"],donut=4)
for cut in [90,126,162]:
    show(f"Placebo {cut}mo bw24",months,"RIDAGEEX",cut,24,["help_none","DR1TKCAL","DR1TNUMF"])
show("Year 2005-23 11.5 bw2.5",df,"RIDAGEYR",11.5,2.5,OUTS)
show("Year 2011-23 11.5 bw2.5",df[df.year>=2011],"RIDAGEYR",11.5,2.5,["help_none","DR1TKCAL","DR1TNUMF","sugar_pct"])
for c,yr in CYC:
    show(f"Year cycle {c} {yr} 11.5 bw2.5",df[df.cycle==c],"RIDAGEYR",11.5,2.5,["help_none","help_parent","DR1TKCAL","DR1TNUMF"])
# age-11 / age-12 weighted means/shares
for age in [11,12]:
    for lab,sub in [("2005-23",df),("2017-18",df[df.cycle=="J"]),("2021-23",df[df.cycle=="L"])]:
        s=sub[sub.RIDAGEYR==age]
        wm=lambda col: float(np.average(s[col].dropna(),weights=s.loc[s[col].notna(),"WTDRD1"]))
        print(f"age{age} {lab} n={len(s)} kcal={wm('DR1TKCAL'):.1f} foods={wm('DR1TNUMF'):.2f} help_none={wm('help_none'):.3f} help_parent={wm('help_parent'):.3f}")
# sex split months 144
for sex,lab in [(1,"boys"),(2,"girls")]:
    show(f"Months 144 {lab}",months[months.RIAGENDR==sex],"RIDAGEEX",144,24,["DR1TKCAL","DR1TNUMF"])
resdir=os.path.join(os.path.dirname(__file__),"..","results"); os.makedirs(resdir,exist_ok=True)
rows=[{"spec":k.split("|")[0],"outcome":k.split("|")[1],**v} for k,v in out.items()]
pd.DataFrame(rows).to_csv(os.path.join(resdir,"headline_results.csv"),index=False)
key=out["Months 2005-10 screening 144 bw24|DR1TNUMF"]
ok=abs(key["jump"]-(-1.792))<0.01
print("HEADLINE foods screening-age jump",round(key["jump"],3),"MATCH" if ok else "MISMATCH")
print("REPRODUCE_STATUS=FULL" if ok else "REPRODUCE_STATUS=MISMATCH")
sys.exit(0 if ok else 1)
