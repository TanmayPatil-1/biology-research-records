import math
rows=[
 ("Yaikwawong a",-1.22,-1.50,-0.93),("Yaikwawong b",-1.22,-1.50,-0.93),
 ("Yaikwawong c",-1.22,-1.50,-0.93),("Yaikwawong d",-1.22,-1.50,-0.93),
 ("Kanchanatawan 2018",-1.35,-1.89,-0.81),
 ("Lopresti 2017a 500mg",-0.39,-0.89,0.10),("Lopresti 2017b 1000mg",-0.34,-0.82,0.13),
 ("Yu a HDRS",0.76,0.36,1.17),("Yu b MADRS",0.91,0.50,1.32),
 ("Lopresti 2014",-0.43,-0.96,0.10),
 ("Panahi a BDI",-1.17,-1.58,-0.77),("Panahi b HADS",-2.55,-3.06,-2.05),
 ("Bergman 2013",-0.35,-0.99,0.28),
]
def pool(sel,label):
    ys=[r[1] for r in sel]; ses=[(r[3]-r[2])/3.92 for r in sel]; vs=[s*s for s in ses]
    w=[1/v for v in vs]; mu=sum(wi*y for wi,y in zip(w,ys))/sum(w)
    Q=sum(wi*(y-mu)**2 for wi,y in zip(w,ys)); k=len(ys); df=k-1
    C=sum(w)-sum(wi*wi for wi in w)/sum(w); tau2=max(0,(Q-df)/C)
    wr=[1/(v+tau2) for v in vs]; mur=sum(wi*y for wi,y in zip(wr,ys))/sum(wr)
    ser=math.sqrt(1/sum(wr)); I2=max(0,(Q-df)/Q*100) if Q else 0
    z=mur/ser; p=math.erfc(abs(z)/math.sqrt(2))
    print(f"{label}: k={k} SMD={mur:.3f} 95%CI {mur-1.96*ser:.3f} to {mur+1.96*ser:.3f} SE={ser:.3f} p={p:.4g} tau2={tau2:.3f} I2={I2:.1f}% Q={Q:.1f}")
    print("  weights%:", ", ".join(f"{r[0]} {wi/sum(wr)*100:.1f}" for r,wi in zip(sel,wr)))
    return mur,ser
pool(rows,"A published 13 rows")
# one per trial, first-listed scale/dose
one=[rows[i] for i in [0,4,5,7,9,10,12]]
pool(one,"B one-row-per-trial (first-listed: Yaik x1, Lop17a, Yu-a, Panahi-a)")
one2=[rows[i] for i in [0,4,6,8,9,11,12]]
pool(one2,"B2 one-row-per-trial (alternate: Lop17b, Yu-b, Panahi-b)")
pool([r for r in one if not r[0].startswith("Yaik")],"C B minus Yaikwawong (non-MDD T2DM PHQ-9)")
pool([r for r in rows if not r[0].startswith("Yaik")],"D published rows minus all Yaik")
# Lopresti combined approx: average two SMDs, SE accounting shared control rho=0.5
import statistics
ys=[-0.39,-0.34]; ses=[(0.10+0.89)/3.92,(0.13+0.82)/3.92]
for rho in [0,0.5,0.8]:
    var=(ses[0]**2+ses[1]**2+2*rho*ses[0]*ses[1])/4
    print(f"Lopresti2017 combined mean SMD {statistics.mean(ys):.3f} SE(rho={rho}) {math.sqrt(var):.3f}")
# counts
print("counted N pooled rows 1623, claimed 1658 incl excluded Sanmukhani 35, unique pooled 695, ratio counted/unique",1623/695)
print("Yaik weight published 4*8.01=32.04%; unique share patients",227/695)
print("\n--- sign sensitivity (Yu original reported improvement, forest shows +) ---")
one_flip=[(n,-y,-hi,-lo) if n.startswith("Yu") else (n,y,lo,hi) for n,y,lo,hi in one]
pool(one_flip,"E B with Yu sign flipped")
pool([r for r in one_flip if not r[0].startswith("Yaik")],"F E minus Yaikwawong")
