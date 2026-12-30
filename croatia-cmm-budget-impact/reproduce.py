#!/usr/bin/env python3
"""Recompute Mucalo et al. Healthcare 2022;10:722 budget-impact arithmetic
from its own published aggregate inputs, and compare with its printed outputs.

Preliminary, AI-assisted, not peer reviewed. Aggregates only; no
patient-level data. The corrected net is a model recalculation assuming
Tables 5/6 inputs were intended -- not observed savings. 138,308 is
patient-years, not unique patients. Inconsistency is not fraud.

OFFLINE: this script reads only aggregates.csv next to itself and needs
no network. Run:  python3 reproduce.py

PRIMARY-SOURCE RETRIEVAL (to verify the staged inputs yourself):
  Paper: Mucalo I. et al. Budget Impact Analysis of Pharmacist-Led
  Medication Management in Cardiovascular and Type 2 Diabetic Patients.
  Healthcare 2022, 10(4):722. DOI: 10.3390/healthcare10040722
  Open-access full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC9027851/
  Publisher page:        https://www.mdpi.com/2227-9032/10/4/722
  Inputs transcribed into aggregates.csv from: Table 2 (patients by
  year/group), Table 4 (avoided-service rates/prices), Table 5
  (incidence + risk reduction by group), Table 6 (event costs).
  Outputs checked against: abstract, Tables 9-13, discussion wording.
  Retrieved 2026-12-30; see sources.md for downstream citations.
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
vals = {}
with (HERE / "aggregates.csv").open(newline="") as f:
    for row in csv.DictReader(f):
        vals[row["item"]] = float(row["value"])

def v(name):
    return vals[name]

# Table 2: patient-years by group (sum of yearly enrolments, not unique patients)
N = {
    "dmt2_cvd": sum(v(f"patients_dmt2_cvd_{y}") for y in (2022, 2023, 2024)),
    "cvd": sum(v(f"patients_cvd_{y}") for y in (2022, 2023, 2024)),
}
PATIENT_YEARS = int(sum(N.values()))
COSTS = int(v("labour_training_cost_3y") + v("additional_medication_cost_3y"))

# Table 10: avoided services (Table 4) x visits/patient-year x price
T10_NAMES = ["clinic_outpatient", "specialty_office", "employee_work_days",
             "laboratory", "urgent_care", "hospital_admission",
             "nursing_home", "home_health"]
t10_formula = sum(
    v("visits_per_patient_year") * PATIENT_YEARS
    * (v(f"t10_{n}_avoided") / v("table4_reference_patients"))
    * v(f"t10_{n}_price")
    for n in T10_NAMES
)
T10_PRINTED = int(v("table10_savings_printed"))

# Table 11 rows from staged aggregates
EVENTS = ["heart_failure", "stroke", "mi_fatal", "mi_nonfatal",
          "angina", "revascularization"]
GROUPS = ["dmt2_cvd", "cvd"]

def row_value(event, group, error_model=False, n=None):
    inc = v(f"t11_{event}_{group}_incidence_per_1000")
    price = v(f"t11_{event}_{group}_event_cost")
    if error_model:
        # Error 1: CVD-only stroke / fatal MI use diabetes+CVD incidence.
        if (event, group) in [("stroke", "cvd"), ("mi_fatal", "cvd")]:
            inc = v(f"t11_{event}_dmt2_cvd_incidence_per_1000")
        # Error 2: nonfatal MI / angina / revascularization priced as fatal MI.
        if event in ("mi_nonfatal", "angina", "revascularization"):
            price = v("t11_mi_fatal_dmt2_cvd_event_cost")  # EUR 864.79
    return (N[group] if n is None else n) * (inc / 1000 * v(f"t11_{event}_{group}_risk_reduction")) * price

# Printed Table 11 year-cells (2022, 2023, 2024), transcribed from PMC9027851.
PRINTED_CELLS = {
    ("heart_failure", "dmt2_cvd"): [424072, 599637, 778672],
    ("heart_failure", "cvd"): [376707, 532664, 691702],
    ("stroke", "dmt2_cvd"): [147328, 208322, 270521],
    ("stroke", "cvd"): [321921, 455197, 591105],
    ("mi_fatal", "dmt2_cvd"): [28627, 40479, 52564],
    ("mi_fatal", "cvd"): [62552, 88448, 114856],
    ("mi_nonfatal", "dmt2_cvd"): [44213, 62517, 81183],
    ("mi_nonfatal", "cvd"): [45176, 63879, 82952],
    ("angina", "dmt2_cvd"): [34352, 48574, 63077],
    ("angina", "cvd"): [50736, 71741, 93161],
    ("revascularization", "dmt2_cvd"): [6123, 8658, 11243],
    ("revascularization", "cvd"): [13379, 18918, 24567],
}
max_cell_diff = 0.0
for (event, group), cells in PRINTED_CELLS.items():
    for i, year in enumerate((2022, 2023, 2024)):
        n_year = v(f"patients_{group}_{year}")
        err = row_value(event, group, error_model=True, n=n_year)
        max_cell_diff = max(max_cell_diff, abs(err - cells[i]))
print(f"error model vs 36 printed Table 11 year-cells: max diff EUR {max_cell_diff:.2f}")
assert max_cell_diff < 9

print(f"patient-years {PATIENT_YEARS} (not unique patients)  costs EUR {COSTS:,}")
print(f"Table 10 formula EUR {t10_formula:,.0f} vs printed EUR {T10_PRINTED:,}")
t11_correct = t11_error = t11_printed = 0.0
for event in EVENTS:
    for group in GROUPS:
        printed = v(f"t11_{event}_{group}_printed")
        correct = row_value(event, group)
        error = row_value(event, group, error_model=True)
        t11_correct += correct
        t11_error += error
        t11_printed += printed
        print(f"{event:18s} {group:9s} printed {printed:>9,.0f}  "
              f"error-model {error:>10,.0f}  own-inputs {correct:>10,.0f}  "
              f"correction {correct - printed:>+10,.0f}")
print(f"Table 11 printed EUR {t11_printed:,.0f} | error-model EUR {t11_error:,.0f} | "
      f"own-inputs EUR {t11_correct:,.0f} | correction EUR {t11_correct - t11_printed:+,.0f}")

tables = T10_PRINTED + t11_printed
abstract = v("abstract_stated_reduction")
corrected_savings = T10_PRINTED + t11_correct
print(f"\nSavings: tables EUR {tables:,.0f} | Results text EUR {abstract:,.2f} | "
      f"gap EUR {abstract - tables:,.2f}")
print(f"Net: headline EUR 92,869 | from tables EUR {COSTS - tables:,.0f} | "
      f"from Results-text legs EUR {COSTS - abstract:,.0f} | "
      f"own-inputs EUR {COSTS - corrected_savings:,.0f}")
print(f"Per patient-year: headline EUR {92869 / PATIENT_YEARS:.2f} | "
      f"Results-text legs EUR {(COSTS - abstract) / PATIENT_YEARS:.2f} | "
      f"own-inputs EUR {(COSTS - corrected_savings) / PATIENT_YEARS:.2f}")
for label, sav in [("printed tables", tables), ("own-inputs", corrected_savings)]:
    print(label, "sensitivity net:",
          {f: round(COSTS - sav * f) for f in (1.05, 0.95, 0.8, 0.6)})

# Assertions: headline values must reproduce from staged aggregates alone.
assert PATIENT_YEARS == 138308 == int(v("patient_years_total"))
assert COSTS == 7_849_962 == int(v("total_direct_costs_3y"))
assert tables == 7_757_094 == int(v("tables_savings_sum"))
assert abs((abstract - tables) - 30_671.60) < 0.01
assert abs((t11_correct - t11_printed) - 879_500) < 5
assert abs(t11_error - t11_printed) < 50  # error model reproduces printed Table 11
assert abs((COSTS - corrected_savings) - (-786_632)) < 5
print("OK")
sys.exit(0)
