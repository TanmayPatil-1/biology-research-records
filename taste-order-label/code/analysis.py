#!/usr/bin/env python3
"""Taste-order label, NHANES 2013-14. Downloads public CDC XPTs to SCRATCH_DIR
(outside the package), recomputes every README number, writes aggregate
results + figure, asserts headlines. No participant rows are written."""
import hashlib, json, os, urllib.request
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRATCH = os.environ.get("SCRATCH_DIR") or os.path.join(os.getcwd(), ".scratch")
OUT = os.environ.get("OUTPUTS_DIR", "results")
os.makedirs(SCRATCH, exist_ok=True); os.makedirs(OUT, exist_ok=True)
os.makedirs("figures", exist_ok=True)
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/{}.xpt"
frames, hashes = {}, {}
for name in ["DEMO_H", "CSX_H", "CSQ_H"]:
    p = os.path.join(SCRATCH, name + ".xpt")
    if not (os.path.exists(p) and os.path.getsize(p) > 10000):
        urllib.request.urlretrieve(BASE.format(name), p)
    hashes[name] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    frames[name] = pd.read_sas(p, format="xport")
df = frames["DEMO_H"].merge(frames["CSX_H"], on="SEQN", how="left").merge(
    frames["CSQ_H"], on="SEQN", how="left", suffixes=("", "_q"))
df["seq"] = df.CSXTSEQ.apply(lambda x: x.decode().strip() if isinstance(x, bytes)
                             else (x.strip() if isinstance(x, str) else x))
df.loc[df.seq == "", "seq"] = np.nan

def svy(y, mask=None, w="WTMEC2YR"):
    dom = df[y].notna() & df[w].notna() & (df[w] > 0)
    if mask is not None: dom &= mask.fillna(False)
    W = df[w].values.astype(float); Y = df[y].astype(float).values
    mu = np.nansum(W[dom] * Y[dom]) / np.sum(W[dom])
    z = np.where(dom, W * (np.nan_to_num(Y) - mu) / np.sum(W[dom]), 0.0)
    d = df.assign(z=z); var = 0.0; dfree = 0
    for _, g in d[d[w].notna() & (d[w] > 0)].groupby("SDMVSTRA"):
        psu = g.groupby("SDMVPSU")["z"].sum().values
        if len(psu) > 1:
            var += len(psu) / (len(psu) - 1) * np.sum((psu - psu.mean()) ** 2)
            dfree += len(psu) - 1
    se = float(np.sqrt(var)); t = stats.t.ppf(.975, dfree)
    return dict(n=int(dom.sum()), est=float(mu), se=se,
                lo=float(mu - t * se), hi=float(mu + t * se), df=int(dfree))

def svy_diff(y, m1, m2, w="WTMEC2YR"):
    W = df[w].values.astype(float); Y = df[y].astype(float).values
    dom = df[y].notna() & df[w].notna() & (df[w] > 0)
    z = np.zeros(len(df)); mus = []
    for m, sign in [(m1, 1), (m2, -1)]:
        dm = (dom & m.fillna(False)).values
        mu = np.sum(W[dm] * Y[dm]) / np.sum(W[dm]); mus.append(mu)
        z += sign * np.where(dm, W * (np.nan_to_num(Y) - mu) / np.sum(W[dm]), 0)
    d = df.assign(z=z); var = 0.0; dfree = 0
    for _, g in d[d[w].notna() & (d[w] > 0)].groupby("SDMVSTRA"):
        psu = g.groupby("SDMVPSU")["z"].sum().values
        if len(psu) > 1:
            var += len(psu) / (len(psu) - 1) * np.sum((psu - psu.mean()) ** 2)
            dfree += len(psu) - 1
    se = float(np.sqrt(var)); diff = mus[0] - mus[1]; t = stats.t.ppf(.975, dfree)
    return dict(diff=float(diff), se=se, lo=float(diff - t * se),
                hi=float(diff + t * se), p=float(2 * stats.t.sf(abs(diff / se), dfree)))

correct = {"CSXQUIST": 2, "CSXSLTST": 1, "CSXNAST": 1, "CSXQUIPT": 2, "CSXNAPT": 1}
for v, c in correct.items():
    df[v + "_fail"] = np.where(df[v].notna(), (df[v] != c).astype(float), np.nan)
A, B = df.seq == "A", df.seq == "B"
rows = []
def add(measure, group, r, scale=100.0):
    rows.append(dict(measure=measure, group=group, n=r["n"],
                     est=round(scale * r["est"], 3), se=round(scale * r["se"], 3),
                     lo=round(scale * r["lo"], 3), hi=round(scale * r["hi"], 3)))
    return r
def add_diff(measure, r):
    rows.append(dict(measure=measure, group="A minus B", n="",
                     est=round(100 * r["diff"], 3), se=round(100 * r["se"], 3),
                     lo=round(100 * r["lo"], 3), hi=round(100 * r["hi"], 3)))
    return r

r_last = add("weak_salt_0.32M_fail_pct", "A weak salt last", svy("CSXNAST_fail", A))
r_first = add("weak_salt_0.32M_fail_pct", "B weak salt first", svy("CSXNAST_fail", B))
add_diff("weak_salt_0.32M_fail_diff_pp", svy_diff("CSXNAST_fail", A, B))
cols3 = ["CSXQUIST_fail", "CSXSLTST_fail", "CSXNAST_fail"]
df["any3"] = np.where(df[cols3].notna().all(axis=1),
                      (df[cols3].max(axis=1) == 1).astype(float), np.nan)
add("any_of_3_label_pct", "A", svy("any3", A)); add("any_of_3_label_pct", "B", svy("any3", B))
add_diff("any_of_3_label_diff_pp", svy_diff("any3", A, B))
for name, cc in [("quinine_only", ["CSXQUIST_fail"]),
                 ("quinine_or_1M", ["CSXQUIST_fail", "CSXSLTST_fail"])]:
    df["lab"] = np.where(df[cc].notna().all(axis=1),
                         (df[cc].max(axis=1) == 1).astype(float), np.nan)
    add(name + "_label_pct", "A", svy("lab", A)); add(name + "_label_pct", "B", svy("lab", B))
    add(name + "_label_pct", "all", svy("lab"))
add("quinine_fail_pct", "all", svy("CSXQUIST_fail"))
add("strong_salt_1M_fail_pct", "A 1M first", svy("CSXSLTST_fail", A))
add("strong_salt_1M_fail_pct", "B 1M last", svy("CSXSLTST_fail", B))
df["rep32_fail"] = np.where(df.CSXNARG.notna(), (df.CSXNARG != 1).astype(float), np.nan)
add("replicate_0.32M_fail_pct", "all", svy("rep32_fail"))
add("replicate_0.32M_fail_pct", "A", svy("rep32_fail", A))
add("replicate_0.32M_fail_pct", "B", svy("rep32_fail", B))
df["quin_notaste"] = np.where(df.CSXQUIST.notna(), (df.CSXQUIST == 4).astype(float), np.nan)
add("no_taste_among_quinine_failures_pct", "all", svy("quin_notaste", df.CSXQUIST_fail == 1))
add("quinine_intensity_gLMS", "quinine fail", svy("CSXQUISG", df.CSXQUIST_fail == 1), scale=1)
add("quinine_intensity_gLMS", "quinine pass", svy("CSXQUISG", df.CSXQUIST_fail == 0), scale=1)
add("weak_salt_intensity_gLMS", "A last", svy("CSXNASG", A), scale=1)
add("weak_salt_intensity_gLMS", "B first", svy("CSXNASG", B), scale=1)
df["sr_taste"] = np.where(df.CSQ080.isin([1, 2]), (df.CSQ080 == 1).astype(float), np.nan)
add("self_report_taste_problem_pct", "quinine fail", svy("sr_taste", df.CSXQUIST_fail == 1))
add("self_report_taste_problem_pct", "quinine pass", svy("sr_taste", df.CSXQUIST_fail == 0))
for code, lab in [(2, "bitter"), (3, "sour"), (4, "no_taste"), (5, "something_else")]:
    df["x"] = np.where(df.CSXNAST.notna(), (df.CSXNAST == code).astype(float), np.nan)
    add(f"weak_salt_called_{lab}_pct", "A last", svy("x", A))
    add(f"weak_salt_called_{lab}_pct", "B first", svy("x", B))
# balance + missingness + Manski
odors = {"CSXCHOOD": 2, "CSXSBOD": 1, "CSXSMKOD": 3, "CSXLEAOD": 3,
         "CSXSOAOD": 1, "CSXGRAOD": 2, "CSXONOD": 3, "CSXNGSOD": 4}
for v, c in odors.items():
    df[v + "_ok"] = np.where(df[v].notna(), (df[v] == c).astype(float), np.nan)
ok = [v + "_ok" for v in odors]
df["smell_n"] = df[ok].sum(axis=1)
df.loc[df[ok].isna().any(axis=1), "smell_n"] = np.nan
df["od5"] = np.where(df.smell_n.notna(), (df.smell_n <= 5).astype(float), np.nan)
df["female"] = np.where(df.RIAGENDR.notna(), (df.RIAGENDR == 2).astype(float), np.nan)
add("age_years", "A", svy("RIDAGEYR", A), scale=1); add("age_years", "B", svy("RIDAGEYR", B), scale=1)
add("female_pct", "A", svy("female", A)); add("female_pct", "B", svy("female", B))
add("smell_score_le5_pct", "A", svy("od5", A)); add("smell_score_le5_pct", "B", svy("od5", B))
mec = (df.RIDAGEYR >= 40) & (df.RIDSTATR == 2)
for col, lab in [("smell_n", "smell"), ("CSXQUIST", "quinine"), ("seq", "sequence")]:
    df["miss"] = df[col].isna().astype(float)
    add(f"missing_{lab}_pct_of_MEC40plus", "MEC 40+", svy("miss", mec))
df["fail_all"] = np.where(mec, np.where(df.CSXQUIST.notna(),
                          (df.CSXQUIST != 2).astype(float), 0.0), np.nan)
df["miss_all"] = np.where(mec, df.CSXQUIST.isna().astype(float), np.nan)
lo_r = add("manski_lower_quinine_fail_pct", "MEC 40+", svy("fail_all"))
miss_r = svy("miss_all")
rows.append(dict(measure="manski_upper_quinine_fail_pct", group="MEC 40+", n=lo_r["n"],
                 est=round(100 * (lo_r["est"] + miss_r["est"]), 3), se="", lo="", hi=""))
# appendix: grape item (no formal DIF model; appendix-grade only)
rest = [x for x in ok if x != "CSXGRAOD_ok"]
df["rest7"] = df[rest].sum(axis=1); df.loc[df[rest].isna().any(axis=1), "rest7"] = np.nan
add("appendix_grape_correct_rest7ge6_pct", "NH-Asian",
    svy("CSXGRAOD_ok", (df.rest7 >= 6) & (df.RIDRETH3 == 6)))
add("appendix_grape_correct_rest7ge6_pct", "NH-White",
    svy("CSXGRAOD_ok", (df.rest7 >= 6) & (df.RIDRETH3 == 3)))

out = pd.DataFrame(rows)
out.to_csv(os.path.join(OUT, "headline.csv"), index=False)
meta = dict(assigned_n={"A": int(A.sum()), "B": int(B.sum())},
            mec40plus_n=int(mec.sum()),
            blank_sequence_n=int((mec & df.seq.isna()).sum()),
            source_sha256=hashes)
json.dump(meta, open(os.path.join(OUT, "results.json"), "w"), indent=1)
print(out.to_string(index=False)); print(meta)

assert abs(100 * r_last["est"] - 19.745) < 0.05 and r_last["n"] == 1569
assert abs(100 * r_first["est"] - 3.516) < 0.05 and r_first["n"] == 1649

labels = ["Weak salt\nfailed", "Any-of-3 label\n(constructed)"]
a_vals = [out[(out.measure == "weak_salt_0.32M_fail_pct") & (out.group.str.startswith("A"))].est.iloc[0],
          out[(out.measure == "any_of_3_label_pct") & (out.group == "A")].est.iloc[0]]
b_vals = [out[(out.measure == "weak_salt_0.32M_fail_pct") & (out.group.str.startswith("B"))].est.iloc[0],
          out[(out.measure == "any_of_3_label_pct") & (out.group == "B")].est.iloc[0]]
a_se = [out[(out.measure == "weak_salt_0.32M_fail_pct") & (out.group.str.startswith("A"))].se.iloc[0],
        out[(out.measure == "any_of_3_label_pct") & (out.group == "A")].se.iloc[0]]
b_se = [out[(out.measure == "weak_salt_0.32M_fail_pct") & (out.group.str.startswith("B"))].se.iloc[0],
        out[(out.measure == "any_of_3_label_pct") & (out.group == "B")].se.iloc[0]]
x = np.arange(2); w = 0.36
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.bar(x - w / 2, a_vals, w, yerr=a_se, capsize=4, label="Arm A: weak salt last")
ax.bar(x + w / 2, b_vals, w, yerr=b_se, capsize=4, label="Arm B: weak salt first")
for i, (a, b) in enumerate(zip(a_vals, b_vals)):
    ax.text(i - w / 2, a + 1, f"{a:.1f}%", ha="center", fontsize=10)
    ax.text(i + w / 2, b + 1, f"{b:.1f}%", ha="center", fontsize=10)
ax.set_xticks(x, labels); ax.set_ylabel("Percent of adults 40+ (weighted)")
ax.set_title("Taste label by solution order, NHANES 2013-14 (Preliminary)")
ax.legend(frameon=False); ax.set_ylim(0, 42); fig.tight_layout()
fig.savefig("figures/fig1_taste_order.png", dpi=200)
print("REPRODUCE_STATUS=MATCH")
