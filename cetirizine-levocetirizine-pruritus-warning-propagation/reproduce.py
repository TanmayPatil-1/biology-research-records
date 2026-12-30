#!/usr/bin/env python3
"""Reproduce / verify this record.

Default (offline): verify data/table.csv internal consistency against the
headline values quoted in README.md and regenerate the figure.
Qualifiers inseparable: counts are SPL label *documents* frozen 2026-12-30
(openFDA vintage 2026-12-29) -- not cartons, patients, or sales; absence of
the phrase in a document is not noncompliance.

Live re-freeze (network, public APIs, no key):
    python3 reproduce.py --live
runs scripts/census.py -> scripts/analyze.py -> scripts/rescue_marketed.py,
which re-pull openFDA drug/label + drug/ndc and DailyMed SPL XML. Counts
drift as SPLs update; a live run is a new freeze, not an exact replay.
"""
import csv, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent

# Headline values as frozen 2026-12-30; asserted against data/table.csv.
EXPECTED = {
    "cetirizine_OTC_single_eff_ge_20260901_itching_after_stopping": (33, 88),
    "levocetirizine_OTC_single_eff_ge_20260901": (1, 17),
    "cetirizine_OTC_single_eff_ge_20260101": (46, 174),
    "levocetirizine_OTC_single_eff_ge_20260101": (3, 24),
    "cetirizine_OTC_single_eff_20250516_20251231": (2, 60),
    "cetirizine_OTC_single_eff_lt_20250516": (0, 144),
    "levocetirizine_Rx_single_eff_ge_20260101_pruritus_after_discontinuation": (12, 17),
    "cetirizine_Rx_single_eff_ge_20260101": (2, 9),  # weak cell, do not headline
    "dailymed_rescue_absent_OTC_eff_ge_20260901": (0, 71),
    "dailymed_rescue_absent_Rx_eff_ge_20260101": (0, 12),
}

# Cetirizine OTC single-substance trajectory by SPL effective-date stratum.
# 2026H1 and Jul-Aug 2026 strata are from the source census report; the
# other three strata are asserted against data/table.csv below.
TRAJECTORY = [
    ("eff. before\n2025-05-16", 0, 144),
    ("2025-05-16 to\n2025-12-31", 2, 60),
    ("2026 H1", 5, 60),
    ("Jul-Aug 2026", 8, 26),
    ("eff. on/after\n2026-09-01", 33, 88),
]

HEADLINE = [
    ("Cetirizine OTC\neff. >=2026-09-01", 33, 88),
    ("Levocetirizine OTC\neff. >=2026-09-01", 1, 17),
    ("Levocetirizine Rx\neff. >=2026-01-01", 12, 17),
]


def verify_table():
    rows = {r["stratum"]: (int(r["present"]), int(r["denominator"]))
            for r in csv.DictReader(open(HERE / "data" / "table.csv"))}
    for k, v in EXPECTED.items():
        assert rows.get(k) == v, f"{k}: table {rows.get(k)} != README {v}"
    # Trajectory strata that also live in the table must agree with it.
    assert TRAJECTORY[0][1:] == rows["cetirizine_OTC_single_eff_lt_20250516"]
    assert TRAJECTORY[1][1:] == rows["cetirizine_OTC_single_eff_20250516_20251231"]
    assert TRAJECTORY[4][1:] == rows[
        "cetirizine_OTC_single_eff_ge_20260901_itching_after_stopping"]
    print("table.csv: all headline assertions passed "
          "(SPL documents frozen 2026-12-30; absence != noncompliance)")


def figure():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not available; figure not regenerated")
        return
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6),
                             gridspec_kw={"width_ratios": [1.5, 1]})
    for ax, data, title in [
        (axes[0], TRAJECTORY,
         "A. Cetirizine OTC: exact phrase by document effective-date stratum"),
        (axes[1], HEADLINE, "B. Headline strata (single-substance documents)"),
    ]:
        shares = [100 * p / n for _, p, n in data]
        ax.bar(range(len(data)), shares, color="#3a6ea5", edgecolor="black")
        for i, (_, p, n) in enumerate(data):
            ax.text(i, shares[i] + 2, f"{p}/{n}", ha="center", fontsize=10)
        ax.set_xticks(range(len(data)))
        ax.set_xticklabels([d[0] for d in data], fontsize=9)
        ax.set_ylim(0, 100)
        ax.set_ylabel("% of SPL documents containing exact phrase")
        ax.set_title(title, fontsize=11)
        ax.grid(axis="y", alpha=0.3)
    fig.suptitle("Discontinuation-itching warning in SPL label documents\n"
                 "Frozen 2026-12-30 (openFDA vintage 2026-12-29). Documents, "
                 "not cartons/patients/sales.\nAbsence is not noncompliance.",
                 fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.88])
    out = HERE / "figure-warning-propagation.png"
    fig.savefig(out, dpi=200)
    print("wrote", out.name)


if __name__ == "__main__":
    if "--live" in sys.argv:
        for s in ["census.py", "analyze.py", "rescue_marketed.py"]:
            subprocess.run([sys.executable, str(HERE / "scripts" / s)],
                           check=True, cwd=HERE / "scripts")
    else:
        verify_table()
        figure()
