"""Supplement: triangular/adjusted/cycle specs, local means by quality.
PRELIMINARY package - see ../README.md. Run code/01_primary_and_robustness.py
first; this script reads the participant-level analytic.pkl it writes
to scratch outside this package
(git-ignored, never redistributed) and writes only aggregate outputs:
on a full (GLI-available) run its stdout is also captured verbatim to
results/supplement_output.txt, regenerating that committed file; a
degraded no-GLI run prints to the console only and leaves the committed
supplement_output.txt untouched.
If script 01 ran without the GLI workbook (degraded), the zRATIO specs
below are skipped with a warning; all other specs still run."""
import os, sys, tempfile
import pandas as pd, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH") or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "spirometry-age11-cliff-scratch"))
RESULTS = os.environ.get('RESULTS_DIR', os.path.join(ROOT, 'results'))
FIGURES = os.path.join(ROOT, 'figures')
os.makedirs(RESULTS, exist_ok=True); os.makedirs(FIGURES, exist_ok=True)
exec(open(os.path.join(ROOT, 'code', '01_primary_and_robustness.py')).read().split('# ---------- load ----------')[0])
h = pd.read_pickle(os.path.join(DATA, 'analytic.pkl'))
GLI_AVAILABLE = 'zRATIO' in h and h['zRATIO'].notna().any()
if not GLI_AVAILABLE:
    print('WARNING: no GLI z-scores in analytic.pkl (script 01 ran without '
          'the GLI workbook); skipping zRATIO specs, core specs still run.')
# Capture stdout to results/supplement_output.txt (full runs only, so a
# degraded run cannot overwrite the committed supplement; see docstring).
_supplement_fh = None
if GLI_AVAILABLE:
    class _Tee:
        def __init__(self, *streams): self._streams = streams
        def write(self, s):
            for st in self._streams: st.write(s)
            return len(s)
        def flush(self):
            for st in self._streams: st.flush()
    _supplement_fh = open(os.path.join(RESULTS, 'supplement_output.txt'), 'w')
    sys.stdout = _Tee(sys.stdout, _supplement_fh)
adj = ['male', 'mex', 'hisp', 'black', 'cyc09']
print('== triangular-kernel quality strata ==')
for bw in [18, 24, 36]:
    show(f'ratio qAB tri bw{bw}', rd(h[h.qAB == 1], 'ratio', bw=bw, kernel='tri'))
    show(f'ratio ALL tri bw{bw}', rd(h, 'ratio', bw=bw, kernel='tri'))
    show(f'low80 qAB tri bw{bw}', rd(h[h.qAB == 1], 'low80', bw=bw, kernel='tri'))
print('== covariate-adjusted ==')
for bw in [24, 36]:
    show(f'ratio adj bw{bw}', rd(h, 'ratio', bw=bw, extra=adj))
    if GLI_AVAILABLE:
        show(f'zRATIO adj bw{bw}', rd(h, 'zRATIO', bw=bw, extra=adj))
    show(f'ratio qAB adj bw{bw}', rd(h[h.qAB == 1], 'ratio', bw=bw, extra=adj))
print('== by cycle bw36 ==')
for c in [2007, 2009]:
    show(f'ratio cycle{c}', rd(h[h.cycle == c], 'ratio', bw=36))
    if GLI_AVAILABLE:
        show(f'zRATIO cycle{c}', rd(h[h.cycle == c], 'zRATIO', bw=36))
    show(f'FET cycle{c}', rd(h[h.cycle == c], 'fet', bw=36))
print('== ever-asthma strata ==')
for bw in [24, 36]:
    show(f'ratio asthma_ever bw{bw}', rd(h[h.asthma_ever == 1], 'ratio', bw=bw))
    show(f'low80 asthma_ever bw{bw}', rd(h[h.asthma_ever == 1], 'low80', bw=bw))
    show(f'FET asthma_ever bw{bw}', rd(h[h.asthma_ever == 1], 'fet', bw=bw))
print('== local weighted means by side x quality (simple diff, no slope) ==')
for bw in [6, 12, 24]:
    w = h[np.abs(h.age_mo - 132) <= bw].dropna(subset=['ratio']).copy()
    w['side'] = np.where(w.age_mo >= 132, 'above', 'below')
    for qv, dd in [('ALL', w), ('qAB', w[w.qAB == 1]), ('non-qAB', w[w.qAB == 0])]:
        ms = {s: (len(g), np.average(g.ratio, weights=g.w), np.average(g.low80, weights=g.w),
                  g.fet.median()) for s, g in dd.groupby('side')}
        print(f"bw{bw} {qv}: below n={ms['below'][0]} ratio={ms['below'][1]:.4f} low80={ms['below'][2]:.3f} fetmed={ms['below'][3]:.1f} | "
              f"above n={ms['above'][0]} ratio={ms['above'][1]:.4f} low80={ms['above'][2]:.3f} fetmed={ms['above'][3]:.1f} | "
              f"diff ratio={ms['above'][1]-ms['below'][1]:+.4f} low80={ms['above'][2]-ms['below'][2]:+.3f}")
print('== asthma baseline levels bw36 (weighted) ==')
w = h[np.abs(h.age_mo - 132) <= 36].dropna(subset=['ratio']).copy()
w['side'] = np.where(w.age_mo >= 132, 'above', 'below')
for (a, s), g in w.groupby(['asthma_cur', 'side']):
    print(f"asthma_cur={a} {s} n={len(g)} ratio={np.average(g.ratio,weights=g.w):.3f} "
          f"low80={np.average(g.low80,weights=g.w):.3f} fetmed={g.fet.median():.1f} "
          f"fet_lt6={np.average(g.fet_lt6.dropna(),weights=g.w[g.fet_lt6.notna()]):.2f}")
print('== ratio SD by quality (bw36) ==')
print(w.groupby('qAB').ratio.agg(['count', 'std', 'mean']).round(4).to_string())

print('supplement specs done (record figures are made by '
      'code/03_fit_lines_and_figures.py)')
if _supplement_fh is not None:
    sys.stdout.flush()
    sys.stdout = sys.stdout._streams[0]
    _supplement_fh.close()
