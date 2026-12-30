"""BRFSS subjective cognitive decline (SCD) wording break, 2019-2025.

Independent rerun including split-sample version files (2019-2023).
Main files: parquet mirror of CDC LLCP{year} XPT (checksum manifest in
the mirror repo). Version files LLCP{yy}V{1,2,3}.XPT: university mirror
of the CDC annual-data tree (CDC direct downloads returned HTTP 403
from the analysis VM on 2026-12-30; see DATA_PROVENANCE.md).
2024-2025: main file only (version files not on the mirror).

Estimates: Taylor linearization, strata = year x file x _STSTR,
PSU = _PSU, weight = _LLCPWT (main) / _LCPWTVk (version k).
Domain: age >=45 (_AGEG5YR 6-13), SCD yes/no valid unless stated.
Aggregates only are written out; raw microdata stays in the scratch directory (outside the package tree when run via reproduce.sh).

Usage: BRFSS_SCRATCH=/path/to/downloads python3 analysis.py [outdir]
Downloads expected in BRFSS_SCRATCH: brfss_{2019..2025}.parquet,
LLCP{19..23}V{1,2,3}.XPT (all 22 files expected; reproduce.sh verifies SHA-256 against
results/provenance.json before running. A missing version file would
silently drop jurisdictions, so do not run on a partial download).
"""
import os, sys, json, gc
import numpy as np
import pandas as pd

SCRATCH = os.environ.get("BRFSS_SCRATCH", ".scratch")
OUT = sys.argv[1] if len(sys.argv) > 1 else "results"
os.makedirs(OUT, exist_ok=True)
YEARS = list(range(2019, 2026))
STATE_ABBR = {1:"AL",2:"AK",4:"AZ",5:"AR",6:"CA",8:"CO",9:"CT",10:"DE",11:"DC",
 12:"FL",13:"GA",15:"HI",16:"ID",17:"IL",18:"IN",19:"IA",20:"KS",21:"KY",22:"LA",
 23:"ME",24:"MD",25:"MA",26:"MI",27:"MN",28:"MS",29:"MO",30:"MT",31:"NE",32:"NV",
 33:"NH",34:"NJ",35:"NM",36:"NY",37:"NC",38:"ND",39:"OH",40:"OK",41:"OR",42:"PA",
 44:"RI",45:"SC",46:"SD",47:"TN",48:"TX",49:"UT",50:"VT",51:"VA",53:"WA",54:"WV",
 55:"WI",56:"WY",66:"GU",72:"PR",78:"VI"}
WANT = ["_STATE","_STSTR","_PSU","_AGEG5YR","SEXVAR","CIMEMLOS","CIMEMLO1",
 "CDHOUSE","CDASSIST","CDSOCIAL","CDHELP","CDDISCUS","CDWORRY","CDDISCU1",
 "CDHOUS1","CDSOCIA1","DECIDE","DEAF","BLIND","DIFFWALK","DIFFDRES","DIFFALON",
 "GENHLTH","ADDEPEV3","MENTHLTH"]
PLACEBOS = {  # name -> (column, positive values, valid values)
 "DECIDE": ("DECIDE",[1],[1,2]), "DEAF": ("DEAF",[1],[1,2]),
 "BLIND": ("BLIND",[1],[1,2]), "DIFFWALK": ("DIFFWALK",[1],[1,2]),
 "DIFFDRES": ("DIFFDRES",[1],[1,2]), "DIFFALON": ("DIFFALON",[1],[1,2]),
 "GENHLTH_fairpoor": ("GENHLTH",[4,5],[1,2,3,4,5]),
 "ADDEPEV3": ("ADDEPEV3",[1],[1,2]),
 "FMD_menthlth14": ("MENTHLTH",list(range(14,31)),list(range(0,31))+[88]),
}

def load_main(y):
    import pyarrow.parquet as pq
    p = os.path.join(SCRATCH, f"brfss_{y}.parquet")
    if not os.path.exists(p): return None
    names = pq.ParquetFile(p).schema_arrow.names
    cols = [c for c in WANT+["_LLCPWT"] if c in names]
    df = pd.read_parquet(p, columns=cols)
    if "_AGEG5YR" in df.columns:
        df = df[df["_AGEG5YR"].between(6,13)].copy()
    df["WT"] = df["_LLCPWT"].astype(float); df["FILE"] = "main"
    return df

def load_version(y, v):
    p = os.path.join(SCRATCH, f"LLCP{str(y)[2:]}V{v}.XPT")
    if not os.path.exists(p): return None
    wcol = f"_LCPWTV{v}"
    parts = []
    for chunk in pd.read_sas(p, format="xport", chunksize=60000):
        chunk.columns = [c.upper() for c in chunk.columns]
        keep = [c for c in WANT+[wcol] if c in chunk.columns]
        c = chunk[keep].copy()
        c = c[c["_AGEG5YR"].between(6,13)] if "_AGEG5YR" in c else c
        parts.append(c)
    df = pd.concat(parts, ignore_index=True); del parts; gc.collect()
    df["WT"] = df[wcol].astype(float); df["FILE"] = f"V{v}"
    return df

def load_year(y):
    cache = os.path.join(SCRATCH, f"extract_{y}.parquet")
    if os.path.exists(cache):
        df = pd.read_parquet(cache)
        files = ["main"] + ([f"V{v}" for v in (1,2,3)] if y <= 2023 else [])
        return df, files
    frames, files = [], []
    m = load_main(y)
    if m is not None: frames.append(m); files.append("main")
    if y <= 2023:
        for v in (1,2,3):
            d = load_version(y, v)
            if d is not None: frames.append(d); files.append(f"V{v}")
    df = pd.concat(frames, ignore_index=True); del frames; gc.collect()
    for c in WANT:
        if c not in df.columns: df[c] = np.nan
    df["YEAR"] = y
    df["SCD_RAW"] = df["CIMEMLOS"] if y < 2023 else df["CIMEMLO1"]
    df = df[df["_AGEG5YR"].between(6,13)].copy()
    df["FILE"] = df["FILE"].map({"main":0,"V1":1,"V2":2,"V3":3}).astype("int8")
    df["STRATUM"] = ((y*10 + df["FILE"].astype("int64"))*1000000 + df["_STSTR"].fillna(0).astype("int64")).astype("int64")
    for c in WANT+["_STATE"]:
        # _PSU IDs reach ~2e9, beyond float32 integer precision; casting
        # them to float32 merges distinct PSUs and distorts Taylor SEs.
        # Keep _PSU (and _STSTR) at float64; small codes may be float32.
        df[c] = pd.to_numeric(df[c], errors="coerce").astype(
            "float64" if c in ("_PSU", "_STSTR") else "float32")
    df["WT"] = df["WT"].astype(float)
    # Avoid double-counting: where the main file already contains the
    # module for a state (asked on all questionnaire versions), version
    # files duplicate a subsample of the same respondents; drop those
    # version rows for that state. Split-sample states (module only in
    # version files, possibly several) keep all version rows.
    asked_main = df[(df.FILE==0) & df.SCD_RAW.isin([1,2,7,9])].groupby("_STATE").size()
    dup_states = asked_main[asked_main>200].index
    df = df[~((df.FILE>0) & df["_STATE"].isin(dup_states))].copy()
    try: df.to_parquet(cache)
    except Exception: pass
    return df, files

# ---------- design-based estimation ----------
def _cov(df, infl):
    """Covariance of influence-function columns under stratified PSU design."""
    infl = np.atleast_2d(infl.T).T if infl.ndim > 1 else infl.reshape(-1,1)
    g = pd.DataFrame(infl).groupby([df["STRATUM"].values, df["_PSU"].values]).sum()
    strata = g.index.get_level_values(0)
    # per-stratum: n PSUs, sum of totals, sum of outer products (vectorized)
    n = g.groupby(strata).size()
    singletons = int((n < 2).sum())
    keep = n[n >= 2].index
    g = g[strata.isin(keep)]; strata = g.index.get_level_values(0)
    n = n.loc[keep].astype(float)
    sums = g.groupby(strata).sum()
    k = infl.shape[1]
    V = np.zeros((k, k))
    for i in range(k):
        for j in range(k):
            ss = (g.iloc[:, i] * g.iloc[:, j]).groupby(strata).sum()
            V[i, j] = float((n/(n-1.0) * (ss - sums.iloc[:, i]*sums.iloc[:, j]/n)).sum())
    return V, singletons

def est(df, ymask, dmask):
    """Weighted % with Taylor SE for domain ratio."""
    d = dmask.values.astype(bool); y = ymask.values.astype(bool)
    w = df["WT"].values; den = (w*d).sum()
    if den == 0 or d.sum() == 0: return None
    r = (w*d*y).sum()/den
    u = w*d*(y-r)/den
    V, sing = _cov(df, u)
    se = float(np.sqrt(max(V[0,0],0)))*100
    return dict(pct=round(float(r*100),3), se=round(se,3),
                ci95=[round(float(r*100-1.96*se),3), round(float(r*100+1.96*se),3)],
                n=int(d.sum()), singleton_strata=int(sing))

def pair_est(dfa, dfb, states, colspec=None):
    """SCD (or placebo) change b-a in balanced states; years independent."""
    def one(df):
        base = df["_STATE"].isin(states)
        if colspec is None:
            return est(df, df.SCD_RAW==1, base & df.SCD_RAW.isin([1,2]))
        col,pos,valid = colspec
        return est(df, df[col].isin(pos), base & df.SCD_RAW.isin([1,2]) & df[col].isin(valid))
    ea, eb = one(dfa), one(dfb)
    ch = eb["pct"]-ea["pct"]; se = float(np.hypot(ea["se"], eb["se"]))
    out = dict(a=ea, b=eb, change_pp=round(ch,3), se=round(se,3),
               ci95=[round(ch-1.96*se,3), round(ch+1.96*se,3)])
    if colspec is None and ea["pct"] > 0:
        lr = np.log(eb["pct"]/ea["pct"])
        lse = float(np.hypot(ea["se"]/ea["pct"], eb["se"]/eb["pct"]))
        out["ratio"] = round(float(np.exp(lr)),3)
        out["ratio_ci95"] = [round(float(np.exp(lr-1.96*lse)),3), round(float(np.exp(lr+1.96*lse)),3)]
    return out

def did(dfa, dfb, states, colspec):
    """Common-sample DiD: SCD change minus placebo change, within-year cov."""
    def year(df):
        col,pos,valid = colspec
        d = (df["_STATE"].isin(states) & df.SCD_RAW.isin([1,2]) & df[col].isin(valid)).values
        w = df["WT"].values; den = (w*d).sum()
        ys = (df.SCD_RAW.values==1); yp = df[col].isin(pos).values
        rs = (w*d*ys).sum()/den; rp = (w*d*yp).sum()/den
        U = np.column_stack([w*d*(ys-rs)/den, w*d*(yp-rp)/den])
        V,_ = _cov(df, U)
        return rs, rp, V, int(d.sum())
    rsa,rpa,Va,na = year(dfa); rsb,rpb,Vb,nb = year(dfb)
    # contrast: (rsb-rsa)-(rpb-rpa); gradient per year
    ga = np.array([-1.0, 1.0]); gb = np.array([1.0,-1.0])
    var = ga@Va@ga + gb@Vb@gb
    d = ((rsb-rsa)-(rpb-rpa))*100; se = float(np.sqrt(max(var,0)))*100
    return dict(scd_a=round(rsa*100,3), scd_b=round(rsb*100,3),
                placebo_a=round(rpa*100,3), placebo_b=round(rpb*100,3),
                did_pp=round(float(d),3), se=round(se,3),
                ci95=[round(float(d-1.96*se),3), round(float(d+1.96*se),3)],
                z=round(float(d/se),2) if se>0 else None, n_a=na, n_b=nb)

def module_states(df):
    d = df[df.SCD_RAW.isin([1,2])]
    cnt = d.groupby("_STATE").size()
    return sorted(int(s) for s in cnt[cnt>=200].index)

def main():
    R = {"years":{}, "files":{}, "state_file_asked":{}}
    frames, states_by_year = {}, {}
    for y in YEARS:
        df, files = load_year(y)
        frames[y] = df; R["files"][y] = files
        st = module_states(df); states_by_year[y] = st
        asked = df[df.SCD_RAW.isin([1,2,7,9])]
        R["state_file_asked"][y] = {f"{STATE_ABBR.get(int(s),s)}/{'main' if f==0 else 'V'+str(f)}": int(n)
            for (s,f),n in asked.groupby(["_STATE","FILE"]).size().items() if n>=50}
        e = est(df, df.SCD_RAW==1, df.SCD_RAW.isin([1,2]) & df["_STATE"].isin(st))
        age = {lab: est(df, df.SCD_RAW==1, df["_AGEG5YR"].between(lo,hi) & df.SCD_RAW.isin([1,2]) & df["_STATE"].isin(st))
               for lab,lo,hi in [("45-64",6,9),("65+",10,13)]}
        sex = {lab: est(df, df.SCD_RAW==1, (df.SEXVAR==v) & df.SCD_RAW.isin([1,2]) & df["_STATE"].isin(st))
               for lab,v in [("male",1),("female",2)]}
        dom_asked = df.SCD_RAW.isin([1,2,7,9]) & df["_STATE"].isin(st)
        R["years"][y] = dict(wording="old_CIMEMLOS" if y<2023 else "new_CIMEMLO1",
            module_jurisdictions=[STATE_ABBR.get(s,s) for s in st], n_jurisdictions=len(st),
            scd=e, by_age=age, by_sex=sex,
            dk_pct=est(df, df.SCD_RAW==7, dom_asked),
            refused_pct=est(df, df.SCD_RAW==9, dom_asked),
            worried_given_scd=est(df, df.CDWORRY==1, (df.SCD_RAW==1)&df.CDWORRY.isin([1,2])&df["_STATE"].isin(st)) if y>=2023 else None,
            discussed_given_scd=est(df, (df.CDDISCUS if y<2023 else df.CDDISCU1)==1,
                (df.SCD_RAW==1)&(df.CDDISCUS if y<2023 else df.CDDISCU1).isin([1,2])&df["_STATE"].isin(st)))
        print(y, files, len(st), e, flush=True)

    # adjacent balanced pairs + same-wording placebo-in-time
    R["pairs"] = {}
    for a,b in [(2019,2020),(2020,2021),(2021,2022),(2022,2023),(2023,2024),(2024,2025),(2021,2023)]:
        st = sorted(set(states_by_year[a]) & set(states_by_year[b]))
        R["pairs"][f"{a}-{b}"] = dict(states=[STATE_ABBR.get(s,s) for s in st],
            n_states=len(st), **pair_est(frames[a], frames[b], st))
        print("pair",a,b,len(st),R["pairs"][f"{a}-{b}"]["change_pp"],flush=True)

    # state jumps 2022->2023 balanced
    st = sorted(set(states_by_year[2022]) & set(states_by_year[2023]))
    jumps = []
    for s in st:
        p = pair_est(frames[2022], frames[2023], [s])
        jumps.append(dict(state=STATE_ABBR.get(s,s), pct_2022=p["a"]["pct"], se_2022=p["a"]["se"],
                          n_2022=p["a"]["n"], pct_2023=p["b"]["pct"], se_2023=p["b"]["se"],
                          n_2023=p["b"]["n"], jump_pp=p["change_pp"], se_jump=p["se"]))
    R["state_jumps_2022_2023"] = jumps
    pd.DataFrame(jumps).to_csv(os.path.join(OUT,"state_jumps_2022_2023.csv"), index=False)

    # subgroups on adjacent balanced panel
    R["subgroups_2022_2023"] = {}
    for lab, maskfn in [("45-64", lambda d: d["_AGEG5YR"].between(6,9)),
                        ("65+", lambda d: d["_AGEG5YR"].between(10,13)),
                        ("male", lambda d: d.SEXVAR==1), ("female", lambda d: d.SEXVAR==2)]:
        ea = est(frames[2022], frames[2022].SCD_RAW==1, maskfn(frames[2022]) & frames[2022].SCD_RAW.isin([1,2]) & frames[2022]["_STATE"].isin(st))
        eb = est(frames[2023], frames[2023].SCD_RAW==1, maskfn(frames[2023]) & frames[2023].SCD_RAW.isin([1,2]) & frames[2023]["_STATE"].isin(st))
        ch = eb["pct"]-ea["pct"]; se = float(np.hypot(ea["se"],eb["se"]))
        R["subgroups_2022_2023"][lab] = dict(a=ea,b=eb,change_pp=round(ch,3),se=round(se,3),
                                            ci95=[round(ch-1.96*se,3),round(ch+1.96*se,3)])

    # placebo DiD battery: adjacent + era (era below) + 2021-2023
    R["placebo_did"] = {}
    for tag,a,b in [("adjacent_2022_2023",2022,2023),("g3_2021_2023",2021,2023)]:
        stb = sorted(set(states_by_year[a]) & set(states_by_year[b]))
        R["placebo_did"][tag] = {name: did(frames[a], frames[b], stb, spec)
                                 for name,spec in PLACEBOS.items()}
        print(tag, {k:v["did_pp"] for k,v in R["placebo_did"][tag].items()}, flush=True)

    # pooled eras: jurisdictions in both eras; weight / years contributed
    def pooled(years, states):
        parts = []
        keep = ["_STATE","_PSU","STRATUM","WT","YEAR","SCD_RAW","CDHOUSE","CDASSIST",
                "CDSOCIAL","CDDISCUS","CDWORRY","CDDISCU1","CDHOUS1","CDSOCIA1",
                "DECIDE","DEAF","BLIND","DIFFWALK","DIFFDRES","DIFFALON","GENHLTH",
                "ADDEPEV3","MENTHLTH"]
        for y in years:
            d = frames[y][frames[y]["_STATE"].isin(states) & frames[y].SCD_RAW.isin([1,2])][keep].copy()
            parts.append(d)
        df = pd.concat(parts, ignore_index=True)
        yrs = df[df.SCD_RAW.isin([1,2])].groupby("_STATE")["YEAR"].nunique()
        df["WT"] = df["WT"] / df["_STATE"].map(yrs).fillna(1)
        return df
    old_states = set().union(*[set(states_by_year[y]) for y in range(2019,2023)])
    new_states = set().union(*[set(states_by_year[y]) for y in (2023,2024)])
    era_states = sorted(old_states & new_states)
    old_df, new_df = pooled(range(2019,2023), era_states), pooled((2023,2024), era_states)
    # state-year cells need year frames; compute them before freeing (below uses frames)
    cells = []
    for y in YEARS:
        for s_ in states_by_year[y]:
            e = est(frames[y], frames[y].SCD_RAW==1, (frames[y]["_STATE"]==s_)&frames[y].SCD_RAW.isin([1,2]))
            d = est(frames[y], frames[y].DECIDE==1, (frames[y]["_STATE"]==s_)&frames[y].SCD_RAW.isin([1,2])&frames[y].DECIDE.isin([1,2]))
            cells.append(dict(year=y,state=STATE_ABBR.get(s_,s_),fips=s_,wording="old" if y<2023 else "new",scd_pct=e["pct"],scd_se=e["se"],n=e["n"],decide_pct=d["pct"] if d else None,decide_se=d["se"] if d else None))
    pd.DataFrame(cells).to_csv(os.path.join(OUT,"state_year_cells.csv"), index=False)
    del frames; gc.collect()
    ea = est(old_df, old_df.SCD_RAW==1, old_df.SCD_RAW.isin([1,2]))
    eb = est(new_df, new_df.SCD_RAW==1, new_df.SCD_RAW.isin([1,2]))
    ch = eb["pct"]-ea["pct"]; se = float(np.hypot(ea["se"],eb["se"]))
    lr = np.log(eb["pct"]/ea["pct"]); lse = float(np.hypot(ea["se"]/ea["pct"], eb["se"]/eb["pct"]))
    R["era_pooled"] = dict(states=[STATE_ABBR.get(s,s) for s in era_states], n_states=len(era_states),
        old_2019_2022=ea, new_2023_2024=eb, change_pp=round(ch,3), se=round(se,3),
        ci95=[round(ch-1.96*se,3),round(ch+1.96*se,3)], z=round(ch/se,2),
        ratio=round(float(np.exp(lr)),3),
        ratio_ci95=[round(float(np.exp(lr-1.96*lse)),3),round(float(np.exp(lr+1.96*lse)),3)])
    print("era", R["era_pooled"], flush=True)
    R["placebo_did"]["era"] = {name: did(old_df, new_df, era_states, spec)
                               for name,spec in PLACEBOS.items()}

    # conditional severity / dilution, era pooled
    def severity(df, era):
        out = {}
        for lab,v in [("decide_given_scd_pos",1),("decide_given_scd_neg",2)]:
            out[lab] = est(df, df.DECIDE==1, (df.SCD_RAW==v)&df.DECIDE.isin([1,2]))
        out["joint_scd_and_decide"] = est(df, (df.SCD_RAW==1)&(df.DECIDE==1),
                                          df.SCD_RAW.isin([1,2])&df.DECIDE.isin([1,2]))
        dcol = "CDDISCUS" if era=="old" else "CDDISCU1"
        out["discussed_given_scd_pos"] = est(df, df[dcol]==1, (df.SCD_RAW==1)&df[dcol].isin([1,2]))
        out["joint_scd_and_discussed"] = est(df, (df.SCD_RAW==1)&(df[dcol]==1),
            df.SCD_RAW.isin([1,2])&(df[dcol].isin([1,2])|(df.SCD_RAW==2)))
        if era=="new":
            out["worried_given_scd_pos"] = est(df, df.CDWORRY==1, (df.SCD_RAW==1)&df.CDWORRY.isin([1,2]))
            out["household_interfered_given_scd_pos"] = est(df, df.CDHOUS1==1, (df.SCD_RAW==1)&df.CDHOUS1.isin([1,2]))
            out["social_interfered_given_scd_pos"] = est(df, df.CDSOCIA1==1, (df.SCD_RAW==1)&df.CDSOCIA1.isin([1,2]))
        else:
            for nm,col in [("household","CDHOUSE"),("social","CDSOCIAL"),("assist","CDASSIST")]:
                out[f"{nm}_aus_given_scd_pos"] = est(df, df[col].isin([1,2,3]), (df.SCD_RAW==1)&df[col].isin([1,2,3,4,5]))
                out[f"{nm}_any_given_scd_pos"] = est(df, df[col].isin([1,2,3,4]), (df.SCD_RAW==1)&df[col].isin([1,2,3,4,5]))
        return out
    so, sn = severity(old_df,"old"), severity(new_df,"new")
    R["severity_era"] = {"old":so, "new":sn}
    R["severity_change"] = {}
    for k in so:
        if k in sn and so[k] and sn[k]:
            c = sn[k]["pct"]-so[k]["pct"]; s = float(np.hypot(so[k]["se"],sn[k]["se"]))
            R["severity_change"][k] = dict(change_pp=round(c,3), se=round(s,3),
                                           ci95=[round(c-1.96*s,3),round(c+1.96*s,3)])
    # aggregates CSV: headline contrasts
    rows = []
    for tag,p in R["pairs"].items():
        rows.append(dict(contrast=f"pair {tag} ({p['n_states']} balanced jurisdictions)",
            a_pct=p["a"]["pct"],a_se=p["a"]["se"],b_pct=p["b"]["pct"],b_se=p["b"]["se"],
            change_pp=p["change_pp"],se=p["se"],ci_lo=p["ci95"][0],ci_hi=p["ci95"][1],
            ratio=p.get("ratio"),n_a=p["a"]["n"],n_b=p["b"]["n"]))
    e = R["era_pooled"]
    rows.append(dict(contrast=f"era pooled 2019-22 vs 2023-24 ({e['n_states']} jurisdictions)",
        a_pct=e["old_2019_2022"]["pct"],a_se=e["old_2019_2022"]["se"],
        b_pct=e["new_2023_2024"]["pct"],b_se=e["new_2023_2024"]["se"],
        change_pp=e["change_pp"],se=e["se"],ci_lo=e["ci95"][0],ci_hi=e["ci95"][1],
        ratio=e["ratio"],n_a=e["old_2019_2022"]["n"],n_b=e["new_2023_2024"]["n"]))
    for tag,dd in R["placebo_did"].items():
        for name,v in dd.items():
            rows.append(dict(contrast=f"DiD {tag} vs {name}",a_pct=v["placebo_a"],a_se=None,
                b_pct=v["placebo_b"],b_se=None,change_pp=v["did_pp"],se=v["se"],
                ci_lo=v["ci95"][0],ci_hi=v["ci95"][1],ratio=None,n_a=v["n_a"],n_b=v["n_b"]))
    for k,v in R["severity_change"].items():
        rows.append(dict(contrast=f"severity era change {k}",a_pct=so[k]["pct"],a_se=so[k]["se"],
            b_pct=sn[k]["pct"],b_se=sn[k]["se"],change_pp=v["change_pp"],se=v["se"],
            ci_lo=v["ci95"][0],ci_hi=v["ci95"][1],ratio=None,n_a=so[k]["n"],n_b=sn[k]["n"]))
    pd.DataFrame(rows).to_csv(os.path.join(OUT,"aggregates.csv"), index=False)
    json.dump(R, open(os.path.join(OUT,"results.json"),"w"), indent=1, default=str)
    print("WROTE", OUT, flush=True)

if __name__ == "__main__":
    main()
