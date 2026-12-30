#!/usr/bin/env python3
"""LSSS monitor-first band census,
NHANES 2017-Mar 2020 pre-pandemic public files. Aggregates only.

Drug flags use EXPLICIT generic-name lists matched on whole tokens of the
RXDDRUG string (split on non-letters), so e.g. 'prilocaine' never counts
as an ACE inhibitor. Survey: WTMECPRP (WTDRD1PP for dietary receipt rows),
Taylor linearization over SDMVSTRA/SDMVPSU.

Usage: python3 analyze.py <dir-with-xpt> <out-prefix>
Writes <out-prefix>_aggregates.csv, <out-prefix>_substrata.csv,
<out-prefix>_means.csv and prints headline + audit lines.
"""
import os, re, sys
import numpy as np
import pandas as pd

SRC = sys.argv[1]
PREFIX = sys.argv[2]

ACEI = {"benazepril", "captopril", "enalapril", "fosinopril", "lisinopril",
        "moexipril", "perindopril", "quinapril", "ramipril", "trandolapril"}
ARB = {"azilsartan", "candesartan", "eprosartan", "irbesartan", "losartan",
       "olmesartan", "telmisartan", "valsartan"}
K_SPARING = {"spironolactone", "eplerenone", "amiloride", "triamterene",
             "finerenone"}
# potassium supplement: exact two-token phrase, checked on token sequence
K_SUPP_PHRASE = ("potassium", "chloride")
K_CITRATE_PHRASE = ("potassium", "citrate")


def read(name):
    return pd.read_sas(os.path.join(SRC, name + ".xpt"), format="xport")


def tokens(raw):
    if isinstance(raw, bytes):
        raw = raw.decode(errors="ignore")
    return re.findall(r"[a-z]+", str(raw).lower())


def has_phrase(toks, phrase):
    return any(tuple(toks[i:i + len(phrase)]) == phrase
               for i in range(len(toks) - len(phrase) + 1))


# ---- load + merge on SEQN -------------------------------------------------
demo = read("P_DEMO")
df = demo.copy()
for name in ["P_BIOPRO", "P_BPQ", "P_KIQ_U", "P_BPXO", "P_DIQ", "P_GHB"]:
    df = df.merge(read(name), on="SEQN", how="left", suffixes=("", "_dup"))
df = df[[c for c in df.columns if not c.endswith("_dup")]]
rx = read("P_RXQ_RX")
dr = read("P_DR1TOT")[["SEQN", "DBQ095Z", "WTDRD1PP"]]
df = df.merge(dr, on="SEQN", how="left")

# ---- drug flags (explicit lists, whole-token match) -----------------------
rx_toks = rx["RXDDRUG"].map(tokens)
def seqns_with(pred):
    return set(rx.loc[rx_toks.map(pred), "SEQN"])
df["acei"] = df["SEQN"].isin(seqns_with(lambda t: bool(ACEI & set(t))))
df["arb"] = df["SEQN"].isin(seqns_with(lambda t: bool(ARB & set(t))))
df["ksparing"] = df["SEQN"].isin(seqns_with(lambda t: bool(K_SPARING & set(t))))
df["ksupp"] = df["SEQN"].isin(seqns_with(lambda t: has_phrase(t, K_SUPP_PHRASE)))
df["kcitrate"] = df["SEQN"].isin(seqns_with(lambda t: has_phrase(t, K_CITRATE_PHRASE)))

# audit: substring '-pril'/'-sartan' hits that explicit lists reject, and
# explicit-list generics present in the file (aggregate counts only)
rx_str = rx["RXDDRUG"].map(lambda x: x.decode(errors="ignore").lower()
                            if isinstance(x, bytes) else str(x).lower())
audit = {}
audit["pril_substring_rows"] = int(rx_str.str.contains("pril").sum())
audit["pril_substring_not_acei_rows"] = int(
    (rx_str.str.contains("pril") & ~rx_toks.map(lambda t: bool(ACEI & set(t)))).sum())
audit["sartan_substring_rows"] = int(rx_str.str.contains("sartan").sum())
audit["sartan_substring_not_arb_rows"] = int(
    (rx_str.str.contains("sartan") & ~rx_toks.map(lambda t: bool(ARB & set(t)))).sum())
present = set()
for t in rx_toks:
    present |= (ACEI | ARB | K_SPARING) & set(t)
audit["generics_present"] = ",".join(sorted(present))
audit["acei_list_absent"] = ",".join(sorted(ACEI - present))
audit["arb_list_absent"] = ",".join(sorted(ARB - present))

# ---- derived clinical variables -------------------------------------------
female = df["RIAGENDR"] == 2
scr, age = df["LBXSCR"], df["RIDAGEYR"]
kappa = np.where(female, 0.7, 0.9)
alpha = np.where(female, -0.241, -0.302)
ratio = scr / kappa
df["egfr"] = (142 * np.minimum(ratio, 1) ** alpha
              * np.maximum(ratio, 1) ** -1.200 * 0.9938 ** age
              * np.where(female, 1.012, 1.0))  # 2021 CKD-EPI, race-free
df["diabetes"] = (df["DIQ010"] == 1) | (df["LBXGH"] >= 6.5)
sy = [c for c in ["BPXOSY1", "BPXOSY2", "BPXOSY3"] if c in df]
di = [c for c in ["BPXODI1", "BPXODI2", "BPXODI3"] if c in df]
df["sbp"] = df[sy].mean(axis=1, skipna=True)
df["dbp"] = df[di].mean(axis=1, skipna=True)
df["sbp23"] = df[sy[1:]].mean(axis=1, skipna=True)
df["dbp23"] = df[di[1:]].mean(axis=1, skipna=True)
df["exam130"] = (df["sbp"] >= 130) | (df["dbp"] >= 80)
df["exam140"] = (df["sbp"] >= 140) | (df["dbp"] >= 90)
df["exam130_23"] = (df["sbp23"] >= 130) | (df["dbp23"] >= 80)
df["diag"] = (df["BPQ020"] == 1) | (df["BPQ050A"] == 1)

adult_creat = (age >= 18) & (df["RIDEXPRG"] != 1) & scr.notna()
adult_exam = adult_creat & df["sbp"].notna()

kidney = (df["egfr"] < 60) | (df["KIQ022"] == 1)
hyperk = df["LBXSKSI"] > 5.0
L1 = ~kidney
L2 = L1 & ~hyperk
L3 = L2 & ~df["ksparing"] & ~df["ksupp"]
L3_cit = L2 & ~df["ksparing"] & ~df["ksupp"] & ~df["kcitrate"]
band = L3 & (df["acei"] | df["arb"])
residual = L3 & ~df["acei"] & ~df["arb"]

# ---- Taylor-linearized ratio / total --------------------------------------
def design_var(z, strata, psu):
    """Variance of a total of linearized values z under stratified PSU design."""
    s = pd.DataFrame({"z": z, "h": strata, "u": psu})
    psu_tot = s.groupby(["h", "u"])["z"].sum().reset_index()
    var = 0.0
    for _, g in psu_tot.groupby("h"):
        t = g["z"].to_numpy()
        if len(t) > 1:
            var += len(t) / (len(t) - 1) * float(((t - t.mean()) ** 2).sum())
    return var


def estimate(num_mask, den_mask, weight="WTMECPRP"):
    ok = df[weight].notna() & (df[weight] > 0)
    w = df.loc[ok, weight].to_numpy(dtype=float)
    num = num_mask[ok].fillna(False).to_numpy(dtype=float)
    den = den_mask[ok].fillna(False).to_numpy(dtype=float)
    strata, psu = df.loc[ok, "SDMVSTRA"], df.loc[ok, "SDMVPSU"]
    tot_num, tot_den = float((w * num).sum()), float((w * den).sum())
    r = tot_num / tot_den
    z_ratio = w * (num - r * den) / tot_den
    z_total = w * num
    return {
        "pct": round(100 * r, 2),
        "se_pp": round(100 * np.sqrt(design_var(z_ratio, strata, psu)), 2),
        "millions": round(tot_num / 1e6, 2),
        "se_m": round(np.sqrt(design_var(z_total, strata, psu)) / 1e6, 2),
        "pct_exact": 100 * r, "millions_exact": tot_num / 1e6,
        "se_pp_exact": 100 * np.sqrt(design_var(z_ratio, strata, psu)),
        "se_m_exact": np.sqrt(design_var(z_total, strata, psu)) / 1e6,
        "n_num": int(num.sum()), "n_den": int(den.sum()),
    }


def wmean(domain_mask, values, weight="WTMECPRP"):
    ok = df[weight].notna() & (df[weight] > 0) & values.notna()
    w = df.loc[ok, weight].to_numpy(dtype=float)
    d = domain_mask[ok].fillna(False).to_numpy(dtype=float)
    y = values[ok].to_numpy(dtype=float)
    tot = float((w * d).sum())
    m = float((w * d * y).sum()) / tot
    z = w * d * (y - m) / tot
    se = np.sqrt(design_var(z, df.loc[ok, "SDMVSTRA"], df.loc[ok, "SDMVPSU"]))
    return round(m, 2), round(float(se), 3), int(d.sum())


# ---- panels ---------------------------------------------------------------
panels = {
    "combined130_creatinine_base": adult_creat & (df["diag"] | df["exam130"]),
    "diag_med_creatinine_base": adult_creat & df["diag"],
    "combined130": adult_exam & (df["diag"] | df["exam130"]),
    "diag_med": adult_exam & df["diag"],
    "exam_only_undiagnosed": adult_exam & df["exam130"] & ~df["diag"],
    "diag_and_exam130": adult_exam & df["diag"] & df["exam130"],
    "diag_exam_below130": adult_exam & df["diag"] & ~df["exam130"],
    "combined140": adult_exam & (df["diag"] | df["exam140"]),
    "combined130_readings23": adult_exam & (df["diag"] | df["exam130_23"]),
    "all_adults_exambp": adult_exam,
}
rows = []
for name, den in panels.items():
    rungs = [
        ("denominator", den),
        ("L1_excl_kidney", den & L1),
        ("L2_+hyperK", den & L2),
        ("L3_+ksparing_ksupp_narrow_eligible", den & L3),
        ("monitor_band_ACEi_ARB_within_L3", den & band),
        ("residual_L3_no_ACEi_ARB", den & residual),
        ("ACEi_only_within_L3", den & L3 & df["acei"] & ~df["arb"]),
        ("ARB_only_within_L3", den & L3 & df["arb"] & ~df["acei"]),
        ("both_ACEi_ARB_within_L3", den & L3 & df["acei"] & df["arb"]),
        ("sensitivity_L3_no_ACEi_ARB_no_diabetes", den & residual & ~df["diabetes"]),
        ("any_ACEi_ARB", den & (df["acei"] | df["arb"])),
    ]
    for rung, num in rungs:
        rows.append({"panel": name, "rung": rung, **estimate(num, den)})
    rows.append({"panel": name, "rung": "monitor_share_of_L3",
                 **estimate(den & band, den & L3)})

# receipt rows (dietary weights): lite/substitute table-salt use
use = df["DBQ095Z"].isin([2, 3])
known = df["DBQ095Z"].isin([1, 2, 3, 4])
receipt_bases = [
    ("receipt_combined_monitor", panels["combined130"] & band),
    ("receipt_combined_residual", panels["combined130"] & residual),
    ("receipt_combined_L3", panels["combined130"] & L3),
    ("receipt_combined_excluded_L3fail", panels["combined130"] & ~L3),
    ("receipt_diag_monitor", panels["diag_med"] & band),
    ("receipt_examonly_residual", panels["exam_only_undiagnosed"] & residual),
]
for name, base in receipt_bases:
    rows.append({"panel": name, "rung": "lite_or_substitute_use",
                 **estimate(base & use, base & known, weight="WTDRD1PP")})

agg = pd.DataFrame(rows)
agg_out = agg[["panel", "rung", "pct", "se_pp", "millions", "se_m",
               "n_num", "n_den"]]
agg_out.to_csv(PREFIX + "_aggregates.csv", index=False)

# ---- monitoring-yield substrata (combined denominator) --------------------
comb = panels["combined130_creatinine_base"]
band_c, resid_c = comb & band, comb & residual
sub_defs = [
    ("monitor_band_combined", "diabetes", band_c & df["diabetes"], band_c),
    ("monitor_band_combined", "age_ge65", band_c & (age >= 65), band_c),
    ("monitor_band_combined", "age_ge75", band_c & (age >= 75), band_c),
    ("monitor_band_combined", "serumK_4.5_to_5.0",
     band_c & (df["LBXSKSI"] >= 4.5) & (df["LBXSKSI"] <= 5.0), band_c),
    ("monitor_band_combined", "serumK_ge4.5", band_c & (df["LBXSKSI"] >= 4.5), band_c),
    ("residual_combined", "serumK_ge4.5", resid_c & (df["LBXSKSI"] >= 4.5), resid_c),
    ("monitor_band_combined", "eGFR_60_to_75",
     band_c & (df["egfr"] >= 60) & (df["egfr"] < 75), band_c),
    ("monitor_band_combined", "eGFR_60_to_90",
     band_c & (df["egfr"] >= 60) & (df["egfr"] < 90), band_c),
    ("monitor_band_combined", "married_partnered", band_c & (df["DMDMARTZ"] == 1), band_c),
    ("residual_combined", "married_partnered", resid_c & (df["DMDMARTZ"] == 1), resid_c),
    ("combined", "band_ksupp_plus_potassium_citrate_sensitivity",
     comb & L3_cit & (df["acei"] | df["arb"]), comb),
    ("combined", "L3_ksupp_plus_potassium_citrate_sensitivity",
     comb & L3_cit, comb),
]
sub_rows = []
for stratum, measure, num, den in sub_defs:
    e = estimate(num, den)
    sub_rows.append({"stratum": stratum, "measure": measure,
                     **{k: e[k] for k in ["pct", "se_pp", "millions", "se_m",
                                          "n_num", "n_den"]},
                     "pct_exact": e["pct_exact"],
                     "millions_exact": e["millions_exact"]})
sub = pd.DataFrame(sub_rows)
sub.to_csv(PREFIX + "_substrata.csv", index=False)

mean_rows = []
for label, dom in [("monitor_band_combined", band_c),
                   ("residual_combined", resid_c)]:
    for var, col in [("serumK_mmol_L", df["LBXSKSI"]), ("eGFR", df["egfr"]),
                     ("age_years", age.astype(float))]:
        m, se, n = wmean(dom, col)
        mean_rows.append({"stratum": label, "variable": var, "mean": m,
                          "se": se, "n": n})
means = pd.DataFrame(mean_rows)
means.to_csv(PREFIX + "_means.csv", index=False)

# ---- headline printout ------------------------------------------------------
def get(panel, rung):
    return agg[(agg.panel == panel) & (agg.rung == rung)].iloc[0]

for panel in ["combined130_creatinine_base", "diag_med_creatinine_base",
              "exam_only_undiagnosed"]:
    den = get(panel, "denominator")
    b = get(panel, "monitor_band_ACEi_ARB_within_L3")
    l3 = get(panel, "L3_+ksparing_ksupp_narrow_eligible")
    res = get(panel, "residual_L3_no_ACEi_ARB")
    print(f"{panel}: denom {den.millions_exact:.4f}M (n={int(den.n_den)}); "
          f"band {b.pct_exact:.4f}±{b.se_pp_exact:.4f}% = "
          f"{b.millions_exact:.4f}±{b.se_m_exact:.4f}M (n={int(b.n_num)}); "
          f"L3 {l3.millions_exact:.4f}M; residual {res.millions_exact:.4f}M; "
          f"ratio L3/residual {l3.millions_exact / res.millions_exact:.4f}x")
print(sub.to_string(index=False))
print(means.to_string(index=False))
print("AUDIT", audit)
print("rows:", len(agg_out))
