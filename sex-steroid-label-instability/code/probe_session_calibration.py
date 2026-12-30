import urllib.request, os, json
import pandas as pd, numpy as np
base=os.path.dirname(os.path.abspath(__file__)); data=os.path.join(base,'..','data'); os.makedirs(data,exist_ok=True)
files={2011:['TST_G','DEMO_G','FASTQX_G','RHQ_G','RXQ_RX_G'],
2013:['TST_H','DEMO_H','FASTQX_H','RHQ_H','RXQ_RX_H'],
2015:['TST_I','DEMO_I','FASTQX_I','RHQ_I','RXQ_RX_I'],
2017:['P_TST','P_DEMO','P_FASTQX','P_RHQ','P_RXQ_RX'],
2021:['TST_L','DEMO_L','FASTQX_L','RHQ_L','RXQ_RX_L']}
# reuse C4 H/I where possible via download anyway (small)
for yr,fs in files.items():
 for f in fs:
  p=os.path.join(data,f+'.xpt')
  if not os.path.exists(p):
   url=f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{f}.xpt'
   try:
    urllib.request.urlretrieve(url,p); print('dl',f,os.path.getsize(p))
   except Exception as e: print('FAIL',f,e)
def read(f):
 p=os.path.join(data,f+'.xpt')
 return pd.read_sas(p,format='xport') if os.path.exists(p) and os.path.getsize(p)>1000 else None
out={}
for yr,fs in files.items():
 for f in fs:
  df=read(f)
  if df is not None: out[f]={'n':len(df),'cols':list(df.columns)}
print(json.dumps({k:{'n':v['n'],'cols':[c for c in v['cols'] if any(s in c for s in ['TST','EST','SHG','SESN','WTMEC','WTPH','WTTST','RIDAGE','RIAGENDR','RIDEXPRG','RHQ031','RHD043','RXDDRUG','SDMV'])]} for k,v in out.items()},indent=1))

# Weighted quantile helper
def wq(x,w,q):
 m=np.isfinite(x)&np.isfinite(w)&(w>0); x,w=np.asarray(x)[m],np.asarray(w)[m]
 if len(x)<20: return np.nan
 i=np.argsort(x); x,w=x[i],w[i]; cw=np.cumsum(w)-0.5*w; cw/=np.sum(w)
 return float(np.interp(q,cw,x))
def wmean(x,w):
 m=np.isfinite(x)&np.isfinite(w)&(w>0); return float(np.average(np.asarray(x)[m],weights=np.asarray(w)[m])) if m.sum()>=20 else np.nan

cycles=[('2011-12','G','WTMEC2YR'),('2013-14','H','WTMEC2YR'),('2015-16','I','WTMEC2YR'),('2017-Mar20','P','WTTSTPP'),('2021-23','L','WTPH2YR')]
rows=[]
for label,suf,wt in cycles:
 if suf=='P': tst,dem,fast='P_TST','P_DEMO','P_FASTQX'
 else: tst,dem,fast=f'TST_{suf}',f'DEMO_{suf}',f'FASTQX_{suf}'
 t,d,fa=read(tst),read(dem),read(fast)
 if t is None or d is None: print('missing',label); continue
 df=d.merge(t,on='SEQN',how='inner',suffixes=('','_t'))
 if fa is not None and 'PHDSESN' in fa: df=df.merge(fa[['SEQN','PHDSESN','PHAFSTHR']],on='SEQN',how='left')
 if fa is not None and 'PHDSESNZ' in fa: df=df.merge(fa[['SEQN','PHDSESNZ','PHAFSTHR']].rename(columns={'PHDSESNZ':'PHDSESN'}),on='SEQN',how='left')
 # harmonise names
 df=df.rename(columns={'LBDTST':'LBXTST','LBXSHG':'LBXSHBG'})
 if wt not in df: # P weight in tst file
  print(label,'weight cols',[c for c in df.columns if c.startswith('WT')])
 w=df[wt] if wt in df else df[[c for c in df.columns if c.startswith('WT')][0]]
 for sex,sl in [(1,'M'),(2,'F')]:
  for agegrp,lo,hi in [('20-44',20,44),('45-59',45,59),('60+',60,200)]:
   s=df[(df.RIAGENDR==sex)&(df.RIDAGEYR>=lo)&(df.RIDAGEYR<=hi)]
   if 'RIDEXPRG' in s: s=s[s.RIDEXPRG!=1]
   sw=s[wt] if wt in s else w.loc[s.index]
   r={'cycle':label,'sex':sl,'age':agegrp,'n':len(s)}
   for v in ['LBXTST','LBXEST','LBXSHBG']:
    if v in s:
     r[v+'_n']=int(s[v].notna().sum()); r[v+'_med']=wq(s[v],sw,.5); r[v+'_p2.5']=wq(s[v],sw,.025); r[v+'_p97.5']=wq(s[v],sw,.975)
     lc={'LBXTST':'LBDTSTLC','LBXEST':'LBDESTLC','LBXSHBG':'LBDSHGLC'}[v]
     if lc in s: r[v+'_belowLLOD%']=100*wmean((s[lc]==1).astype(float),sw)
   if 'LBXTST' in s and sex==1:
    for cut in [264,300,350]: r[f'T<{cut}%']=100*wmean(np.where(s.LBXTST.notna(),(s.LBXTST<cut).astype(float),np.nan),sw)
   rows.append(r)
 # session effect men 20-59 T<300 / median; women estradiol
 if 'PHDSESN' in df:
  for sex,sl,v,cut in [(1,'M','LBXTST',300),(2,'F','LBXEST',None)]:
   if v not in df: continue
   s=df[(df.RIAGENDR==sex)&(df.RIDAGEYR>=20)&(df.RIDAGEYR<=59)]
   if 'RIDEXPRG' in s: s=s[s.RIDEXPRG!=1]
   for ses in sorted(s.PHDSESN.dropna().unique()):
    ss=s[s.PHDSESN==ses]; sw=ss[wt] if wt in ss else w.loc[ss.index]
    print(f"SESSION {label} {sl} ses={ses} n={len(ss)} {v} med={wq(ss[v],sw,.5):.1f}"+(f" <{cut}%={100*wmean(np.where(ss[v].notna(),(ss[v]<cut).astype(float),np.nan),sw):.1f}" if cut else ""))
res=pd.DataFrame(rows); res.to_csv(os.path.join(base,'..','results','probe_atlas.csv'),index=False)
pd.set_option('display.width',250); print(res.round(1).to_string())

# Contraceptive / menopause strata pooled 2013-16 (C4 exposure defn simplified) + 2021-23 check RX availability
for label,sufs in [('2013-16',['H','I']),('2021-23',['L']),('2017-Mar20',['P'])]:
 frames=[]
 for suf in sufs:
  if suf=='P': tst,dem,rhq,rx='P_TST','P_DEMO','P_RHQ','P_RXQ_RX'; wt='WTTSTPP'
  elif suf=='L': tst,dem,rhq,rx='TST_L','DEMO_L','RHQ_L','RXQ_RX_L'; wt='WTPH2YR'
  else: tst,dem,rhq,rx=f'TST_{suf}',f'DEMO_{suf}',f'RHQ_{suf}',f'RXQ_RX_{suf}'; wt='WTMEC2YR'
  t,d,r,x=read(tst),read(dem),read(rhq),read(rx)
  if t is None: continue
  df=d.merge(t,on='SEQN',how='inner',suffixes=('','_t')).rename(columns={'LBDTST':'LBXTST','LBXSHG':'LBXSHBG'})
  if r is not None: df=df.merge(r[[c for c in ['SEQN','RHQ031','RHD043'] if c in r]],on='SEQN',how='left')
  # estrogen Rx
  est=set()
  if x is not None and 'RXDDRUG' in x:
   drug=x.RXDDRUG.astype(str).str.lower()
   m=drug.str.contains('ethinyl estradiol|estradiol|estrogens|estropipate|estrone|estriol',regex=True)&~drug.str.contains('topical|methyltestosterone')
   est=set(x.loc[m,'SEQN'])
  df['est_rx']=df.SEQN.isin(est); df['wt']=df[wt] if wt in df else np.nan; df['cyc']=suf
  frames.append(df)
 if not frames: continue
 df=pd.concat(frames,ignore_index=True)
 print('\nSTRATA',label,'cols TST/EST/SHBG',[c in df for c in ['LBXTST','LBXEST','LBXSHBG']],'est_rx women20-44',int(((df.RIAGENDR==2)&df.RIDAGEYR.between(20,44)&df.est_rx).sum()))
 def show(name,s):
  if len(s)<20: print(name,'n',len(s)); return
  print(f"{name}: n={len(s)}",end=' ')
  for v in ['LBXTST','LBXEST','LBXSHBG']:
   if v in s and s[v].notna().sum()>=20: print(f"{v} med={wq(s[v],s.wt,.5):.1f} p2.5={wq(s[v],s.wt,.025):.1f} p97.5={wq(s[v],s.wt,.975):.1f}",end='; ')
  print()
 w=df[(df.RIAGENDR==2)&(df.RIDEXPRG!=1 if 'RIDEXPRG' in df else True)]
 show('F20-44 estrogenRx',w[w.RIDAGEYR.between(20,44)&w.est_rx])
 show('F20-44 no estrogenRx, periods12m',w[w.RIDAGEYR.between(20,44)&~w.est_rx&(w.get('RHQ031')==1)])
 show('F45-59 periods12m',w[w.RIDAGEYR.between(45,59)&(w.get('RHQ031')==1)])
 show('F45-59 menopause reason',w[w.RIDAGEYR.between(45,59)&(w.get('RHD043')==7)])
 show('F60+ menopause reason noEstRx',w[(w.RIDAGEYR>=60)&(w.get('RHD043')==7)&~w.est_rx])
 show('F60+ estrogenRx',w[(w.RIDAGEYR>=60)&w.est_rx])
 show('M20-44',df[(df.RIAGENDR==1)&df.RIDAGEYR.between(20,44)])
