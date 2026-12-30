"""G9 deepen ESC2024 BP US. Usage: python3 analyze_g9.py SCRATCH OUTCSV
SCRATCH: DEMO_L BPXO_L BPQ_L MCQ_L DIQ_L GHB_L BIOPRO_L ALB_CR_L P_DEMO P_BPXO (.xpt)
Aggregates only. Protocol BP = mean readings 2-3 fallback 1, DBP0=missing.
Taylor SEs MEC weights (WTMEC2YR 2021-23; WTMECPRP 2017-Mar2020)."""
import sys, numpy as np, pandas as pd
S, OUT = sys.argv[1], sys.argv[2]
def load(n): return pd.read_sas(f"{S}/{n}.xpt")
demo,bp,bpq,mcq,diq,ghb,bio,alb = [load(n) for n in
  ["DEMO_L","BPXO_L","BPQ_L","MCQ_L","DIQ_L","GHB_L","BIOPRO_L","ALB_CR_L"]]
b = demo
for d in (bp,bpq,mcq,diq,ghb,bio,alb): b = b.merge(d,on="SEQN",how="left")
b = b[b.RIDAGEYR>=20].copy()

def bp_pair(df):
    s = df[["BPXOSY2","BPXOSY3"]].mean(axis=1).fillna(df.BPXOSY1)
    d = df[["BPXODI2","BPXODI3"]].replace(0,np.nan).mean(axis=1).fillna(df.BPXODI1.replace(0,np.nan))
    return s,d
b["SBP"],b["DBP"] = bp_pair(b)
b = b[b.SBP.notna() & b.DBP.notna()].copy()
print("n BP sample", len(b), "weighted pop (M)", round(b.WTMEC2YR.sum()/1e6,2))
for c in ["BPQ020","BPQ150","DIQ010","MCQ160B","MCQ160C","MCQ160D","MCQ160E","MCQ160F"]:
    print(c, b[c].value_counts(dropna=False).to_dict() if c in b else "MISSING COL")
print("cols ghb/bio/alb present:", [c for c in ["LBXGH","LBXSCR","URDACT","URXUMA","URXUCR"] if c in b])

def sp(df, mask, wcol="WTMEC2YR"):
    """weighted % of mask within df + Taylor SE pp; also weighted millions in mask"""
    y = mask.fillna(False).astype(float).values; w = df[wcol].values
    R = (w*y).sum()/w.sum(); z = w*(y-R)/w.sum(); var=0.0
    for _,g in df.assign(z=z).groupby("SDMVSTRA"):
        psu=g.groupby("SDMVPSU").z.sum(); n=len(psu)
        if n>1: var += n/(n-1)*((psu-psu.mean())**2).sum()
    return round(100*R,2), round(100*np.sqrt(var),2), int(y.sum()), len(df), round((w*y).sum()/1e6,2)

rows=[]
def add(section, name, df, mask, wcol="WTMEC2YR"):
    p,se,n,N,m = sp(df,mask,wcol)
    rows.append(dict(section=section,measure=name,pct=p,se_pp=se,n=n,denominator_n=N,weighted_millions=m))

SBP,DBP=b.SBP,b.DBP
hyp=(SBP>=140)|(DBP>=90)
elev=(((SBP>=120)&(SBP<140))|((DBP>=70)&(DBP<90)))&~hyp
nonelev=~hyp&~elev
usnorm=(SBP<120)&(DBP<80)
slice_=usnorm&elev
treated=b.BPQ150==1
untreated=((b.BPQ020==2)|(b.BPQ150==2))&~treated
drugband=elev&((SBP>=130)|(DBP>=80))   # = US stage1 exactly
# risk proxies
diabetes=(b.DIQ010==1)|(b.LBXGH>=6.5)
cvd=b[["MCQ160B","MCQ160C","MCQ160D","MCQ160E","MCQ160F"]].eq(1).any(axis=1)
female=b.RIAGENDR==2
k=np.where(female,0.7,0.9); a=np.where(female,-0.241,-0.302); scr=b.LBXSCR
egfr=142*np.minimum(scr/k,1)**a*np.maximum(scr/k,1)**-1.200*0.9938**b.RIDAGEYR*np.where(female,1.012,1.0)
b["EGFR"]=egfr
ckd_strict=egfr<60
ckd_broad=(egfr<60)|(b.URDACT>=30)
highrisk_obs=diabetes|cvd|ckd_strict
highrisk_broad=diabetes|cvd|ckd_broad
# missingness of proxies: diabetes known if DIQ010 in 1,2,3 or LBXGH present; cvd known if any MCQ answered 1/2;
# ckd known if creatinine present
diab_known=b.DIQ010.isin([1,2,3])|b.LBXGH.notna()
cvd_known=b[["MCQ160B","MCQ160C","MCQ160D","MCQ160E","MCQ160F"]].isin([1,2]).any(axis=1)
ckd_known=b.LBXSCR.notna(); acr_known=b.URDACT.notna()
all_known=diab_known&cvd_known&ckd_known

add("headline","ESC non-elevated",b,nonelev); add("headline","ESC elevated",b,elev)
add("headline","ESC >=140/90",b,hyp); add("headline","US-normal but ESC-elevated (diastolic slice)",b,slice_)
add("headline","slice as % of US-normal",b[usnorm],slice_[usnorm])
# treatment pool bounds, % of ALL adults and % within subsets
add("pool","ESC-elevated & >=130/80 (drug band = US stage1)",b,drugband)
add("pool","drug band & treated (already on BP meds)",b,drugband&treated)
add("pool","drug band & untreated (ceiling scenario, single-visit classification fixed, before confirmation/lifestyle)",b,drugband&untreated)
add("pool","drug band & untreated & observable high-risk proxy (diab/CVD/eGFR<60) floor scenario, single-visit fixed",b,drugband&untreated&highrisk_obs)
add("pool","drug band & untreated & observable high-risk broad CKD (+ACR>=30)",b,drugband&untreated&highrisk_broad)
add("pool","drug band & untreated & NO observable high-risk (SCORE2/HMOD/FH only could qualify)",b,drugband&untreated&~highrisk_broad)
add("pool","floor-scenario pool as % of untreated drug band",b[drugband&untreated],(drugband&untreated&highrisk_obs)[drugband&untreated])
add("pool","floor-scenario pool as % of ESC-elevated",b[elev],(drugband&untreated&highrisk_obs)[elev])
for nm,m in [("diabetes",diabetes),("established CVD",cvd),("eGFR<60",ckd_strict),("ACR>=30",b.URDACT>=30)]:
    add("pool_components",f"drug band & untreated & {nm}",b,drugband&untreated&m)
add("pool","ESC-elevated & <130/80 (does not meet ESC >=130/80 trigger at this visit; lifestyle/monitoring if confirmed)",b,elev&(SBP<130)&(DBP<80))
add("pool","diastolic slice & observable high-risk proxy (still below >=130/80 trigger at this visit)",b,slice_&highrisk_broad)
add("pool","diastolic slice & treated",b,slice_&treated)
# missingness within untreated drug band
sub=b[drugband&untreated]
for nm,m in [("diabetes proxy missing",~diab_known),("CVD proxy missing",~cvd_known),
             ("creatinine missing",~ckd_known),("ACR missing",~acr_known),("any of diab/CVD/creat missing",~all_known)]:
    add("missingness",nm+" | untreated drug band",sub,m[drugband&untreated])
# risk profile slice vs non-elevated (attacker: is slice higher-risk phenotype?)
for nm,m in [("diabetes",diabetes),("established CVD",cvd),("eGFR<60",ckd_strict),("observable high-risk broad",highrisk_broad)]:
    add("risk_profile",nm+" | diastolic slice",b[slice_],m[slice_])
    add("risk_profile",nm+" | ESC non-elevated",b[nonelev],m[nonelev])
    add("risk_profile",nm+" | US-normal & ESC non-elevated",b[usnorm&nonelev],m[usnorm&nonelev])
add("risk_profile","age>=60 | diastolic slice",b[slice_],(b.RIDAGEYR>=60)[slice_])
add("risk_profile","age>=60 | ESC non-elevated",b[nonelev],(b.RIDAGEYR>=60)[nonelev])
# within-visit fragility
d2=b.BPXODI2.replace(0,np.nan); d3=b.BPXODI3.replace(0,np.nan)
s2,s3=b.BPXOSY2,b.BPXOSY3
both=d2.notna()&d3.notna()
straddle70=((d2<70)&(d3>=70))|((d2>=70)&(d3<70))
add("fragility","slice with DBP readings2/3 straddling 70 | slice with 2 DBP readings",b[slice_&both],straddle70[slice_&both])
add("fragility","slice with both DBP2,3 >=70 | slice with 2 DBP readings",b[slice_&both],((d2>=70)&(d3>=70))[slice_&both])
add("fragility","slice mean DBP 70-74 (within 5 of threshold) | slice",b[slice_],((DBP>=70)&(DBP<75))[slice_])
# category flip reading1 vs protocol
def cat(s,d):
    h=(s>=140)|(d>=90); e=(((s>=120)&(s<140))|((d>=70)&(d<90)))&~h
    return np.where(h,2,np.where(e,1,0))
c_prot=cat(SBP,DBP); c_r1=cat(b.BPXOSY1,b.BPXODI1.replace(0,np.nan))
ok1=b.BPXOSY1.notna()&b.BPXODI1.notna()
add("fragility","ESC category differs reading1 vs protocol | all with reading1",b[ok1],pd.Series(c_prot!=c_r1,index=b.index)[ok1])
add("fragility","protocol-elevated but reading1 non-elevated | protocol-elevated",b[elev&ok1],
    pd.Series((c_prot==1)&(c_r1==0),index=b.index)[elev&ok1])
add("fragility","protocol slice but reading1 DBP<70 & SBP<120 (non-elevated) | slice",b[slice_&ok1],
    pd.Series((c_r1==0),index=b.index)[slice_&ok1])
# mean DBP/SBP in slice vs nonelev (weighted means, no SE - descriptive)
for nm,m in [("slice",slice_),("non-elevated",nonelev),("elevated",elev)]:
    w=b.WTMEC2YR[m]
    print(f"MEANS {nm}: SBP {(w*SBP[m]).sum()/w.sum():.1f} DBP {(w*DBP[m]).sum()/w.sum():.1f} age {(w*b.RIDAGEYR[m]).sum()/w.sum():.1f}")

# G9b attacker closures: untreated-only risk profile; age mix of pool; age-standardized cycle
for nm,m in [("diabetes",diabetes),("established CVD",cvd),("observable high-risk broad",highrisk_broad)]:
    add("risk_profile_untreated",nm+" | slice & untreated",b[slice_&untreated],m[slice_&untreated])
    add("risk_profile_untreated",nm+" | non-elevated & untreated",b[nonelev&untreated],m[nonelev&untreated])
add("risk_profile_untreated","treated share | ESC non-elevated",b[nonelev],treated[nonelev])
add("risk_profile_untreated","treated share | diastolic slice",b[slice_],treated[slice_])
for lo,hi,lab in [(20,40,"20-39"),(40,60,"40-59"),(60,200,"60+")]:
    ag=(b.RIDAGEYR>=lo)&(b.RIDAGEYR<hi)
    add("pool_age",f"untreated drug band age {lab} (% of all adults)",b,drugband&untreated&ag)
    add("pool_age",f"untreated drug band, no observable high-risk, age {lab} (% of all)",b,drugband&untreated&~highrisk_broad&ag)
    add("pool_age",f"floor-scenario pool age {lab} (% of all)",b,drugband&untreated&highrisk_obs&ag)

# cross-cycle 2017-Mar2020
try:
    dp,bpp=load("P_DEMO"),load("P_BPXO")
    p=dp.merge(bpp,on="SEQN",how="left"); p=p[p.RIDAGEYR>=20].copy()
    p["SBP"],p["DBP"]=bp_pair(p); p=p[p.SBP.notna()&p.DBP.notna()].copy()
    print("2017-20 n",len(p),"weighted pop M",round(p.WTMECPRP.sum()/1e6,2))
    ph=(p.SBP>=140)|(p.DBP>=90); pe=(((p.SBP>=120)&(p.SBP<140))|((p.DBP>=70)&(p.DBP<90)))&~ph
    pn=~ph&~pe; pu=(p.SBP<120)&(p.DBP<80)
    add("cycle2017_20","ESC non-elevated 2017-Mar2020",p,pn,"WTMECPRP")
    add("cycle2017_20","ESC elevated 2017-Mar2020",p,pe,"WTMECPRP")
    add("cycle2017_20","ESC >=140/90 2017-Mar2020",p,ph,"WTMECPRP")
    add("cycle2017_20","diastolic slice 2017-Mar2020",p,pu&pe,"WTMECPRP")
    add("cycle2017_20","slice % of US-normal 2017-Mar2020",p[pu],(pu&pe)[pu],"WTMECPRP")

    # direct age-std to 2021-23 age-group shares (20-39/40-59/60+), descriptive, no SE
    shares={}
    for lo,hi in [(20,40),(40,60),(60,200)]:
        m=(b.RIDAGEYR>=lo)&(b.RIDAGEYR<hi); shares[(lo,hi)]=b.WTMEC2YR[m].sum()/b.WTMEC2YR.sum()
    for lab,mm21,mm17 in [("elevated",elev,pe),("slice",slice_,pu&pe),(">=140/90",hyp,ph),("non-elevated",nonelev,pn)]:
        v21=sum(shares[k]* (b.WTMEC2YR[mm21&(b.RIDAGEYR>=k[0])&(b.RIDAGEYR<k[1])].sum()/b.WTMEC2YR[(b.RIDAGEYR>=k[0])&(b.RIDAGEYR<k[1])].sum()) for k in shares)
        v17=sum(shares[k]* (p.WTMECPRP[mm17&(p.RIDAGEYR>=k[0])&(p.RIDAGEYR<k[1])].sum()/p.WTMECPRP[(p.RIDAGEYR>=k[0])&(p.RIDAGEYR<k[1])].sum()) for k in shares)
        print(f"AGESTD {lab}: 2021-23 {100*v21:.2f} 2017-20 {100*v17:.2f} diff {100*(v21-v17):+.2f}pp")
        rows.append(dict(section="cycle_agestd",measure=f"{lab} age-std 2021-23 (to own age shares)",pct=round(100*v21,2),se_pp=None,n=None,denominator_n=None,weighted_millions=None))
        rows.append(dict(section="cycle_agestd",measure=f"{lab} age-std 2017-20 (to 2021-23 age shares)",pct=round(100*v17,2),se_pp=None,n=None,denominator_n=None,weighted_millions=None))
except Exception as e:
    print("CYCLE FAIL",repr(e))
res=pd.DataFrame(rows); res.to_csv(OUT,index=False)
pd.set_option("display.width",250)
print(res.to_string(index=False)); print("wrote",OUT,len(res))
