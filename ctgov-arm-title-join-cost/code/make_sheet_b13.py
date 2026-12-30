#!/usr/bin/env python3
"""Binary coding sheet + kappa. AI codes (M=MATERIAL, S=SAFE) entered
in printed sample order 0-149 in chunks of 10, coded from titles in
scratch/hand_b13.json against the PRESTATE.md definition, blind to rule codes.
Rule codes from rule_coder_binary.py (written before titles seen).
Sheet CSV carries NCT ID + kind + codes only, no titles."""
import csv, json, math, sys

CHUNKS = [
    "MMMMMSSMMM",  # 0-9
    "MMSMMSMSSM",  # 10-19
    "MSMSSMSMSM",  # 20-29
    "SMSSSSSMSM",  # 30-39
    "SSMMSMMSSM",  # 40-49
    "MMMSSMMMSS",  # 50-59
    "SMMMSMMMMM",  # 60-69
    "SSSSSMMMSM",  # 70-79
    "SMSMSSSMSS",  # 80-89
    "MSSMSMSMMM",  # 90-99
    "MSSMSMSMMS",  # 100-109
    "SSSSMSSSMM",  # 110-119
    "SSMSMMSSSM",  # 120-129
    "SMSSMMSSSS",  # 130-139
    "SSMSMMSSSM",  # 140-149
]
CODES = "".join(CHUNKS)
assert len(CODES) == 150 and all(len(c) == 10 for c in CHUNKS)

def main(hand_path, rule_path):
    sample = json.load(open(hand_path))
    rows = [g for g in sample if g["kind"] in ("same", "positional")]
    assert len(rows) == 150
    rule = json.load(open(rule_path))
    sheet, conf = [], {"MM": 0, "MS": 0, "SM": 0, "SS": 0}
    for g, c in zip(rows, CODES):
        ai = "MATERIAL" if c == "M" else "SAFE"
        rc = rule[g["nct"]]
        conf[ai[0] + rc[0]] += 1
        sheet.append({"nct_id": g["nct"], "kind": g["kind"],
                      "ai_binary": ai, "rule_binary": rc})
    with open("coding_sheet_binary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sheet[0]))
        w.writeheader(); w.writerows(sheet)
    n = 150
    po = (conf["MM"] + conf["SS"]) / n
    pa = (conf["MM"] + conf["MS"]) / n
    pr = (conf["MM"] + conf["SM"]) / n
    pe = pa * pr + (1 - pa) * (1 - pr)
    kappa = (po - pe) / (1 - pe)
    out = {"n": n, "confusion_MM_MS_SM_SS": conf, "agreement": po,
           "kappa": kappa, "diff_count_n_excluded": 30}
    for kind in ("same", "positional"):
        sub = [r for r in sheet if r["kind"] == kind]
        m = sum(r["ai_binary"] == "MATERIAL" for r in sub)
        out[kind] = {"n": len(sub), "ai_material": m,
                     "rule_material": sum(r["rule_binary"] == "MATERIAL"
                                          for r in sub),
                     "agree": sum(r["ai_binary"] == r["rule_binary"]
                                  for r in sub)}
    m, N = out["same"]["ai_material"], out["same"]["n"]
    p, z = m / N, 1.96
    den = 1 + z * z / N
    ctr = (p + z * z / (2 * N)) / den
    half = z * math.sqrt(p * (1 - p) / N + z * z / (4 * N * N)) / den
    out["same_material_share"] = p
    out["same_material_wilson95"] = [ctr - half, ctr + half]
    out["extension_to_20831"] = [round((ctr - half) * 20831),
                                 round(p * 20831),
                                 round((ctr + half) * 20831)]
    json.dump(out, open("coding_aggregates_binary.json", "w"), indent=1)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
