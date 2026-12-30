#!/usr/bin/env python3
"""Figure from results/summary.json. Field-validity panels only: account
conventions (explicit-No %) and selective non-entry (missing %). No pooled
high-risk No% bar. Usage: make_figures.py <summary.json> <out.png>"""
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

s = json.load(open(sys.argv[1])); out = sys.argv[2]
h = s["headline_field_validity"]
groups = h["nctn_groups_phase3_2015_24"]
labels = ["NCI-lead\nPhase 3", "Other-NIH\nPhase 3"] + [g.replace(" for Clinical Trials in Oncology", "").replace("Canadian Cancer Trials Group", "Canadian CTG").replace("Children's Oncology Group", "Children's OG") for g in groups]
vals = [h["nci_lead_phase3_2015_24"]["no_pct_nonmissing"], h["other_nih_phase3_2015_24"]["no_pct_nonmissing"]] + [groups[g]["no_pct_nonmissing"] for g in groups]
ns = [h["nci_lead_phase3_2015_24"]["n"], h["other_nih_phase3_2015_24"]["n"]] + [groups[g]["n"] for g in groups]
comp = h["comparator_missing_2015_24"]
fields = [("oversightHasDmc", "DMC field"), ("allocation", "Allocation"), ("masking", "Masking"),
          ("interventionModel", "Intervention\nmodel"), ("primaryPurpose", "Primary\npurpose"),
          ("enrollmentCount", "Enrollment"), ("oversightModule_absent", "Whole oversight\nmodule absent")]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axes[0]
ax.bar(range(len(vals)), vals, color=["#b2182b", "#2166ac"] + ["#762a83"] * len(groups))
for i, (v, n) in enumerate(zip(vals, ns)):
    ax.text(i, v + 2, f"{v:.1f}%\nn={n}", ha="center", fontsize=7)
ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels, rotation=35, ha="right", fontsize=7)
ax.set_ylim(0, 112); ax.set_ylabel("Explicit No, % of Yes+No")
ax.set_title("A. Account conventions, Phase 3 2015-24\n(same field, different sponsor accounts)", fontsize=9)
ax = axes[1]
mv = [comp[k]["missing_pct"] for k, _ in fields]
ax.bar(range(len(mv)), mv, color=["#b2182b"] + ["#4393c3"] * 5 + ["#762a83"])
for i, v in enumerate(mv):
    ax.text(i, v + 0.4, f"{v:.2f}%" if v < 1 else f"{v:.1f}%", ha="center", fontsize=7)
ax.set_xticks(range(len(fields))); ax.set_xticklabels([l for _, l in fields], rotation=35, ha="right", fontsize=7)
ax.set_ylim(0, max(mv) * 1.25); ax.set_ylabel("Missing, % of records")
ax.set_title("B. Selective non-entry, interventional\nPhase 1-4 start 2015-24 (n=95,004)", fontsize=9)
fig.suptitle("ClinicalTrials.gov oversightHasDmc encodes account conventions + selective non-entry (Preliminary, 2026-12-30)", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.92]); fig.savefig(out, dpi=200)
print(out)
