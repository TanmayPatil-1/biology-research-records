"""Read only public NHANES files and published XML. Output aggregate sufficient statistics.

Usage: python extract.py --refresh --out DIR  (or --inputs RAW_SOURCE_DIR)
No participant, stratum or PSU records are written. Keep identifiers as join keys only.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
YEARS = [1999, 2001, 2003, 2005, 2009, 2011, 2015, 2017]
EXT = 2020  # separate overlapping 2017–March 2020 release
PTA = ("500", "1K1", "2K", "4K")
ALL = PTA + ("3K", "6K", "8K")
T3 = {"age20": 6, "age30": 8, "age40": 10, "age50": 12, "age60": 14, "age70": 16,
      "age80": 18, "men": 21, "women": 23, "hispanic": 26, "white": 28, "black": 30,
      "other": 32, "below_hs": 35, "hs": 37, "college": 39, "pir_low": 42,
      "pir_mid": 44, "pir_high": 46, "pir_missing": 48, "off_no": 51, "off_yes": 53,
      "work_no": 56, "work_yes": 58, "work_missing": 60}
GRADE = ["unilateral", "mild", "moderate", "ge50"]


def require(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def save(out, name, rows):
    with (out / name).open("w", newline="", encoding="utf8") as handle:
        w = csv.DictWriter(handle, fieldnames=rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def accessor(inputs):
    with (BASE / "sources.csv").open() as f:
        spec = {r["file"]: r for r in csv.DictReader(f) if r["category"] == "replay"}

    def raw(name):
        rec = spec[name]
        if inputs is not None:
            block = (inputs / name).read_bytes()
        else:
            require(rec["url"].startswith(("https://wwwn.cdc.gov/",
                                           "https://pmc-oa-opendata.s3.amazonaws.com/")), "source")
            for attempt in range(3):
                try:
                    with urlopen(Request(rec["url"], headers={"User-Agent": "PublicSurveyAudit/1.0"}),
                                 timeout=40) as response:
                        block = response.read()
                    break
                except OSError:
                    if attempt == 2:
                        raise
        require(hashlib.sha256(block).hexdigest() == rec["sha256"], f"source changed: {name}")
        return block

    return raw


def parse_paper(blob):
    doc = ET.fromstring(blob)
    flat = lambda el: " ".join("".join(el.itertext()).split())
    tables = {t.findtext("label"): [[flat(x) for x in r] for r in t.iter("tr")]
              for t in doc.iter("table-wrap")}
    t, u = tables["Table 3"], tables["Table 4"]
    rows = []

    def add(code, year, n, cases, cell, p):
        values = re.findall(r"[0-9]+(?:\.[0-9]+)?", cell)
        require(len(values) == 3, f"paper cell {code} {year}")
        rows.append(dict(group=code, start=year, n=n, cases=cases, percent=values[0],
                         low=values[1], high=values[2], p_reported=p.replace(" ", "")))

    for idx, year in enumerate([0] + YEARS):
        if year:
            require(t[0][idx + 1].replace("–", "-") == f"{year}-{year+1}", "year")
        add("all", year, t[2][idx+1], t[3][idx+1], t[4][idx+1], t[4][-1] if not year else "")
        for g, i in T3.items():
            if not year:
                rows.append(dict(group=g, start=0, n=t[i][1], cases="", percent="", low="",
                                 high="", p_reported=t[i][-1].replace(" ", "")))
            elif t[i+1][idx]:
                add(g, year, "", t[i][idx+1], t[i+1][idx], "")
        for j, g in enumerate(GRADE):
            if year:
                require(u[idx*2+2][0].replace("–", "-") == f"{year}-{year+1}", "grade year")
                add(g, year, t[2][idx+1], u[idx*2+2][j+1], u[idx*2+3][j], "")
            else:
                add(g, 0, t[2][1], u[1][j+1], u[2][j+1], u[20][j+1])
    t2 = tables["Table 2"]
    require("70–79" in t2[15][0] and t2[1][1] == "2009–2010", "T2 order")
    context = dict(codes=[int(x) for x in t[1][2:10]],
                   t2_normal_n=int(t2[15][1]), t2_case_n=int(t2[15][2]),
                   t2_pct_age70to79_among_normal=float(t2[16][0].split()[0]),
                   t2_pct_age70to79_among_cases=float(t2[16][1].split()[0]))
    return rows, context


def get_data(y, raw):
    def read(stem):
        if y == EXT:
            name = "P_" + stem
        elif y == 1999:
            name = stem + ("1" if stem == "AUX" else "")
        else:
            name = stem + "_" + chr(65 + (y - 1999)//2)
        return pd.read_sas(io.BytesIO(raw(name+".xpt")), format="xport")

    demo = read("DEMO")
    adults = demo[(demo.RIDSTATR == 2) & (demo.RIDAGEYR >= 20)]
    full_weight = "WTMECPRP" if y == EXT else "WTMEC4YR" if y < 2003 else "WTMEC2YR"
    factor = 4/16 if y < 2003 else 2/16 if y != EXT else 1
    full = adults[full_weight] * factor
    require((full > 0).all(), "exam weights")
    age70 = adults.RIDAGEYR >= 70
    old = y in (2005, 2009, 2017, EXT)
    book = dict(start=y, band="70+" if old else "20-69", full_mec20=full.sum(),
                full_mec70=full[age70].sum(), band_mec=full[age70 == old].sum())
    d = read("AUX").merge(demo, on="SEQN", validate="one_to_one")
    d = d[d.RIDAGEYR >= 20].copy()
    require((d.RIDSTATR == 2).all() and ((d.RIDAGEYR >= 70) == old).all(), "eligibility")
    if y != EXT:
        off = "AUQ230" if y < 2005 else "AUQ231" if y < 2011 else "AUQ370"
        work = "OCQ350" if y < 2005 else "AUQ290" if y < 2011 else "AUQ331" if y == 2015 else "AUQ330"
        q = read("AUQ")
        for key, dest in [(off, "off"), (work, "work")]:
            source = q if key[:3] == "AUQ" else read("OCQ")
            d = d.merge(source[["SEQN", key]], how="left", on="SEQN", validate="one_to_one")
            d[dest] = d[key]
    w = "WTSAU4YR" if y < 2003 else "WTSAU2YR" if y == 2003 else full_weight
    book["weight"] = w
    book["factor"] = factor
    d["weight"] = d[w] * factor
    require(d.SDMVSTRA.notna().all() and d.SDMVPSU.notna().all(), "design")
    return d, book


def cols(freqs):
    return ["AUXU" + x + ear for ear in "RL" for x in freqs]


def domains(d, y):
    age = d.RIDAGEYR
    for i in range(2, 9):
        yield "age" + str(i*10), age // 10 == i
    yield "men", d.RIAGENDR == 1
    yield "women", d.RIAGENDR == 2
    yield "hispanic", d.RIDRETH1.isin([1, 2])
    yield "white", d.RIDRETH1 == 3
    yield "black", d.RIDRETH1 == 4
    yield "other", d.RIDRETH1 == 5
    yield "below_hs", d.DMDEDUC2 < 3
    yield "hs", d.DMDEDUC2 == 3
    # The next two residual codings are forensic matches, not recommended recodes.
    yield "college", d.DMDEDUC2 > 3
    yield "pir_low", d.INDFMPIR <= 1.3
    yield "pir_mid", (d.INDFMPIR > 1.3) & (d.INDFMPIR <= 3.5)
    yield "pir_high", d.INDFMPIR > 3.5
    yield "pir_missing", d.INDFMPIR.isna()
    yield "off_no", d.off != 1
    yield "off_yes", d.off == 1
    yield "work_no", (d.work != 1) & ((y >= 2005) | d.work.notna())
    yield "work_yes", d.work == 1
    yield "work_missing", d.work.isna() & (y < 2005)


def summarize(d, book):
    y = book["start"]
    a = d[cols(ALL)]
    valid = a.ge(-10) & a.le(120)
    require((valid | a.isna() | a.isin([666, 888])).all().all(), "unexpected code")
    seven = valid.all(axis=1)
    four = valid[cols(PTA)].all(axis=1)
    complete = d.AUAEXSTS == 1
    added = four & ~seven
    require((d.loc[four, "weight"] > 0).all(), "weight")
    require((seven == (seven & d[cols(["1K2"])].ge(-10).all(axis=1) &
                       d[cols(["1K2"])].le(120).all(axis=1))).all(), "repeat completeness")
    ears = d[cols(PTA)].to_numpy().reshape(-1, 2, 4).mean(axis=2)
    low, high = ears.min(axis=1), ears.max(axis=1)
    loss = low >= 20
    book.update(adult_audio=len(d), added=int(added.sum()), added_cases=int((loss & added).sum()),
                added_no_response=int((added & a.eq(666).any(axis=1)).sum()),
                added_8k_no_response=int((added & a[cols(["8K"])].eq(666).any(axis=1)).sum()),
                added_exam_complete=int((added & complete).sum()))
    # Design covariance of totals, summed across strata. Keep zero-contribution PSUs.
    cluster, ids = pd.factorize(pd.MultiIndex.from_frame(d[["SDMVSTRA", "SDMVPSU"]]))
    strata = ids.get_level_values(0).to_numpy()
    _, s = np.unique(strata, return_inverse=True)
    m = np.bincount(s)
    require((m >= 2).all(), "singleton stratum")
    book["df"] = len(ids) - len(m)
    rows, scores = [], {}

    def centered(value):
        ps = np.bincount(cluster, weights=value, minlength=len(ids))
        return (ps - (np.bincount(s, weights=ps)/m)[s]) * np.sqrt(m[s]/(m[s]-1))

    def add(label, mask, outcome=loss, w=d.weight):
        if not mask.any():
            return
        use = np.asarray(mask, dtype=bool)
        weights = np.where(use, np.asarray(w), 0.)
        num = np.where(use & np.asarray(outcome), weights, 0.)
        W, Y = weights.sum(), num.sum()
        A, B = centered(weights), centered(num)
        scores[label] = (B - (Y/W) * A) / W
        rows.append(dict(start=y, group=label, n=int(use.sum()), cases=int((use & outcome).sum()),
                         W=W, Y=Y, Vww=A@A, Vwy=A@B, Vyy=B@B))

    add("all", seven)
    add("pta", four)
    add("drop8", valid[cols(ALL[:-1])].all(axis=1))
    add("only666", four & (valid | a.eq(666)).all(axis=1))
    add("exam7", seven & complete)
    add("exam4", four & complete)
    alt = ["500", "1K2", "2K", "4K"]
    repeat = d[cols(alt)]
    ok = repeat.ge(-10).all(axis=1) & repeat.le(120).all(axis=1)
    repeated = repeat.to_numpy().reshape(-1, 2, 4).mean(axis=2).min(axis=1) >= 20
    add("repeat7", seven & ok, repeated)
    add("repeat4", four & ok, repeated)
    for suffix, part in [("70", d.RIDAGEYR.between(70, 79)), ("80", d.RIDAGEYR >= 80),
                         ("men", d.RIAGENDR == 1), ("women", d.RIAGENDR == 2)]:
        if book["band"] == "70+":
            add("selection7_"+suffix, seven & part)
            add("selection4_"+suffix, four & part)
    if y != EXT:
        for k, mask in domains(d, y):
            add(k, seven & mask)
        add("unilateral", seven, (low < 20) & (high >= 35))
        add("mild", seven, (low >= 20) & (low < 35))
        add("moderate", seven, (low >= 35) & (low < 50))
        add("ge50", seven, low >= 50)
        add("strict_age", seven & (d.RIDAGEYR != 70))
        add("two_year", seven, w=(d.WTSAU2YR if y < 2005 else d.WTMEC2YR)/8)
        add("mec_only", seven, w=(d.WTMEC4YR/4 if y < 2003 else d.WTMEC2YR/8))
        add("college_valid", seven & d.DMDEDUC2.isin([4, 5]))
        add("off_no_valid", seven & (d.off == 2))
        add("work_no_valid", seven & d.work.isin([2, 3]))
    book["cov_7_4"] = scores["all"] @ scores["pta"]
    for pair, left, right in [("sex", "men", "women"), ("age", "70", "80")]:
        for rule in ["7", "4"]:
            key = "selection"+rule+"_"
            score = (scores[key+left] - scores[key+right]) if book["band"] == "70+" else None
            book[f"var_{pair}_{rule}"] = "" if score is None else score @ score
            if rule == "7":
                original = score
            else:
                book[f"var_{pair}_delta"] = "" if score is None else (score-original) @ (score-original)
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--refresh", action="store_true")
    src.add_argument("--inputs", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    raw = accessor(args.inputs)
    paper, context = parse_paper(raw("mo.xml"))
    totals, cycles = [], []
    for y in YEARS + [EXT]:
        data, book = get_data(y, raw)
        totals.extend(summarize(data, book))
        cycles.append(book)
    args.out.mkdir(exist_ok=True, parents=True)
    (args.out / "paper_context.json").write_text(json.dumps(context, indent=2) + "\n")
    save(args.out, "paper.csv", paper)
    save(args.out, "cycles.csv", cycles)
    save(args.out, "moments.csv", totals)
    print(f"Verified 29 public data files and the paper. Wrote {len(totals)} aggregate rows.")


if __name__ == "__main__":
    main()
