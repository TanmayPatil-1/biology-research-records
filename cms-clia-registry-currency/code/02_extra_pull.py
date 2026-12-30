#!/usr/bin/env python3
"""Extra aggregates for Q2/Q3 2026: VA batch, test volumes, long-term
effective-date origin, state x type tail cells, mailed-after-expiration.
Range-downloads the two quarterly CMS CSVs to a temporary directory
outside this package, aggregates, and deletes the raw files.
Aggregates only; no laboratory is named. Registry currency as
published is not evidence of illegal testing or patient harm.
Requires: pandas. Usage: python3 code/02_extra_pull.py
"""
import tempfile
import urllib.request, concurrent.futures, os, json, collections
import pandas as pd
PKG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE=tempfile.mkdtemp(prefix="clia-extra-")
FILES={"Q3_2026":("https://data.cms.gov/sites/default/files/2026-10/fb46beda-9e19-4141-882e-7da5fd35b6da/Clia_Data.Q3_2026.csv",221994249),
"Q2_2026":("https://data.cms.gov/sites/default/files/2026-07/633ce84d-b9ba-4ef2-aff5-d5cde49db4c6/Clia_DATA.Q2_2026.csv",220374565)}
def seg(args):
    url,start,end,path=args
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0","Range":f"bytes={start}-{end}"})
    with urllib.request.urlopen(req,timeout=300) as r: data=r.read()
    with open(path,"r+b") as f: f.seek(start); f.write(data)
    return len(data)
for label,(url,size) in FILES.items():
    path=f"{BASE}/{label}.csv"
    with open(path,"wb") as f: f.truncate(size)
    n=12; chunk=(size+n-1)//n
    jobs=[(url,i*chunk,min(size,(i+1)*chunk)-1,path) for i in range(n)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=n) as ex:
        print(label, sum(ex.map(seg,jobs)), size)
COLS=["PRVDR_NUM","STATE_CD","PGM_TRMNTN_CD","CLIA_TRMNTN_CD","TRMNTN_EXPRTN_DT","CRTFCT_EFCTV_DT","CRTFCT_MAIL_DT","CRTFCT_TYPE_CD","CURRENT_CLIA_LAB_CLSFCTN_CD","GNRL_FAC_TYPE_CD","GNRL_CNTL_TYPE_CD","ORGNL_PRTCPTN_DT","CRTFCTN_DT","APLCTN_RCVD_DT","FORM_116_TEST_VOL_CNT","FORM_116_ACRDTD_TEST_VOL_CNT","WVD_TEST_VOL_CNT","PPMP_TEST_VOL_CNT","MLT_SITE_EXCPTN_SW","SHR_LAB_SW","LAB_SITE_CNT"]
out={}
for label,pe in [("Q3_2026","2026-09-30"),("Q2_2026","2026-06-30")]:
    df=pd.read_csv(f"{BASE}/{label}.csv",usecols=COLS,dtype=str,keep_default_na=False)
    for col in ("TRMNTN_EXPRTN_DT","CRTFCT_EFCTV_DT","CRTFCT_MAIL_DT","ORGNL_PRTCPTN_DT","CRTFCTN_DT","APLCTN_RCVD_DT"):
        df[col]=pd.to_datetime(df[col],format="%Y%m%d",errors="coerce")
    a=df[(df.PGM_TRMNTN_CD.str.strip()=="00")&(df.CLIA_TRMNTN_CD.str.strip()=="00")].copy()
    a["days_past"]=(pd.Timestamp(pe)-a.TRMNTN_EXPRTN_DT).dt.days
    a["term"]=(a.TRMNTN_EXPRTN_DT-a.CRTFCT_EFCTV_DT).dt.days
    e=a[a.days_past>=1]; e90=a[a.days_past>90]; lt=a[a.term>761]
    def vol(d,col):
        v=pd.to_numeric(d[col],errors="coerce").fillna(0); return int(v.sum())
    r={}
    r["va_exp_date_top"]=a.loc[a.CURRENT_CLIA_LAB_CLSFCTN_CD.str.strip()=="10","TRMNTN_EXPRTN_DT"].dt.strftime("%Y-%m-%d").value_counts().head(5).to_dict()
    r["va_by_type"]=a.loc[a.CURRENT_CLIA_LAB_CLSFCTN_CD.str.strip()=="10","CRTFCT_TYPE_CD"].value_counts().to_dict()
    r["expired_exp_month_top"]=e.TRMNTN_EXPRTN_DT.dt.strftime("%Y-%m").value_counts().head(8).to_dict()
    r["longterm_eff_eq_orgnl"]=int((lt.CRTFCT_EFCTV_DT==lt.ORGNL_PRTCPTN_DT).sum())
    r["longterm_eff_eq_crtfctn"]=int((lt.CRTFCT_EFCTV_DT==lt.CRTFCTN_DT).sum())
    r["longterm_n"]=len(lt)
    r["all_eff_eq_orgnl"]=int((a.CRTFCT_EFCTV_DT==a.ORGNL_PRTCPTN_DT).sum())
    r["mail_missing_active"]=int(a.CRTFCT_MAIL_DT.isna().sum())
    r["mail_missing_longterm"]=int(lt.CRTFCT_MAIL_DT.isna().sum())
    r["mail_missing_by_type"]={t:int(g.CRTFCT_MAIL_DT.isna().sum()) for t,g in a.groupby(a.CRTFCT_TYPE_CD.str.strip())}
    r["vol_expired"]={c:vol(e,c) for c in COLS if "VOL" in c}
    r["vol_gt90"]={c:vol(e90,c) for c in COLS if "VOL" in c}
    r["vol_active"]={c:vol(a,c) for c in COLS if "VOL" in c}
    r["expired_ownership"]=e.GNRL_CNTL_TYPE_CD.str.strip().value_counts().to_dict()
    r["active_ownership"]=a.GNRL_CNTL_TYPE_CD.str.strip().value_counts().to_dict()
    r["gt90_state_x_type"]={f"{s}|{t}":int(n) for (s,t),n in e90.groupby([e90.STATE_CD.str.strip(),e90.CRTFCT_TYPE_CD.str.strip()]).size().items() if n>=3}
    r["expired_mail_after_exp_by_type"]={t:int((g.CRTFCT_MAIL_DT>g.TRMNTN_EXPRTN_DT).sum()) for t,g in e.groupby(e.CRTFCT_TYPE_CD.str.strip())}
    r["future_eff_term_top"]=a.loc[a.CRTFCT_EFCTV_DT>pd.Timestamp(pe),"term"].value_counts().head(5).to_dict()
    out[label]=r
    print(label,json.dumps(r,indent=1,default=str))
json.dump(out,open(os.path.join(PKG,"results","results-extra.json"),"w"),indent=1,default=str)
for label in FILES: os.remove(f"{BASE}/{label}.csv")
os.rmdir(BASE)
print("raw deleted")
