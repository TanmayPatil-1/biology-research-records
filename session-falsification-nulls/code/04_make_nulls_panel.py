#!/usr/bin/env python3
"""Generate results/nulls_panel.csv from the packaged script outputs.

The panel is a one-row-per-control summary of tables that scripts
01-03 already regenerate:

  results/falsification.csv    (code/01_falsification_battery.py)
  results/balance.csv          (code/01_falsification_battery.py)
  results/tpo_decomposition.csv (code/02_sensitivity_tpo.py)
  results/phq_calcium.csv      (code/03_phq_calcium.py)

Every number in the panel is read from those files and formatted
here; nothing is transcribed by hand. The control labels, verdict
wording, and one-line readings are fixed interpretation text tied to
the committed results, so this script first checks that the source
tables still say what those readings claim (verdicts, the anti-TPO
decomposition pattern, the PHQ-9/calcium null pattern, the age
balance pattern). If a future rerun changes any of that, the script
fails loudly instead of emitting a panel whose readings no longer
match its numbers; update the wording deliberately in that case.

Language rule (see README): the panel licenses "no material
selection detected in-cohort" only -- never a claim that selection
has been ruled out. The anti-TPO evening cell is printed in full:
adj eve -2.28pp, p=.040, exceeding its +/-2.0pp bound, decomposed
2007-08 -0.44 / 2009-10 -10.04 / 2011-12 +0.21.

Rounding note: values are rounded once, directly from the source
tables. The previously hand-maintained panel differed in three
tokens, each by 0.01 in the last printed digit, consistent with
double rounding during transcription: HbA1c >=6.5% adj eve was
-0.07pp (source -0.0648 -> -0.06pp), anti-TPO afternoon CI lower
bound was -3.44 (source -3.4349 -> -3.43), and PHQ-9 >=10 evening
CI lower bound was -1.38 (source -1.3750 -> -1.37). The generated
panel prints the directly rounded values; no verdict, bound, or
reading changes.
"""
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"


def read_csv(name):
    with open(RESULTS / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def num(value, digits, signed=False):
    return f"{float(value):+.{digits}f}" if signed else f"{float(value):.{digits}f}"


def pval(value, digits=2):
    """p=.42 style (no leading zero); p<.001 only when p rounds to .000."""
    p = float(value)
    if digits == 3 and p < 0.0005:
        return "p<.001"
    text = f"{p:.{digits}f}"
    if text.startswith("0."):
        text = text[1:]
    return f"p={text}"


def bound(row, digits, unit=""):
    return f"bound ±{float(row['bound']):.{digits}f}{unit}"


def eve(row, digits, unit="", p_digits=None, ci=True, bound_digits=None,
        bound_unit=""):
    text = f"adj eve {num(row['adj_eve_morn'], digits, signed=True)}{unit}"
    if ci:
        text += (f" [{num(row['adj_eve_morn_lo'], digits)}, "
                 f"{num(row['adj_eve_morn_hi'], digits)}]")
    if p_digits is not None:
        text += f", {pval(row['adj_eve_morn_p'], p_digits)}"
    if bound_digits is not None:
        text += f"; {bound(row, bound_digits, bound_unit)}"
    return text


def main():
    fals = {r["outcome"]: r for r in read_csv("falsification.csv")}
    decomp = read_csv("tpo_decomposition.csv")
    phq_ca = {(r["outcome"], r["spec"]): r for r in read_csv("phq_calcium.csv")}
    balance = read_csv("balance.csv")

    # --- Guards: the fixed verdict/reading text below is only valid
    # while the source tables still match the committed pattern.
    expected_verdicts = {
        "HbA1c_mean_pct": "PASS",
        "HbA1c_ge6.5": "INCONCLUSIVE",
        "antiTPO_pos_gt9": "MATERIAL",
        "log10_TPO_titer": "PASS",
        "sodium_mean": "PASS",
        "Na_lt135": "INCONCLUSIVE",
        "Na_gt145": "PASS",
        "MCV_fL_extra": "PASS",
        "height_cm_posctl": "INCONCLUSIVE",
    }
    problems = []
    for outcome, verdict in expected_verdicts.items():
        got = fals[outcome]["outcome_verdict"]
        if got != verdict:
            problems.append(f"{outcome} verdict {got!r} != {verdict!r}")

    cycles = decomp[:3]
    if [r["cycle"] for r in cycles] != ["2007-08", "2009-10", "2011-12"]:
        problems.append("tpo_decomposition cycle rows changed order/labels")
    # Decomposition pattern the reading asserts: only 2009-10 beyond
    # the +/-2.0pp bound, the other two cycles inside it.
    if not (abs(float(cycles[0]["adj_eve_morn_pp"])) <= 2.0
            and abs(float(cycles[1]["adj_eve_morn_pp"])) > 2.0
            and abs(float(cycles[2]["adj_eve_morn_pp"])) <= 2.0):
        problems.append("anti-TPO decomposition pattern changed")

    phq = phq_ca[("PHQ9_ge10", "phq_origin_age18_edu_pir")]
    ca_total = phq_ca[("calcium_total", "package_standard_age20_bmi")]
    ca_corr = phq_ca[("calcium_corrected", "package_standard_age20_bmi")]
    ca_label = phq_ca[("corrCa_gt10.5", "package_standard_age20_bmi")]
    if not (float(phq["adj_aft_morn_p"]) > 0.05
            and float(phq["adj_eve_morn_p"]) > 0.05):
        problems.append("PHQ-9 >=10 is no longer a clean null")
    if not (float(ca_corr["adj_eve_morn_p"]) > 0.05
            and float(ca_corr["adj_aft_morn_p"]) < 0.001
            and float(ca_label["adj_eve_morn_p"]) > 0.05):
        problems.append("calcium falsification pattern changed")

    bal_a = [r for r in balance if r["cohort"] == "A_2011-18"]
    age = next(r for r in bal_a if r["var"] == "age")
    max_aft_smd = max(abs(float(r["SMD_aft_morn"])) for r in bal_a)
    if not (float(age["SMD_eve_morn"]) < -0.2 and max_aft_smd <= 0.05):
        problems.append("age-balance pattern changed")

    height = fals["height_cm_posctl"]
    if not (float(height["unadj_eve_morn"]) > 0
            and abs(float(height["adj_eve_morn"]))
            < abs(float(height["unadj_eve_morn"]))):
        problems.append("height positive-control pattern changed")

    if problems:
        print("nulls_panel NOT regenerated; source tables no longer "
              "match the panel's verdict/reading text:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        print("Review the wording in code/04_make_nulls_panel.py "
              "(and README) before regenerating.", file=sys.stderr)
        return 1

    def n_total(outcome):
        return str(int(float(fals[outcome]["n_total"])))

    tpo = fals["antiTPO_pos_gt9"]
    rows = [
        ["HbA1c mean", "2011-18", n_total("HbA1c_mean_pct"),
         "adj eve " + num(fals["HbA1c_mean_pct"]["adj_eve_morn"], 3, signed=True)
         + f" [95% CI {num(fals['HbA1c_mean_pct']['adj_eve_morn_lo'], 3)}, "
         + f"{num(fals['HbA1c_mean_pct']['adj_eve_morn_hi'], 3)}], "
         + pval(fals["HbA1c_mean_pct"]["adj_eve_morn_p"])
         + f"; {bound(fals['HbA1c_mean_pct'], 2)}",
         "PASS equivalence",
         "Trait-like mean flat in evening claims' own cohort"],
        ["HbA1c >=6.5% label", "2011-18", n_total("HbA1c_ge6.5"),
         eve(fals["HbA1c_ge6.5"], 2, "pp", p_digits=2,
             bound_digits=1, bound_unit="pp"),
         "Inconclusive",
         "Point inside bound; CI too wide - label equivalence unproven"],
        ["Anti-TPO >9 IU/mL", "2007-12", n_total("antiTPO_pos_gt9"),
         eve(tpo, 2, "pp", p_digits=3, bound_digits=1, bound_unit="pp"),
         "Material failure (strict)",
         f"Decomposed: {cycles[0]['cycle']} "
         f"{num(cycles[0]['adj_eve_morn_pp'], 2, signed=True)}, "
         f"{cycles[1]['cycle']} "
         f"{num(cycles[1]['adj_eve_morn_pp'], 2, signed=True)}pp "
         f"({int(float(cycles[1]['eve_events']))} eve events), "
         f"{cycles[2]['cycle']} "
         f"{num(cycles[2]['adj_eve_morn_pp'], 2, signed=True)}; "
         "direction opposite TSH rebound"],
        ["Anti-TPO afternoon", "2007-12", n_total("antiTPO_pos_gt9"),
         f"adj aft {num(tpo['adj_aft_morn'], 2, signed=True)}pp "
         f"[{num(tpo['adj_aft_morn_lo'], 2)}, "
         f"{num(tpo['adj_aft_morn_hi'], 2)}], "
         f"{pval(tpo['adj_aft_morn_p'])}",
         "inside bound (ns)",
         "TSH afternoon headline contrast not materially selected "
         "on this control"],
        ["log10 anti-TPO titer", "2007-12", n_total("log10_TPO_titer"),
         eve(fals["log10_TPO_titer"], 3, bound_digits=2),
         "PASS (secondary)", "Continuous titer flat"],
        ["Sodium mean", "2011-18", n_total("sodium_mean"),
         eve(fals["sodium_mean"], 2, " mmol/L", p_digits=3,
             bound_digits=1),
         "PASS (sub-bound shift)",
         "Small significant dip well inside bound"],
        ["Na <135 label", "2011-18", n_total("Na_lt135"),
         eve(fals["Na_lt135"], 2, "pp", p_digits=2,
             bound_digits=1, bound_unit="pp"),
         "Inconclusive", "Point inside bound; CI crosses bound"],
        ["Na >145 label", "2011-18", n_total("Na_gt145"),
         eve(fals["Na_gt145"], 2, "pp", bound_digits=1, bound_unit="pp"),
         "PASS", "Flat"],
        ["MCV mean", "2011-18", n_total("MCV_fL_extra"),
         eve(fals["MCV_fL_extra"], 2, " fL", p_digits=3, bound_digits=1),
         "PASS (extra)", "Sub-bound shift"],
        ["Height (positive control)", "2011-18", n_total("height_cm_posctl"),
         f"adj aft {num(height['adj_aft_morn'], 2, signed=True)}cm, "
         f"eve {num(height['adj_eve_morn'], 2, signed=True)}cm; "
         f"unadj eve {num(height['unadj_eve_morn'], 2, signed=True)}cm",
         "behaves",
         "Unadjusted evening taller (younger composition); erased by "
         "adjustment; small PM dip as expected"],
        ["PHQ-9 >=10", "2011-18", str(int(float(phq["adj_n"]))),
         f"adj aft {num(phq['adj_aft_morn'], 2, signed=True)}pp "
         f"[{num(phq['adj_aft_morn_lo'], 2)}, "
         f"{num(phq['adj_aft_morn_hi'], 2)}], {pval(phq['adj_aft_morn_p'])}; "
         f"adj eve {num(phq['adj_eve_morn'], 2, signed=True)}pp "
         f"[{num(phq['adj_eve_morn_lo'], 2)}, "
         f"{num(phq['adj_eve_morn_hi'], 2)}], {pval(phq['adj_eve_morn_p'])} "
         "(age>=18, education/PIR adj; package-standard spec also null)",
         "clean null",
         "Discriminant null: questionnaire label does not swing with session"],
        ["Calcium label", "2011-18", str(int(float(ca_corr["adj_n"]))),
         f"total Ca adj aft/eve "
         f"{num(ca_total['adj_aft_morn'], 3, signed=True)}/"
         f"{num(ca_total['adj_eve_morn'], 3, signed=True)} mg/dL; "
         f"albumin-corrected Ca eve "
         f"{num(ca_corr['adj_eve_morn'], 3, signed=True)} "
         f"[{num(ca_corr['adj_eve_morn_lo'], 3)}, "
         f"{num(ca_corr['adj_eve_morn_hi'], 3)}] "
         f"{pval(ca_corr['adj_eve_morn_p'])}, "
         f"aft {num(ca_corr['adj_aft_morn'], 3, signed=True)} "
         f"{pval(ca_corr['adj_aft_morn_p'], 3)}; "
         f"corrCa>10.5 adj eve "
         f"{num(ca_label['adj_eve_morn'], 2, signed=True)}pp "
         f"{pval(ca_label['adj_eve_morn_p'])}, "
         f"aft {num(ca_label['adj_aft_morn'], 2, signed=True)}pp "
         f"{pval(ca_label['adj_aft_morn_p'], 3)}",
         "clean falsification (evening)",
         "Evening total-Ca rise albumin-mediated and corrected calcium "
         "flat; small afternoon corrected residual"],
        ["Age balance", "2011-18",
         str(sum(int(float(age[k])) for k in ("n_morn", "n_aft", "n_eve"))),
         f"age {num(age['morn'], 1)}/{num(age['aft'], 1)}/"
         f"{num(age['eve'], 1)}y morn/aft/eve; "
         f"evening SMD {num(age['SMD_eve_morn'], 2, signed=True)}; "
         f"afternoon |SMD|<={max_aft_smd:.3f} all observables",
         "selection on observables (evening)",
         "Evening attendees younger - adjusted in every session claim; "
         "afternoon approx morning"],
    ]

    # The result column is always quoted (as in the committed panel);
    # other fields use standard minimal quoting.
    def csv_field(value, force_quote=False):
        buf = io.StringIO()
        csv.writer(buf, lineterminator="",
                   quoting=csv.QUOTE_ALL if force_quote
                   else csv.QUOTE_MINIMAL).writerow([value])
        return buf.getvalue()

    out = RESULTS / "nulls_panel.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh:
        fh.write("control,cohort,n,result,verdict,reading\n")
        for row in rows:
            fh.write(",".join(csv_field(v, force_quote=(i == 3))
                              for i, v in enumerate(row)) + "\n")
    print(f"Wrote {out} ({len(rows)} rows) from falsification.csv, "
          "balance.csv, tpo_decomposition.csv, phq_calcium.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
