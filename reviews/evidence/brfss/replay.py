"""One-command BRFSS replay in a fresh scratch directory outside the checkout."""

import argparse, csv, hashlib, json, os, shutil, subprocess, sys, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RECORD = "brfss-missing-state-pooled-trend-artifact"


def digest(f):
    with Path(f).open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


def copy_and_check(src, dest, size, sha):
    h = hashlib.sha256()
    with dest.open("xb") as w:
        while b := src.read(1024 * 1024):
            if w.tell() + len(b) > int(size):
                raise ValueError(f"Unexpected length for {dest.name}")
            w.write(b)
            h.update(b)
        if w.tell() != int(size) or h.hexdigest() != sha:
            raise ValueError(f"Digest or length mismatch for {dest.name}")


def get_annual(row, work, archive_cache=None):
    y = int(row["year"])
    url = row["url"]
    archive = (archive_cache or work) / f"{y}.zip"
    if archive_cache is None:
        with urllib.request.urlopen(url, timeout=180) as r:
            copy_and_check(r, archive, row["archive_bytes"], row["archive_sha256"])
    elif (
        archive.stat().st_size != int(row["archive_bytes"])
        or digest(archive) != row["archive_sha256"]
    ):
        raise ValueError(f"Archive mismatch for {y}")
    out = work / f"LLCP{y}.XPT"
    with zipfile.ZipFile(archive) as z:
        if len(z.infolist()) != 1:
            raise ValueError("Unexpected archive layout")
        member = z.infolist()[0]
        if (
            repr(member.filename) != row["member_repr"]
            or member.filename.strip().upper() != out.name
        ):
            raise ValueError("Unexpected transport member")
        with z.open(member) as src:
            copy_and_check(src, out, row["xpt_bytes"], row["xpt_sha256"])
    print("Verified", y, repr(member.filename), "as", out.name, flush=True)
    return out


def copy_record(source, dest):
    dest.mkdir()
    for line in (ROOT / "record.sha256").read_text().splitlines():
        sha, name = line.split("  ")
        if digest(source / name) != sha:
            raise ValueError("Original record differs at " + name)
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, dest / name)


def patch(dest, original=False):
    subprocess.run(
        ["git", "apply", "--whitespace=error", str(ROOT / "preflight.patch")],
        cwd=dest,
        check=True,
    )
    if not original:
        subprocess.run(
            ["git", "apply", "--whitespace=error", str(ROOT / "valid_signs.patch")],
            cwd=dest,
            check=True,
        )
    subprocess.run(["sh", "-n", "reproduce.sh"], cwd=dest, check=True)


def compare(original, run, receipt):
    results = []
    for line in (ROOT / "record.sha256").read_text().splitlines():
        sha, name = line.split("  ")
        if not name.startswith(("figures/", "results/")):
            continue
        a, b = original / name, run / name
        same = sha == digest(b)
        verdict = "byte-identical" if same else "different"
        if (
            not same
            and a.suffix == ".json"
            and json.loads(a.read_text()) == json.loads(b.read_text())
        ):
            verdict = "equal JSON values"
        if not same and a.name == "episodes_2021_2025.csv":
            delta = []
            with a.open() as f1, b.open() as f2:
                for old, new in zip(
                    csv.DictReader(f1), csv.DictReader(f2), strict=True
                ):
                    if old == new:
                        continue
                    keys = {k for k in old if old[k] != new[k]}
                    if (
                        keys != {"sign_flip_any"}
                        or old["sign_flip_any"] != "True"
                        or new["sign_flip_any"] != "False"
                        or (old["naive_trend"] and old["balanced_trend"])
                    ):
                        raise ValueError("Unexpected row change")
                    delta.append(
                        [
                            old["episode"],
                            old["indicator"],
                            old["sign_flip_any"],
                            new["sign_flip_any"],
                        ]
                    )
            if len(delta) != 4:
                raise ValueError("Expected four missing trend pairs")
            with receipt.with_name("flag_changes.csv").open("w", newline="") as o:
                w = csv.writer(o, lineterminator="\n")
                w.writerow(
                    [
                        "episode",
                        "indicator",
                        "shipped_sign_flip_any",
                        "revised_sign_flip_any",
                    ]
                )
                w.writerows(delta)
            verdict = "four undefined comparisons no longer counted"
        elif not same and a.suffix == ".csv":
            import pandas as pd

            pd.testing.assert_frame_equal(
                pd.read_csv(a), pd.read_csv(b), rtol=1e-11, atol=1e-11
            )
            verdict = "equal to 1e-11 rel/abs"
        if not same and a.suffix == ".png":
            from PIL import Image

            with Image.open(a) as x, Image.open(b) as y:
                v = (
                    x.size == y.size
                    and x.convert("RGBA").tobytes() == y.convert("RGBA").tobytes()
                )
                verdict = "equal pixels" if v else "different pixels"
        results.append([name, sha, digest(b), verdict])
        print(name, verdict, flush=True)
    with receipt.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["artifact", "shipped_sha256", "fresh_sha256", "comparison"])
        w.writerows(results)
    if any(v[-1] == "different" for v in results):
        raise ValueError("Check differences in receipt")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "repo", type=Path, help="Local checkout of the documented repository commit"
    )
    ap.add_argument(
        "work", type=Path, help="New scratch directory outside the checkout"
    )
    ap.add_argument(
        "--archives",
        type=Path,
        help="Existing exact archives named 2021.zip to 2025.zip",
    )
    ap.add_argument(
        "--original",
        action="store_true",
        help="Keep the original Python logic. Expect a metadata discrepancy.",
    )
    args = ap.parse_args()
    work = args.work.resolve()
    repo = args.repo.resolve()
    if work.is_relative_to(repo):
        ap.error("Use a scratch directory outside the checkout")
    work.mkdir(mode=0o700)
    source = repo / RECORD
    dest = work / "run"
    copy_record(source, dest)
    patch(dest, args.original)
    annual = list(csv.DictReader((ROOT / "sources.csv").open()))
    if [int(r["year"]) for r in annual] != list(range(2021, 2026)):
        raise ValueError("Source set changed")
    for r in annual:
        get_annual(r, work, args.archives)
    env = dict(os.environ, BRFSS_SCRATCH=str(work), MPLBACKEND="Agg")
    if (work / "cellcache.pkl").exists():
        raise ValueError("Unexpected cache")
    for key in ("PYTHONOPTIMIZE", "PYTHONPATH"):
        env.pop(key, None)
    # The launcher calls python3. Refuse to silently switch interpreters.
    if not shutil.which("python3") or not os.path.samefile(
        shutil.which("python3"), sys.executable
    ):
        raise RuntimeError("Run this script with python3 on PATH")
    subprocess.run(["sh", "reproduce.sh"], cwd=dest, env=env, check=True)
    compare(source, dest, work / "receipt.csv")


if __name__ == "__main__":
    main()
