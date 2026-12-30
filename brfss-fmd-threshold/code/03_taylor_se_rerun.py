#!/usr/bin/env python3
"""Design-SE code: independent Taylor-linearization rerun (2026-12-30).

This is the code that independently reproduced every headline estimate, SE,
and CI in this record at claimed rounding. It reads BRFSS mirror parquet
files (brfss_<year>.parquet; see DATA_PROVENANCE.md for the mirror URL and
its exact validation against CDC extracts) from $MIRROR_DIR (default:
./mirror next to this script's parent folder). Respondent-level files are
inputs only and are never written out; outputs are aggregates-only JSON
(partial_<stage>.json in the current directory).

Usage: MIRROR_DIR=/path/to/parquet python3 code/03_taylor_se_rerun.py pooled22
Stages: pooled22, pooled11, year<YYYY>, sex, incomg, common48, presence.
Requires numpy + pyarrow. CDC-direct all-years download remains owed
before Settled (CDC returned HTTP 403 from the packaging/rerun networks;
CDC 2023 zip was SHA-anchored and re-parsed exactly in the rerun).
"""
import json, math, os, sys
import numpy as np
import pyarrow.parquet as pq

BASE = os.path.dirname(os.path.abspath(__file__))
MIRROR = os.environ.get("MIRROR_DIR", os.path.join(os.path.dirname(BASE), "mirror"))
FIPS51 = {1,2,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,49,50,51,53,54,55,56}
COLS = ["_STATE","MENTHLTH","PHYSHLTH","_LLCPWT","_STSTR","_PSU","_AGE_G","_EDUCAG","_INCOMG1","_INCOMG","_SEX","_MENT14D"]

def load(year):
    f = pq.ParquetFile(os.path.join(MIRROR, f"brfss_{year}.parquet"))
    names = f.schema_arrow.names
    cols = [c for c in COLS if c in names]
    t = f.read(columns=cols).to_pydict()
    d = {c: np.array(t[c], dtype=np.float64 if c in ("_LLCPWT", "_PSU", "_STSTR") else np.float32)
         if c in t else np.full(f.metadata.num_rows, np.nan, dtype=np.float32) for c in COLS}
    d["year"] = np.full(f.metadata.num_rows, year, dtype=np.float32)
    d["_has_SEX"] = "_SEX" in names
    d["_has_INCOMG"] = "_INCOMG" in names
    d["_has_INCOMG1"] = "_INCOMG1" in names
    return d

def stack(years):
    ds = [load(y) for y in years]
    out = {c: np.concatenate([d[c] for d in ds]) for c in COLS + ["year"]}
    return out, ds

def days(v):
    d = np.where(v == 88, 0.0, v)
    ok = np.isfinite(d) & (d >= 0) & (d <= 30)
    return np.where(ok, d, np.nan), ok

class Design:
    """Ultimate-cluster Taylor variance for linearized variables.
    Frame: 50 states+DC, _LLCPWT>0. Strata = year x _STSTR, PSU=_PSU."""
    def __init__(self, d):
        keep = np.array([s in FIPS51 for s in d["_STATE"]]) & np.isfinite(d["_LLCPWT"]) & (d["_LLCPWT"] > 0)
        self.idx = np.where(keep)[0]
        self.d = {c: v[keep] for c, v in d.items()}
        self.w = self.d["_LLCPWT"]
        strata_key = self.d["year"] * 1e7 + self.d["_STSTR"]
        _, self.sid = np.unique(strata_key, return_inverse=True)
        _, psu_code = np.unique(np.nan_to_num(self.d["_PSU"]), return_inverse=True)
        psu_key = self.sid.astype(np.int64) * (psu_code.max() + 1) + psu_code
        _, self.pid = np.unique(psu_key, return_inverse=True)
        self.n_psu = self.pid.max() + 1
        # stratum of each PSU
        self.psu_stratum = np.zeros(self.n_psu, dtype=int)
        self.psu_stratum[self.pid] = self.sid
        self.n_strata = self.sid.max() + 1
        self.psu_per_stratum = np.bincount(self.psu_stratum, minlength=self.n_strata)
    def var(self, lin):
        """lin: per-respondent linearized values (already include weight)."""
        tot = np.bincount(self.pid, weights=lin, minlength=self.n_psu)
        grand = tot.mean()
        n = self.psu_per_stratum.astype(float)
        s1 = np.bincount(self.psu_stratum, weights=tot, minlength=self.n_strata)
        s2 = np.bincount(self.psu_stratum, weights=tot ** 2, minlength=self.n_strata)
        multi = n > 1
        v = np.sum((n[multi] / (n[multi] - 1)) * (s2[multi] - s1[multi] ** 2 / n[multi]))
        single = n == 1
        v += np.sum((s1[single] - grand) ** 2)  # singleton centred at grand mean
        return float(v)
    def se(self, lin):
        return math.sqrt(max(self.var(lin), 0.0))

def prev(des, domain, y):
    """Weighted prevalence of y (0/1) in domain; returns est, se, lin (for combos)."""
    w, dom = des.w, domain
    W = np.sum(w[dom]); p = np.sum(w[dom] * y[dom]) / W
    lin = np.where(dom, w * (y - p) / W, 0.0)
    return p, des.se(lin), lin

def ratio_totals(des, domain, a, b):
    """R = sum(w a)/sum(w b) over domain."""
    w = des.w
    A = np.sum(w[domain] * a[domain]); B = np.sum(w[domain] * b[domain]); R = A / B
    lin = np.where(domain, w * (a - R * b) / B, 0.0)
    return R, des.se(lin), lin

def log_prev_ratio(des, dom1, dom2, y):
    p1, _, l1 = prev(des, dom1, y); p2, _, l2 = prev(des, dom2, y)
    lin = l1 / p1 - l2 / p2
    return p1, p2, p1 / p2, des.se(lin), lin

def pct(x): return round(100 * x, 4)
def r3(x): return round(float(x), 3)

def analyse(years, label):
    d, per = stack(years)
    des = Design(d)
    dd = des.d
    ment, mok = days(dd["MENTHLTH"])
    phys, pok = days(dd["PHYSHLTH"])
    out = {"label": label, "years": years,
           "n_frame_51areas_wtpos": int(len(mok)), "n_valid_menthlth": int(np.sum(mok)),
           "menthlth_excluded_n": int(len(mok)-np.sum(mok)),
           "menthlth_excluded_pct": round(100*float(len(mok)-np.sum(mok))/len(mok),4),
           "areas": sorted(set(int(s) for s in dd["_STATE"][mok])),
           "n_areas": len(set(dd["_STATE"][mok])),
           "psu_unique_frac": float(des.n_psu / len(des.w)),
           "singleton_strata": int(np.sum(des.psu_per_stratum == 1)),
           "n_strata": int(des.n_strata)}
    ge14 = (ment >= 14).astype(float); ge6 = (ment >= 6).astype(float)
    eq = {k: (ment == k).astype(float) for k in [13,14,15,20,25,28,30]}
    for name, y in [("ge14", ge14), ("ge6", ge6), ("eq30", eq[30]), ("eq14", eq[14]), ("eq15", eq[15]), ("eq20", eq[20])]:
        p, se, _ = prev(des, mok, y); out[f"prev_{name}"] = {"pct": pct(p), "se_pp": pct(se)}
    for name, a in [("share30", eq[30]), ("share152030", ((ment==15)|(ment==20)|(ment==30)).astype(float)),
                    ("share14", eq[14]), ("heapset", np.isin(ment, [14,15,20,25,28,30]).astype(float))]:
        R, se, _ = ratio_totals(des, mok, a, ge14)
        out[name] = {"pct": pct(R), "se_pp": pct(se), "ci95": [pct(R-1.96*se), pct(R+1.96*se)]}
    # mean days
    m = np.nansum(des.w[mok] * ment[mok]) / np.sum(des.w[mok])
    lin = np.where(mok, des.w * (np.nan_to_num(ment) - m) / np.sum(des.w[mok]), 0.0)
    out["mean_days"] = {"est": round(float(m),4), "se": round(des.se(lin),4)}
    # trough
    ps = {}
    lins = {}
    for k in [13,14,15]:
        p, se, lin = prev(des, mok, (ment==k).astype(float)); ps[k]=p; lins[k]=lin
    trough = ps[14] - 0.5*(ps[13]+ps[15])
    out["trough"] = {"p13": pct(ps[13]), "p14": pct(ps[14]), "p15": pct(ps[15]),
                     "diff_pp": pct(trough), "se_pp": pct(des.se(lins[14]-0.5*(lins[13]+lins[15])))}
    # day distribution
    out["day_dist_pct"] = {str(k): pct(prev(des, mok, (ment==k).astype(float))[0]) for k in range(31)}
    # PHYSHLTH control (valid phys domain)
    pge14 = (phys >= 14).astype(float)
    for name, a in [("phys_share30", (phys==30).astype(float)),
                    ("phys_share152030", np.isin(phys,[15,20,30]).astype(float))]:
        R, se, _ = ratio_totals(des, pok & mok, a, pge14)
        out[name] = {"pct": pct(R), "se_pp": pct(se), "n_valid_phys": int(np.sum(pok)),
                     "n_valid_both": int(np.sum(pok & mok))}
    # _MENT14D validation
    if np.isfinite(dd["_MENT14D"]).any():
        derived = np.where(~mok, 9, np.where(ment==0,1,np.where(ment<=13,2,3)))
        both = np.isfinite(dd["_MENT14D"])
        out["ment14d_agree_frac"] = float(np.mean(derived[both] == dd["_MENT14D"][both]))
    # disparity groups
    groups = {
        "income_INCOMG1_1v7": (dd["_INCOMG1"]==1, dd["_INCOMG1"]==7),
        "income_INCOMG_1v5": (dd["_INCOMG"]==1, dd["_INCOMG"]==5),
        "educ_EDUCAG_1v4": (dd["_EDUCAG"]==1, dd["_EDUCAG"]==4),
        "age_AGE_G_1v6": (dd["_AGE_G"]==1, dd["_AGE_G"]==6),
        "sex_SEX_2v1": (dd["_SEX"]==2, dd["_SEX"]==1),
    }
    out["disparity"] = {}
    for gname, (g1, g2) in groups.items():
        dom1, dom2 = mok & g1, mok & g2
        if dom1.sum() < 100 or dom2.sum() < 100:
            out["disparity"][gname] = {"n1": int(dom1.sum()), "n2": int(dom2.sum()), "skipped": True}; continue
        rec = {"n1": int(dom1.sum()), "n2": int(dom2.sum())}
        lins_log = {}
        for tname, y in [("ge6", ge6), ("ge14", ge14), ("eq30", eq[30])]:
            p1, p2, R, se_log, lin = log_prev_ratio(des, dom1, dom2, y)
            rec[tname] = {"p1_pct": pct(p1), "p2_pct": pct(p2), "ratio": r3(R),
                          "ci95": [r3(R*math.exp(-1.96*se_log)), r3(R*math.exp(1.96*se_log))]}
            lins_log[tname] = lin
        swing_lin = lins_log["eq30"] - lins_log["ge6"]
        se_s = des.se(swing_lin); swing = rec["eq30"]["ratio"] / rec["ge6"]["ratio"]
        # exact swing from unrounded
        swing_exact = math.exp(np.log(rec["eq30"]["ratio"]) - np.log(rec["ge6"]["ratio"]))
        rec["swing"] = {"fold": r3(swing_exact), "se_log": round(se_s,5),
                        "ci95": [r3(swing_exact*math.exp(-1.96*se_s)), r3(swing_exact*math.exp(1.96*se_s))]}
        out["disparity"][gname] = rec
    # age-standardised ratios (standard = pooled valid age dist, fixed)
    age_ok = mok & np.isin(dd["_AGE_G"], [1,2,3,4,5,6])
    s = np.array([np.sum(des.w[age_ok & (dd["_AGE_G"]==a)]) for a in range(1,7)])
    s = s / s.sum()
    out["age_std_weights"] = [round(float(x),5) for x in s]
    def std_prev(gmask, y):
        tot = 0.0
        for i, a in enumerate(range(1,7)):
            dom = mok & gmask & (dd["_AGE_G"]==a)
            if dom.sum()==0: return float("nan")
            tot += s[i] * np.sum(des.w[dom]*y[dom]) / np.sum(des.w[dom])
        return tot
    out["age_std_ratios"] = {}
    for gname, (g1, g2) in groups.items():
        if (mok&g1).sum()<100 or (mok&g2).sum()<100: continue
        out["age_std_ratios"][gname] = {t: r3(std_prev(g1,y)/std_prev(g2,y))
                                        for t,y in [("ge6",ge6),("ge14",ge14),("eq30",eq[30])]}
    # state age-std prevalences + ranks
    states = sorted(set(int(x) for x in dd["_STATE"][mok]))
    state_prev = {}
    for st in states:
        smask = dd["_STATE"] == st
        state_prev[st] = {t: std_prev(smask, y) for t,y in [("ge6",ge6),("ge14",ge14),("eq30",eq[30])]}
    out["state_agestd_pct"] = {str(st): {t: pct(v) for t,v in dct.items()} for st,dct in state_prev.items()}
    def ranks(vals):
        order = np.argsort(np.argsort([-v for v in vals])); return order + 1  # 1=highest
    if len(states) >= 40:
        r14 = ranks([state_prev[st]["ge14"] for st in states])
        for t in ["ge6","eq30"]:
            rt = ranks([state_prev[st][t] for st in states])
            # spearman
            a = r14 - r14.mean(); b = rt - rt.mean()
            rho = float(np.sum(a*b)/math.sqrt(np.sum(a*a)*np.sum(b*b)))
            top14 = set(np.array(states)[r14<=10]); topt = set(np.array(states)[rt<=10])
            bot14 = set(np.array(states)[r14>len(states)-10]); bott = set(np.array(states)[rt>len(states)-10])
            out[f"rank_ge14_vs_{t}"] = {"spearman": r3(rho), "max_shift": int(np.max(np.abs(r14-rt))),
                "mean_abs_shift": round(float(np.mean(np.abs(r14-rt))),3),
                "top10_overlap": len(top14&topt), "bottom10_overlap": len(bot14&bott)}
    # income valid share unweighted (among valid menthlth)
    inc_ok = mok & np.isin(dd["_INCOMG1"], [1,2,3,4,5,6,7])
    out["income_valid_share_unweighted"] = round(float(inc_ok.sum()/mok.sum()),4) if np.isfinite(dd["_INCOMG1"]).any() else None
    out["group_value_counts"] = {c: {str(int(k)): int(v) for k,v in zip(*np.unique(dd[c][mok & np.isfinite(dd[c])], return_counts=True))}
                                 for c in ["_INCOMG1","_INCOMG","_EDUCAG","_AGE_G","_SEX"]}
    return out

def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    years_all = list(range(2011, 2025))
    if stage == "presence":
        res = {}
        for y in years_all:
            f = pq.ParquetFile(os.path.join(MIRROR, f"brfss_{y}.parquet"))
            names = f.schema_arrow.names
            res[str(y)] = {c: (c in names) for c in ["_SEX","_INCOMG","_INCOMG1","_MENT14D"]}
    elif stage == "pooled22":
        res = analyse([2022,2023,2024], "pooled22-24")
    elif stage == "pooled11":
        res = analyse(years_all, "pooled11-24")
    elif stage.startswith("year"):
        y = int(stage[4:]); res = analyse([y], f"y{y}")
    elif stage == "sex":
        res = analyse([2019,2020,2021,2022,2023,2024], "sex-years-candidate")
    elif stage == "incomg":
        res = analyse(list(range(2011,2021)), "incomg-years-candidate")
    elif stage == "common48":
        res = {}
        for y in [2022,2023,2024]:
            d,_ = stack([y]); des = Design(d); dd = des.d
            ment, mok = days(dd["MENTHLTH"])
            dom = mok & ~np.isin(dd["_STATE"], [21,42,47])
            rec = {"n": int(dom.sum())}
            for t,yv in [("ge6",(ment>=6).astype(float)),("ge14",(ment>=14).astype(float)),("eq30",(ment==30).astype(float))]:
                p,se,_ = prev(des, dom, yv); rec[t+"_pct"] = pct(p); rec[t+"_se_pp"] = pct(se)
            R,se,_ = ratio_totals(des, dom, (ment==30).astype(float), (ment>=14).astype(float))
            rec["share30_pct"] = pct(R); rec["share30_se_pp"] = pct(se)
            res[str(y)] = rec
    else:
        raise SystemExit(f"unknown stage {stage}")
    with open(os.path.join(BASE, f"partial_{stage}.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print("DONE", stage)

if __name__ == "__main__":
    main()
