"""IRA Part D cost-related nonadherence: replication-with-fragility + NHIS 2025 extension.
Downloads public NHIS Sample Adult 2021-2025 zips from CDC FTP (or reads ./scratch/adult{21..25}.zip
if present), keeps needed columns in memory, writes results/aggregates.csv.
No participant-level data is written. Requires python3, pandas, numpy.
Specs: A=PartD 62-67 vs private 62-67; B=PartD 65-67 vs private 62-67;
C=B + treated income-not-imputed (forensic bound); P=B + treated no private-Rx-coverage (PRRXCOV1!=1).
Base filters: RX12M=1, outcome nonmissing, POVRATTC>1.35, MEDICAID!=1, DIBINS!=1.
Outcome: any of RXDG/RXDL/RXLS/RXSK12M=1. Survey-weighted linear DiD, age+sex adjusted,
Taylor SEs with year-specific PSTRAT/PPSU.
"""
import io, os, urllib.request, zipfile, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH", os.path.join(ROOT, "data"))
COLS = ["RXDG12M_A","RXDL12M_A","RXLS12M_A","RXSK12M_A","AGEP_A","SEX_A","WTFA_A","RX12M_A",
        "POVRATTC_A","IMPINCFLG_A","MEDICAID_A","MEDICARE_A","MCPARTD_A","PRIVATE_A","PRRXCOV1_A",
        "DIBINS_A","PSTRAT","PPSU","HYPEV_A","CHLEV_A","CHDEV_A","MIEV_A","STREV_A","DIBEV_A",
        "CANEV_A","COPDEV_A","BMICAT_A"]
frames = []
for yr in [2021, 2022, 2023, 2024, 2025]:
    local = os.path.join(SCRATCH, f"adult{str(yr)[2:]}.zip")
    if os.path.exists(local):
        raw = open(local, "rb").read()
    else:
        url = f"https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/{yr}/adult{str(yr)[2:]}csv.zip"
        print("downloading", url); raw = urllib.request.urlopen(url, timeout=180).read()
    z = zipfile.ZipFile(io.BytesIO(raw))
    name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
    hdr = pd.read_csv(z.open(name), nrows=0).columns.tolist()
    d = pd.read_csv(z.open(name), low_memory=False, usecols=[c for c in COLS if c in hdr])
    rx = ["RXDG12M_A", "RXDL12M_A", "RXLS12M_A", "RXSK12M_A"]
    d["y"] = np.where(d[rx].isin([1, 2]).any(axis=1), (d[rx] == 1).any(axis=1).astype(float), np.nan)
    d["year"] = yr; frames.append(d); print(yr, len(d))
d = pd.concat(frames).reset_index(drop=True)
ch = ["HYPEV_A","CHLEV_A","CHDEV_A","MIEV_A","STREV_A","DIBEV_A","CANEV_A","COPDEV_A"]
d["chronic"] = (d[ch] == 1).sum(axis=1) + (d.BMICAT_A == 4).astype(int)

def wls(s, X, y):
    w = s.WTFA_A.values.astype(float); X = np.asarray(X, float); y = np.asarray(y, float)
    Ainv = np.linalg.inv(X.T @ (X * w[:, None])); beta = Ainv @ (X.T @ (w * y)); e = y - X @ beta
    g = pd.DataFrame((w * e)[:, None] * X)
    g["strat"] = s.year.values * 10000 + s.PSTRAT.values; g["psu"] = s.PPSU.values
    V = np.zeros((X.shape[1], X.shape[1]))
    for _, grp in g.groupby(["strat", "psu"]).sum().groupby(level=0):
        G = grp.values; nh = len(G)
        if nh >= 2:
            Gc = G - G.mean(axis=0); V += nh / (nh - 1) * (Gc.T @ Gc)
    cov = Ainv @ V @ Ainv
    return beta, np.sqrt(np.diag(cov)), cov

def did(s, label, post_years, pre_years):
    s = s[s.year.isin(pre_years + post_years)].copy()
    s["post"] = s.year.isin(post_years).astype(int)
    X = np.column_stack([np.ones(len(s)), s.treat, s.post, s.treat * s.post,
                         s.AGEP_A, (s.SEX_A == 2).astype(float)]).astype(float)
    beta, se, cov = wls(s, X, s.y.values)
    cells = {}
    for t in [0, 1]:
        for yy in sorted(s.year.unique()):
            ss = s[(s.treat == t) & (s.year == yy)]
            cells[f"{'treat' if t else 'ctrl'}_{yy}_pct"] = round(float((ss.WTFA_A * ss.y).sum() / ss.WTFA_A.sum() * 100), 2)
            cells[f"{'treat' if t else 'ctrl'}_{yy}_n"] = len(ss)
    row = dict(spec=label, n_treat=int((s.treat == 1).sum()), n_ctrl=int((s.treat == 0).sum()),
               adj_pp=round(float(beta[3] * 100), 2), se_pp=round(float(se[3] * 100), 2),
               ci_lo=round(float((beta[3] - 1.96 * se[3]) * 100), 2),
               ci_hi=round(float((beta[3] + 1.96 * se[3]) * 100), 2),
               treat_change_pp=round(float((beta[2] + beta[3]) * 100), 2),
               ctrl_change_pp=round(float(beta[2] * 100), 2), **cells)
    print(label, row["adj_pp"], [row["ci_lo"], row["ci_hi"]])
    return row

base = d[(d.RX12M_A == 1) & d.y.notna() & (d.POVRATTC_A > 1.35) & (d.MEDICAID_A != 1) & (d.DIBINS_A != 1)].copy()
partd = (base.MEDICARE_A == 1) & (base.MCPARTD_A == 1)
priv = (base.PRIVATE_A == 1) & (base.MEDICARE_A != 1) & (base.MEDICAID_A != 1)
def sample(tm, cm, ages=(62, 67)):
    s = base[base.AGEP_A.between(*ages) & (tm | cm)].copy()
    s["treat"] = tm.loc[s.index].astype(int); return s

specs = {"A62-67": sample(partd, priv),
         "B65-67": sample(partd & (base.AGEP_A >= 65), priv),
         "Cforensic": sample(partd & (base.AGEP_A >= 65) & (base.IMPINCFLG_A == 0), priv),
         "Pprrx": sample(partd & (base.AGEP_A >= 65) & (base.PRRXCOV1_A != 1), priv)}
rows = []
for lab, s in specs.items():
    rows.append(did(s, f"{lab} pre21-23 post2024", [2024], [2021, 2022, 2023]))
    rows.append(did(s, f"{lab} pre21-23 post2025", [2025], [2021, 2022, 2023]))
    rows.append(did(s, f"{lab} pre21-23 post24-25", [2024, 2025], [2021, 2022, 2023]))
    rows.append(did(s, f"{lab} pre21-22 post2025 excl2023", [2025], [2021, 2022]))
    rows.append(did(s, f"{lab} pre21-22 post24-25 excl2023", [2024, 2025], [2021, 2022]))
    rows.append(did(s, f"{lab} 2024to2025", [2025], [2024]))
    rows.append(did(s[s.chronic >= 2], f"{lab} chronic>=2 pre21-23 post2025", [2025], [2021, 2022, 2023]))
    rows.append(did(s[s.chronic >= 2], f"{lab} chronic>=2 pre21-23 post24-25", [2024, 2025], [2021, 2022, 2023]))
rows.append(did(sample(partd & (base.AGEP_A >= 65), priv & (base.AGEP_A >= 65)),
                "D both65-67 pre21-23 post2025", [2025], [2021, 2022, 2023]))
rows.append(did(sample(partd & (base.AGEP_A >= 65), priv & (base.AGEP_A >= 65)),
                "D both65-67 pre21-23 post24-25", [2024, 2025], [2021, 2022, 2023]))
rows.append(did(sample(partd & (base.AGEP_A >= 65),
                       (base.MEDICARE_A == 1) & (base.MCPARTD_A != 1) & (base.AGEP_A >= 65)),
                "B vs MedicareNoPartD65-67 pre21-23 post2025", [2025], [2021, 2022, 2023]))
dual = d[(d.RX12M_A == 1) & d.y.notna() & (d.POVRATTC_A <= 1.35) & (d.MEDICAID_A == 1)
         & (d.MEDICARE_A == 1) & (d.DIBINS_A != 1)].copy()
sec = base[(base.MEDICARE_A == 1) & (base.MCPARTD_A == 1) & (base.AGEP_A >= 65)].copy()
s2 = pd.concat([sec.assign(treat=1), dual.assign(treat=0)])
rows.append(did(s2, "secondary partd65+ vs dualAllAge post2025", [2025], [2021, 2022, 2023]))
rows.append(did(s2, "secondary partd65+ vs dualAllAge post24-25", [2024, 2025], [2021, 2022, 2023]))
os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
pd.DataFrame(rows).to_csv(os.path.join(ROOT, "results", "aggregates.csv"), index=False)
print("wrote aggregates.csv", len(rows), "rows")
