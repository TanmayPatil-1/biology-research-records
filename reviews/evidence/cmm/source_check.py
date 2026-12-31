"""Check the official text, numeric tables and public tariff references. No external writes."""

from __future__ import annotations
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.request import Request, urlopen
from lxml import html, etree
import openpyxl

ROOT = Path(__file__).resolve().parent
DOI = "10.3390/healthcare10040722"
EVENTS = ["HF", "stroke", "fatal_MI", "nonfatal_MI", "angina", "revascularization"]
TARIFF_CODES = ["F62A", "B70A", "F60C", "F41A", "F72A", "F66A", "F12Z"]
TARIFF_ROLES = EVENTS + ["device"]
SERVICES = [
    "clinic",
    "specialty",
    "work_days",
    "laboratory",
    "urgent",
    "hospital",
    "nursing",
    "home",
]
PERIODS = ["2022", "2023", "2024", "total"]
EFFECTS = ["base", "plus5", "minus5", "minus20", "minus40"]


def read(p):
    with p.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(p, rows):
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def document(cache, name):
    h = html.fromstring(
        (cache / name).read_bytes(), parser=html.HTMLParser(encoding="utf-8")
    )
    for e in h.xpath("//style|//script"):
        e.drop_tree()
    return h


def flat(e):
    return " ".join("".join(e.itertext()).split())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def grid(t):
    return [[flat(c) for c in row.xpath("./th|./td")] for row in t.xpath(".//tr")]


def tables(cache):
    m = document(cache, "mdpi.html")
    p = etree.parse(
        str(cache / "9027851.xml"),
        parser=etree.XMLParser(load_dtd=False, no_network=True, resolve_entities=False),
    ).getroot()
    md = {}
    for t in m.xpath("//table"):
        match = re.search("t([0-9]{3})$", t.xpath("ancestor::*/@id")[-1])
        if match:
            md[int(match.group(1))] = grid(t)
    pmc = {int(t.get("id")[-3:]): grid(t) for t in p.xpath("//table-wrap")}
    require(
        not p.xpath("//supplementary-material|//related-article"),
        "Check supplemental or linked material",
    )
    for i in range(2, 14):
        require(md[i] == pmc[i], f"MDPI / PMC table mismatch {i}")
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(cache / "front.pdf"), "-"], text=True
    )
    for text in (flat(m), flat(p), " ".join(pdf.split())):
        for phrase in [
            "7,787,765.60",
            "138,308",
            "7,849,962",
            "92,869",
            "10% decrease",
            "Data sharing is available upon request",
            "EUR 200 per",
            "EUR 37.47",
            "EUR 0.10",
            "(access date 4 February 2022)",
            "(access date 14 February 2022)",
        ]:
            require(phrase in text, f"Missing methods/results check {phrase}")
    return md


def number(x):
    m = re.search(r"\d[\d,]*(?:\.\d+)?", x)
    if not m:
        raise ValueError(x)
    return ("-" if x.startswith(("−", "-")) else "") + m.group(0).replace(",", "")


def block(prefix, values, periods=PERIODS):
    require(len(values) == len(periods), prefix)
    return {prefix + "_" + label: number(v) for label, v in zip(periods, values)}


def model_inputs(t):
    core = []

    def add(table, item, values, periods=PERIODS):
        require(len(values) == len(periods), item)
        for value, period in zip(values, periods):
            core.append(
                {"table": table, "item": item, "period": period, "value": number(value)}
            )

    for j, item in [
        (4, "D_medication"),
        (7, "all_medication"),
        (9, "all_eligible"),
        (10, "D_eligible"),
        (11, "C_eligible"),
        (12, "uptake_pct"),
        (13, "all_enrolled"),
        (14, "D_enrolled"),
        (15, "C_enrolled"),
    ]:
        add(2, item, t[2][j][1:4], PERIODS[:3])
    add(3, "salary", [t[3][4][1]], ["annual"])
    add(3, "capacity", [t[3][3][1].split("/")[-1]], ["annual"])
    for j, item in [(1, "pharmacists"), (2, "labour"), (3, "training")]:
        add(3, item, t[3][j][-3:], PERIODS[:3])
    for j, item in [(1, "labour_reported"), (2, "medication"), (3, "cost")]:
        add(9, item, t[9][j][-4:])
    for j, item in [(10, "service"), (11, "event"), (12, "events")]:
        add(j, item, t[j][-1][-4:])
    add(13, "net", t[13][1][-5:], EFFECTS)
    add(13, "per_patient", t[13][2][-5:], EFFECTS)
    for source, item, value in [
        ("Results", "text_savings", "7787765.60"),
        ("Abstract", "abstract_savings", "7787765"),
        ("Methods 2.4", "annual_drug", "37.47"),
        ("Methods 2.4", "daily_drug", "0.10"),
        ("Table 3 footnote", "training_rate", "200"),
    ]:
        add(source, item, [value], ["text"])
    events = []
    for j in range(12):
        x = t[5][j + 3][-8:]
        z = t[6][1 + j // 2]
        require(x[-8].replace(".", "").isdigit(), "Table 5 layout")
        require(t[5][j + 3][-9] == ("CVD" if j % 2 else "DMT2 + CVD"), "group")
        if j % 2 == 0:
            require(
                t[5][j + 3][0] == z[0] == t[11][1 + j][0] == t[12][1 + j][0], "event"
            )
        events.append(
            {
                "event": EVENTS[j // 2],
                "group": "C" if j % 2 else "D",
                "T5_incidence_1000": number(x[0]),
                "T5_unadjusted_pct": number(x[2]),
                "T5_adjusted_pct": number(x[3]),
                "T5_absolute": number(x[6]),
                "T6_inpatient": number(z[1]),
                "T6_rehab": number(z[2]),
                "T6_device": number(z[2].split("+")[1]) if "+" in z[2] else "0",
                "T6_total": number(z[3]),
                **block("T8", t[8][1 + j][-5:], EFFECTS),
                **block("T11", t[11][1 + j][-4:]),
                **block("T12", t[12][1 + j][-4:]),
            }
        )
    services = []
    for j, name in enumerate(SERVICES):
        x = t[4][j + 2]
        services.append(
            {
                "service": name,
                "T4_encounters": number(x[1]),
                "T4_avoided": number(x[2]),
                "T4_rate": number(x[3]),
                "T4_price": number(x[4]),
                **block("T7", t[7][j + 1][-5:], EFFECTS),
                **block("T10", t[10][j + 1][-4:]),
            }
        )
    return {"core.csv": core, "events.csv": events, "services.csv": services}


def tariffs(cache):
    # These are candidate numerical correspondences, not event code assignments.
    articles = [
        ("2017_06_56_1235.html", "7.500,00"),
        ("2020_02_22_558.html", "8.210,00"),
        ("2021_02_12_223.html", "8.456,30"),
        ("2022_06_63_919.html", "8.800,00"),
        ("2022_11_133_2016.html", "9.504,00"),
    ]
    bases = []
    for name, expected in articles:
        text = flat(document(cache, name))
        if name.startswith("2017"):
            require(
                "Osnovna vrijednost kojom se množe koeficijenti iz Tablice 3.1" in text
                and "7.500,00 kuna" in text,
                "Article 103(2)",
            )
        else:
            require(
                re.search(
                    r"U članku 103\. stavku 2\..{0,90}" + re.escape(expected), text
                )
                is not None,
                name,
            )
        bases.append(
            {"source": name, "base_HRK": expected.replace(".", "").replace(",", ".")}
        )
    law = grid_of_codes(document(cache, "2019_03_32_680.html"))
    wb = openpyxl.load_workbook(cache / "DTS_22.xlsx", data_only=True, read_only=True)
    table = {
        r[1]: (i, r)
        for i, r in enumerate(wb.active.values, 1)
        if len(r) > 4 and r[1] in TARIFF_CODES
    }
    wb.close()
    rows = []
    for role, code in zip(TARIFF_ROLES, TARIFF_CODES):
        i, row = table[code]
        w = law[code]
        require(
            float(w) == row[3] and round(row[3] * 9504, 2) == round(float(row[4]), 2),
            code,
        )
        rows.append(
            {
                "candidate": role,
                "DTS": code,
                "weight": w,
                "November_2022_row": i,
                "November_2022_HRK": format(row[4], ".2f"),
            }
        )
    return {"bases.csv": bases, "tariffs.csv": rows}


def grid_of_codes(page):
    found = {}
    for tr in page.xpath("//tr[td]"):
        cells = tr.xpath("./td")
        code = flat(cells[0])
        if code in TARIFF_CODES:
            found[code] = flat(cells[2]).replace(",", ".")
    return found


def metadata(cache):
    def data(name):
        return json.loads((cache / (name + ".json")).read_text())

    md = flat(document(cache, "mdpi.html")).lower()
    notes = document(cache, "mdpi_notes.html")
    nr = grid(notes.xpath("//table")[0])
    cross = data("cross")["message"]
    record = data("epmc")["resultList"]["result"][0]
    require(
        record["doi"].lower() == DOI and cross["DOI"].lower() == DOI,
        "publication identity",
    )
    print("Version-note dates", [(x[1][:17], x[2][:19]) for x in nr[1:]])
    print(
        "OpenAlex citation query",
        data("later")["meta"]["count"],
        "Europe PMC CITES",
        data("citing")["hitCount"],
    )
    for n, target in [("10433912", "B67"), ("10509682", "R54")]:
        article = etree.parse(
            str(cache / (n + ".xml")),
            parser=etree.XMLParser(
                load_dtd=False, no_network=True, resolve_entities=False
            ),
        )
        ref = article.xpath("//ref[@id=$ref]", ref=target)
        require(
            ref and "budget impact analysis of pharmacist" in flat(ref[0]).lower(),
            "Check citing article",
        )
        require(
            article.xpath("//xref[@rid=$ref]", ref=target), "Check citation context"
        )
        require(
            not any(
                x in flat(article.getroot())
                for x in ["92,869", "7,787,765", "7,849,962"]
            ),
            "Inspect citing numbers",
        )
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(cache / "ct3.pdf"), "-"], text=True
    )
    require(
        DOI in pdf and not any(x in pdf for x in ["92,869", "7,787,765", "7,849,962"]),
        "Inspect preprint",
    )
    checks = {
        "Title correction search": data("cmmCorr")["hitCount"] != 0,
        "Publisher correction or erratum marker": any(
            s in md for s in ("correction", "erratum")
        ),
        "Crossref update or relation": bool(
            cross.get("relation") or cross.get("update-to") or cross.get("updated-by")
        ),
        "Crossref reverse relationship": data("crossrelations")["message"][
            "total-results"
        ]
        != 0,
        "Europe PMC linked comment or correction": bool(
            record.get("commentCorrectionList")
        ),
        "Europe PMC supplementary record": record.get("hasSuppl") != "N",
        "Europe PMC title/abstract query changed": data("corrections")["hitCount"] != 1,
    }
    for key, value in checks.items():
        if value:
            print("Review required", key)
    return checks


def extract(cache):
    return {**model_inputs(tables(cache)), **tariffs(cache)}


def replay(cache, fetch, out, strict):
    drift = []
    for row in read(ROOT / "sources.csv"):
        name = row["file"]
        p = cache / name
        if fetch:
            request = Request(
                row["url"], headers={"User-Agent": "BudgetModelReproduction/1.0"}
            )
            with urlopen(request, timeout=50) as r:
                p.write_bytes(r.read())
        if hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]:
            drift.append(name)
    if drift:
        print(
            "Changed bytes, inspect before relying on new releases:", ", ".join(drift)
        )
        if strict:
            raise ValueError("Byte mismatch")
    status = metadata(cache)
    out.mkdir(parents=True, exist_ok=False)
    for name, rows in extract(cache).items():
        write(out / name, rows)
        require(
            read(out / name) == read(ROOT / "inputs" / name), f"Data changed {name}"
        )
    print("All numeric tables match the saved extracts.")
    require(not any(status.values()), "Metadata requires manual review.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument(
        "--cache", type=Path, help="Originals with the filenames in sources.csv"
    )
    g.add_argument(
        "--fetch",
        action="store_true",
        help="Read the public URLs into temporary storage.",
    )
    p.add_argument("--out", type=Path, required=True, help="New output directory.")
    p.add_argument(
        "--strict",
        action="store_true",
        help="Stop even for page or metadata byte changes.",
    )
    args = p.parse_args()
    if args.out.exists():
        p.error("Choose a fresh destination.")
    if args.fetch:
        with tempfile.TemporaryDirectory() as tmp:
            replay(Path(tmp), True, args.out, args.strict)
    else:
        replay(args.cache, False, args.out, args.strict)
