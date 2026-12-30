#!/usr/bin/env python3
"""Audiometry crossover-retest capture, NHANES 9 cycles. Downloads public CDC
XPTs to SCRATCH_DIR (outside package), recomputes README numbers, writes
aggregate results + figure, asserts headlines. No participant rows written.
Capture-only record: 1 kHz repeat shift is context, below materiality bar."""
import hashlib, json, os, urllib.request
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRATCH = os.environ.get("SCRATCH_DIR") or os.path.join(os.getcwd(), ".scratch")
OUT = os.environ.get("OUTPUTS_DIR", "results")
os.makedirs(SCRATCH, exist_ok=True); os.makedirs(OUT, exist_ok=True)
os.makedirs("figures", exist_ok=True)
CYCLES = [("1999-2000", "1999", "AUX1", "DEMO", "WTSAU2YR"),
          ("2001-2002", "2001", "AUX_B", "DEMO_B", "WTSAU2YR"),
          ("2003-2004", "2003", "AUX_C", "DEMO_C", "WTSAU2YR"),
          ("2005-2006", "2005", "AUX_D", "DEMO_D", "WTMEC2YR"),
          ("2007-2008", "2007", "AUX_E", "DEMO_E", "WTMEC2YR"),
          ("2009-2010", "2009", "AUX_F", "DEMO_F", "WTMEC2YR"),
          ("2011-2012", "2011", "AUX_G", "DEMO_G", "WTMEC2YR"),
          ("2015-2016", "2015", "AUX_I", "DEMO_I", "WTMEC2YR"),
          ("2017-2020pre", "2017", "P_AUX", "P_DEMO", "WTMECPRP")]
hashes = {}
def load(yr, name):
    p = os.path.join(SCRATCH, name + ".xpt")
    if not (os.path.exists(p) and os.path.getsize(p) > 10000):
        urllib.request.urlretrieve(
            f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{name}.xpt", p)
    hashes[name] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return pd.read_sas(p, format="xport")

def clean(s): return s.where((s >= -10) & (s <= 120))
def design_mean(df, y):
    d = df.dropna(subset=[y, "wt", "strata_u", "SDMVPSU"])
    W = d["wt"].sum(); mu = (d["wt"] * d[y]).sum() / W
    z = d["wt"] * (d[y] - mu) / W; var = 0.0
    for _, g in d.assign(z=z).groupby("strata_u"):
        ps = g.groupby("SDMVPSU")["z"].sum(); m = len(ps)
        if m > 1: var += m / (m - 1) * ((ps - ps.mean()) ** 2).sum()
    return float(mu), float(np.sqrt(var)), len(d)

frames = []
for label, yr, aux, demo, wtcol in CYCLES:
    a = load(yr, aux); d = load(yr, demo)
    keep = ["SEQN", "RIDAGEYR", "SDMVSTRA", "SDMVPSU"] + \
           [c for c in ("WTMEC2YR", "WTMECPRP") if c in d.columns]
    df = a.merge(d[keep], on="SEQN", how="left", suffixes=("", "_demo"))
    df["cycle"] = label; df["wt"] = df[wtcol]
    df["strata_u"] = label + "_" + df["SDMVSTRA"].astype(str)
    frames.append(df)
prim = pd.concat(frames, ignore_index=True, sort=False)

FREQS = [("500", "AUXU500", "AUXR5C", 25), ("1K", "AUXU1K1", "AUXR1K1", 25),
         ("2K", "AUXU2K", "AUXR2K", 40), ("3K", "AUXU3K", "AUXR3K", 40),
         ("4K", "AUXU4K", "AUXR4K", 40), ("6K", "AUXU6K", "AUXR6K", 40),
         ("8K", "AUXU8K", "AUXR8K", 40)]

def trigger_frames(df, strict=False, include_666=False):
    """Per ear-frequency trigger / released-retest indicators."""
    recs = []
    for fname, up, rp, thr in FREQS:
        for ear in "RL":
            other = "L" if ear == "R" else "R"
            if include_666:
                u = df[up + ear].where(df[up + ear] != 888)
                o = df[up + other].where(df[up + other] != 888)
                u = u.where((u >= -10) & (u <= 666)); o = o.where((o >= -10) & (o <= 666))
            else:
                u, o = clean(df[up + ear]), clean(df[up + other])
            r = clean(df[rp + ear]) if rp + ear in df else pd.Series(np.nan, index=df.index)
            t = (u - o > thr) if strict else (u - o >= thr)
            recs.append(pd.DataFrame(dict(idx=df.index, cycle=df.cycle.values,
                                          freq=fname, ear=ear, asym=(u - o).values,
                                          thr=thr, trig=t.fillna(False).values,
                                          has=r.notna().values)))
    return pd.concat(recs, ignore_index=True)

def capture_stats(df, **kw):
    rec = trigger_frames(df, **kw); tg = rec[rec.trig]
    per = tg.groupby("idx")["has"].agg(["count", "sum"])
    return dict(trig_earfreq=int(len(tg)), captured=int(tg.has.sum()),
                capture_pct=round(100 * float(tg.has.mean()), 2) if len(tg) else None,
                trig_persons=int(len(per)),
                persons_none=int((per["sum"] == 0).sum()),
                persons_any=int((per["sum"] > 0).sum()),
                persons_all=int((per["sum"] == per["count"]).sum()))

rows = []
def add(measure, group, est, se="", n=""):
    rows.append(dict(measure=measure, group=group, n=n, est=est, se=se))

pool = capture_stats(prim)
add("capture_pct", "pooled 9 cycles", pool["capture_pct"], n=pool["trig_earfreq"])
add("captured_earfreq", "pooled", pool["captured"], n=pool["trig_earfreq"])
add("trigger_persons", "pooled", pool["trig_persons"])
add("persons_no_capture", "pooled", pool["persons_none"], n=pool["trig_persons"])
add("persons_any_capture", "pooled", pool["persons_any"], n=pool["trig_persons"])
add("persons_all_captured", "pooled", pool["persons_all"], n=pool["trig_persons"])
comp = capture_stats(prim[prim.AUAEXSTS == 1])
add("capture_pct", "complete exams", comp["capture_pct"], n=comp["trig_earfreq"])
part = capture_stats(prim[prim.AUAEXSTS != 1])
add("capture_pct", "not complete exams", part["capture_pct"], n=part["trig_earfreq"])
add("capture_pct", "strict >threshold sensitivity",
    capture_stats(prim, strict=True)["capture_pct"])
add("capture_pct", "666-inclusive denominator sensitivity",
    capture_stats(prim, include_666=True)["capture_pct"])
rec = trigger_frames(prim); tg = rec[rec.trig].copy(); tg["excess"] = tg.asym - tg.thr
tg["bin"] = pd.cut(tg.excess, [-1, 0, 5, 10, 20, 40, 500],
                   labels=["0", "1-5", "6-10", "11-20", "21-40", "41+"])
for b, g in tg.groupby("bin", observed=True):
    add("capture_pct_by_excess", str(b), round(100 * float(g.has.mean()), 2), n=len(g))
for f, g in tg.groupby("freq"):
    add("capture_pct_by_freq", f, round(100 * float(g.has.mean()), 2), n=len(g))
n_retest = int(rec.has.sum()); n_both = int((rec.trig & rec.has).sum())
add("retests_without_reconstructed_trigger", "pooled", n_retest - n_both, n=n_retest)
cycle_rows = []
for label, g in prim.groupby("cycle", sort=False):
    cs = capture_stats(g)
    cycle_rows.append(dict(cycle=label, **cs))
    add("capture_pct", label, cs["capture_pct"], n=cs["trig_earfreq"])
pd.DataFrame(cycle_rows).to_csv(os.path.join(OUT, "capture_by_cycle.csv"), index=False)

# substitution impact: replace primary with captured retest where present
def pta(df, use_retest, ear_agg):
    vals = []
    for ear in "RL":
        cols = {}
        for f, up, rp, thr in [("500", "AUXU500", "AUXR5C", 25),
                               ("1K", "AUXU1K1", "AUXR1K1", 25),
                               ("2K", "AUXU2K", "AUXR2K", 40),
                               ("4K", "AUXU4K", "AUXR4K", 40)]:
            v = clean(df[up + ear])
            if use_retest:
                r = clean(df[rp + ear]); v = r.where(r.notna(), v)
            cols[f] = v
        vals.append((cols["500"] + cols["1K"] + cols["2K"] + cols["4K"]) / 4)
    m = pd.concat(vals, axis=1)
    return (m.min(axis=1) if ear_agg == "better" else m.max(axis=1)).where(
        m.notna().all(axis=1))
for agg, cut, lab in [("better", 20, "better_ear_pta4_ge20"),
                      ("worse", 25, "worse_ear_pta4_gt25")]:
    d = prim.copy()
    base = pta(d, False, agg); sub = pta(d, True, agg)
    d["a"] = (base >= cut if cut == 20 else base > cut).astype(float).where(base.notna())
    d["b"] = (sub >= cut if cut == 20 else sub > cut).astype(float).where(sub.notna())
    d["paired"] = d.b - d.a
    mu, se, n = design_mean(d, "paired")
    add(f"substitution_shift_pp_{lab}", "pooled", round(100 * mu, 3),
        se=round(100 * se, 3), n=n)
# asymmetry >=15 dB at 1kHz, substitution
d = prim.copy()
def asym(use_retest):
    v = {}
    for ear in "RL":
        x = clean(d["AUXU1K1" + ear])
        if use_retest:
            r = clean(d["AUXR1K1" + ear]); x = r.where(r.notna(), x)
        v[ear] = x
    return (v["R"] - v["L"]).abs()
ba, sa = asym(False), asym(True)
d["a"] = (ba >= 15).astype(float).where(ba.notna())
d["b"] = (sa >= 15).astype(float).where(sa.notna()); d["paired"] = d.b - d.a
mu, se, n = design_mean(d, "paired")
add("substitution_shift_pp_asymmetry_1k_ge15", "pooled", round(100 * mu, 3),
    se=round(100 * se, 3), n=n)

# context appendix: 1 kHz repeat (below materiality bar)
for ear in "RL":
    prim[f"diff{ear}"] = clean(prim[f"AUXU1K2{ear}"]) - clean(prim[f"AUXU1K1{ear}"])
prim["diff_mean"] = prim[["diffR", "diffL"]].mean(axis=1)
mu, se, n = design_mean(prim, "diff_mean")
add("context_1khz_second_minus_first_db", "pooled synthetic", round(mu, 4),
    se=round(se, 4), n=n)
for label, g in prim.groupby("cycle", sort=False):
    mu, se, n = design_mean(g, "diff_mean")
    add("context_1khz_second_minus_first_db", label, round(mu, 4), se=round(se, 4), n=n)
ears = pd.concat([prim.diffR, prim.diffL]).dropna()
add("context_ears_absdiff_ge10_pct", "pooled", round(100 * float((ears.abs() >= 10).mean()), 3), n=len(ears))
add("context_ears_absdiff_gt10_pct", "pooled", round(100 * float((ears.abs() > 10).mean()), 4), n=len(ears))
def pta_better(which):
    vals = []
    for ear in "RL":
        k = clean(prim[f"AUXU1K1{ear}"]) if which == "first" else clean(prim[f"AUXU1K2{ear}"])
        vals.append((clean(prim[f"AUXU500{ear}"]) + k + clean(prim[f"AUXU2K{ear}"])
                     + clean(prim[f"AUXU4K{ear}"])) / 4)
    m = pd.concat(vals, axis=1)
    return m.min(axis=1).where(m.notna().all(axis=1))
prim["pta_first"], prim["pta_second"] = pta_better("first"), pta_better("second")
for name, g in [("ages 20-69", prim[prim.RIDAGEYR.between(20, 69)]),
                ("ages 70+", prim[prim.RIDAGEYR >= 70])]:
    gg = g.copy()
    gg["a"] = (gg.pta_first >= 20).astype(float).where(gg.pta_first.notna())
    gg["b"] = (gg.pta_second >= 20).astype(float).where(gg.pta_second.notna())
    gg["paired"] = gg.b - gg.a
    for col, lab in [("a", "first"), ("b", "second"), ("paired", "shift_pp")]:
        mu, se, n = design_mean(gg, col)
        add(f"context_pta4_ge20_{lab}_pct", name, round(100 * mu, 3),
            se=round(100 * se, 3), n=n)

out = pd.DataFrame(rows); out.to_csv(os.path.join(OUT, "headline.csv"), index=False)
json.dump(dict(source_sha256=hashes), open(os.path.join(OUT, "results.json"), "w"), indent=1)
print(out.to_string(index=False)); print(pool, comp)
assert pool["trig_earfreq"] == 3456 and pool["captured"] == 1925
assert abs(pool["capture_pct"] - 55.70) < 0.05
assert abs(comp["capture_pct"] - 61.08) < 0.05

cdf = pd.DataFrame(cycle_rows)
fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.bar(cdf.cycle, cdf.capture_pct)
ax.axhline(pool["capture_pct"], linestyle="--", color="gray",
           label=f"Pooled {pool['capture_pct']:.1f}%")
for i, v in enumerate(cdf.capture_pct):
    ax.text(i, v + 1, f"{v:.0f}%", ha="center", fontsize=9)
ax.set_ylabel("Reconstructed triggers with released retest (%)")
ax.set_title("Crossover retest capture by cycle, NHANES (Preliminary)")
plt.setp(ax.get_xticklabels(), rotation=40, ha="right", fontsize=8)
ax.set_ylim(0, 85); ax.legend(frameon=False); fig.tight_layout()
fig.savefig("figures/fig1_capture_by_cycle.png", dpi=200)
print("REPRODUCE_STATUS=MATCH")
