#!/usr/bin/env python3
"""Package the analysis outputs into the committed results/ files.

01_pull_openfda.py and 02_analyze.py write their outputs to scratch
outside this package (counts.json, results.json, generics_table.json).
The committed, citable copies live in results/ under different names.
This script performs that rename/convert step so a fresh pull actually
refreshes results/ before make_figures.py reads it:

    <scratch>/counts.json         -> results/api_counts.json   (copy)
    <scratch>/results.json        -> results/summary.json      (copy)
    <scratch>/generics_table.json -> results/table_generics.csv
    <scratch>/results.json        -> results/table_dedupe_levels.csv
    <scratch>/results.json        -> results/table_top_generics.csv

Standard library only. Run from anywhere; scratch is resolved from
$OPENBIOLOGY_SCRATCH / $RECORD_SCRATCH / the system temp directory
(same rule as 01/02) and results/ relative to this file. Note: table_top_generics.csv is the top 25 generics by
numerator products; ties at the cutoff are truncated in the order
02_analyze.py produced them (see README).
"""
import csv
import json
import os
import shutil
import tempfile
from pathlib import Path

# Raw pulls/intermediates live in scratch OUTSIDE this package tree
# (never in code/ or data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH)
# if set, else a named folder in the system temp directory.
# reproduce.sh sets OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes
# it on exit; set it yourself to a folder with room if your temp
# directory is small or full, and the files are then kept for reuse.
SCRATCH = Path(os.environ.get("OPENBIOLOGY_SCRATCH")
               or os.environ.get("RECORD_SCRATCH")
               or Path(tempfile.gettempdir())
               / "pllr-pregnancy-letter-persistence-scratch")
SCRATCH.mkdir(parents=True, exist_ok=True)
RESULTS = Path(__file__).resolve().parent.parent / "results"
RESULTS.mkdir(exist_ok=True)

shutil.copyfile(SCRATCH / "counts.json", RESULTS / "api_counts.json")
shutil.copyfile(SCRATCH / "results.json", RESULTS / "summary.json")

summary = json.loads((SCRATCH / "results.json").read_text())
generics = json.loads((SCRATCH / "generics_table.json").read_text())

with (RESULTS / "table_generics.csv").open("w", newline="") as fh:
    writer = csv.DictWriter(fh, fieldnames=list(generics[0].keys()))
    writer.writeheader()
    writer.writerows(generics)

with (RESULTS / "table_dedupe_levels.csv").open("w", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow(["level", "numerator_eff24",
                     "denominator_all_marketed_nonrep", "floor_share_pct"])
    for level, share in summary["floor_share_pct"].items():
        writer.writerow([level,
                         summary["numerator_eff24_section_phrase"][level],
                         summary["denominator"][level],
                         share])

with (RESULTS / "table_top_generics.csv").open("w", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow(["generic_name", "numerator_products"])
    writer.writerows(summary["top_generics_by_num_products"])

print("wrote results/api_counts.json, results/summary.json, "
      "results/table_generics.csv, results/table_dedupe_levels.csv, "
      "results/table_top_generics.csv")
