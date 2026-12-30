import pandas as pd, numpy as np, json, os, tempfile
from scipy import stats
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARENT=BASE
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "single-reading-abi-scratch"))
def psu_meat(scores,strata,psu):
    k=scores.shape[1]; meat=np.zeros((k,k)); npsu=nstra=0
    for h,idx in pd.DataFrame({"h":strata}).groupby("h").groups.items():
        idx=np.array(list(idx)); ps=np.unique(psu[idx]); nstra+=1; npsu+=len(ps)
        if len(ps)<2: continue
        tots=np.array([scores[idx[psu[idx]==p]].sum(axis=0) for p in ps]); cen=tots-tots.mean(0)
        meat+=len(ps)/(len(ps)-1)*(cen.T@cen)
    return meat,npsu-nstra
def wls(dat,y,X):
    w=dat.wt6.values.astype(float); bread=np.linalg.pinv(X.T@(X*w[:,None]))
    beta=bread@(X.T@(w*y)); r=y-X@beta
    meat,dof=psu_meat(X*(w*r)[:,None],dat.SDMVSTRA.values,dat.SDMVPSU.values)
    cov=bread@meat@bread; se=np.sqrt(np.diag(cov))
    return beta,se,dof
frames=[]
for cyc,lex,dem in [(1999,"LEXABPI","DEMO"),(2001,"LEXAB_B","DEMO_B"),(2003,"LEXAB_C","DEMO_C")]:
    l=pd.read_sas(os.path.join(SCRATCH,"data",lex+".xpt"))
    d=pd.read_sas(os.path.join(SCRATCH,"data",dem+".xpt"))[["SEQN","RIDAGEYR","RIDAGEEX","WTMEC2YR","SDMVSTRA","SDMVPSU"]+(["WTMEC4YR"] if cyc<2003 else [])]
    m=l.merge(d,on="SEQN",how="left"); m["cycle"]=cyc; frames.append(m)
df=pd.concat(frames,ignore_index=True)
df["wt6"]=np.where(df.cycle<=2001,(2/3)*df.WTMEC4YR,(1/3)*df.WTMEC2YR)
for s in["L","R"]: df[f"abip_{s}"]=df[f"LEX{s}PTSM"]/df.LEXBRPM
df["minp"]=df[["abip_L","abip_R"]].min(axis=1,skipna=False); df["maxp"]=df[["abip_L","abip_R"]].max(axis=1,skipna=False)
out={}
def rd(dat,label):
    x=(dat.RIDAGEEX.values-720)/12; post=(dat.RIDAGEEX.values>=720).astype(float)
    X=np.column_stack([np.ones(len(dat)),post,x,x*post,(dat.cycle.values==2001).astype(float),(dat.cycle.values==2003).astype(float)])
    res={"n":int(len(dat))}
    for k,y in[("PADbord",((dat.minp<1.0)).astype(float).values),
               ("borderline",((dat.minp>0.9)&(dat.minp<1.0)).astype(float).values),
               ("PAD",(dat.minp<=0.9).astype(float).values)]:
        b,se,dof=wls(dat,y,X); res[k]={"jump_pp":100*float(b[1]),"se_pp":100*float(se[1]),
            "p":float(2*stats.t.sf(abs(b[1]/se[1]),dof))}
    out[label]=res
for bw in[36,60]:
    w=df[df.RIDAGEEX.between(720-bw,720+bw-1)&df.minp.notna()]
    rd(w,f"bw{bw}_all"); rd(w[~w.RIDAGEEX.between(714,719)],f"bw{bw}_donut_excl_714_719")
    rd(w[~w.RIDAGEEX.between(714,725)],f"bw{bw}_donut_pm6mo")
print(json.dumps(out,indent=1))
os.makedirs(os.path.join(BASE,"results"),exist_ok=True)
json.dump(out,open(os.path.join(BASE,"results","addendum_donut_RD.json"),"w"),indent=1)
