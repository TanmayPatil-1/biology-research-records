"""Replay report anchors and estimate national denominators. Keep only aggregate rows."""

from pathlib import Path
import csv, hashlib, sys, subprocess, argparse, re
from collections import Counter
import pandas as pd
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "brfss_earlier"))
from predict import load
from extract import require, pin, read, US, EXTRA, outcome, save

CENSUS_SHA = "0e82431e3869554aff9541fcf00c22a8defc2af3c66fb0ec6bae094f23749230"


def pages(directory, figures):
    result = []
    for src in read(HERE / "reports.csv"):
        y = src["edition"]
        f = directory / f"r{y}.pdf"
        pin(f, src["sha256"])
        pages = (
            subprocess.check_output(["pdftotext", "-layout", str(f), "-"])
            .decode("utf8")
            .rstrip("\f")
            .split("\f")
        )
        pages = [" ".join(p.split()) for p in pages]
        # This broad locator is for manual review. It includes unrelated mentions.
        for i, page in enumerate(pages, 1):
            if re.search(r"\bmillion|\bthousand adults|\b\d+[.]?\d* ?M\b", page, re.I):
                result.append(dict(edition=y, pdf_page=i))
        if y == "2023":
            for r in figures:
                require(
                    r["printed_percentage"] + "%" in pages[int(r["page_rate"]) - 1], r
                )
                i = int(r["page_count"]) - 1
                require(r["printed_million"] + " million" in pages[i], r)
                require("2022" in pages[i] or "2022" in pages[i - 1], r)
                require(
                    r["measure"].lower()
                    in " ".join(pages[max(0, i - 1) : i + 1]).lower()
                    or r["field"] in {"CHCKDNY2", "CHCCOPD3"},
                    r,
                )
    return result


def census(folder):
    path = folder / "sc-est2024-alldata6.csv"
    pin(path, CENSUS_SHA)
    d = pd.read_csv(path, encoding="latin1")
    d = d[
        (d.SUMLEV == 40)
        & d.STATE.isin(US)
        & (d.SEX == 0)
        & (d.ORIGIN == 0)
        & d.RACE.between(1, 6)
        & d.AGE.between(18, 85)
    ]
    require(
        len(d) == 51 * 6 * 68 and not d.duplicated(["STATE", "RACE", "AGE"]).any(),
        "census keys",
    )
    require(d.POPESTIMATE2024.sum() == 266978268, "reference control")
    return d.POPESTIMATE2022.sum()


def raw(folder, figures):
    data = load(folder, 2022)
    w = data._LLCPWT.to_numpy() / 1e6
    code = data._STATE.to_numpy(dtype=int)
    n = census(folder)
    base = set(US)
    all_codes = base | set(EXTRA)
    frames = {
        "all": all_codes,
        "state_dc": base,
        "states": base - {11},
        "no_dc": all_codes - {11},
        "no_gu": all_codes - {66},
        "no_pr": all_codes - {72},
        "no_vi": all_codes - {78},
    }
    records = []
    for r in figures:
        field = r["field"]
        valid, hit = outcome(data, field)
        for name, geo in frames.items():
            ok = np.isin(code, sorted(geo))
            respondent = w[ok].sum()
            included = w[ok & valid].sum()
            cases = w[ok & hit].sum()
            records.append(
                dict(
                    field=field,
                    frame=name,
                    jurisdictions=len(geo),
                    respondents=int(ok.sum()),
                    valid=int((ok & valid).sum()),
                    positive=int((ok & hit).sum()),
                    respondent_m=f"{respondent:.9f}",
                    valid_m=f"{included:.9f}",
                    event_m=f"{cases:.9f}",
                    percent=f"{100*cases/included:.9f}",
                    census_2022_adults=int(n),
                )
            )
    return records


def main(archives, reports, dest):
    figures = read(HERE / "figures.csv")
    candidates = pages(reports, figures)
    result = raw(archives, figures)
    dest.mkdir(exist_ok=True, parents=True)
    save(dest / "locator.csv", candidates, list(candidates[0]))
    save(dest / "frames.csv", result, list(result[0]))
    print(
        "Verified two report files and six paired anchors.",
        len(candidates),
        "pages to inspect and",
        len(result),
        "aggregate cells.",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for arg in ["raw", "reports", "dest"]:
        p.add_argument(arg, type=Path)
    a = p.parse_args()
    main(a.raw, a.reports, a.dest)
