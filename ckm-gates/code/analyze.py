#!/usr/bin/env python3
"""CKM gates Preliminary record: PREVENT-HF >=5% gate audit (HUNT-F6 publish lane).

Fresh downloads only from CDC/NCHS public NHANES XPT files into data/
(not shipped). Never reads any local F4/F5 copy; the 1999-2004 MCQ files
are downloaded fresh (F4 local copies were truncated at ~half the SEQN
range -- see README/CHANGELOG). Aggregates only in results/.

Kill triggers (attacker, HUNT-F6 worker 6) checked and printed:
 K-A exact-gate operating-characteristics paper/preprint (literature, README)
 K-B paired CIs: gate significantly worse than age>=62 at NT>=125 AND
     no better at NT>=250 (sensitivity) -> residue gone
 K-C proper CKM stage 2-3 (excl. NT criterion) band 5-<10% yield <15%
 K-D ADA 2027 primary text contradicts >=5% screen (verified, README)
Asserts MATCH on corrected era cohort n=7,307 and headline values.
"""
import os, json, math, hashlib, urllib.request, sys
import numpy as np, pandas as pd
from scipy import stats

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("CKM_DATA", os.path.join(PKG, "data"))
os.makedirs(DATA, exist_ok=True)
os.makedirs(os.path.join(PKG, "results"), exist_ok=True)
os.makedirs(os.path.join(PKG, "figures"), exist_ok=True)

# ---------------- fresh downloads ----------------
FILES = {}  # name -> url
for yr, names in {1999: ["DEMO","BPX","BMX","LAB13","LAB18","LAB10","LAB16","DIQ","SMQ","BPQ","MCQ","SSBNP_A"],
                  2001: ["DEMO_B","BPX_B","BMX_B","L13_B","L40_B","L10_B","L16_B","DIQ_B","SMQ_B","BPQ_B","MCQ_B"],
                  2003: ["DEMO_C","BPX_C","BMX_C","L13_C","L40_C","L10_C","L16_C","DIQ_C","SMQ_C","BPQ_C","MCQ_C"]}.items():
    for n in names:
        FILES[n] = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{n}.xpt"
for n in ["P_DEMO","P_BPXO","P_BMX","P_TCHOL","P_HDL","P_BIOPRO","P_DIQ","P_SMQ","P_BPQ",
          "P_MCQ","P_GHB","P_ALB_CR","P_RXQ_RX","P_CBC"]:
    FILES[n] = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{n}.xpt"
for n in ["DEMO_L","BPXO_L","BMX_L","TCHOL_L","HDL_L","BIOPRO_L","DIQ_L","SMQ_L","BPQ_L",
          "MCQ_L","GHB_L","ALB_CR_L","RXQ_RX_L","CBC_L"]:
    FILES[n] = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/{n}.xpt"

HASHES = {}
def _fetch(item):
    n, url = item; p = os.path.join(DATA, n + ".xpt")
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        fn, hdr = urllib.request.urlretrieve(url, p + ".tmp")
        exp = hdr.get("Content-Length")
        assert exp is None or os.path.getsize(fn) == int(exp), f"truncated download {n}"
        os.replace(p + ".tmp", p)
    return n, hashlib.sha256(open(p, "rb").read()).hexdigest()
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=8) as ex:
    for n, h in ex.map(_fetch, FILES.items()): HASHES[n] = h

def read(n): return pd.read_sas(os.path.join(DATA, n + ".xpt"), format="xport")
def merge(b, n, cols=None):
    d = read(n)
    if cols: d = d[["SEQN"] + [c for c in cols if c in d.columns]]
    d = d[[c for c in d.columns if c == "SEQN" or c not in b.columns]]
    return b.merge(d, on="SEQN", how="left")

# ---------------- PREVENT coefficients (Khan et al. Circulation 2024) ----------------
COEF = {
 'cvd': {
  'female': dict(age=0.7939329, non_hdl=0.0305239, hdl=-0.1606857, sbp_lt110=-0.2394003, sbp_gte110=0.3600781, dm=0.8667604, smk=0.5360739, bmi_lt30=0, bmi_gte30=0, egfr_lt60=0.6045917, egfr_gte60=0.0433769, bptx=0.3151672, statin=-0.1477655, bptx_sbp=-0.0663612, statin_non_hdl=0.1197879, age_non_hdl=-0.0819715, age_hdl=0.0306769, age_sbp=-0.0946348, age_dm=-0.2705700, age_smk=-0.0787150, age_bmi=0, age_egfr=-0.1637806, const=-3.3077280),
  'male': dict(age=0.7688528, non_hdl=0.0736174, hdl=-0.0954431, sbp_lt110=-0.4347345, sbp_gte110=0.3362658, dm=0.7692857, smk=0.4386871, bmi_lt30=0, bmi_gte30=0, egfr_lt60=0.5378979, egfr_gte60=0.0164827, bptx=0.2888790, statin=-0.1337349, bptx_sbp=-0.0475924, statin_non_hdl=0.1502730, age_non_hdl=-0.0517874, age_hdl=0.0191169, age_sbp=-0.1049477, age_dm=-0.2251948, age_smk=-0.0895067, age_bmi=0, age_egfr=-0.1543702, const=-3.0311680)},
 'ascvd': {
  'female': dict(age=0.7198830, non_hdl=0.1176967, hdl=-0.1511850, sbp_lt110=-0.0835358, sbp_gte110=0.3592852, dm=0.8348585, smk=0.4831078, bmi_lt30=0, bmi_gte30=0, egfr_lt60=0.4864619, egfr_gte60=0.0397779, bptx=0.2265309, statin=-0.0592374, bptx_sbp=-0.0395762, statin_non_hdl=0.0844423, age_non_hdl=-0.0567839, age_hdl=0.0325692, age_sbp=-0.1035985, age_dm=-0.2417542, age_smk=-0.0791142, age_bmi=0, age_egfr=-0.1671492, const=-3.8199750),
  'male': dict(age=0.7099847, non_hdl=0.1658663, hdl=-0.1144285, sbp_lt110=-0.2837212, sbp_gte110=0.3239977, dm=0.7189597, smk=0.3956973, bmi_lt30=0, bmi_gte30=0, egfr_lt60=0.3690075, egfr_gte60=0.0203619, bptx=0.2036522, statin=-0.0865581, bptx_sbp=-0.0322916, statin_non_hdl=0.1145630, age_non_hdl=-0.0300005, age_hdl=0.0232747, age_sbp=-0.0927024, age_dm=-0.2018525, age_smk=-0.0970527, age_bmi=0, age_egfr=-0.1217081, const=-3.5006550)},
 'hf': {
  'female': dict(age=0.8998235, non_hdl=0, hdl=0, sbp_lt110=-0.4559771, sbp_gte110=0.3576505, dm=1.0383460, smk=0.5839160, bmi_lt30=-0.0072294, bmi_gte30=0.2997706, egfr_lt60=0.7451638, egfr_gte60=0.0557087, bptx=0.3534442, statin=0, bptx_sbp=-0.0981511, statin_non_hdl=0, age_non_hdl=0, age_hdl=0, age_sbp=-0.0946663, age_dm=-0.3581041, age_smk=-0.1159453, age_bmi=-0.0038780, age_egfr=-0.1884289, const=-4.3104090),
  'male': dict(age=0.8972642, non_hdl=0, hdl=0, sbp_lt110=-0.6811466, sbp_gte110=0.3634461, dm=0.9237760, smk=0.5023736, bmi_lt30=-0.0485841, bmi_gte30=0.3726929, egfr_lt60=0.6926917, egfr_gte60=0.0251827, bptx=0.2980922, statin=0, bptx_sbp=-0.0497731, statin_non_hdl=0, age_non_hdl=0, age_hdl=0, age_sbp=-0.1289201, age_dm=-0.3040924, age_smk=-0.1401688, age_bmi=0.0068126, age_egfr=-0.1797778, const=-3.9463910)}}

def prevent(df, outcome):
    """df needs RIDAGEYR, RIAGENDR, sbp, bmi, tc, hdl, egfr, dm, smk, bptx, statin (clipped by caller)."""
    age = (df.RIDAGEYR - 55) / 10; nh = (df.tc - df.hdl) * 0.02586 - 3.5; hd = (df.hdl * 0.02586 - 1.3) / 0.3
    sl = (df.sbp.clip(upper=110) - 110) / 20; sg = (df.sbp.clip(lower=110) - 130) / 20
    bl = (df.bmi.clip(upper=30) - 25) / 5; bg = (df.bmi.clip(lower=30) - 30) / 5
    el = (df.egfr.clip(upper=60) - 60) / -15; eg = (df.egfr.clip(lower=60) - 90) / -15
    out = np.full(len(df), np.nan)
    for sex, lab in [(2, 'female'), (1, 'male')]:
        m = (df.RIAGENDR == sex).values; c = COEF[outcome][lab]
        lp = (c['const'] + c['age']*age + c['non_hdl']*nh + c['hdl']*hd + c['sbp_lt110']*sl + c['sbp_gte110']*sg
              + c['dm']*df.dm + c['smk']*df.smk + c['bmi_lt30']*bl + c['bmi_gte30']*bg
              + c['egfr_lt60']*el + c['egfr_gte60']*eg + c['bptx']*df.bptx + c['statin']*df.statin
              + c['bptx_sbp']*sg*df.bptx + c['statin_non_hdl']*nh*df.statin
              + c['age_non_hdl']*age*nh + c['age_hdl']*age*hd + c['age_sbp']*age*sg
              + c['age_dm']*age*df.dm + c['age_smk']*age*df.smk
              + c['age_bmi']*age*((df.bmi - 25)/5) + c['age_egfr']*age*el)
        out[m] = 1 / (1 + np.exp(-lp.values[m]))
    return out * 100

def egfr2021(scr, age, female):
    k = np.where(female, 0.7, 0.9); a = np.where(female, -0.241, -0.302)
    return 142 * np.minimum(scr/k, 1)**a * np.maximum(scr/k, 1)**-1.200 * 0.9938**age * np.where(female, 1.012, 1.0)

# ---------------- survey design ----------------
class Design:
    def __init__(self, strata, psu, w):
        self.W = np.asarray(w, float); self.n = len(self.W)
        self.psu_keys = {}
        for i, (s, p) in enumerate(zip(strata, psu)): self.psu_keys.setdefault((s, p), []).append(i)
        self.strata_psus = {}
        for (s, p) in self.psu_keys: self.strata_psus.setdefault(s, []).append(p)
        self.df = len(self.psu_keys) - len(self.strata_psus)
        self.tc = stats.t.ppf(.975, self.df)
    def var(self, u):
        v = 0.0
        for s, ps in self.strata_psus.items():
            tot = np.array([u[self.psu_keys[(s, p)]].sum() for p in ps]); nh = len(ps)
            if nh > 1: v += nh/(nh-1) * ((tot - tot.mean())**2).sum()
        return v
    def _est(self, r, u, scale=100.0):
        se = math.sqrt(max(self.var(u), 0))
        return dict(pct=round(scale*r, 2), lo=round(scale*(r-self.tc*se), 2),
                    hi=round(scale*(r+self.tc*se), 2), se_pp=round(scale*se, 2), df=int(self.df))
    def ratio_infl(self, num, den):
        y = np.asarray(num, float); x = np.asarray(den, float)
        Y, X = (self.W*y).sum(), (self.W*x).sum(); r = Y/X if X else np.nan
        return r, (self.W*(y - r*x)/X if X else np.zeros(self.n))
    def ratio(self, num, den):
        r, u = self.ratio_infl(num, den); d = self._est(r, u)
        d.update(n_num=int(np.asarray(num).sum()), n_den=int(np.asarray(den).sum())); return d
    def total_M(self, mask):
        y = np.asarray(mask, float); T = (self.W*y).sum()
        se = math.sqrt(self.var(self.W*y))
        return dict(M=round(T/1e6, 2), lo_M=round((T-self.tc*se)/1e6, 2),
                    hi_M=round((T+self.tc*se)/1e6, 2), n=int(y.sum()), df=int(self.df))
    def mean(self, vals, mask):
        v = np.asarray(vals, float); m = np.asarray(mask, float)
        ok = ~np.isnan(v); y = np.where(ok, v, 0)*m; x = m*ok
        r, u = self.ratio_infl(y, x); d = self._est(r, u, scale=1.0)
        return dict(mean=round(r, 2), lo=d['lo'], hi=d['hi'], n=int(x.sum()))
    def diff(self, num1, den1, num2, den2):
        r1, u1 = self.ratio_infl(num1, den1); r2, u2 = self.ratio_infl(num2, den2)
        d = self._est(r1-r2, u1-u2); d.update(est1=round(100*r1, 2), est2=round(100*r2, 2)); return d
    def ratio_of_ratios(self, num1, den1, num2, den2):
        r1, u1 = self.ratio_infl(num1, den1); r2, u2 = self.ratio_infl(num2, den2)
        lr = math.log(r1/r2); u = u1/r1 - u2/r2; se = math.sqrt(self.var(u))
        return dict(ratio=round(math.exp(lr), 3), lo=round(math.exp(lr-self.tc*se), 3),
                    hi=round(math.exp(lr+self.tc*se), 3))
    def jackknife(self, fn):
        full = fn(self.W); acc = 0.0
        for s, ps in self.strata_psus.items():
            nh = len(ps)
            if nh < 2: continue
            for p in ps:
                mult = np.ones(self.n)
                for q in ps: mult[self.psu_keys[(s, q)]] = 0.0 if q == p else nh/(nh-1)
                acc += (nh-1)/nh * (fn(self.W*mult) - full)**2
        se = math.sqrt(acc)
        return dict(est=round(full, 4), lo=round(full-self.tc*se, 4), hi=round(full+self.tc*se, 4), se=round(se, 4))

def wauc(score, pos, w):
    sp, wp = score[pos], w[pos]; sn, wn = score[~pos], w[~pos]
    o = np.argsort(sn); sn, wn = sn[o], wn[o]; cw = np.concatenate([[0], np.cumsum(wn)])
    less = cw[np.searchsorted(sn, sp, side="left")]; leq = cw[np.searchsorted(sn, sp, side="right")]
    return float((wp*(less + 0.5*(leq-less))).sum() / (wp.sum()*wn.sum()))

# ---------------- CKM staging (operational approx; see README) ----------------
def ckm_stage(d, include_nt=True):
    """d: standardized columns. Returns stage array (0-4, nan if core missing) + components.
    Stage 3: very-high-risk CKD, PREVENT-CVD>=20, (era) NT-proBNP>=125. No CAC/echo/troponin
    in NHANES -> stage 3 undercounted. Persistence (>=3mo) unobservable: single visit."""
    fem = d.RIAGENDR.values == 2
    waist_hi = np.where(fem, d.waist >= 88, d.waist >= 102)
    asian = d['asian'].values if 'asian' in d else np.zeros(len(d), bool)
    adip = (d.bmi_raw.values >= np.where(asian, 23, 25)) | waist_hi | ((d.hba1c.values >= 5.7) & (d.hba1c.values <= 6.4))
    htn = (d.sbp_raw.values >= 130) | (d.dbp_raw.values >= 80) | (d.bptx.values == 1)
    tg_hi = d.tg.values >= 150
    hdl_low = np.where(fem, d.hdl.values < 50, d.hdl.values < 40)
    bp_mets = (d.sbp_raw.values >= 130) | (d.dbp_raw.values >= 85) | (d.bptx.values == 1)
    gly = (d.hba1c.values >= 5.7) | (d.dm.values == 1)
    mets = (waist_hi.astype(int) + tg_hi.astype(int) + hdl_low.astype(int) + bp_mets.astype(int) + gly.astype(int)) >= 3
    G = np.select([d.egfr_raw.values >= 90, d.egfr_raw.values >= 60, d.egfr_raw.values >= 45,
                   d.egfr_raw.values >= 30, d.egfr_raw.values >= 15], [1, 2, 3, 4, 5], default=6)  # 3=G3a 4=G3b 5=G4 6=G5
    A = np.select([d.uacr.values < 30, d.uacr.values < 300], [1, 2], default=3)
    modhigh_ckd = ((np.isin(G, [1, 2]) & np.isin(A, [2, 3])) | ((G == 3) & np.isin(A, [1, 2])) | ((G == 4) & (A == 1)))
    veryhigh_ckd = np.isin(G, [5, 6]) | ((G == 3) & (A == 3)) | ((G == 4) & np.isin(A, [2, 3]))
    stage2 = htn | tg_hi | mets | (d.dm.values == 1) | modhigh_ckd
    stage3 = veryhigh_ckd.copy()
    if 'prevent_cvd' in d: stage3 = stage3 | (d.prevent_cvd.values >= 20)
    if include_nt and 'nt' in d: stage3 = stage3 | (d.nt.values >= 125)
    stage = np.zeros(len(d))
    stage[adip] = 1; stage[stage2] = 2; stage[stage3] = 3; stage[d.cvd_hist.values] = 4
    core = d[['bmi_raw', 'waist', 'hba1c', 'sbp_raw', 'dbp_raw', 'tg', 'hdl', 'egfr_raw', 'uacr']].notna().all(axis=1).values
    stage = np.where(core, stage, np.nan)
    comp = dict(htn=htn, tg150=tg_hi, mets=mets, modhigh_ckd=modhigh_ckd, veryhigh_ckd=veryhigh_ckd,
                stage2_criteria=stage2, core_complete=core)
    return stage, comp

R = {"source_urls": FILES, "sha256": HASHES}

# ================================================================ ERA 1999-2004
frames = []
for yr, suf, chol, bio, ghb, alb in [(1999, "", "LAB13", "LAB18", "LAB10", "LAB16"),
                                     (2001, "_B", "L13_B", "L40_B", "L10_B", "L16_B"),
                                     (2003, "_C", "L13_C", "L40_C", "L10_C", "L16_C")]:
    df = read("DEMO" + suf)[["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH1", "RIDEXPRG", "SDMVSTRA", "SDMVPSU"]].copy()
    df["cycle"] = yr
    df = merge(df, "BPX" + suf, ["BPXSY1", "BPXSY2", "BPXSY3", "BPXSY4", "BPXDI1", "BPXDI2", "BPXDI3", "BPXDI4"])
    df = merge(df, "BMX" + suf, ["BMXBMI", "BMXWAIST"])
    df = merge(df, chol); df = merge(df, bio, ["LBXSCR", "LBDSCR", "LBXSTR"])
    df = merge(df, ghb); df = merge(df, alb)
    df = merge(df, "DIQ" + suf, ["DIQ010", "DIQ050", "DIQ070"])
    df = merge(df, "SMQ" + suf, ["SMQ020", "SMQ040"])
    df = merge(df, "BPQ" + suf, ["BPQ020", "BPQ050A", "BPQ100D"])
    df = merge(df, "MCQ" + suf, ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"])
    frames.append(df)
e = pd.concat(frames, ignore_index=True)
e = merge(e, "SSBNP_A")
e["wt"] = np.where(e.cycle < 2003, e.WTSSCB4Y * 2/3, e.WTSSCB2Y * 1/3)
e["sbp_raw"] = e[["BPXSY1", "BPXSY2", "BPXSY3", "BPXSY4"]].replace(0, np.nan).mean(axis=1)
e["dbp_raw"] = e[["BPXDI1", "BPXDI2", "BPXDI3", "BPXDI4"]].replace(0, np.nan).mean(axis=1)
e["bmi_raw"] = e.BMXBMI; e["waist"] = e.BMXWAIST; e["tc"] = e.LBXTC
e["hdl"] = e["LBDHDL"] if "LBDHDL" in e else np.nan
e["hdl"] = e["hdl"].fillna(e.get("LBXHDD"))
e["tg"] = e["LBXSTR"]  # nonfasting serum TG
scr = e["LBXSCR"].fillna(e.get("LBDSCR"))
e["scr"] = np.where(e.cycle == 1999, 1.013*scr + 0.147, scr)
e["egfr_raw"] = egfr2021(e.scr.values, e.RIDAGEYR.values, (e.RIAGENDR == 2).values)
e["dm"] = ((e.DIQ010 == 1) | (e.LBXGH >= 6.5) | (e.DIQ050 == 1) | (e.DIQ070 == 1)).astype(float)
e["hba1c"] = e.LBXGH
e["smk"] = ((e.SMQ020 == 1) & (e.SMQ040.isin([1, 2]))).astype(float)
e["bptx"] = (e.BPQ050A == 1).astype(float)
e["statin"] = 0.0  # HF coefficients for statin/lipids are 0
e["cvd_hist"] = e[["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"]].eq(1).any(axis=1)
e["uacr"] = e.URXUMA / e.URXUCR * 100
e["nt"] = e.SSBNP
e = e[(e.RIDAGEYR >= 30) & (e.RIDAGEYR <= 79) & (e.wt > 0) & e.SSBNP.notna()].copy().reset_index(drop=True)
e["complete"] = e[["sbp_raw", "bmi_raw", "tc", "hdl", "egfr_raw"]].notna().all(axis=1)
e["cohort"] = (~e.cvd_hist) & (e.RIDEXPRG != 1) & e.complete
e["sbp"] = e.sbp_raw.clip(90, 200); e["bmi"] = e.bmi_raw.clip(18.5, 39.9); e["egfr"] = e.egfr_raw.clip(15, 150)
e["tc_c"] = e.tc.clip(130, 320); e["hdl_c"] = e.hdl.clip(20, 100)
tmp = e.copy(); tmp["tc"] = tmp.tc_c; tmp["hdl"] = tmp.hdl_c
e["hf"] = prevent(tmp, 'hf'); e["prevent_cvd"] = prevent(tmp, 'cvd'); e["prevent_ascvd"] = prevent(tmp, 'ascvd')

D = Design(e.SDMVSTRA.values, e.SDMVPSU.values, e.wt.values)
coh = e.cohort.values; age = e.RIDAGEYR.values.astype(float); gate = coh & (e.hf.values >= 5)
assert int(coh.sum()) == 7307, f"corrected cohort n={coh.sum()} != 7307"

def gate_stats(des, flag, coh_m, pos):
    return {"flag_share": des.ratio(flag, coh_m), "yield": des.ratio(flag & pos, flag),
            "sensitivity": des.ratio(flag & pos, coh_m & pos),
            "specificity": des.ratio(coh_m & ~flag & ~pos, coh_m & ~pos)}

nt125 = e.nt.values >= 125
era = {"frame_n": int(len(e)), "cohort_n": int(coh.sum()), "design_df": int(D.df),
       "nt125_prevalence": D.ratio(coh & nt125, coh),
       "prevent_ge5": gate_stats(D, gate, coh, nt125),
       "yield_below_gate": D.ratio(coh & (e.hf.values < 5) & nt125, coh & (e.hf.values < 5)),
       "yield_band_5_10": D.ratio(coh & (e.hf.values >= 5) & (e.hf.values < 10) & nt125,
                                  coh & (e.hf.values >= 5) & (e.hf.values < 10)),
       "mean_age": {"cohort": D.mean(age, coh), "gate": D.mean(age, gate),
                    "below": D.mean(age, coh & ~gate),
                    "ntpos_below_gate": D.mean(age, coh & ~gate & nt125),
                    "ntpos_gate": D.mean(age, gate & nt125)}}
# truncation audit (caps = max SEQN in truncated F4 MCQ copies, HUNT-F6 W1)
caps = {1999: 4967, 2001: 15577, 2003: 26584}
cvd_trunc = e.cvd_hist.values & (e.SEQN.values <= e.cycle.map(caps).values)
coh_trunc = (~cvd_trunc) & (e.RIDEXPRG.values != 1) & e.complete.values
gate_trunc = coh_trunc & (e.hf.values >= 5); extra = coh_trunc & ~coh
era["truncation_audit"] = {"caps_max_seqn_f4_mcq": caps, "cohort_n_truncated_mcq": int(coh_trunc.sum()),
    "wrongly_included_n": int(extra.sum()),
    "trunc_gate_yield": D.ratio(gate_trunc & nt125, gate_trunc),
    "trunc_sensitivity": D.ratio(gate_trunc & nt125, coh_trunc & nt125),
    "trunc_band_yield": D.ratio(coh_trunc & (e.hf.values >= 5) & (e.hf.values < 10) & nt125,
                                coh_trunc & (e.hf.values >= 5) & (e.hf.values < 10)),
    "extra_gate_share": D.ratio(extra & (e.hf.values >= 5), extra),
    "extra_yield": D.ratio(extra & nt125, extra), "extra_mean_age": D.mean(age, extra)}

# --- FIX 2: full age frontier 58-66 + PREVENT frontier + paired CIs + sex-specific rule
era["age_frontier"] = {str(c): gate_stats(D, coh & (age >= c), coh, nt125) for c in range(55, 71)}
era["prevent_frontier"] = {str(t): gate_stats(D, coh & (e.hf.values >= t), coh, nt125)
                           for t in [2, 3, 4, 5, 6, 7.5, 10, 15]}
def paired(flag2, pos):
    return {"yield_diff_pp": D.diff(gate & pos, gate, flag2 & pos, flag2),
            "sensitivity_diff_pp": D.diff(gate & pos, coh & pos, flag2 & pos, coh & pos),
            "specificity_diff_pp": D.diff(coh & ~gate & ~pos, coh & ~pos, coh & ~flag2 & ~pos, coh & ~pos),
            "flag_share_diff_pp": D.diff(gate, coh, flag2, coh)}
era["paired_gate_minus_age"] = {str(c): paired(coh & (age >= c), nt125) for c in [60, 61, 62, 63, 65]}
sex_age = coh & (((e.RIAGENDR.values == 2) & (age >= 60)) | ((e.RIAGENDR.values == 1) & (age >= 65)))
era["sex_specific_age_F60_M65"] = gate_stats(D, sex_age, coh, nt125)
era["paired_gate_minus_sex_age"] = paired(sex_age, nt125)

# --- FIX 3: threshold table on corrected cohort
thr_defs = {"nt_ge125": nt125,
            "nt_age_adjusted_125_250_500": np.where(age < 50, e.nt.values >= 125,
                                           np.where(age <= 75, e.nt.values >= 250, e.nt.values >= 500)),
            "nt_ge250": e.nt.values >= 250, "nt_ge300": e.nt.values >= 300,
            "nt_ge450": e.nt.values >= 450}
era["threshold_table"] = {}
ag62 = coh & (age >= 62)
for lab, pos in thr_defs.items():
    era["threshold_table"][lab] = {"prevalence": D.ratio(coh & pos, coh),
        "gate": gate_stats(D, gate, coh, pos), "age62": gate_stats(D, ag62, coh, pos),
        "paired_gate_minus_age62": paired(ag62, pos),
        "yield_below_gate": D.ratio(coh & ~gate & pos, coh & ~gate),
        "yield_band_5_10": D.ratio(coh & (e.hf.values >= 5) & (e.hf.values < 10) & pos,
                                   coh & (e.hf.values >= 5) & (e.hf.values < 10))}

# discordance + within-age + strata (matched-flag) + diabetes comparator
era["discordance_gate_x_age62"] = {}
for lab, m in [("both", gate & ag62), ("gate_only", gate & ~ag62),
               ("age62_only", ag62 & ~gate), ("neither", coh & ~gate & ~ag62)]:
    era["discordance_gate_x_age62"][lab] = {"share_of_cohort": D.ratio(m, coh),
        "yield": D.ratio(m & nt125, m), "mean_age": D.mean(age, m), "mean_hf": D.mean(e.hf.values, m),
        "diabetes_share": D.ratio(m & (e.dm.values == 1), m)}
era["within_age_bands"] = {}
for lo, hi in [(30, 49), (50, 59), (60, 69), (70, 79), (30, 59), (50, 69)]:
    m = coh & (age >= lo) & (age <= hi); g, b = m & gate, m & ~gate
    era["within_age_bands"][f"{lo}-{hi}"] = {"cohort_n": int(m.sum()), "gate_share": D.ratio(g, m),
        "yield_gate": D.ratio(g & nt125, g), "yield_below": D.ratio(b & nt125, b),
        "yield_diff_pp": D.diff(g & nt125, g, b & nt125, b),
        "yield_ratio": D.ratio_of_ratios(g & nt125, g, b & nt125, b),
        "sensitivity_within_band": D.ratio(g & nt125, m & nt125),
        "yield_band_5_10": D.ratio(m & (e.hf.values >= 5) & (e.hf.values < 10) & nt125,
                                   m & (e.hf.values >= 5) & (e.hf.values < 10))}
race = np.where(e.RIDRETH1.isin([1, 2]), "Hispanic", np.where(e.RIDRETH1 == 3, "NH White",
        np.where(e.RIDRETH1 == 4, "NH Black", "Other")))
strata_defs = [("female", e.RIAGENDR.values == 2), ("male", e.RIAGENDR.values == 1),
               ("NH White", race == "NH White"), ("NH Black", race == "NH Black"),
               ("Hispanic", race == "Hispanic"), ("Other race", race == "Other"),
               ("diabetes", e.dm.values == 1), ("no diabetes", e.dm.values == 0)]
era["strata"] = {}
for lab, s in strata_defs:
    m = coh & s; g = m & gate
    gflag = D.W[g].sum() / D.W[m].sum()
    best = min(range(50, 76), key=lambda c: abs(D.W[m & (age >= c)].sum()/D.W[m].sum() - gflag))
    ag = m & (age >= best)
    era["strata"][lab] = {"cohort_n": int(m.sum()),
        "gate": {"flag_share": D.ratio(g, m), "yield": D.ratio(g & nt125, g),
                 "sensitivity": D.ratio(g & nt125, m & nt125),
                 "specificity": D.ratio(m & ~gate & ~nt125, m & ~nt125),
                 "yield_below": D.ratio(m & ~gate & nt125, m & ~gate),
                 "below_share": D.ratio(m & ~gate, m)},
        "matched_age": {"cutoff": int(best), "flag_share": D.ratio(ag, m),
                 "yield": D.ratio(ag & nt125, ag), "sensitivity": D.ratio(ag & nt125, m & nt125),
                 "specificity": D.ratio(m & (age < best) & ~nt125, m & ~nt125),
                 "paired_yield_diff_pp": D.diff(g & nt125, g, ag & nt125, ag),
                 "paired_sens_diff_pp": D.diff(g & nt125, m & nt125, ag & nt125, m & nt125)}}
# AUC + adjusted OR (jackknife)
hf_s = e.hf.values
era["auc"] = {"prevent_hf_continuous": D.jackknife(lambda w: wauc(hf_s[coh], nt125[coh], w[coh])),
              "age_continuous": D.jackknife(lambda w: wauc(age[coh], nt125[coh], w[coh])),
              "diff_hf_minus_age": D.jackknife(lambda w: wauc(hf_s[coh], nt125[coh], w[coh]) - wauc(age[coh], nt125[coh], w[coh]))}
for lo, hi in [(30, 59), (50, 69), (60, 69), (70, 79)]:
    m = coh & (age >= lo) & (age <= hi)
    era["auc"][f"hf_within_{lo}_{hi}"] = D.jackknife(lambda w, m=m: wauc(hf_s[m], nt125[m], w[m]))
    era["auc"][f"age_within_{lo}_{hi}"] = D.jackknife(lambda w, m=m: wauc(age[m], nt125[m], w[m]))
bands5 = np.clip(((age - 30)//5).astype(int), 0, 9)
Xcols = [np.ones(len(e)), gate.astype(float), (e.RIAGENDR.values == 2).astype(float)]
Xcols += [(bands5 == b).astype(float) for b in range(1, 10)]
X = np.column_stack(Xcols)[coh]; yv = nt125[coh].astype(float)
def wlogit(w):
    ww = w[coh]/w[coh].mean(); beta = np.zeros(X.shape[1])
    for _ in range(50):
        p = 1/(1+np.exp(-X@beta)); g = X.T@(ww*(yv-p))
        H = X.T@(X*(ww*p*(1-p))[:, None]); step = np.linalg.solve(H, g); beta += step
        if np.max(np.abs(step)) < 1e-10: break
    return beta[1]
jk = D.jackknife(wlogit)
era["logistic_gate_adj_5y_age_sex"] = {"or": round(math.exp(jk["est"]), 3),
    "or_lo": round(math.exp(jk["lo"]), 3), "or_hi": round(math.exp(jk["hi"]), 3)}

# --- FIX 5 (era): proper CKM staging in cohort; band yield stage 2-3 excl NT criterion
stage_e, comp_e = ckm_stage(e, include_nt=True)
stage_e_nonNT, _ = ckm_stage(e, include_nt=False)
e["stage"] = stage_e; e["stage_nonNT"] = stage_e_nonNT
era["ckm_staging_cohort"] = {"core_complete_n": int((coh & comp_e['core_complete']).sum()),
    "cohort_n": int(coh.sum())}
for lab, st in [("with_nt_stage3", stage_e), ("excl_nt_stage3", stage_e_nonNT)]:
    den = coh & ~np.isnan(st)
    era["ckm_staging_cohort"][lab] = {f"stage{int(s)}": D.ratio(den & (st == s), den) for s in [0, 1, 2, 3]}
    s23 = den & np.isin(st, [2, 3]); band = s23 & (e.hf.values >= 5) & (e.hf.values < 10)
    era["ckm_staging_cohort"][lab].update({
        "stage2_3_share": D.ratio(s23, den),
        "gate_share_in_stage2_3": D.ratio(s23 & gate, s23),
        "gate_yield_in_stage2_3": D.ratio(s23 & gate & nt125, s23 & gate),
        "band_yield_in_stage2_3": D.ratio(band & nt125, band),
        "below_gate_yield_in_stage2_3": D.ratio(s23 & ~gate & nt125, s23 & ~gate),
        "age62_yield_in_stage2_3": D.ratio(s23 & ag62 & nt125, s23 & ag62)})
R["era_1999_2004"] = era

# ================================================================ MODERN
STATINS = ["ATORVASTATIN", "ROSUVASTATIN", "SIMVASTATIN", "PRAVASTATIN", "LOVASTATIN", "FLUVASTATIN", "PITAVASTATIN"]
def build_modern(tag):
    if tag == "P":
        df = read("P_DEMO"); df = merge(df, "P_BPXO")
        for s in ["BMX", "TCHOL", "HDL", "BIOPRO", "DIQ", "SMQ", "BPQ", "MCQ", "GHB", "ALB_CR", "CBC"]:
            df = merge(df, "P_" + s)
        wtcol, rxname = "WTMECPRP", "P_RXQ_RX"
    else:
        df = read("DEMO_L"); df = merge(df, "BPXO_L")
        for s in ["BMX", "TCHOL", "HDL", "BIOPRO", "DIQ", "SMQ", "BPQ", "MCQ", "GHB", "ALB_CR", "CBC"]:
            df = merge(df, s + "_L")
        wtcol, rxname = "WTMEC2YR", "RXQ_RX_L"
    df = df[(df.RIDAGEYR >= 20) & (df[wtcol] > 0)].copy().reset_index(drop=True)
    df["wt"] = df[wtcol]; df["cycle"] = tag
    sy = [c for c in df.columns if c.startswith("BPXOSY")]; di = [c for c in df.columns if c.startswith("BPXODI")]
    df["sbp_raw"] = df[sy].replace(0, np.nan).mean(axis=1)
    df["dbp_raw"] = df[di].replace(0, np.nan).mean(axis=1)
    df["bmi_raw"] = df.get("BMXBMI"); df["waist"] = df.get("BMXWAIST")
    df["tc"] = df.get("LBXTC"); df["hdl"] = df.get("LBDHDD", df.get("LBXHDD"))
    df["egfr_raw"] = egfr2021(df.LBXSCR.values, df.RIDAGEYR.values, (df.RIAGENDR == 2).values)
    df["dm"] = (((df.get("DIQ010") == 1) | (df.get("LBXGH") >= 6.5) | (df.get("DIQ050") == 1) | (df.get("DIQ070") == 1))).astype(float)
    df["dm_dxonly"] = (((df.get("DIQ010") == 1) | (df.get("DIQ050") == 1) | (df.get("DIQ070") == 1))).astype(float)
    df["hba1c"] = df.get("LBXGH")
    df["smk"] = (((df.get("SMQ020") == 1) & (df.get("SMQ040").isin([1, 2])))).astype(float)
    bpc = "BPQ050A" if "BPQ050A" in df.columns else "BPQ150"
    df["bptx"] = ((df[bpc] == 1)).astype(float)
    rx = read(rxname)
    if rx is not None and "RXDDRUG" in rx.columns:
        g = rx.RXDDRUG.astype(str).str.upper()
        ss = set(rx.loc[g.apply(lambda x: any(s in x for s in STATINS)), "SEQN"])
        df["statin"] = df.SEQN.isin(ss).astype(float); df["statin_src"] = "rx_drug_names"
    else:
        chc = "BPQ100D" if "BPQ100D" in df.columns else "BPQ101D"
        df["statin"] = ((df[chc] == 1)).astype(float); df["statin_src"] = "cholmed_proxy"
    cvdcols = [c for c in ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"] if c in df.columns]
    df["cvd_hist"] = df[cvdcols].eq(1).any(axis=1)
    df["uacr"] = df.URXUMA/df.URXUCR*100 if "URXUMA" in df.columns else np.nan
    df["tg"] = df["LBXSTR"]  # nonfasting serum TG (BIOPRO), as HUNT-F6 W3
    df["asian"] = df.RIDRETH3 == 6 if "RIDRETH3" in df.columns else False
    df["complete"] = df[["sbp_raw", "bmi_raw", "tc", "hdl", "egfr_raw"]].notna().all(axis=1)
    df["cohort"] = (df.RIDAGEYR >= 30) & (df.RIDAGEYR <= 79) & (~df.cvd_hist) & df.complete & (df.RIDEXPRG != 1)
    t = df.copy()
    t["sbp"] = t.sbp_raw.clip(90, 200); t["bmi"] = t.bmi_raw.clip(18.5, 39.99)
    t["tc"] = t.tc.clip(130, 320); t["hdl"] = t.hdl.clip(20, 100); t["egfr"] = t.egfr_raw.clip(15, 150)
    for o in ["hf", "ascvd", "cvd"]:
        df["prevent_" + o] = np.where(df.complete, prevent(t, o), np.nan)
    return df

def modern_cycle(tag):
    d = build_modern(tag)
    des = Design(d.SDMVSTRA.values, d.SDMVPSU.values, d.wt.values)
    hf, asc = d.prevent_hf.values, d.prevent_ascvd.values
    coh_m = d.cohort.values; dm = coh_m & (d.dm.values == 1); dmdx = coh_m & (d.dm_dxonly.values == 1)
    gate_dm, band_dm, below_dm = dm & (hf >= 5), dm & (hf >= 5) & (hf < 10), dm & (hf < 5)
    gate_all = coh_m & (hf >= 5)
    ckd = (d.egfr_raw.values < 60) | (d.uacr.values >= 30)
    def cell(mask, den): return {"total": des.total_M(mask), "share": des.ratio(mask, den)}
    out = {"tag": tag, "statin_src": str(d.statin_src.iloc[0]), "design_df": int(des.df),
           "cohort_all": cell(coh_m, coh_m), "gate_all_adults": cell(gate_all, coh_m),
           "gate_band_all": cell(coh_m & (hf >= 5) & (hf < 10), coh_m),
           "diabetics_applicable": cell(dm, coh_m), "dm_gate_ge5": cell(gate_dm, dm),
           "dm_band_5_10": cell(band_dm, dm), "dm_ge10": cell(dm & (hf >= 10), dm),
           "dm_below_lt5_deflagged_vs2026": cell(below_dm, dm),
           "dm_3_5": cell(dm & (hf >= 3) & (hf < 5), dm), "dm_lt3": cell(dm & (hf < 3), dm),
           "dmdx_gate_ge5": cell(dmdx & (hf >= 5), dmdx),
           "dm_share_of_all_gate": des.ratio(gate_dm, gate_all),
           "dm_mean_hf": des.mean(hf, dm), "gate_dm_mean_hf": des.mean(hf, gate_dm),
           "below_dm_mean_hf": des.mean(hf, below_dm)}
    for lab, m in [("dm", dm), ("gate_dm", gate_dm), ("band_dm", band_dm), ("below_dm", below_dm)]:
        out[f"age_{lab}"] = {"mean": des.mean(d.RIDAGEYR.values.astype(float), m),
            **{f"age{lo}_{hi}": des.ratio(m & (d.RIDAGEYR.values >= lo) & (d.RIDAGEYR.values <= hi), m)
               for lo, hi in [(30, 49), (50, 59), (60, 69), (70, 79)]}}
    out["gate_share_dm_by_age"] = {f"{lo}-{hi}": des.ratio(
        dm & (d.RIDAGEYR.values >= lo) & (d.RIDAGEYR.values <= hi) & (hf >= 5),
        dm & (d.RIDAGEYR.values >= lo) & (d.RIDAGEYR.values <= hi)) for lo, hi in [(30, 49), (50, 59), (60, 69), (70, 79)]}
    out["gate_share_all_by_age"] = {f"{lo}-{hi}": des.ratio(
        coh_m & (d.RIDAGEYR.values >= lo) & (d.RIDAGEYR.values <= hi) & (hf >= 5),
        coh_m & (d.RIDAGEYR.values >= lo) & (d.RIDAGEYR.values <= hi)) for lo, hi in [(30, 49), (50, 59), (60, 69), (70, 79)]}
    for lab, m in [("gate_dm", gate_dm), ("band_dm", band_dm), ("below_dm", below_dm), ("gate_all", gate_all)]:
        out[f"overlap_{lab}"] = {
            "ckd_egfr60_or_uacr30": des.ratio(m & ckd, m),
            "egfr_lt60": des.ratio(m & (d.egfr_raw.values < 60), m),
            "uacr_ge30_measured": des.ratio(m & (d.uacr.values >= 30), m & d.uacr.notna().values),
            "ascvd_risk_ge5": des.ratio(m & (asc >= 5), m), "ascvd_risk_ge10": des.ratio(m & (asc >= 10), m),
            "sbp_ge140": des.ratio(m & (d.sbp_raw.values >= 140), m),
            "on_bptx": des.ratio(m & (d.bptx.values == 1), m),
            "on_statin_or_cholmed": des.ratio(m & (d.statin.values == 1), m),
            "female": des.ratio(m & (d.RIAGENDR.values == 2), m),
            "bmi_ge35": des.ratio(m & (d.bmi_raw.values >= 35), m),
            "diabetes": des.ratio(m & (d.dm.values == 1), m),
            "proxy_ckd_or_ascvdrisk10": des.ratio(m & (ckd | (asc >= 10)), m),
            "no_ckd_and_ascvdrisk_lt5": des.ratio(m & ~ckd & (asc < 5), m),
            "no_trigger_dm_ckd_sbp140_ascvd5": des.ratio(
                m & (d.dm.values == 0) & ~ckd & (d.sbp_raw.values < 140) & (asc < 5), m)}
    broad = (d.RIDAGEYR.values >= 30) & (d.RIDAGEYR.values <= 79) & d.complete.values & (d.RIDEXPRG.values != 1) & (d.dm.values == 1)
    out["broad_diabetics_incl_cvd"] = cell(broad, broad)
    out["broad_hf_history"] = cell(broad & (d.MCQ160B.values == 1), broad)
    out["broad_any_cvd_history"] = cell(broad & d.cvd_hist.values, broad)
    out["broad_gate_mechanical_outofscope"] = cell(broad & (hf >= 5), broad)
    dm_frame = (d.RIDAGEYR.values >= 30) & (d.RIDAGEYR.values <= 79) & (d.dm.values == 1) & (d.RIDEXPRG.values != 1)
    out["dm_frame"] = cell(dm_frame, dm_frame)
    out["dm_applicable_share_of_frame"] = des.ratio(dm, dm_frame)
    # FIX 5/6 modern: proper staging (30-79 cohort + >=20 census) and gate census
    stage_m, comp_m = ckm_stage(d, include_nt=False)
    d["stage"] = stage_m
    for lab, den0 in [("staging_30_79_cohort", coh_m), ("staging_adults20plus", (d.RIDEXPRG.values != 1))]:
        den = den0 & ~np.isnan(stage_m)
        out[lab] = {"denominator": des.total_M(den), "n": int(den.sum()),
                    **{f"stage{int(s)}": des.ratio(den & (stage_m == s), den) for s in [0, 1, 2, 3, 4]},
                    "stage2plus": des.ratio(den & (stage_m >= 2), den),
                    "stage2_3": des.ratio(den & np.isin(stage_m, [2, 3]), den)}
        if lab == "staging_30_79_cohort":
            s23 = den & np.isin(stage_m, [2, 3])
            out[lab].update({"gate_share_in_stage2_3": des.ratio(s23 & gate_all, s23),
                             "stage2_3_share_of_gate": des.ratio(s23 & gate_all, gate_all & den)})
    # census gates (adults >=20, complete staging core): stage>=2 annual eGFR+UACR; FIB-4 eligibility
    adults = (d.RIDEXPRG.values != 1) & ~np.isnan(stage_m)
    s2plus = adults & (stage_m >= 2)
    fem = d.RIAGENDR.values == 2
    waist_hi = np.where(fem, d.waist.values >= 88, d.waist.values >= 102)
    hdl_low = np.where(fem, d.hdl.values < 50, d.hdl.values < 40)
    rf = (comp_m['htn'].astype(int) + (d.tg.values >= 150).astype(int) + hdl_low.astype(int)
          + waist_hi.astype(int) + ((d.hba1c.values >= 5.7) | (d.dm.values == 1)).astype(int))
    fib_elig = adults & ((d.dm.values == 1) | (rf >= 2))
    fib4 = d.RIDAGEYR.values * d.LBXSASSI.values / (d.LBXPLTSI.values * np.sqrt(d.LBXSATSIN.values if "LBXSATSIN" in d else d.LBXSATSI.values)) \
        if "LBXSASSI" in d.columns and "LBXPLTSI" in d.columns else np.full(len(d), np.nan)
    fib_ref = np.where((d.RIDAGEYR.values >= 35) & (d.RIDAGEYR.values < 65), fib4 >= 1.3,
                       np.where(d.RIDAGEYR.values >= 65, fib4 >= 2.0, False))
    def wjacc(x, y, den):
        inter = des.W[den & x & y].sum(); union = des.W[den & (x | y)].sum()
        return round(float(inter/union), 3) if union else None
    def age_auc(mask, den):
        m = den & ~np.isnan(d.RIDAGEYR.values)
        return round(wauc(d.RIDAGEYR.values[m].astype(float), mask[m], des.W[m]), 3)
    out["gate_census_adults20plus"] = {
        "denominator": des.total_M(adults),
        "stage2plus_annual_egfr_uacr": {**cell(s2plus, adults), "age_auc": age_auc(s2plus, adults)},
        "fib4_eligibility": {**cell(fib_elig, adults), "age_auc": age_auc(fib_elig, adults)},
        "jaccard_stage2plus_fib4elig": wjacc(s2plus, fib_elig, adults),
        "fib4_ge1p3_among_eligible": des.ratio(fib_elig & (fib4 >= 1.3), fib_elig & ~np.isnan(fib4)),
        "fib4_agebanded_referral_eligible35plus": des.ratio(
            fib_elig & (d.RIDAGEYR.values >= 35) & fib_ref, fib_elig & (d.RIDAGEYR.values >= 35) & ~np.isnan(fib4)),
        "stage2plus_with_htn": des.ratio(s2plus & comp_m['htn'], s2plus),
        "stage2plus_with_diabetes": des.ratio(s2plus & (d.dm.values == 1), s2plus),
        "stage2plus_increment_beyond_dm_or_htn": des.ratio(
            s2plus & (d.dm.values == 0) & ~comp_m['htn'], s2plus)}
    # TG 135->150 reclassification (stage-2 criteria, adults>=20 core-complete)
    def stage2_tg(cut):
        return comp_m['htn'] | (d.tg.values >= cut) | comp_m['mets'] | (d.dm.values == 1) | comp_m['modhigh_ckd']
    out["tg_threshold"] = {"stage2crit_tg135": des.ratio(adults & stage2_tg(135), adults),
                           "stage2crit_tg150": des.ratio(adults & stage2_tg(150), adults),
                           "reclassified_down": cell(adults & stage2_tg(135) & ~stage2_tg(150), adults)}
    return out, d, des

modP, dP, desP = modern_cycle("P")
modL, dL, desL = modern_cycle("L")
R["modern_2017_mar2020"] = modP; R["modern_2021_2023"] = modL

# --- FIX 6: era->modern transport scenario (labelled; assumption inseparable)
# Standardize era gate/band yield to modern (2017-20) gate+ age-decade x sex mix.
cells = [(lo, hi, sx) for lo, hi in [(30, 49), (50, 59), (60, 69), (70, 79)] for sx in [1, 2]]
gateP = dP.cohort.values & (dP.prevent_hf.values >= 5)
bandP = dP.cohort.values & (dP.prevent_hf.values >= 5) & (dP.prevent_hf.values < 10)
def std_scenario(mod_mask, era_mask):
    shares = {}
    for lo, hi, sx in cells:
        m = mod_mask & (dP.RIDAGEYR.values >= lo) & (dP.RIDAGEYR.values <= hi) & (dP.RIAGENDR.values == sx)
        shares[(lo, hi, sx)] = desP.W[m].sum() / desP.W[mod_mask].sum()
    def fn(w):
        tot = 0.0
        for (lo, hi, sx), sh in shares.items():
            m = era_mask & (age >= lo) & (age <= hi) & (e.RIAGENDR.values == sx)
            tot += sh * (w[m & nt125].sum()/w[m].sum() if w[m].sum() else 0.0)
        return tot * 100
    return D.jackknife(fn)
R["era_transport_scenario"] = {
    "assumption": "conditional exchangeability: era cell yields transport to modern age-decade x sex mix; unmeasured era forces net sign unknown; scenario only, never a modern yield estimate",
    "gate_yield_standardized_to_modern_gate_mix_pct": std_scenario(gateP, gate),
    "band_yield_standardized_to_modern_band_mix_pct": std_scenario(
        bandP, coh & (e.hf.values >= 5) & (e.hf.values < 10)),
    "composition_gate_positive": {
        "era": {"mean_age": D.mean(age, gate), "diabetes": D.ratio(gate & (e.dm.values == 1), gate),
                "bmi_ge35": D.ratio(gate & (e.bmi_raw.values >= 35), gate),
                "mean_sbp": D.mean(e.sbp_raw.values, gate), "flag_share": D.ratio(gate, coh)},
        "modern_2017_20": {"mean_age": desP.mean(dP.RIDAGEYR.values.astype(float), gateP),
                "diabetes": desP.ratio(gateP & (dP.dm.values == 1), gateP),
                "bmi_ge35": desP.ratio(gateP & (dP.bmi_raw.values >= 35), gateP),
                "mean_sbp": desP.mean(dP.sbp_raw.values, gateP),
                "flag_share": desP.ratio(gateP, dP.cohort.values)}}}

# kill-trigger evaluation
t125 = era["threshold_table"]["nt_ge125"]["paired_gate_minus_age62"]
t250 = era["threshold_table"]["nt_ge250"]["paired_gate_minus_age62"]
band23 = era["ckm_staging_cohort"]["excl_nt_stage3"]["band_yield_in_stage2_3"]
R["kill_triggers"] = {
    "K_B_worse_at_125_and_no_better_250": {
        "yield_diff_125": t125["yield_diff_pp"], "sens_diff_250": t250["sensitivity_diff_pp"],
        "triggered": bool(t125["yield_diff_pp"]["hi"] < 0 and t250["sensitivity_diff_pp"]["pct"] <= 0)},
    "K_C_stage23_band_yield_lt15": {"band_yield": band23, "triggered": bool(band23["pct"] < 15)}}

json.dump(R, open(os.path.join(PKG, "results", "summary.json"), "w"), indent=1, default=float)

# tables.csv (headline rows)
rows = []
for lab, t in era["threshold_table"].items():
    rows.append(dict(table="threshold", row=lab, gate_yield=t["gate"]["yield"]["pct"],
                     age62_yield=t["age62"]["yield"]["pct"], gate_sens=t["gate"]["sensitivity"]["pct"],
                     age62_sens=t["age62"]["sensitivity"]["pct"],
                     sens_diff_pp=t["paired_gate_minus_age62"]["sensitivity_diff_pp"]["pct"],
                     sens_diff_lo=t["paired_gate_minus_age62"]["sensitivity_diff_pp"]["lo"],
                     sens_diff_hi=t["paired_gate_minus_age62"]["sensitivity_diff_pp"]["hi"]))
for c in range(58, 67):
    a = era["age_frontier"][str(c)]
    rows.append(dict(table="age_frontier_nt125", row=f"age>={c}", flag_share=a["flag_share"]["pct"],
                     yield_pct=a["yield"]["pct"], sensitivity=a["sensitivity"]["pct"],
                     specificity=a["specificity"]["pct"]))
pd.DataFrame(rows).to_csv(os.path.join(PKG, "results", "tables.csv"), index=False)

# figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
labs = ["≥125", "age-adj.\n125/250/500", "≥250", "≥300", "≥450"]
keys = ["nt_ge125", "nt_age_adjusted_125_250_500", "nt_ge250", "nt_ge300", "nt_ge450"]
x = np.arange(len(keys)); wdt = 0.38
for i, (who, col) in enumerate([("gate", "#1f6f5b"), ("age62", "#b07d2b")]):
    vals = [era["threshold_table"][k][who]["sensitivity"]["pct"] for k in keys]
    los = [era["threshold_table"][k][who]["sensitivity"]["pct"] - era["threshold_table"][k][who]["sensitivity"]["lo"] for k in keys]
    his = [era["threshold_table"][k][who]["sensitivity"]["hi"] - era["threshold_table"][k][who]["sensitivity"]["pct"] for k in keys]
    axes[0].bar(x + (i-0.5)*wdt, vals, wdt, yerr=[los, his], capsize=3, color=col,
                label="PREVENT-HF ≥5% gate" if who == "gate" else "Age ≥62")
axes[0].set_xticks(x); axes[0].set_xticklabels(labs, fontsize=8)
axes[0].set_ylabel("Sensitivity for NT-proBNP endpoint (%)")
axes[0].set_title("A. Sensitivity by NT-proBNP endpoint\n(NHANES 1999–2004, n=7,307)", fontsize=10)
axes[0].legend(fontsize=8); axes[0].set_ylim(0, 100)
for src, col, mk, lab in [("age_frontier", "#b07d2b", "o", "Age cutoffs (integer years)"),
                          ("prevent_frontier", "#1f6f5b", "s", "PREVENT-HF cutoffs")]:
    pts = [(v["flag_share"]["pct"], v["yield"]["pct"]) for v in era[src].values()
           if 8 <= v["flag_share"]["pct"] <= 30]
    pts.sort(); axes[1].plot([p[0] for p in pts], [p[1] for p in pts], marker=mk, color=col, label=lab)
g = era["prevent_ge5"]; a62 = era["age_frontier"]["62"]
axes[1].annotate("gate ≥5%", (g["flag_share"]["pct"], g["yield"]["pct"]), textcoords="offset points", xytext=(-38, -14), fontsize=8)
axes[1].annotate("age ≥62", (a62["flag_share"]["pct"], a62["yield"]["pct"]), textcoords="offset points", xytext=(4, 6), fontsize=8)
axes[1].set_xlabel("Share flagged (%)"); axes[1].set_ylabel("Yield: NT-proBNP ≥125 among flagged (%)")
axes[1].set_title("B. Yield–flag frontier at NT-proBNP ≥125", fontsize=10); axes[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(PKG, "figures", "fig1-threshold-frontier.png"), dpi=200)

# MATCH asserts
def close(a, b, tol=0.15): return abs(a - b) <= tol
assert close(era["prevent_ge5"]["yield"]["pct"], 41.2), era["prevent_ge5"]["yield"]
assert close(era["prevent_ge5"]["sensitivity"]["pct"], 48.6)
assert close(era["age_frontier"]["62"]["yield"]["pct"], 43.5)
assert close(modP["dm_below_lt5_deflagged_vs2026"]["total"]["M"], 6.15, 0.05)
assert close(modL["dm_below_lt5_deflagged_vs2026"]["total"]["M"], 6.35, 0.05)
print("MATCH era n=7307 gate yield", era["prevent_ge5"]["yield"]["pct"],
      "sens", era["prevent_ge5"]["sensitivity"]["pct"],
      "| age62 yield", era["age_frontier"]["62"]["yield"]["pct"])
for k in keys:
    t = era["threshold_table"][k]
    print(k, "prev", t["prevalence"]["pct"], "gate y/s", t["gate"]["yield"]["pct"], t["gate"]["sensitivity"]["pct"],
          "age62 y/s", t["age62"]["yield"]["pct"], t["age62"]["sensitivity"]["pct"],
          "paired sens diff", t["paired_gate_minus_age62"]["sensitivity_diff_pp"])
print("sex-age", era["sex_specific_age_F60_M65"]["flag_share"]["pct"],
      era["sex_specific_age_F60_M65"]["yield"]["pct"], era["sex_specific_age_F60_M65"]["sensitivity"]["pct"],
      era["paired_gate_minus_sex_age"]["yield_diff_pp"])
print("staging era exclNT", json.dumps(era["ckm_staging_cohort"]["excl_nt_stage3"], default=float)[:600])
print("modern P gate_all", modP["gate_all_adults"], "dm gate", modP["dm_gate_ge5"], "deflag", modP["dm_below_lt5_deflagged_vs2026"])
print("modern L gate_all", modL["gate_all_adults"], "dm gate", modL["dm_gate_ge5"], "deflag", modL["dm_below_lt5_deflagged_vs2026"])
print("census L", json.dumps(modL["gate_census_adults20plus"], default=float)[:800])
print("staging L 20+", json.dumps(modL["staging_adults20plus"], default=float)[:500])
print("transport", json.dumps(R["era_transport_scenario"], default=float)[:700])
print("kill", json.dumps(R["kill_triggers"], default=float))
print("DONE")
