"""AGQ030 hay-fever denominator/wording splice.

Downloads public NHANES XPTs from CDC into a temporary scratch folder
(deleted on exit; nothing participant-level is kept or redistributed),
prints aggregates, and writes results/aggregates.csv.
Interview weights WTINT2YR; Taylor linearization SDMVSTRA x SDMVPSU.
Age 1+. Computation identical to the source hunt package.
"""
import os
import shutil
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TMP = tempfile.mkdtemp(prefix="agq030-")
# (label, year, suffix, component file carrying AGQ030, gate description)
ERAS = [('2005-06', 2005, 'D', 'AGQ_D', 'ever hay fever (AGQ010)'),
        ('2007-08', 2007, 'E', 'RDQ_E', 'all age 1+ (unconditional)'),
        ('2009-10', 2009, 'F', 'RDQ_F', 'all age 1+ (unconditional)'),
        ('2011-12', 2011, 'G', 'RDQ_G', 'all age 1+ (unconditional)'),
        ('2013-14', 2013, 'H', 'MCQ_H', 'current asthma (MCQ010=Yes, MCQ035=Yes)'),
        ('2015-16', 2015, 'I', 'MCQ_I', 'current asthma (MCQ010=Yes, MCQ035=Yes)'),
        ('2017-18', 2017, 'J', 'MCQ_J', 'current asthma (MCQ010=Yes, MCQ035=Yes)'),
        ('2021-23', 2021, 'L', 'MCQ_L',
         'unconditional; wording=told hay fever/seasonal allergies')]


def fetch(year, name):
    path = os.path.join(TMP, name + '.xpt')
    urllib.request.urlretrieve(
        f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt',
        path)
    return pd.read_sas(path)


def est(df, y, domain, w='WTINT2YR'):
    d = domain.fillna(False).astype(float)
    yy = y.astype(float)
    W = (df[w] * d).sum()
    mu = (df[w] * d * yy.fillna(0)).sum() / W
    z = df[w] * d * (yy.fillna(mu) - mu) / W
    tmp = pd.DataFrame({'h': df.SDMVSTRA, 'psu': df.SDMVPSU, 'z': z})
    var = 0.0
    for _, g in tmp.groupby('h'):
        psu = g.groupby('psu').z.sum()
        n = len(psu)
        if n > 1:
            var += n / (n - 1) * ((psu - psu.mean()) ** 2).sum()
    return round(mu * 100, 2), round(float(np.sqrt(var)) * 100, 2), int(d.sum())


rows = []
last = None
try:
    for label, year, suf, comp, gate in ERAS:
        demo = fetch(year, f'DEMO_{suf}')[
            ['SEQN', 'RIDAGEYR', 'WTINT2YR', 'SDMVSTRA', 'SDMVPSU']]
        df = demo.merge(fetch(year, comp), on='SEQN', how='left')
        elig = df.RIDAGEYR >= 1
        nonmiss = elig & df.AGQ030.isin([1, 2])
        cond = est(df, (df.AGQ030 == 1).astype(float), nonmiss)
        pop = est(df, (df.AGQ030 == 1).astype(float), elig)
        rows.append([label, gate, cond[0], cond[1], cond[2],
                     pop[0], pop[1], pop[2]])
        print(label, gate, 'nonmissing-only %', cond, 'missing=no %', pop)
        last = df
finally:
    shutil.rmtree(TMP, ignore_errors=True)

# Consistency cells, 2021-23 (told-diagnosis wording; not a trend):
for name, dom in [('current asthma', (last.MCQ010 == 1) & (last.MCQ035 == 1)),
                  ('never asthma', last.MCQ010 == 2)]:
    d = (last.RIDAGEYR >= 1) & dom & last.AGQ030.isin([1, 2])
    print('2021-23', name, 'yes % (SE, n):',
          est(last, (last.AGQ030 == 1).astype(float), d))

out = ROOT / 'results' / 'aggregates.csv'
out.parent.mkdir(exist_ok=True)
pd.DataFrame(rows, columns=['cycle', 'gate', 'nonmissing_pct', 'nonmissing_se',
                            'n_nonmissing', 'missing_as_no_pct',
                            'missing_as_no_se', 'n_eligible']).to_csv(out, index=False)
print(f'wrote {out}')
