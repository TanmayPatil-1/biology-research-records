"""Offline checks of the static annotations. Only reads files, never runs a launcher."""

import argparse
import hashlib
import re
from collections import Counter
from pathlib import Path

import figures

BASE = Path(__file__).resolve().parent
EXPECTED = dict(fetch=122, staged=1, table=17, check=5, figure=2, setup=2)
CALL = re.compile(
    r"urlopen\(|urlretrieve\(|\b(?:requests|s|S)\.get\(|\bcurl\b|read_csv\(url"
)


def verify_paths(repo):
    rows = figures.read(BASE / "paths.csv")
    folders = [r["record"] for r in rows]
    counts = Counter(r["path"] for r in rows)
    figures.require(folders == sorted(set(folders)), "record order or duplicate")
    figures.require(counts == EXPECTED, "path counts")
    figures.require(
        all(re.fullmatch("[0-9a-f]{64}", r["sha256_pair"]) for r in rows), "bad digest"
    )
    print("Static annotations", len(folders), dict(sorted(counts.items())))
    if repo is None:
        return
    files = sorted(repo.glob("*/reproduce.sh"))
    figures.require(
        folders == [p.parent.name for p in files], "shell inventory differs"
    )
    for p, r in zip(files, rows):
        q = p.parent / r["evidence_file"]
        dig = hashlib.sha256(p.read_bytes() + b"\0" + q.read_bytes()).hexdigest()
        label = p.parent.name
        figures.require(dig == r["sha256_pair"], label + " input changed")
        shell = p.read_text(encoding="utf-8").splitlines()
        line = shell[int(r["launcher_line"]) - 1].strip()
        cited = (
            q.read_text(encoding="utf-8")
            .splitlines()[int(r["evidence_line"]) - 1]
            .strip()
        )
        figures.require(
            line and cited and not line.startswith("#"), label + " reference"
        )
        if r["path"] == "fetch":
            figures.require(
                CALL.search(cited) and not cited.startswith("#"), label + " call"
            )
        elif r["path"] == "setup":
            body = [s.strip() for s in shell if s.strip() and not s.startswith("#")]
            figures.require(
                len(body) == 4
                and body[2] == "python3 -m pip install -r requirements.txt"
                and body[3].startswith("echo "),
                label + " setup",
            )
        elif r["path"] == "figure":
            figures.require(
                "assert s[" in line
                and "assert rows" in shell[11]
                and "figure-data.csv" in cited,
                label + " figure",
            )
    print(
        "Matched 149 file pairs and line references, including 122 retrieval markers."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, help="Pinned local checkout, optional")
    args = parser.parse_args()
    verify_paths(args.repo)
    figures.verify(args.repo)
