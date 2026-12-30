import os, tempfile, urllib.request, json
import pandas as pd, numpy as np
SCR=os.path.dirname(os.path.abspath(__file__))
CYC=[('2007-08',2007,'E'),('2009-10',2009,'F'),('2011-12',2011,'G'),('2013-14',2013,'H'),('2015-16',2015,'I'),('2017-18',2017,'J'),('2021-23',2021,'L')]
def fetch(tmp,year,name):
    p=os.path.join(tmp,name)
    req=urllib.request.Request(f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}',headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=120) as r, open(p,'wb') as f: f.write(r.read())
    d=pd.read_sas(p,format='xport'); d.columns=[c.upper() for c in d.columns]; return d
def est(d,y,dom):
    m=np.asarray(dom,bool); w=d['W'].values.astype(float); y=np.asarray(y,float)
    yy=np.where(m,y,0); dd=m.astype(float); den=(w*dd).sum(); R=(w*yy).sum()/den
    z=w*(yy-R*dd)/den
    df=pd.DataFrame({'s':d['SDMVSTRA'].values,'p':d['SDMVPSU'].values,'z':z}); var=0.
    for _,g in df.groupby('s'):
        t=g.groupby('p')['z'].sum().values
        if len(t)>1: var+=len(t)/(len(t)-1)*((t-t.mean())**2).sum()
    se=np.sqrt(var); return dict(pct=round(100*R,2),se=round(100*se,2),lo=round(100*(R-1.96*se),2),hi=round(100*(R+1.96*se),2),n=int(m.sum()))
out={}
os.makedirs(os.path.join(SCR,'..','scratch'),exist_ok=True)
with tempfile.TemporaryDirectory(dir=os.path.join(SCR,'..','scratch')) as tmp:
    frames={}
    for cyc,year,suf in CYC:
        d=fetch(tmp,year,f'DEMO_{suf}.xpt').merge(fetch(tmp,year,f'MCQ_{suf}.xpt'),on='SEQN',how='left')
        try: d=d.merge(fetch(tmp,year,f'SMQ_{suf}.xpt'),on='SEQN',how='left')
        except Exception as e: print('SMQ fail',cyc,e)
        d['W']=d['WTINT2YR']; d['CYC']=cyc; frames[cyc]=d
        print(cyc,len(d),[c for c in d.columns if c.startswith('MCQ16') or c in('SMQ020','SMQ040')])
    for cyc in frames:
        d=frames[cyc]; a=d.RIDAGEYR>=20; r={}
        if 'MCQ160P' in d and d.MCQ160P.notna().sum()>100:
            r['P']=est(d,d.MCQ160P==1,a&d.MCQ160P.isin([1,2]))
        else:
            v=a&d.MCQ160G.isin([1,2])&d.MCQ160K.isin([1,2])
            g,k=d.MCQ160G==1,d.MCQ160K==1
            r['GK']=est(d,g|k,v); r['G']=est(d,g,v); r['K']=est(d,k,v)
            if 'MCQ160O' in d:
                v2=v&d.MCQ160O.isin([1,2]); o=d.MCQ160O==1
                r['GKO']=est(d,g|k|o,v2); r['O']=est(d,o,v2); r['Oonly']=est(d,o&~g&~k,v2)
                r['Oonly_share_pos']=est(d,o&~g&~k,v2&(g|k|o))
        r['asthma']=est(d,d.MCQ010==1,a&d.MCQ010.isin([1,2])) if 'MCQ010' in d else None
        out[cyc]=r
    pooled=[]
    for i,cyc in enumerate(['2013-14','2015-16','2017-18']):
        d=frames[cyc].copy(); d['W']/=3; d['SDMVSTRA']=d.SDMVSTRA*10+i; pooled.append(d)
    d=pd.concat(pooled,ignore_index=True)
    a=d.RIDAGEYR>=20; v=a&d.MCQ160G.isin([1,2])&d.MCQ160K.isin([1,2])&d.MCQ160O.isin([1,2])
    g,k,o=d.MCQ160G==1,d.MCQ160K==1,d.MCQ160O==1
    P={'GK':est(d,g|k,v),'GKO':est(d,g|k|o,v),'Oonly':est(d,o&~g&~k,v),'G':est(d,g,v),'K':est(d,k,v),'O':est(d,o,v),
       'Gonly':est(d,g&~k&~o,v),'Konly':est(d,k&~g&~o,v),'GK_noO':est(d,g&k&~o,v),'GO_noK':est(d,g&o&~k,v),'KO_noG':est(d,k&o&~g,v),'all3':est(d,g&k&o,v),
       'missing_any':int((a&~v).sum()),'n_adult':int(a.sum())}
    if 'MCQ170K' in d: P['stillK_G']=est(d,g|(d.MCQ170K==1),v)
    d['AGEG']=pd.cut(d.RIDAGEYR,[19,39,59,79,200],labels=['20-39','40-59','60-79','80+'])
    d['SMK']=np.where(d.SMQ020==2,'never',np.where((d.SMQ020==1)&(d.SMQ040==3),'former',np.where((d.SMQ020==1)&d.SMQ040.isin([1,2]),'current','unk')))
    strata={}
    for label,mask in [('age20-39',d.AGEG=='20-39'),('age40-59',d.AGEG=='40-59'),('age60-79',d.AGEG=='60-79'),('age80+',d.AGEG=='80+'),
                       ('male',d.RIAGENDR==1),('female',d.RIAGENDR==2),
                       ('never',d.SMK=='never'),('former',d.SMK=='former'),('current',d.SMK=='current'),
                       ('age>=40',d.RIDAGEYR>=40),('age>=65',d.RIDAGEYR>=65)]:
        vv=v&mask; strata[label]={'GK':est(d,g|k,vv),'GKO':est(d,g|k|o,vv),'Oonly':est(d,o&~g&~k,vv)}
    prof={}
    for label,mask in [('Oonly',o&~g&~k),('GKpos',g|k),('neither',~g&~k&~o)]:
        vv=v&mask
        prof[label]={'n':int(vv.sum()),'age_mean':round(est(d,d.RIDAGEYR,vv)['pct']/100,1),
          'ever_smoke':est(d,d.SMQ020==1,vv&d.SMQ020.isin([1,2])),
          'current_smoke_of_ever':est(d,d.SMQ040.isin([1,2]),vv&(d.SMQ020==1)&d.SMQ040.isin([1,2,3])),
          'asthma':est(d,d.MCQ010==1,vv&d.MCQ010.isin([1,2])),
          'female':est(d,d.RIAGENDR==2,vv)}
    shares={ag:est(d,d.AGEG==ag,v)['pct']/100 for ag in ['20-39','40-59','60-79','80+']}
    def agestd(dd,y,dom):
        dd=dd.copy(); dd['AGEG']=pd.cut(dd.RIDAGEYR,[19,39,59,79,200],labels=['20-39','40-59','60-79','80+'])
        tot=0; var=0
        for ag,s in shares.items():
            e=est(dd,y,dom&(dd.AGEG==ag)); tot+=s*e['pct']; var+=(s*e['se'])**2
        return dict(pct=round(tot,2),se_approx=round(float(np.sqrt(var)),2))
    era={}
    d1718=frames['2017-18']; a1=d1718.RIDAGEYR>=20; v1=a1&d1718.MCQ160G.isin([1,2])&d1718.MCQ160K.isin([1,2])&d1718.MCQ160O.isin([1,2])
    era['2017-18_GKO_std']=agestd(d1718,(d1718.MCQ160G==1)|(d1718.MCQ160K==1)|(d1718.MCQ160O==1),v1)
    era['2017-18_GK_std']=agestd(d1718,(d1718.MCQ160G==1)|(d1718.MCQ160K==1),v1)
    era['2013-18_GKO_std']=agestd(d,g|k|o,v); era['2013-18_GK_std']=agestd(d,g|k,v)
    d21=frames['2021-23']; a2=d21.RIDAGEYR>=20; v2=a2&d21.MCQ160P.isin([1,2])
    era['2021-23_P_std']=agestd(d21,d21.MCQ160P==1,v2)
    era['shares']=shares
    sp=[]
    for i,(cyc,year,suf) in enumerate([('2007-08',2007,'E'),('2009-10',2009,'F'),('2011-12',2011,'G')]):
        try:
            s=fetch(tmp,year,f'SPX_{suf}.xpt'); print('SPX',cyc,[c for c in s.columns if 'FEV' in c or 'FVC' in c][:20])
            dd=frames[cyc].merge(s,on='SEQN',how='left'); dd['W']=dd['WTMEC2YR']/3; dd['SDMVSTRA']=dd.SDMVSTRA*10+i; sp.append(dd)
        except Exception as e: print('SPX fail',cyc,e)
    spi=None
    if sp:
        s=pd.concat(sp,ignore_index=True)
        print('SPXN cols',[c for c in s.columns if c.startswith('SPXN')])
        if 'SPXNFEV1' in s and 'SPXNFVC' in s:
            ratio=s.SPXNFEV1/s.SPXNFVC; obst=ratio<0.70
            aa=(s.RIDAGEYR>=20)&(s.RIDAGEYR<=79)
            vv=aa&s.MCQ160G.isin([1,2])&s.MCQ160K.isin([1,2])&ratio.notna()&(s.SPXNFVC>0)
            gg,kk=s.MCQ160G==1,s.MCQ160K==1
            spi={'n':int(vv.sum()),'obst_GKpos':est(s,obst,vv&(gg|kk)),'obst_Gonly':est(s,obst,vv&gg&~kk),
                 'obst_Konly':est(s,obst,vv&kk&~gg),'obst_neither':est(s,obst,vv&~gg&~kk),
                 'GKpos_given_obst':est(s,gg|kk,vv&obst),'GKpos_given_noobst':est(s,gg|kk,vv&~obst)}
    res={'per_cycle':out,'pooled':P,'strata':strata,'profile':prof,'era_std':era,'spirometry':spi}
    print(json.dumps(res,indent=1))
    json.dump(res,open(os.path.join(SCR,'..','results','results.json'),'w'),indent=1)
print('REPRODUCE_STATUS=FULL')
