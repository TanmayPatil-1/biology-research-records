import math, itertools, random, statistics
rows=[("Yaik",-1.22,-1.50,-0.93),("Yaik",-1.22,-1.50,-0.93),("Yaik",-1.22,-1.50,-0.93),("Yaik",-1.22,-1.50,-0.93),
("Kanch",-1.35,-1.89,-0.81),("Lop17-500",-0.39,-0.89,0.10),("Lop17-1000",-0.34,-0.82,0.13),
("Yu-HDRS",0.76,0.36,1.17),("Yu-MADRS",0.91,0.50,1.32),("Lop14",-0.43,-0.96,0.10),
("Pan-BDI",-1.17,-1.58,-0.77),("Pan-HADS",-2.55,-3.06,-2.05),("Berg",-0.35,-0.99,0.28)]
def se(r): return (r[3]-r[2])/3.92
def pool(sel,tau='DL',hk=False):
    ys=[r[1] for r in sel]; vs=[se(r)**2 for r in sel]; k=len(ys)
    w=[1/v for v in vs]; mu=sum(a*b for a,b in zip(w,ys))/sum(w); Q=sum(a*(b-mu)**2 for a,b in zip(w,ys))
    if tau=='FE': t2=0
    elif tau=='DL':
        C=sum(w)-sum(a*a for a in w)/sum(w); t2=max(0,(Q-(k-1))/C)
    elif tau in ('PM','REML'):
        # Paule-Mandel / REML via bisection on estimating eq (REML approx via profile score numeric)
        def F(t):
            wr=[1/(v+t) for v in vs]; m=sum(a*b for a,b in zip(wr,ys))/sum(wr)
            if tau=='PM': return sum(a*(b-m)**2 for a,b in zip(wr,ys))-(k-1)
            return sum(a*a*(b-m)**2 for a,b in zip(wr,ys))-(sum(wr)-sum(a*a for a in wr)/sum(wr))
        lo,hi=0.0,100.0
        if F(0)<=0: t2=0
        else:
            for _ in range(200):
                mid=(lo+hi)/2
                if F(mid)>0: lo=mid
                else: hi=mid
            t2=(lo+hi)/2
    wr=[1/(v+t2) for v in vs]; m=sum(a*b for a,b in zip(wr,ys))/sum(wr); s=math.sqrt(1/sum(wr))
    if hk:
        q=sum(a*(b-m)**2 for a,b in zip(wr,ys))/(k-1); s_hk=s*math.sqrt(max(q,1e-9))
        # t_{k-1} crit approx via table for k=6,7,13
        tcrit={5:2.571,6:2.447,12:2.179}.get(k-1,1.96)
        return m,m-tcrit*s_hk,m+tcrit*s_hk,None,t2,Q
    z=m/s; p=math.erfc(abs(z)/math.sqrt(2))
    return m,m-1.96*s,m+1.96*s,p,t2,Q
def show(label,sel,**kw):
    m,lo,hi,p,t2,Q=pool(sel,**kw)
    print(f"{label:62s} k={len(sel)} SMD={m:+.3f} CI[{lo:+.3f},{hi:+.3f}] p={p if p is None else round(p,5)} tau2={t2:.3f} I2={max(0,(Q-len(sel)+1)/Q*100) if Q else 0:.1f}%")
    return m,lo,hi,p
print("== all 8 one-per-trial combos, Yu as printed / flipped ==")
for flip in [False,True]:
  ps=[]
  for lop,yu,pan in itertools.product([5,6],[7,8],[10,11]):
    sel=[rows[i] for i in [0,4,lop,yu,9,pan,12]]
    if flip: sel=[(n,-y,-hi,-lo) if n.startswith('Yu') else (n,y,lo,hi) for n,y,lo,hi in sel]
    _,_,_,p=show(f"flip={flip} {rows[lop][0]}/{rows[yu][0]}/{rows[pan][0]}",sel); ps.append(p)
  print(f"  flip={flip}: p range {min(ps):.4g}-{max(ps):.4g}; sig {sum(p<.05 for p in ps)}/8")
print("\n== composite within-trial (avg scales/arms, rho) one row/trial ==")
def comp(a,b,rho):
    y=(a[1]+b[1])/2; s=math.sqrt((se(a)**2+se(b)**2+2*rho*se(a)*se(b))/4)
    return (a[0]+'+'+b[0],y,y-1.96*s,y+1.96*s)
for flip in [False,True]:
  for rho in [0,0.5,0.8,1.0]:
    yu=(rows[7][0],-rows[7][1],-rows[7][3],-rows[7][2]) if flip else rows[7]
    yu2=(rows[8][0],-rows[8][1],-rows[8][3],-rows[8][2]) if flip else rows[8]
    sel=[rows[0],rows[4],comp(rows[5],rows[6],rho),comp(yu,yu2,rho),rows[9],comp(rows[10],rows[11],rho),rows[12]]
    show(f"composite flip={flip} rho={rho}",sel)
print("\n== keep all 13 rows but deflate precision: SE x sqrt(m_trial) (rho=1 design effect) ==")
mult={'Yaik':4,'Kanch':1,'Lop17-500':2,'Lop17-1000':2,'Yu-HDRS':2,'Yu-MADRS':2,'Lop14':1,'Pan-BDI':2,'Pan-HADS':2,'Berg':1}
for flip in [False,True]:
  for mode in ['sqrtm','m']:
    sel=[]
    for n,y,lo,hi in rows:
        if flip and n.startswith('Yu'): y,lo,hi=-y,-hi,-lo
        f=math.sqrt(mult[n]) if mode=='sqrtm' else mult[n]; mid=y; half=(hi-lo)/2*f
        sel.append((n,mid,mid-half,mid+half))
    show(f"13rows SE-inflation {mode} flip={flip}",sel)
print("\n== estimator sensitivity B and E ==")
B=[rows[i] for i in [0,4,5,7,9,10,12]]; E=[(n,-y,-hi,-lo) if n.startswith('Yu') else (n,y,lo,hi) for n,y,lo,hi in B]
for name,sel in [('A13',rows),('B',B),('E',E)]:
  for tau in ['FE','DL','PM','REML']: show(f"{name} {tau}",sel,tau=tau)
  show(f"{name} DL+HartungKnapp",sel,hk=True)
  m,lo,hi,p,t2,Q=pool(sel); s=(hi-lo)/3.92
  print(f"  {name} 95% prediction interval approx [{m-2.447*math.sqrt(t2+s*s):+.3f},{m+2.447*math.sqrt(t2+s*s):+.3f}] (t5)")
print("\n== leave-one-trial-out B / E ==")
for name,sel in [('B',B),('E',E)]:
  for i in range(len(sel)): show(f"{name} minus {sel[i][0]}",sel[:i]+sel[i+1:])
print("\n== rounding perturbation MC (SMD & CI bounds +-0.005 uniform, 20000) ==")
random.seed(7)
for name,sel0 in [('A13',rows),('B',B),('E',E)]:
  sig=0; ps=[]
  for _ in range(20000):
    sel=[(n,y+random.uniform(-.005,.005),lo+random.uniform(-.005,.005),hi+random.uniform(-.005,.005)) for n,y,lo,hi in sel0]
    p=pool(sel)[3]; ps.append(p); sig+=p<.05
  ps.sort(); print(f"{name}: P(p<.05)={sig/20000:.3f} p median={ps[10000]:.4g} p95={ps[19000]:.4g}")
print("\n== N arithmetic ==")
print("counted",227*4+65+(28+36)+(33+36)+200+56+222+39,"unique",227+65+97+100+56+111+39,"ratio",(227*4+65+133+200+56+222+39)/695)
print("unique excl Yaik (diagnosed-depression trials only)",695-227)
print("Yaik share unique",227/695,"counted share",908/1623)
