"""Find numerical screening leads in pinned Annual PDFs. No text is retained."""

from pathlib import Path
import argparse, csv, hashlib, re, subprocess

ROOT = Path(__file__).resolve().parent
MEASURES = {
    "HAVARTH4": r"arthritis",
    "MEDCOST1": r"avoid(?:ed|ing) care|care due to cost|could not (?:afford|see a doctor)",
    "CHCKDNY2": r"chronic kidney|kidney disease",
    "ADDEPEV3": r"depress(?:ion|ive disorder)",
    "CHCCOPD3": r"chronic obstructive|\bCOPD\b",
    "EXERANY2": r"physical(?:ly)? inactiv|no physical activity",
    "GENHLTH": r"high health status|excellent or very good|very good or excellent",
    "MENTHLTH": r"mental distress|poor mental health|mental health was not good",
    "PHYSHLTH": r"physical distress|poor physical health|physical health was not good",
    "_BMI5CAT": r"obes(?:ity|e)",
}
# Include references to money, events and groups outside the population of interest.
MARKER = re.compile(
    r"\b(?:millions?|thousands?)\b|(?<!\w)\d{1,3}(?:,\d{3}){2,}\b|(?<!\w)\d+(?:\.\d+)?[MK]\b|(?<!\w)(?:\d{1,3},\d{3}|\d{6,})(?= (?:U\.S\.|Americans?|adults?|people|residents?|more|fewer|patients?|men|women)\b)",
    re.I,
)


def run(folder, out):
    rows = []
    with (ROOT / "sources.csv").open() as f:
        for src in csv.DictReader(f):
            path = folder / src["name"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != src["sha256"]:
                raise ValueError("source hash " + path.name)
            layers = []
            for mode in ["-raw", "-layout"]:
                text = subprocess.check_output(
                    ["pdftotext", mode, str(path), "-"]
                ).decode("utf8")
                pp = text.rstrip("\f").split("\f")
                if len(pp) != int(src["pages"]):
                    raise ValueError("pagination")
                layers.append(pp)
            for i in range(int(src["review_pages"])):
                text = [" ".join(layer[i].split()) for layer in layers]
                hits = [
                    k
                    for k, v in MEASURES.items()
                    if any(re.search(v, s, re.I) for s in text)
                ]
                counts = [len(MARKER.findall(s)) for s in text]
                rows.append(
                    dict(
                        edition=src["edition"],
                        name=path.name,
                        pdf_page=i + 1,
                        measure_leads=" ".join(hits),
                        percent_sign=int(any("%" in s for s in text)),
                        raw_markers=counts[0],
                        layout_markers=counts[1],
                    )
                )
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(
        len(rows),
        "pages screened. Classify potential counts in context before interpreting.",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    run(a.inputs, a.out)
