"""Regenerate the public source extracts in a separate directory, with a strict byte lock."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import re
import subprocess
import tempfile
import urllib.request
from collections import defaultdict
from pathlib import Path
from urllib.parse import urljoin
from warnings import filterwarnings
from zipfile import ZipFile

from lxml import html
import openpyxl

from audit import (
    ROOT,
    EV,
    CFU,
    CONTROL,
    NOT,
    PA,
    UNRESTRICTED,
    compact,
    ingredients,
    read,
    write,
    outputs,
)

MANIFEST = read(ROOT / "sources.csv")
URLS = {r["file"]: r["url"] for r in MANIFEST}
HEADINGS = {
    "Drugs (and Supplies) Added to the VA National Formulary WITHOUT Prior Authorization": UNRESTRICTED,
    "Drugs (and Supplies) Added to the VA National Formulary WITH Prior Authorization": PA,
    "Drugs (and Supplies) Not Added to the VA National Formulary": NOT,
    "Drugs (and Supplies) Removed from the VA National Formulary": "Removed",
    "Updated Criteria for Use": CFU,
    "Other CFU Revisions:": CFU,
    "Criteria for Use": CFU,
}
VA_FILES = {
    "products": (
        "VAProductNameList202610.xlsx",
        "VA PRODUCT NAMES",
        6,
        [
            "GENERIC",
            "VA_PRODUCT",
            "VA_CLASS",
            "NF_INDICATOR",
            "ITEM_STATUS",
            "PPS Add Date",
            "PPS Delete Date",
        ],
    ),
    "formulary": (
        "VA_National_Formulary_OCT_2026.xlsx",
        "Formulary",
        16,
        ["VA Class", "Restriction", "Generic", "Dosage Form"],
    ),
    "changes": (
        "VA_National_Formulary_Changes_OCT_2026.xlsx",
        "Changes",
        16,
        ["VA Class", "Restriction", "Generic", "Dosage Form"],
    ),
}


def verify(path, r):
    if hashlib.sha256(path.read_bytes()).hexdigest() != r["sha256"]:
        raise ValueError(
            f"Source bytes differ for {path.name}. Current web releases can replace archived URLs. Preserve the original, and inspect changes separately."
        )


def sources(cache, fetch):
    for r in MANIFEST:
        path = cache / r["file"]
        if not path.exists() and fetch:
            req = urllib.request.Request(
                r["url"], headers={"User-Agent": "PublicFormularyMethodsCheck/1.0"}
            )
            with urllib.request.urlopen(req, timeout=70) as response:
                blob = response.read()
            path.write_bytes(blob)
        verify(path, r)


def clean(text):
    return " ".join(str(text or "").split())


def date_value(text):
    if not text:
        return ""
    if isinstance(text, dt.datetime):
        return text.date().isoformat()
    return dt.datetime.strptime(text, "%m/%d/%Y").date().isoformat()


def html_tree(cache, name):
    return html.fromstring((cache / name).read_bytes())


def linked(tree, name):
    return {
        urljoin(URLS[name], x.get("href")): clean(x.text_content())
        for x in tree.xpath("//a[@href]")
    }


def pdf_pages(path):
    result = subprocess.run(
        ["pdftotext", "-layout", str(path), "-"],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    if result.stderr.strip() and not (
        path.name == "nuzolvence.pdf" and "optional content group list" in result.stderr
    ):
        raise ValueError(result.stderr)
    return result.stdout.rstrip("\f").split("\f")


def fda(cache):
    page = html_tree(cache, "fda.html")
    cohort = []
    for tr in page.xpath("//table[1]//tr[td]"):
        number, brand, inn, approval = [
            clean(td.text_content()) for td in tr.xpath("./td")[:4]
        ]
        cohort.append(
            {
                "fda_number": int(number.strip(".")),
                "brand": brand,
                "ingredients": inn,
                "approval": date_value(approval),
            }
        )
    cohort.sort(key=lambda r: r["fda_number"])
    if [r["fda_number"] for r in cohort] != list(range(1, 47)) or len(
        {r["brand"] for r in cohort}
    ) != 46:
        raise ValueError("Unexpected FDA denominator")
    if (
        URLS["emrelis.pdf"] not in linked(page, "fda.html")
        or "telisotuzumab vedotin-tllv) for injection"
        not in clean(pdf_pages(cache / "emrelis.pdf")[0]).lower()
    ):
        raise ValueError("Emrelis label check")
    if URLS["DrugsAtFDA.zip"] not in linked(
        html_tree(cache, "drugs_at_fda.html"), "drugs_at_fda.html"
    ):
        raise ValueError("Missing FDA archive link")
    brands = {compact(r["brand"]): r["brand"] for r in cohort}

    def table(z, name):
        with z.open(name + ".txt") as f:
            yield from csv.DictReader(
                io.TextIOWrapper(f, encoding="latin1"),
                delimiter="\t",
                quoting=csv.QUOTE_NONE,
            )

    with ZipFile(cache / "DrugsAtFDA.zip") as z:
        labels = {
            r["ApplicationDocsURL"].strip().replace("http://", "https://")
            for r in table(z, "ApplicationDocs")
            if r["SubmissionType"].strip() == "ORIG"
        }
        for file, phrase in [
            ("kygevvi.pdf", "powder, for oral solution"),
            ("sephience.pdf", "(sepiapterin) oral powder"),
            ("nuzolvence.pdf", "granules for oral suspension"),
        ]:
            if (
                URLS[file] not in labels
                or phrase not in clean(" ".join(pdf_pages(cache / file))).lower()
            ):
                raise ValueError(f"FDA form check {file}")
        approved = defaultdict(list)
        for r in table(z, "Submissions"):
            if r["SubmissionType"] == "ORIG" and r["SubmissionStatus"] == "AP":
                approved[r["ApplNo"]].append(r["SubmissionStatusDate"][:10])
        rows = []
        for r in table(z, "Products"):
            raw = r["DrugName"]
            brand = brands.get(
                compact(re.sub(r" \((AUTOINJECTOR|COPACKAGED)\)$", "", raw))
            )
            if not brand or r["ApplNo"] not in approved:
                continue
            rows.append(
                {
                    "brand": brand,
                    "application": r["ApplNo"],
                    "product": r["ProductNo"],
                    "drug_name": raw,
                    "active": r["ActiveIngredient"],
                    "form": r["Form"],
                    "strength": r["Strength"],
                    "original_date": min(approved[r["ApplNo"]]),
                }
            )
    return cohort, rows


def tokens(row):
    return [
        a.split()[0].split("-")[0].upper() for a in row["ingredients"].split(" and ")
    ]


def newsletters(cache, cohort):
    links = linked(html_tree(cache, "va.html"), "va.html")
    for name, url in URLS.items():
        if (
            name in ["faq.pdf", "NDC.csv"] or name.endswith("xlsx")
        ) and url not in links:
            raise ValueError(f"VA index link {name}")
    # VA FAQ questions 4 and 5 explain generic and dosage form matching.
    if "specifies only the drugs and dosage forms" not in clean(
        pdf_pages(cache / "faq.pdf")[0]
    ):
        raise ValueError("VA FAQ check")
    archive = {}
    for url, label in links.items():
        if "/Decision_Document/" not in url:
            continue
        try:
            ym = dt.datetime.strptime(label, "%B %Y").strftime("%Y-%m")
        except ValueError:
            if re.search(r"202[56]", label):
                raise
            continue
        if not "2025-01" <= ym <= "2026-10":
            continue
        if ym in archive:
            raise ValueError(f"Duplicate month {ym}")
        archive[ym] = url
    if set(archive.values()) != {
        r["url"] for r in MANIFEST if re.fullmatch(r"20\d{4}\.pdf", r["file"])
    }:
        raise ValueError("Manifest differs from archive")
    issues = []
    hits = []
    for ym, url in sorted(archive.items()):
        name = ym.replace("-", "") + ".pdf"
        if URLS[name] != url:
            raise ValueError("Label/URL mismatch")
        p = cache / name
        pages = pdf_pages(p)
        label = dt.datetime.strptime(ym, "%Y-%m").strftime("%B %Y")
        if label not in clean(pages[0][:1000]):
            raise ValueError(f"PDF label {ym}")
        volume, issue = re.search(
            r"Volume (\d+), Issue (\d+)", clean(pages[0])
        ).groups()
        meta = subprocess.check_output(["pdfinfo", "-isodates", str(p)], text=True)

        def stamp(key):
            return re.search(r"^" + key + r":\s*(\S+)", meta, re.M).group(1)

        issues.append(
            {
                "issue": ym,
                "volume": volume,
                "number": issue,
                "pages": len(pages),
                "created": stamp("CreationDate"),
                "modified": stamp("ModDate"),
            }
        )
        sec = role = ""
        seen = set()
        for pg, page in enumerate(pages, 1):
            for line_no, raw in enumerate(page.splitlines(), 1):
                line = clean(raw)
                if not line:
                    continue
                heading = next((h for h in HEADINGS if line.startswith(h)), None)
                if heading:
                    sec = line
                    role = HEADINGS[heading]
                    seen.add(role)
                    continue
                if line.startswith(
                    (
                        "Drugs (and Supplies)",
                        "Formulary Drugs",
                        "Other Announcements",
                        "Updated documents",
                        "New documents",
                    )
                ):
                    sec = line
                    role = "Other"
                for row in cohort:
                    brand = row["brand"]
                    words = tokens(row)
                    # Restrict a multi-ingredient hit to the whole brand or ALL components.
                    brand_hit = compact(brand) in compact(line)
                    found = [word in line.upper() for word in words]
                    if not brand_hit and not any(found):
                        continue
                    status = role if brand_hit or all(found) else CONTROL
                    if status in ["Other", ""]:
                        raise ValueError(f"Unclassified mention {ym} {brand}")
                    hits.append(
                        {
                            "brand": brand,
                            "issue": ym,
                            "page": pg,
                            "line_in_layout": line_no,
                            "section": sec,
                            "role": status,
                            "excerpt": line,
                        }
                    )
        if not {PA, UNRESTRICTED, NOT} <= seen:
            raise ValueError(f"Missing heading {ym}")
    return issues, hits


def screen(cohort):
    pats = [
        (r["brand"], {s[:7] for s in tokens(r)} | {r["brand"].upper().split()[0][:7]})
        for r in cohort
    ]
    probe = re.compile(
        "|".join(sorted({re.escape(s) for _, parts in pats for s in parts}))
    )

    def find(text):
        if not probe.search(text):
            return []
        return [brand for brand, parts in pats if any(word in text for word in parts)]

    return find


def ndc(cache, cohort):
    find = screen(cohort)
    hits = []
    with (cache / "NDC.csv").open(encoding="latin1", newline="") as f:
        if next(f).strip() != "November 2026" or next(f).strip():
            raise ValueError("NDC issue label")
        for i, r in enumerate(csv.DictReader(f), 4):
            text = " ".join(
                r[k]
                for k in (
                    "GENERIC_NAME",
                    "VA_PRODUCT_NAME",
                    "TRADE_NAME",
                    "VA_PRINT_NAME",
                )
            ).upper()
            for brand in find(text):
                hits.append(
                    {
                        "brand": brand,
                        "record": i,
                        "ndc": r["NDC_NUMBER"],
                        "trade": r["TRADE_NAME"],
                        "generic": r["GENERIC_NAME"],
                        "description": r["VA_PRODUCT_NAME"],
                        "form": r["DOSAGE_FORM"],
                        "nf": r["NATIONAL_FORMULARY_INDICATOR"],
                        "code_inactivated": r["NDC_INACTIVATION_DATE"],
                        "product_inactivated": r["PRODUCT_INACTIVATION_DATE"],
                    }
                )
    return hits


def xlsx(cache, cohort):
    # Wide candidate net. Final match is always exact on generic and form group.
    find = screen(cohort)
    hits = []
    books = []
    for kind, (name, sheet, header, fields) in VA_FILES.items():
        filterwarnings(
            "ignore",
            message="Cannot parse header or footer.*",
            category=UserWarning,
            module="openpyxl.worksheet.header_footer",
        )
        book = openpyxl.load_workbook(cache / name, read_only=True, data_only=True)
        ws = book[sheet]
        books.append(
            {
                "workbook": kind,
                "file": name,
                "sheet": sheet,
                "header_row": header,
                "max_row": ws.max_row,
                "modified": book.properties.modified.isoformat(),
            }
        )
        for i, values in enumerate(
            ws.iter_rows(max_col=len(fields), values_only=True), 1
        ):
            if i == header and list(map(clean, values)) != fields:
                raise ValueError(f"{name} schema")
            if i <= header:
                continue
            if kind == "products":
                generic, description, cls, nf, status, add, delete = values
                restriction = ""
            else:
                cls, restriction, generic, description = (
                    values  # zero-based Generic column 2
                )
                nf = status = add = delete = ""
            text = (clean(generic) + " " + clean(description)).upper()
            for brand in find(text):
                hits.append(
                    {
                        "brand": brand,
                        "workbook": kind,
                        "row": i,
                        "generic": clean(generic),
                        "description": clean(description),
                        "class": clean(cls),
                        "nf": clean(nf),
                        "status": clean(status),
                        "add": date_value(add),
                        "delete": date_value(delete),
                        "restriction": clean(restriction),
                    }
                )
        book.close()
    return books, hits


def run(cache, fetch, out):
    sources(cache, fetch)
    cohort, products = fda(cache)
    issues, hits = newsletters(cache, cohort)
    books, rows = xlsx(cache, cohort)
    extracts = {
        "fda_novel.csv": cohort,
        "fda_products.csv": products,
        "issues.csv": issues,
        "newsletter_lines.csv": hits,
        "va_candidates.csv": rows,
        "workbooks.csv": books,
        "ndc_candidates.csv": ndc(cache, cohort),
    }
    out.mkdir(exist_ok=False, parents=True)
    for filename, records in extracts.items():
        write(out / "evidence" / filename, records)
        if read(out / "evidence" / filename) != read(EV / filename):
            raise ValueError(f"Extract mismatch in {filename}")
    # Only after extracting source evidence do we use the comparison file.
    write(out / "evidence" / "muse_reference.csv", read(EV / "muse_reference.csv"))
    for name, data in outputs(out / "evidence").items():
        write(out / name, data)
        if read(out / name) != read(ROOT / name):
            raise ValueError(f"Output mismatch in {name}")
    print("Source hashes, extracted evidence and derived tables verified.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument(
        "--cache",
        type=Path,
        help="Read complete files with exactly the manifest names.",
    )
    g.add_argument(
        "--fetch",
        action="store_true",
        help="GET all official files to temporary storage.",
    )
    p.add_argument(
        "--out", type=Path, required=True, help="New directory for regenerated tables."
    )
    args = p.parse_args()
    if args.out.exists():
        p.error("Use a new output directory.")
    if args.fetch:
        with tempfile.TemporaryDirectory() as tmp:
            run(Path(tmp), True, args.out)
    else:
        run(args.cache, False, args.out)


if __name__ == "__main__":
    main()
