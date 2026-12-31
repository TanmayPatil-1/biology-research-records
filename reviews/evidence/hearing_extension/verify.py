"""Offline provenance check. --refresh replays only official metadata checks."""

import argparse
from collections import Counter
import csv
import hashlib
import html
from pathlib import Path
import re
import urllib.request
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def plain(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def text_hash(document):
    stripped = re.sub(
        r"<(script|style|noscript)\b[^>]*>.*?</\1>", " ", document, flags=re.I | re.S
    )
    return digest(plain(stripped).encode("utf-8"))


def rows(document):
    return [
        [plain(td) for td in re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.I | re.S)]
        for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>", document, re.I | re.S)
        if re.search(r"<td\b", row, re.I)
    ]


def check_documents(raw):
    text = {k: plain(v) for k, v in raw.items()}

    def expect(file, *phrases):
        for phrase in phrases:
            require(phrase in text[file], f"Check {file} for {phrase!r}")

    expect(
        "pre.htm",
        "completed in 18 of 30 locations",
        "comparisons or examination of trends between 2017-2018 and 2019-March 2020 data are not possible and should not be conducted",
        "changes have been made to respondent sequence identification numbers and PSU and strata variables have been masked",
        "no appropriate survey weights to make national estimates using 2019-March 2020 data",
    )
    expect(
        "P_AUX.htm",
        "data collected from 2019 to March 2020 were combined with data from the NHANES 2017-2018 cycle",
        "In the 2017-2018 cycle, the software was programmed to require a third signal presentation",
        "modified for the 2019-2020 cycle to eliminate the need for a third presentation when a subject responded consistently to the first two presentations",
    )
    for entry in load("codebooks.csv"):
        exam = entry["audiometry"]
        expect(
            entry["demographics"],
            "RIDAGEYR - Age in years at screening",
            "Individuals 80 and over are topcoded at 80 years of age.",
            "First Published: " + entry["demo_date"] + " Last Revised: NA",
        )
        expect(
            exam,
            "70 years and older",
            "First Published: " + entry["audio_date"] + " Last Revised: NA",
        )
        for ear, side in [("R", "Right"), ("L", "Left")]:
            for tag, hz in [
                ("500", 500),
                ("1K1", 1000),
                ("2K", 2000),
                ("3K", 3000),
                ("4K", 4000),
                ("6K", 6000),
                ("8K", 8000),
            ]:
                key = "AUXU" + tag + ear
                section = (
                    raw[exam].split('id="' + key + '"', 1)[-1].split("</table>", 1)[0]
                )
                require(
                    plain(section).find(f"{key} - {side} threshold @ {hz}Hz (db)") >= 0,
                    key,
                )
                codes = {row[0]: row[1] for row in rows(section)}
                require(
                    codes.get("666") == "No response"
                    and codes.get("888") == "Could not obtain",
                    key,
                )
    expect("cycles.htm", "NHANES 2025-2027", "NHANES 08/2021-08/2023")
    expect("exam21.htm", "August 2021-August 2023 Examination Data")
    expect("var21.htm", "August 2021-August 2023 Examination Variable List")
    expect(
        "exam25.htm",
        "2025-2027 Examination Data",
        "These datasets are not yet released",
    )
    require(not rows(raw["exam25.htm"]), "Inspect new examination tables")
    inventory = load("inventory.csv")
    variables = rows(raw["var21.htm"])
    require(
        not any(
            re.search(r"audiometr|AUX|hear|pure.tone", " ".join(r[:4]), re.I)
            for r in variables
        ),
        "Inspect new examination variables",
    )
    require(
        Counter(r[2] for r in variables)
        == {x["file"]: int(x["variable_rows"]) for x in inventory},
        "Check variable-list counts",
    )
    expected = sorted((x["name"], x["file"] + " Doc") for x in inventory)
    require(
        sorted((r[0], r[1]) for r in rows(raw["exam21.htm"])) == expected,
        "Check 2021-23 examination files",
    )
    all_rows = rows(raw["exam.htm"])
    require(
        sorted((r[0], r[1], r[2]) for r in all_rows if r[0] >= "2021")
        == [("2021-2023", *e) for e in expected],
        "Inspect later releases",
    )
    require(
        sorted(r[2] for r in all_rows if r[0] >= "2017" and r[1] == "Audiometry")
        == ["AUX_J Doc", "P_AUX Doc"],
        "Review audiometry inventory",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="GET CDC documentation and recheck fields in memory",
    )
    args = parser.parse_args()
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        sha, name = line.split("  ", 1)
        require(digest((ROOT / name).read_bytes()) == sha, name)
    sources = load("sources.csv")
    require(
        len({r["id"] for r in sources}) == len(sources) == 11, "Unexpected source count"
    )
    for r in sources:
        url = urlsplit(r["url"])
        require(
            url.scheme == "https"
            and url.netloc in {"wwwn.cdc.gov", "www.cdc.gov"}
            and url.path.endswith((".aspx", ".htm", ".pdf"))
            and re.fullmatch("[0-9a-f]{64}", r["sha256"])
            and (
                not r["id"].endswith(".htm")
                or re.fullmatch("[0-9a-f]{64}", r["text_sha256"])
            )
            and int(r["bytes"]) > 1000,
            r["id"],
        )
    require(
        len(load("codebooks.csv")) == 2
        and sum(int(x["variable_rows"]) for x in load("inventory.csv")) == 92,
        "Metadata count",
    )
    print("PASS package hashes, source receipts and local metadata counts")
    if args.refresh:
        raw = {}
        for r in sources:
            key = r["id"]
            with urllib.request.urlopen(r["url"], timeout=40) as resp:
                data = resp.read(5_000_000)
            require(len(data) < 5_000_000, "Oversize response")
            if digest(data) != r["sha256"]:
                require(key.endswith(".htm"), f"Review changed manual {key}")
                print("Raw HTML changed. Checking text digest and fields for", key)
            if key.endswith(".htm"):
                raw[key] = data.decode("utf-8-sig")
                require(
                    text_hash(raw[key]) == r["text_sha256"],
                    f"Review changed documentation text {key}",
                )
        check_documents(raw)
        print("PASS official guidance, codebook and release-inventory spot checks")
    print("STOP period separation. No participant files or period estimates.")


if __name__ == "__main__":
    main()
