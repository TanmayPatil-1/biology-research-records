#!/usr/bin/env python3
"""Read-only static checks for the research record index in a Git checkout.

No downloads, dependency installs, or record execution. Use --list for commands.
The file hashes check working files. Tracked names and file modes come from the
Git index. Stage intentional file additions and mode changes before checking.
"""

import argparse
import ast
from collections import Counter
import hashlib
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "MANIFEST.sha256"


def tracked(root):
    raw = subprocess.check_output(["git", "-C", str(root), "ls-files", "-s", "-z"])
    modes = {}
    for entry in raw.decode("utf8").split("\0"):
        if entry:
            meta, name = entry.split("\t", 1)
            mode, _, stage = meta.split()
            if stage != "0":
                raise ValueError(f"Unmerged file {name}")
            modes[name] = mode
    return modes


def records(text):
    s = text.partition("\n## Records\n")[2].split("\n## ", 1)[0]
    names = re.findall(r"^- \*\*\[[^\]]+\]\(([\w.-]+)/?\)\*\*", s, re.M)
    if not names or len(names) != len(set(names)):
        raise ValueError("Missing or repeated folder in the Records section")
    if any(name in {".", ".."} for name in names):
        raise ValueError("Invalid folder name")
    return names


def launchers(root, modes, names, problems):
    found = {
        n.split("/")[0] for n in modes if n.count("/") == 1 and n.endswith("/README.md")
    }
    for n in sorted(found - set(names)):
        problems.append(f"Missing from Records section: {n}")
    for name in names:
        if name not in found:
            problems.append(f"Missing tracked README for {name}")
            continue
        sh, py = name + "/reproduce.sh", name + "/reproduce.py"
        if sh in modes:
            entry, command = sh, "bash reproduce.sh"
        elif py in modes:
            entry, command = py, "python3 reproduce.py"
        else:
            problems.append(f"No top-level entry point in {name}")
            continue
        path = root / entry
        if path.is_symlink() or not path.is_file():
            problems.append(f"Missing file or symbolic link: {entry}")
            continue
        if entry == sh:
            result = subprocess.run(
                ["bash", "--noprofile", "--norc", "-n", str(path)],
                capture_output=True,
                text=True,
                env={},
            )
            if result.returncode:
                problems.append(f"{sh}: {result.stderr.strip()}")
            if modes[entry] != "100755":
                problems.append(f"Not executable in Git: {entry}")
        else:
            try:
                ast.parse(path.read_text(encoding="utf-8-sig"), filename=entry)
            except SyntaxError as err:
                problems.append(f"{py}: {err}")
        yield name, command


def check_manifest(root, modes, problems):
    expected = set(modes) - {MANIFEST}
    seen = set()
    for i, line in enumerate(
        (root / MANIFEST).read_text(encoding="utf8").splitlines(), 1
    ):
        value, _, name = line.partition("  ")
        if (
            name not in expected
            or name in seen
            or not re.fullmatch("[0-9a-f]{64}", value)
        ):
            problems.append(
                f"Unexpected, duplicate or malformed manifest entry on line {i}: {name}"
            )
            continue
        seen.add(name)
        path = root / name
        if path.is_symlink() or not path.is_file():
            problems.append(f"Missing file or symbolic link: {name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != value:
            problems.append(f"Checksum mismatch: {name}")
    problems.extend(f"Not in manifest: {n}" for n in sorted(expected - seen))
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--list",
        action="store_true",
        help="List folders and commands separated by a tab",
    )
    args = parser.parse_args()
    modes = tracked(ROOT)
    names = records((ROOT / "README.md").read_text(encoding="utf8"))
    issues = []
    rows = list(launchers(ROOT, modes, names, issues))
    n = check_manifest(ROOT, modes, issues)
    if args.list:
        for folder, command in rows:
            print(folder, command, sep="\t")
    summary = Counter(cmd for _, cmd in rows)
    print(
        f"{len(names)} records, {summary['bash reproduce.sh']} shell launchers, {summary['python3 reproduce.py']} Python launchers, {n} manifest entries",
        file=sys.stderr,
    )
    for issue in issues:
        print(issue, file=sys.stderr)
    if not issues:
        print("Static checks passed. No analysis was run.", file=sys.stderr)
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
