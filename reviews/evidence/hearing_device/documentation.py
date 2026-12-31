"""Audit local original codebooks and manuals. No network operations."""

import argparse
import csv
from hashlib import sha256
from pathlib import Path
import re
from subprocess import check_output
from lxml import html

HERE = Path(__file__).resolve().parent


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def text(value):
    return " ".join(value.split())


def audit(folder, txt):
    with (HERE.parent / "hearing_quality" / "sources.csv").open() as f:
        pins = {r["file"]: r["sha256"] for r in csv.DictReader(f)}

    def doc(name):
        data = (folder / name).read_bytes()
        require(sha256(data).hexdigest() == pins[name], "source digest " + name)
        return data

    for tag, year in zip("DFJ", [2005, 2009, 2017]):
        codebook = html.fromstring(doc(f"AUX_{tag}.htm"))
        alltext = text(codebook.text_content())
        instrument = "ART" if year == 2017 else "AD226"
        phone = "TDH-49P" if year == 2017 else "TDH-39"
        require(
            all(k in alltext for k in (instrument, phone, "EarTone 3A", "AUAMODE")),
            "instrument labels",
        )
        manual = f"manual{year}.pdf"
        if txt:
            pages = (txt / (manual + ".txt")).read_text().split("\f")
        else:
            doc(manual)
            pages = (
                check_output(["pdftotext", "-layout", str(folder / manual), "-"])
                .decode()
                .split("\f")
            )
        pages = [text(p) for p in pages]
        if year in (2005, 2009):
            pg = 99 if year == 2005 else 101
            require(
                "90 dB HL at 8000 Hz" in pages[pg - 1]
                and "20 dB further" in pages[pg - 1],
                "default plus extension",
            )
            require(
                "Extended range can only be activated in manual mode" in pages[pg + 8],
                "activation",
            )
        else:
            require(
                "approximate audiometer output constraints" in pages[173],
                "approximation",
            )
            for hz in [500, 1000, 2000, 3000, 4000, 6000, 8000]:
                value = "90" if hz == 8000 else "100"
                require(
                    str(hz) + " Hz " + value + " " + value in pages[173], "output table"
                )
        for field in ("AUXU8KR", "AUXU8KL", "AUXR8KR", "AUXR8KL"):
            (head,) = codebook.xpath("//*[@id='" + field + "']")
            section = text(head.getparent().text_content())
            found = re.search(r"(-?\d+) to (\d+) Range of Values (\d+)", section)
            require(found is not None, field + " range")
            yield dict(
                start=year,
                field=field,
                codebook_all_ages_min=found[1],
                codebook_all_ages_max=found[2],
                codebook_all_ages_n=found[3],
                instrument=instrument,
                standard=phone,
                insert="EarTone 3A",
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    p.add_argument(
        "--manual-text",
        type=Path,
        help="Use existing manualYEAR.pdf.txt files. Skips original PDF hash recheck.",
    )
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    out = list(audit(args.inputs, args.manual_text))
    with (args.out / "codebooks.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    kind = "previously extracted manual text" if args.manual_text else "pinned manuals"
    print(
        "PASS pinned codebooks, 12 public variable ranges and relevant instructions from "
        + kind
        + "."
    )
