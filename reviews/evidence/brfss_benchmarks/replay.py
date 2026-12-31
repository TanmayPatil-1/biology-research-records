"""Download only on --fetch. Replay the survey, table and count checks outside this checkout."""

from pathlib import Path
import csv, sys, subprocess, hashlib, shutil, tempfile, argparse, os
from urllib.request import urlopen
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent


def table(name):
    with (ROOT / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def inputs():
    specs = {}

    def add(name, r, archive=""):
        value = (r["url"], int(r[archive + "bytes"]), r[archive + "sha256"])
        require(name not in specs or specs[name] == value, name)
        specs[name] = value

    for r in table("brfss/sources.csv"):
        add(r["year"] + ".zip", r, "archive_")
    for r in table("brfss_denominator/sources.csv"):
        if r["name"] in ["2020.zip", "sc-est2024-alldata6.csv", "r2021.pdf"]:
            add(r["name"], r)
    for r in table("brfss_ahr/sources.csv"):
        if r["filename"] in ("data24.csv", "data25.csv", "data26.csv"):
            add(r["filename"], r)
    for r in table("brfss_earlier/sources.csv") + table("brfss_pairs/reports.csv"):
        if r["role"] == "csv":
            add("data" + r["edition"][2:] + ".csv", r)
        if r["role"] == "pdf":
            add("r" + r["edition"] + ".pdf", r)
    require(len(specs) == 15, "source count")
    return specs


def require(cond, label):
    if not cond:
        raise ValueError(label)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def get_inputs(cache, fetch):
    for name, (url, size, sha) in inputs().items():
        path = cache / name
        require(
            path.name == name
            and urlsplit(url).scheme == "https"
            and urlsplit(url).hostname
            in {"www.cdc.gov", "www2.census.gov", "assets.americashealthrankings.org"},
            "source",
        )
        if fetch and not path.exists():
            print("Fetching", name, flush=True)
            with tempfile.TemporaryDirectory(dir=cache) as td:
                partial = Path(td) / name
                with urlopen(url, timeout=180) as src, partial.open("xb") as dest:
                    while block := src.read(1024 * 1024):
                        if dest.tell() + len(block) > size:
                            raise RuntimeError("size changed " + name)
                        dest.write(block)
                require(
                    partial.stat().st_size == size and digest(partial) == sha,
                    "source changed " + name,
                )
                os.link(partial, path)
        require(path.stat().st_size == size and digest(path) == sha, name)
    print("Verified", len(inputs()), "source checksums and lengths.", flush=True)


def run(folder, script, *args):
    subprocess.run(
        [sys.executable, "-B", str(ROOT / folder / script), *map(str, args)], check=True
    )


def check(folder, dest, files):
    for file in files.split():
        f = file + ".csv"
        require(
            digest(ROOT / folder / f) == digest(dest / f),
            "different " + folder + "/" + f,
        )
    print("Matched", folder, files, flush=True)


def earlier_text(pdf, dest):
    """Extract the two previously selected 2021 percentage and count pairs by page."""
    import re

    pages = (
        subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"])
        .decode("utf-8")
        .split("\f")
    )
    out = []
    for item, title, number in [
        ("cost", "Avoided care due to cost", 20),
        ("distress", "Frequent mental distress", 32),
    ]:
        body = " ".join(pages[number - 1].split())
        require(title.lower() in body.lower(), "2021 title")
        (point,) = re.findall(r"decreased \d+% from [\d.]+% to (\d+\.\d)%", body)
        year, adverb, count = re.search(
            r"(2020), (?:equaling|affecting) (nearly|approximately) (\d+\.\d) million adults",
            body,
        ).groups()
        printed = re.search(r"(\d+) ANNUAL REPORT www", body).group(1)
        out.append([item, title, 2021, year, number, printed, adverb, point, count])
    with dest.open("x", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            "item description report_year survey_year pdf_page printed_page phrase percent millions".split()
        )
        w.writerows(out)


def replay(cache, scratch):
    current = scratch / "recent"
    earlier = scratch / "earlier"
    pairs = scratch / "pairs"
    first = scratch / "first"
    run("brfss_holdout", "extract.py", cache, cache, current)
    run("brfss_holdout", "score.py", current)
    check("brfss_holdout", current, "predictions scores benchmarks discrepancies")
    run("brfss_earlier", "predict.py", cache, earlier)
    run("brfss_earlier", "gather.py", cache, earlier, "--check-pdf")
    check("brfss_earlier", earlier, "estimates local outcomes discrepancies coverage")
    run("brfss_pairs", "read.py", cache, cache, pairs)
    # audit.py reads the saved frames, so verify that the fresh source frames are identical first.
    check("brfss_pairs", pairs, "frames locator")
    run("brfss_pairs", "audit.py", pairs)
    check("brfss_pairs", pairs, "comparison summary")
    first.mkdir()
    earlier_text(cache / "r2021.pdf", first / "pairs.csv")
    run("brfss_denominator", "aggregate.py", cache, first / "jurisdictions.csv")
    run("brfss_denominator", "summarize.py", first / "jurisdictions.csv", first)
    check("brfss_denominator", first, "jurisdictions frames pairs bounds alternatives")
    run("brfss_benchmarks", "combine.py", scratch / "combined")
    check("brfss_benchmarks", scratch / "combined", "headlines fit benchmarks")
    for name in (
        "brfss_holdout",
        "brfss_earlier",
        "brfss_pairs",
        "brfss_denominator",
        "brfss_qa",
        "brfss_benchmarks",
    ):
        run(name, "verify.py")
    print(
        "PASS 21 data and summary tables from six survey years, five Annual CSVs, three Annual PDFs and a Census file."
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cache", type=Path)
    ap.add_argument(
        "scratch",
        type=Path,
        help="New path for aggregate outputs, outside the checkout",
    )
    ap.add_argument(
        "--fetch", action="store_true", help="Download missing pinned public files"
    )
    args = ap.parse_args()
    if not __debug__:
        raise RuntimeError("Do not use -O")
    if not shutil.which("pdftotext"):
        raise RuntimeError("Requires Poppler pdftotext")
    cache = args.cache.resolve()
    scratch = args.scratch.resolve()
    # The repository or unpacked review folder contains the source code only.
    forbidden = (
        ROOT.parent.parent
        if ROOT.name == "evidence" and ROOT.parent.name == "reviews"
        else ROOT
    )
    for p in [cache, scratch]:
        require(
            not p.is_relative_to(forbidden),
            "use scratch space outside the analysis folder",
        )
    if scratch.exists():
        raise FileExistsError("Use a new destination")
    cache.mkdir(exist_ok=True, parents=True)
    get_inputs(cache, args.fetch)
    scratch.mkdir(exist_ok=False, parents=True)
    replay(cache, scratch)
