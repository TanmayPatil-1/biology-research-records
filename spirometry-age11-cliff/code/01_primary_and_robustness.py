"""Age-11 spirometry protocol change: primary RD + caveat investigation + robustness.
PRELIMINARY package - see ../README.md. Raw NHANES data are NOT redistributed;
run code/download_nhanes.py first (fetches public XPTs into scratch
outside this package; see DATA below). The GLI Global lookup workbook
in that scratch directory (gli_global_lookuptables.xlsx) (rspiro /
Bowerman et al. 2023; not redistributed here - code/fetch_gli.py fetches
the knots from the pinned rspiro CRAN source, see README) is OPTIONAL: without
it this script warns loudly and runs the full core analysis (FET, FEV1/FVC,
<=0.80 share, quality strata, placebos), skipping only GLI z-score / LLN /
%-predicted rows. Set GLI_REQUIRED=1 to hard-fail instead. Degraded outputs
(no 'gli' section in results_full_rd.csv) must not be committed over the
committed full outputs.
NHANES 2007-2010 (DEMO/SPX/BMX/MCQ E+F), exam age months RIDAGEEX, cutoff 132.
Survey-weighted local-linear RD, Taylor SEs (strata x cycle / PSU), MEC wts /2.
GLI Global (race-neutral, Bowerman 2023) LMS from rspiro lookup xlsx + equations
in the rspiro getLMS_GLIgl.R source; splines linearly interpolated on 0.25y knots.
Kill criteria pre-stated in ../PRESTATED_CRITERIA.md before results.
"""
import json, os, tempfile
import pandas as pd, numpy as np
from scipy import stats
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH") or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "spirometry-age11-cliff-scratch"))
os.makedirs(DATA, exist_ok=True)
RESULTS = os.environ.get('RESULTS_DIR', os.path.join(ROOT, 'results'))
os.makedirs(RESULTS, exist_ok=True)
pd.set_option('display.width', 220)

def clean(d):
    for c in d.columns:
        if d[c].dtype.kind == 'f':
            d.loc[np.abs(d[c]) < 1e-30, c] = np.nan
    return d

def wls(y, X, w, strata, psu):
    y, X, w = np.asarray(y, float), np.asarray(X, float), np.asarray(w, float)
    w = w / w.mean()
    XtWX_inv = np.linalg.inv(X.T @ (X * w[:, None]))
    beta = XtWX_inv @ (X.T @ (w * y))
    resid = y - X @ beta
    score = pd.DataFrame(X * (w * resid)[:, None])
    score['s'] = np.asarray(strata); score['p'] = np.asarray(psu)
    psu_tot = score.groupby(['s', 'p']).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1])); npsu = nstr = 0
    for s, grp in psu_tot.groupby(level=0):
        G = grp.values; n = len(G); npsu += n; nstr += 1
        if n < 2: continue
        dev = G - G.mean(0); meat += (n / (n - 1)) * (dev.T @ dev)
    V = XtWX_inv @ meat @ XtWX_inv
    return beta, np.sqrt(np.diag(V)), V, npsu - nstr

def rd(d, ycol, cutoff=132, bw=24, extra=None, kernel='uniform', donut=0, quad=False):
    sub = d[(np.abs(d.age_mo - cutoff) <= bw)].copy()
    if donut: sub = sub[np.abs(sub.age_mo - cutoff + 0.5) > donut]
    sub = sub.dropna(subset=[ycol] + (extra or []))
    x = (sub.age_mo - cutoff).values.astype(float); D = (x >= 0).astype(float)
    cols = [np.ones(len(sub)), D, x, D * x]
    if quad: cols += [x**2, D * x**2]
    if extra: cols += [sub[c].values.astype(float) for c in extra]
    X = np.column_stack(cols); w = sub.w.values.copy()
    if kernel == 'tri': w = w * (1 - np.abs(x) / (bw + 1))
    b, se, V, dof = wls(sub[ycol].values, X, w, sub.strata.values, sub.psu.values)
    p = 2 * stats.t.sf(abs(b[1] / se[1]), dof)
    return dict(n=len(sub), n_below=int((x < 0).sum()), n_above=int((x >= 0).sum()),
                jump=b[1], se=se[1], lo=b[1] - 1.96 * se[1], hi=b[1] + 1.96 * se[1], p=p)

def rd_interact(d, ycol, gcol, bw=24, cutoff=132):
    """Fully-interacted RD: jump for g=0, jump for g=1, difference (g1-g0)."""
    sub = d[np.abs(d.age_mo - cutoff) <= bw].dropna(subset=[ycol, gcol]).copy()
    x = (sub.age_mo - cutoff).values.astype(float); D = (x >= 0).astype(float)
    G = sub[gcol].values.astype(float)
    X = np.column_stack([np.ones(len(sub)), D, x, D * x, G, D * G, x * G, D * x * G])
    b, se, V, dof = wls(sub[ycol].values, X, sub.w.values, sub.strata.values, sub.psu.values)
    def combo(c):
        est = c @ b; s = np.sqrt(c @ V @ c)
        return est, s, 2 * stats.t.sf(abs(est / s), dof)
    j0 = combo(np.array([0,1,0,0,0,0,0,0.])); diff = combo(np.array([0,0,0,0,0,1,0,0.]))
    j1 = combo(np.array([0,1,0,0,0,1,0,0.]))
    return dict(n=len(sub), n_g1=int(G.sum()), n_g0=int((1-G).sum()),
                jump_g0=j0[0], se_g0=j0[1], p_g0=j0[2], jump_g1=j1[0], se_g1=j1[1], p_g1=j1[2],
                diff=diff[0], se_diff=diff[1], p_diff=diff[2])

def show(label, r):
    print(f"{label:58s} n={r['n']:5d} ({r['n_below']}/{r['n_above']}) jump={r['jump']:+.4f} "
          f"SE={r['se']:.4f} 95%CI[{r['lo']:+.4f},{r['hi']:+.4f}] p={r['p']:.3f}")

# ---------- load ----------
frames = []
for cyc, suf in [(2007, 'E'), (2009, 'F')]:
    demo = clean(pd.read_sas(os.path.join(DATA, f'DEMO_{suf}.xpt')))
    spx = clean(pd.read_sas(os.path.join(DATA, f'SPX_{suf}.xpt')))
    bmx = clean(pd.read_sas(os.path.join(DATA, f'BMX_{suf}.xpt')))[['SEQN', 'BMXHT', 'BMXWT', 'BMXBMI']]
    mcq = clean(pd.read_sas(os.path.join(DATA, f'MCQ_{suf}.xpt')))[['SEQN', 'MCQ010', 'MCQ035', 'MCQ040']]
    m = demo.merge(spx, on='SEQN', how='inner').merge(bmx, on='SEQN', how='left').merge(mcq, on='SEQN', how='left')
    m['cycle'] = cyc; frames.append(m)
h = pd.concat(frames, ignore_index=True)
h['age_mo'] = h.RIDAGEEX; h['age_y'] = h.age_mo / 12
h['w'] = h.WTMEC2YR / 2; h['strata'] = h.SDMVSTRA.astype(str) + '_' + h.cycle.astype(str); h['psu'] = h.SDMVPSU
h['ratio'] = h.SPXNFEV1 / h.SPXNFVC; h['ratio6'] = h.SPXNFEV1 / h.SPXNFEV6
h['fev6_fvc'] = h.SPXNFEV6 / h.SPXNFVC; h['post6vol'] = (h.SPXNFVC - h.SPXNFEV6)/1000
h['fet'] = h.SPXNFET; h['male'] = (h.RIAGENDR == 1).astype(float)
h['logFEV1'] = np.log(h.SPXNFEV1); h['logFVC'] = np.log(h.SPXNFVC); h['logHT'] = np.log(h.BMXHT)
for r, lab in [(1, 'mex'), (2, 'hisp'), (3, 'white'), (4, 'black')]:
    h[lab] = (h.RIDRETH1 == r).astype(float)
h['cyc09'] = (h.cycle == 2009).astype(float)
h['season'] = (h.RIDEXMON == 2).astype(float)  # May-Oct vs Nov-Apr (only public timing var; no session/technician)
for src, dst in [('SPXNQFVC', 'qFVC'), ('SPXNQFV1', 'qFV1'), ('SPXNQEFF', 'qEFF')]:
    h[dst] = h[src].apply(lambda v: v.decode() if isinstance(v, bytes) else '')
h['qAB'] = (h.qFVC.isin(['A', 'B']) & h.qFV1.isin(['A', 'B'])).astype(float)
h['qA'] = ((h.qFVC == 'A') & (h.qFV1 == 'A')).astype(float)
h['qAB_fvc'] = h.qFVC.isin(['A', 'B']).astype(float)
h.loc[h.ratio.isna(), ['qAB', 'qA', 'qAB_fvc']] = np.nan
h['low80'] = (h.ratio <= 0.80).astype(float); h['low70'] = (h.ratio < 0.70).astype(float)
h.loc[h.ratio.isna(), ['low80', 'low70']] = np.nan
h['fet_lt6'] = (h.fet < 6).astype(float); h.loc[h.fet.isna(), 'fet_lt6'] = np.nan
h['nacc'] = h.SPDNACC
h['asthma_ever'] = np.where(h.MCQ010 == 1, 1., np.where(h.MCQ010 == 2, 0., np.nan))
h['asthma_cur'] = np.where((h.MCQ010 == 1) & (h.MCQ035 == 1), 1.,
                           np.where((h.MCQ010 == 2) | ((h.MCQ010 == 1) & (h.MCQ035 == 2)), 0., np.nan))

# ---------- GLI Global z-scores ----------
COEF = {  # (sex 1=M/2=F, param): M:(a0,a_ht,a_age) S:(a0,a_age) L: const or (a0,a_age)
 (1,'FEV1'):    dict(M=(-11.399108,2.462664,-0.011394), S=(-2.256278,0.080729), L=(1.22703,0)),
 (1,'FVC'):     dict(M=(-12.629131,2.727421, 0.009174), S=(-2.195595,0.068466), L=(0.9346,0)),
 (1,'FEV1FVC'): dict(M=(  1.022608,-0.218592,-0.027586), S=(-2.882025,0.068889), L=(3.8243,-0.3328)),
 (2,'FEV1'):    dict(M=(-10.901689,2.385928,-0.076386), S=(-2.364047,0.129402), L=(1.21388,0)),
 (2,'FVC'):     dict(M=(-12.055901,2.621579,-0.035975), S=(-2.310148,0.120428), L=(0.899,0)),
 (2,'FEV1FVC'): dict(M=(  0.9189568,-0.1840671,-0.0461306), S=(-3.171582,0.144358), L=(6.6490,-0.9920)),
}
GLI_PATH = os.path.join(DATA, 'gli_global_lookuptables.xlsx')
GLI_REQUIRED = os.environ.get('GLI_REQUIRED', '') == '1'
SPL = {}
try:
    xl = pd.ExcelFile(GLI_PATH)
    for sex, sname in [(1, 'Male'), (2, 'Female')]:
        for param, sheet in [('FEV1', f'{sname} FEV1'), ('FVC', f'{sname} FVC'), ('FEV1FVC', f'{sname} FEV1 FVC')]:
            d = xl.parse(sheet, header=0).iloc[:, :3]
            d.columns = ['age', 'Ms', 'Ss']; d = d.apply(pd.to_numeric, errors='coerce').dropna()
            if d.empty:
                raise ValueError(f'GLI sheet {sheet!r} has no numeric rows')
            SPL[(sex, param)] = d
    GLI_AVAILABLE = True
except Exception as e:  # missing / unreadable / wrong workbook: degrade, don't die
    GLI_AVAILABLE = False
    msg = (f'WARNING: GLI Global lookup workbook unavailable ({GLI_PATH}: '
           f'{type(e).__name__}: {e}). It is not redistributed here; obtain it '
           'under the GLI terms (ERS GLI Tools / rspiro, Bowerman et al. 2023; '
           'see README "Reproduce"). Continuing WITHOUT GLI z-score / LLN / '
           '%-predicted rows; core FET / FEV1/FVC / <=0.80 / quality / placebo '
           'results still run. Do not commit these degraded outputs over the '
           'committed full outputs.')
    if GLI_REQUIRED:
        raise SystemExit(msg + ' GLI_REQUIRED=1 set: stopping.')
    print('\n' + '=' * 78 + '\n' + msg + '\n' + '=' * 78 + '\n')
def gli_z(sex, param, age_y, ht_cm, val):
    c = COEF[(sex, param)]; sp = SPL[(sex, param)]
    Ms = np.interp(age_y, sp.age, sp.Ms); Ss = np.interp(age_y, sp.age, sp.Ss)
    M = np.exp(c['M'][0] + c['M'][1] * np.log(ht_cm) + c['M'][2] * np.log(age_y) + Ms)
    S = np.exp(c['S'][0] + c['S'][1] * np.log(age_y) + Ss)
    L = c['L'][0] + c['L'][1] * np.log(age_y)
    z = ((val / M) ** L - 1) / (L * S)
    return z, 100 * val / M, M
h['FEV1_L']=h.SPXNFEV1/1000; h['FVC_L']=h.SPXNFVC/1000  # NHANES SPX volumes are mL
for param, valcol, zcol in [('FEV1', 'FEV1_L', 'zFEV1'), ('FVC', 'FVC_L', 'zFVC'), ('FEV1FVC', 'ratio', 'zRATIO')]:
    h[zcol] = np.nan; h['pp' + param] = np.nan
    for sex in ([1, 2] if GLI_AVAILABLE else []):
        m = (h.RIAGENDR == sex) & h[valcol].notna() & h.BMXHT.notna() & h.age_y.between(3, 95)
        z, pp, M = gli_z(sex, param, h.loc[m, 'age_y'].values, h.loc[m, 'BMXHT'].values, h.loc[m, valcol].values)
        h.loc[m, zcol] = z; h.loc[m, 'pp' + param] = pp
h['lln_ratio'] = (h.zRATIO < -1.645).astype(float); h.loc[h.zRATIO.isna(), 'lln_ratio'] = np.nan
h['lln_fev1'] = (h.zFEV1 < -1.645).astype(float); h.loc[h.zFEV1.isna(), 'lln_fev1'] = np.nan
h['fev1_pp80'] = (h.ppFEV1 <= 80).astype(float); h.loc[h.ppFEV1.isna(), 'fev1_pp80'] = np.nan
# naepp_uncontrolled: general-population indicator (every child in the
# window, regardless of asthma status or side of the cutoff) for meeting
# FEV1 %-predicted <= 80 OR FEV1/FVC <= 0.80. The label is shorthand for
# that NAEPP-style spirometry criterion only; these rows are NOT an
# asthma-control classification and support no asthma claim (see README
# Methods, "Threshold context").
h['naepp_uncontrolled'] = ((h.ppFEV1 <= 80) | (h.ratio <= 0.80)).astype(float)
h.loc[h.ppFEV1.isna() | h.ratio.isna(), 'naepp_uncontrolled'] = np.nan

rows = []
def rec(section, label, r, **kw):
    rows.append(dict(section=section, label=label, **r, **kw)); show(f"[{section}] {label}", r)

print('=== SAMPLE ===')
for bw in [12, 24, 36]:
    win = h[np.abs(h.age_mo - 132) <= bw]
    print(f"bw{bw}: rows={len(win)} ratio n={win.ratio.notna().sum()} qAB n={int(win.qAB.sum())} "
          f"({win.qAB.mean():.1%} of ratio) asthma_cur n={int((win.asthma_cur==1).sum())} "
          f"asthma_ever n={int((win.asthma_ever==1).sum())}")
if GLI_AVAILABLE:
    chk = h[h.age_mo.between(96, 180) & (h.asthma_cur == 0)]
    print('GLI z sanity (age 8-15, no current asthma):',
          {c: (round(chk[c].mean(), 3), round(chk[c].std(), 3), int(chk[c].notna().sum()))
           for c in ['zFEV1', 'zFVC', 'zRATIO']})
else:
    print('GLI z sanity: SKIPPED (no GLI workbook; degraded run)')

print('\n=== PRIMARY: FET / ratio / low80 by bandwidth ===')
for bw in [12, 18, 24, 36]:
    rec('primary', f'FET bw{bw}', rd(h, 'fet', bw=bw))
    rec('primary', f'ratio bw{bw}', rd(h, 'ratio', bw=bw))
    rec('primary', f'low80 bw{bw}', rd(h, 'low80', bw=bw))

print('\n=== (a) QUALITY CAVEAT: RD ratio by quality stratum ===')
for bw in [12, 18, 24, 30, 36, 48]:
    rec('quality', f'ratio ALL bw{bw}', rd(h, 'ratio', bw=bw))
    rec('quality', f'ratio qAB bw{bw}', rd(h[h.qAB == 1], 'ratio', bw=bw))
    rec('quality', f'ratio non-qAB bw{bw}', rd(h[h.qAB == 0], 'ratio', bw=bw))
print('\n-- interaction (diff = qAB jump - non-qAB jump) --')
for bw in [18, 24, 36, 48]:
    r = rd_interact(h, 'ratio', 'qAB', bw=bw)
    print(f"bw{bw}: n={r['n']} qAB={r['n_g1']} non={r['n_g0']} jump_non={r['jump_g0']:+.4f}(se{r['se_g0']:.4f},p{r['p_g0']:.3f}) "
          f"jump_qAB={r['jump_g1']:+.4f}(se{r['se_g1']:.4f},p{r['p_g1']:.3f}) diff={r['diff']:+.4f}(se{r['se_diff']:.4f},p{r['p_diff']:.3f})")
    rows.append(dict(section='quality_interact', label=f'bw{bw}', n=r['n'], jump=r['diff'], se=r['se_diff'], p=r['p_diff'],
                     jump_qAB=r['jump_g1'], se_qAB=r['se_g1'], jump_non=r['jump_g0'], se_non=r['se_g0']))
for bw in [24, 36]:
    rec('quality', f'ratio grade-A-only bw{bw}', rd(h[h.qA == 1], 'ratio', bw=bw))
    rec('quality', f'ratio qAB-FVC-only bw{bw}', rd(h[h.qAB_fvc == 1], 'ratio', bw=bw))
    rec('quality', f'FET qAB bw{bw}', rd(h[h.qAB == 1], 'fet', bw=bw))
    rec('quality', f'FET non-qAB bw{bw}', rd(h[h.qAB == 0], 'fet', bw=bw))
    rec('quality', f'low80 qAB bw{bw}', rd(h[h.qAB == 1], 'low80', bw=bw))

print('\n-- power arithmetic (qAB stratum) --')
for bw in [24, 36]:
    a = rd(h, 'ratio', bw=bw); q = rd(h[h.qAB == 1], 'ratio', bw=bw)
    print(f"bw{bw}: n_all={a['n']} n_qAB={q['n']} ({q['n']/a['n']:.0%}) SE_all={a['se']:.4f} SE_qAB={q['se']:.4f} "
          f"SE ratio={q['se']/a['se']:.2f} vs sqrt(n_all/n_qAB)={np.sqrt(a['n']/q['n']):.2f}; "
          f"MDE80_qAB={2.8*q['se']:.4f}; power vs true -0.011: "
          f"{stats.norm.cdf(-1.96+0.011/q['se'])+stats.norm.cdf(-1.96-0.011/q['se']):.2f}; "
          f"qAB CI includes all-sample jump {a['jump']:+.4f}: {q['lo']<=a['jump']<=q['hi']}")

print('\n-- who gets qAB: rates by side/age/sex/cycle/season/asthma (weighted, ratio sample) --')
win = h[np.abs(h.age_mo - 132) <= 36].dropna(subset=['ratio']).copy()
win['side'] = np.where(win.age_mo >= 132, 'above(11-13y)', 'below(8-10y)')
def wrate(d, col='qAB'):
    return np.average(d[col].dropna(), weights=d.w[d[col].notna()])
for keys in [['side'], ['RIDAGEYR'], ['side', 'male'], ['side', 'cycle'], ['side', 'season'], ['side', 'asthma_cur'], ['side', 'white'], ['side', 'black']]:
    g = win.groupby(keys).apply(lambda d: pd.Series(dict(n=len(d), qAB_w=wrate(d), fet_med=d.fet.median(),
                                    fet_lt6_w=wrate(d, 'fet_lt6'), ratio_w=np.average(d.ratio, weights=d.w))))
    print(g.round(3).to_string()); print()
print('grade dist FVC by side (unweighted %):')
print(pd.crosstab(win.side, win.qFVC, normalize='index').round(3).to_string())
print('grade dist FEV1 by side:'); print(pd.crosstab(win.side, win.qFV1, normalize='index').round(3).to_string())
print('effort grade by side:'); print(pd.crosstab(win.side, win.qEFF, normalize='index').round(3).to_string())
for bw in [24, 36]:
    rec('quality_mix', f'qAB share jump bw{bw}', rd(h, 'qAB', bw=bw))
    rec('quality_mix', f'n acceptable curves jump bw{bw}', rd(h, 'nacc', bw=bw))
print('\n-- selection: characteristics qAB vs non, by side (bw36, weighted means) --')
for side, d in win.groupby('side'):
    for qv, dd in d.groupby('qAB'):
        print(f"{side} qAB={int(qv)} n={len(dd)} male={np.average(dd.male,weights=dd.w):.2f} ht={np.average(dd.BMXHT.dropna(),weights=dd.w[dd.BMXHT.notna()]):.1f} "
              f"fet_med={dd.fet.median():.2f} fet_lt6={wrate(dd,'fet_lt6'):.2f} ratio={np.average(dd.ratio,weights=dd.w):.3f} "
              f"asthma_cur={np.average(dd.asthma_cur.dropna(),weights=dd.w[dd.asthma_cur.notna()]):.3f} nacc={dd.nacc.median():.0f}")
print('\n-- FET distribution by side x quality (bw12) --')
w12 = h[np.abs(h.age_mo - 132) <= 12].dropna(subset=['ratio']).copy()
w12['side'] = np.where(w12.age_mo >= 132, 'above', 'below')
for (side, qv), dd in w12.groupby(['side', 'qAB']):
    print(f"{side} qAB={int(qv)} n={len(dd)} FET quantiles 10/25/50/75/90: "
          f"{np.nanpercentile(dd.fet,[10,25,50,75,90]).round(2)} share<6s={wrate(dd,'fet_lt6'):.2f} ratio_w={np.average(dd.ratio,weights=dd.w):.3f}")

print('\n=== (b) GLI GLOBAL z / classification ===')
if GLI_AVAILABLE:
    for bw in [12, 18, 24, 36]:
        for y in ['zRATIO', 'zFEV1', 'zFVC', 'lln_ratio', 'lln_fev1', 'fev1_pp80', 'naepp_uncontrolled', 'ppFEV1']:
            rec('gli', f'{y} bw{bw}', rd(h, y, bw=bw))
    print('\n-- GLI zRATIO in qAB / asthma strata bw36 --')
    rec('gli', 'zRATIO qAB bw36', rd(h[h.qAB == 1], 'zRATIO', bw=36))
    rec('gli', 'zRATIO asthma_cur bw36', rd(h[h.asthma_cur == 1], 'zRATIO', bw=36))
else:
    print('SKIPPED: no GLI workbook (degraded run; no gli rows written)')

print('\n=== (b) ASTHMA strata ===')
for bw in [24, 36, 48]:
    rec('asthma', f'ratio asthma_cur bw{bw}', rd(h[h.asthma_cur == 1], 'ratio', bw=bw))
    rec('asthma', f'ratio no-asthma_cur bw{bw}', rd(h[h.asthma_cur == 0], 'ratio', bw=bw))
    rec('asthma', f'low80 asthma_cur bw{bw}', rd(h[h.asthma_cur == 1], 'low80', bw=bw))
    rec('asthma', f'FET asthma_cur bw{bw}', rd(h[h.asthma_cur == 1], 'fet', bw=bw))
for bw in [36, 48]:
    r = rd_interact(h, 'ratio', 'asthma_cur', bw=bw)
    print(f"asthma interact bw{bw}: n={r['n']} asth={r['n_g1']} jump_no={r['jump_g0']:+.4f}(se{r['se_g0']:.4f}) "
          f"jump_asth={r['jump_g1']:+.4f}(se{r['se_g1']:.4f},p{r['p_g1']:.3f}) diff={r['diff']:+.4f}(se{r['se_diff']:.4f},p{r['p_diff']:.3f})")

print('\n=== (b) SEX strata ===')
for bw in [24, 36]:
    rec('sex', f'ratio boys bw{bw}', rd(h[h.male == 1], 'ratio', bw=bw))
    rec('sex', f'ratio girls bw{bw}', rd(h[h.male == 0], 'ratio', bw=bw))
    rec('sex', f'FET boys bw{bw}', rd(h[h.male == 1], 'fet', bw=bw))
    rec('sex', f'FET girls bw{bw}', rd(h[h.male == 0], 'fet', bw=bw))
    rec('sex', f'low80 boys bw{bw}', rd(h[h.male == 1], 'low80', bw=bw))
    rec('sex', f'low80 girls bw{bw}', rd(h[h.male == 0], 'low80', bw=bw))
    r = rd_interact(h, 'ratio', 'male', bw=bw)
    print(f"sex interact bw{bw}: jump_girls={r['jump_g0']:+.4f}(se{r['se_g0']:.4f}) jump_boys={r['jump_g1']:+.4f}(se{r['se_g1']:.4f}) "
          f"diff={r['diff']:+.4f}(se{r['se_diff']:.4f},p{r['p_diff']:.3f})")

print('\n=== (b) BANDWIDTH / KERNEL / DONUT / PLACEBO ===')
for bw in [9, 12, 15, 18, 21, 24, 30, 36, 42, 48]:
    rec('bandwidth', f'ratio bw{bw}', rd(h, 'ratio', bw=bw))
for bw in [18, 24, 36]:
    rec('kernel', f'ratio tri bw{bw}', rd(h, 'ratio', bw=bw, kernel='tri'))
    rec('kernel', f'low80 tri bw{bw}', rd(h, 'low80', bw=bw, kernel='tri'))
    if GLI_AVAILABLE:
        rec('kernel', f'zRATIO tri bw{bw}', rd(h, 'zRATIO', bw=bw, kernel='tri'))
for donut in [1, 2, 3]:
    for bw in [24, 36]:
        rec('donut', f'ratio donut{donut} bw{bw}', rd(h, 'ratio', bw=bw, donut=donut))
        rec('donut', f'FET donut{donut} bw{bw}', rd(h, 'fet', bw=bw, donut=donut))
for cut in [96, 108, 120, 144, 156, 168]:
    rec('placebo_cut', f'ratio cut{cut} bw11', rd(h, 'ratio', cutoff=cut, bw=11))
    rec('placebo_cut', f'FET cut{cut} bw11', rd(h, 'fet', cutoff=cut, bw=11))
    rec('placebo_cut', f'low80 cut{cut} bw11', rd(h, 'low80', cutoff=cut, bw=11))
for bw in [24, 36]:
    rec('placebo_out', f'logFEV1 adj bw{bw}', rd(h, 'logFEV1', bw=bw, extra=['male','mex','hisp','black','cyc09','logHT']))
    rec('placebo_out', f'logFVC adj bw{bw}', rd(h, 'logFVC', bw=bw, extra=['male','mex','hisp','black','cyc09','logHT']))
    rec('placebo_out', f'ratio6 FEV1/FEV6 bw{bw}', rd(h, 'ratio6', bw=bw))
    rec('placebo_out', f'height bw{bw}', rd(h, 'BMXHT', bw=bw))
    rec('placebo_out', f'asthma_cur share bw{bw}', rd(h, 'asthma_cur', bw=bw))

print('\n=== (b) MECHANISM: exhalation-time distribution ===')
for bw in [12, 24]:
    rec('mechanism', f'FET bw{bw}', rd(h, 'fet', bw=bw))
    rec('mechanism', f'fet_lt6 share bw{bw}', rd(h, 'fet_lt6', bw=bw))
    rec('mechanism', f'FEV6/FVC bw{bw}', rd(h, 'fev6_fvc', bw=bw))
    rec('mechanism', f'post-6s volume FVC-FEV6 (L) bw{bw}', rd(h, 'post6vol', bw=bw))
w12b = h[h.age_mo.between(120, 143)].dropna(subset=['ratio']).copy()
w12b['side'] = np.where(w12b.age_mo >= 132, 'above', 'below')
for side, dd in w12b.groupby('side'):
    print(f"{side} n={len(dd)} FET q10/25/50/75/90={np.nanpercentile(dd.fet,[10,25,50,75,90]).round(2)} "
          f"share FET<3={np.average(dd.fet<3,weights=dd.w):.3f} 3-6={np.average(dd.fet.between(3,6,inclusive='left'),weights=dd.w):.3f} "
          f">=6={np.average(dd.fet>=6,weights=dd.w):.3f} ratio_w={np.average(dd.ratio,weights=dd.w):.4f} low80_w={np.average(dd.low80,weights=dd.w):.3f}")
print('counts per exam-month 120-143 (ratio nonmiss):')
print(h[h.age_mo.between(120, 143)].groupby('age_mo').ratio.count().to_string())
# ratio vs FET slope below cutoff (descriptive, confounded) vs above
for lab, dd in [('below 108-131', h[h.age_mo.between(108, 131)]), ('above 132-155', h[h.age_mo.between(132, 155)])]:
    d2 = dd.dropna(subset=['ratio', 'fet'])
    X = np.column_stack([np.ones(len(d2)), d2.fet, d2.age_mo - 132, d2.male])
    b, se, V, dof = wls(d2.ratio.values, X, d2.w.values, d2.strata.values, d2.psu.values)
    print(f"ratio~FET slope {lab}: {b[1]:+.4f}/s (se {se[1]:.4f}) n={len(d2)} [descriptive]")

pd.DataFrame(rows).to_csv(os.path.join(RESULTS, 'results_full_rd.csv'), index=False)
# results/summary.json is regenerated here from the same in-memory rows
# written to results_full_rd.csv (full GLI runs only; a degraded
# no-workbook run leaves the committed summary.json untouched rather
# than overwriting it without its GLI section).
if GLI_AVAILABLE:
    _by = {(r['section'], r['label']): r for r in rows}
    def _pick(section, label):
        r = _by[(section, label)]
        return {k: float(r[k]) for k in
                ('n', 'n_below', 'n_above', 'jump', 'se', 'lo', 'hi', 'p')}
    _summary = {
        'status': 'Preliminary',
        'design': ('survey-weighted local-linear RD at 132 exam-age months, '
                   'NHANES 2007-2010'),
        'primary_bw36': {
            'FET_s': _pick('primary', 'FET bw36'),
            'FEV1_FVC': _pick('primary', 'ratio bw36'),
            'share_le_0.80': _pick('primary', 'low80 bw36'),
        },
        'gli_bw36': {
            'z_ratio': _pick('gli', 'zRATIO bw36'),
            'z_FEV1_placebo': _pick('gli', 'zFEV1 bw36'),
            'below_LLN_ratio': _pick('gli', 'lln_ratio bw36'),
        },
        'quality_AB_ratio': {
            'bw12': _pick('quality', 'ratio qAB bw12'),
            'bw24': _pick('quality', 'ratio qAB bw24'),
            'bw36': _pick('quality', 'ratio qAB bw36'),
        },
        'asthma_current_bw36_NOT_A_CLAIM': {
            'ratio': _pick('asthma', 'ratio asthma_cur bw36'),
            'share_le_0.80': _pick('asthma', 'low80 asthma_cur bw36'),
        },
        'note': ('All values generated from results/results_full_rd.csv '
                 '(script 01 output). Asthma subgroup is inconclusive '
                 '(n=221); no asthma-control reclassification claim is made.'),
    }
    with open(os.path.join(RESULTS, 'summary.json'), 'w') as _f:
        json.dump(_summary, _f, indent=2)
        _f.write('\n')
else:
    print('summary.json NOT regenerated (degraded no-GLI run; committed '
          'summary.json left untouched)')
# binned means for figure (3-mo bins, +-36)
hb = h[np.abs(h.age_mo - 132) <= 36].dropna(subset=['ratio']).copy()
hb['bin'] = ((hb.age_mo - 132) // 3) * 3 + 1  # bin center approx
binned = hb.groupby('bin').apply(lambda g: pd.Series(dict(
    n=len(g), ratio_w=np.average(g.ratio, weights=g.w), fet_med=g.fet.median(),
    fet_w=np.average(g.fet.dropna(), weights=g.w[g.fet.notna()]),
    low80_w=np.average(g.low80, weights=g.w),
    zratio_w=(np.average(g.zRATIO.dropna(), weights=g.w[g.zRATIO.notna()])
              if g.zRATIO.notna().any() else np.nan),
    qAB_w=np.average(g.qAB, weights=g.w))))
binned.to_csv(os.path.join(RESULTS, 'binned_3mo.csv'))
print('\n3-mo bins:\n', binned.round(3).to_string())
h.to_pickle(os.path.join(DATA, 'analytic.pkl'))  # participant-level: scratch only, never in-package
print('\nwrote results/results_full_rd.csv, results/binned_3mo.csv'
      + (', results/summary.json' if GLI_AVAILABLE else '')
      + ', analytic.pkl (in scratch)'
      + ('' if GLI_AVAILABLE else
         '  [DEGRADED: no GLI rows - do not commit over committed outputs]'))
