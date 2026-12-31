"""Offline check without pandas. Optionally check the exact pinned record and shell behavior."""

import argparse, csv, json, math, os, subprocess, tempfile
from pathlib import Path
from replay import ROOT, RECORD, copy_record, patch


def rows(f):
    return list(csv.DictReader((ROOT / f).open()))


def tbl(f):
    return rows("age_results/" + f + ".csv")


def eq(x, y):
    assert math.isclose(float(x), float(y), abs_tol=1e-8, rel_tol=1e-9), (x, y)


def summarize(r):
    d = tbl("cells")
    z = tbl("reference")
    ref = [float(t["weight"]) for t in z]
    eq(sum(ref), 1)
    ann = {}
    for a in tbl("annual"):
        key = (a["pair"], a["year"], a["measure"], a["scheme"])
        assert key not in ann
        ann[key] = a
        taken = [x for x in d if all(x[k] == a[k] for k in ("pair", "year", "measure"))]
        if key[:3] == ("2024-2025", "2024", "obesity"):
            c = [x for x in taken if x["common"] == "1"]
            T = sum(float(x["population"]) for x in c)
            for x in c:
                eq(float(x["population"]) / T, ref[int(x["age"]) - 1])
        for name in ["available", "common"]:
            s = [x for x in taken if name == "available" or x["common"] == "1"]
            groups = {
                "crude": [[1, 2, 3, 4, 5, 6]],
                "fixed6": [[i] for i in range(1, 7)],
                "fixed3": [[1, 2, 3], [4, 5], [6]],
            }[a["scheme"]]
            expected = 0
            for ages in groups:
                q = [x for x in s if int(x["age"]) in ages]
                assert q and all(
                    0
                    <= float(x["positive"])
                    <= float(x["denominator"])
                    <= float(x["population"]) + 0.001
                    for x in q
                )
                p = sum(float(x["positive"]) for x in q) / sum(
                    float(x["denominator"]) for x in q
                )
                expected += 100 * p * sum(ref[i - 1] for i in ages)
            eq(expected, a[name])
        cov = (
            float(a["v_available"]) + float(a["v_common"]) - float(a["v_contrast"])
        ) / 2
        assert cov**2 <= float(a["v_available"]) * float(a["v_common"]) + 1e-12
    assert len(ann) == 90 and len(r) == 45 and len(d) == 300
    for b in r:
        x, y = [
            ann[b["pair"], yr, b["measure"], b["scheme"]] for yr in b["pair"].split("-")
        ]
        for k in ("available", "common", "contrast"):
            if k == "contrast":
                value = float(b["available_pp"]) - float(b["common_pp"])
            else:
                value = float(y[k]) - float(x[k])
            eq(value, b[k + "_pp"])
            se = math.sqrt(float(x["v_" + k]) + float(y["v_" + k]))
            eq(se, b[k + "_se"])
            eq(value - 1.96 * se, b[k + "_lo"])
            eq(value + 1.96 * se, b[k + "_hi"])
            assert se <= float(b[k + "_singleton_se"]) + 1e-8
            if k == "contrast":
                eq(
                    float(b[k + "_singleton_se"]) ** 2,
                    float(x["v_contrast_sensitivity"])
                    + float(y["v_contrast_sensitivity"]),
                )
        p, q = map(float, (b["available_pp"], b["common_pp"]))
        assert b["sign_flip_005"] == str(p * q < 0 and min(abs(p), abs(q)) > 0.05)
    assert all(
        x["sign_flip_005"] == "False"
        for x in r
        if x["pair"] != "2024-2025" and x["scheme"] == "fixed6"
    )
    for k, n in [("fixed6", 2), ("fixed3", 2), ("crude", 3)]:
        assert (
            len(
                [
                    x
                    for x in r
                    if x["pair"] == "2024-2025"
                    and x["scheme"] == k
                    and x["sign_flip_005"] == "True"
                ]
            )
            == n
        )
    assert [(x["year"], x["absent"]) for x in tbl("coverage")] == [
        ("2018", ""),
        ("2019", "34"),
        ("2020", ""),
        ("2024", "47"),
        ("2025", "6 28 32"),
    ]
    print(
        "PASS 300 age cells, 90 annual estimates, 45 paired comparisons and interval arithmetic"
    )


def shelltest(repo):
    orig = repo / RECORD
    census = list(csv.DictReader((orig / "results/design_ses_2024_2025.csv").open()))
    for b in tbl("comparisons"):
        if (
            b["scheme"] != "crude"
            or b["pair"] != "2024-2025"
            or b["measure"] == "diabetes_inclusive"
        ):
            continue
        old = next(z for z in census if z["indicator"] == b["measure"])
        for col, target in [
            ("naive_trend", "available_pp"),
            ("balanced_trend", "common_pp"),
            ("trend_artifact", "contrast_pp"),
            ("se_naive", "available_se"),
            ("se_balanced", "common_se"),
            ("se_artifact", "contrast_se"),
        ]:
            eq(b[target], old[col])
    print(
        "PASS four 2024–25 crude outcome comparisons with the original record, including all standard errors"
    )
    raw = list(csv.DictReader((orig / "results/episodes_2021_2025.csv").open()))
    ch = {(r["episode"], r["indicator"]) for r in rows("flag_changes.csv")}
    assert len(ch) == 4
    assert ch == {
        (r["episode"], r["indicator"])
        for r in raw
        if r["sign_flip_any"] == "True"
        and not r["naive_trend"]
        and not r["balanced_trend"]
    }
    meta = json.loads((orig / "results/meta.json").read_text())
    for y in range(2021, 2025):
        subset = [
            r
            for r in raw
            if r["episode"] == f"{y}->{y+1}"
            and r["naive_trend"]
            and r["balanced_trend"]
        ]
        for field, cut in [("n_sign_flips_any", 0), ("n_sign_flips", 0.05)]:
            n = sum(
                float(r["naive_trend"]) * float(r["balanced_trend"]) < 0
                and min(abs(float(r[k])) for k in ("naive_trend", "balanced_trend"))
                > cut
                for r in subset
            )
            assert n == meta[f"episode_{y}_{y+1}"][field]
    print(
        "PASS the four undefined rows and both definitions of reversal in all four episodes"
    )
    # Empty file fixtures exercise the guard only. Stop before any analysis runs.
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work).resolve()
        stub = tmp / "python3"
        stub.write_text("#!/bin/sh\nexit 77\n")
        stub.chmod(0o700)
        found = []
        for tag, suffixes, external in [
            ("upper", [".XPT"] * 5, False),
            ("lower", [".xpt"] * 5, False),
            ("mixed", [".XPT", ".xpt"] * 2 + [".xpt"], False),
            ("separate", [".XPT", ".xpt"] * 2 + [".XPT"], True),
            ("incomplete", [".XPT", ".xpt"], False),
            ("trailing", [".XPT "] * 5, False),
            ("empty", [], False),
        ]:
            results = []
            for revision in [0, 1]:
                wd = tmp / f"{tag}{revision}"
                copy_record(orig, wd)
                if revision:
                    patch(wd)
                inp = wd / ("data folder" if external else "scratch")
                inp.mkdir()
                for y, suffix in enumerate(suffixes, 2021):
                    (inp / f"LLCP{y}{suffix}").touch()
                env = dict(os.environ)
                env.pop("BRFSS_SCRATCH", None)
                env["PATH"] = str(tmp) + os.pathsep + env["PATH"]
                if external:
                    env["BRFSS_SCRATCH"] = str(inp)
                p = subprocess.run(
                    ["/bin/sh", "reproduce.sh"], cwd=wd, env=env, capture_output=True
                )
                results.append(p.returncode)
            if (
                tag in ("upper", "lower")
                and (
                    tmp
                    / f"{tag}0"
                    / "scratch"
                    / ("LLCP2021.xpt" if tag == "upper" else "LLCP2021.XPT")
                ).exists()
            ):
                print("SKIP old case-sensitive behavior on this filesystem", tag)
            else:
                assert results[0] == (77 if tag in ("mixed", "incomplete") else 2), (
                    tag,
                    results,
                )
            assert results[1] == (
                77 if tag in ("upper", "lower", "mixed", "separate") else 2
            ), (tag, results)
            found.append(f"{tag} {results[0]}->{results[1]}")
        print(
            "PASS preflight, 2 stops and 77 reaches the Python stub:", ", ".join(found)
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path)
    a = ap.parse_args()
    assert len(rows("receipt.csv")) == 6 and len(rows("original_receipt.csv")) == 6
    assert len(rows("flag_changes.csv")) == 4
    assert all(r["member_repr"].endswith(".XPT '") for r in rows("sources.csv"))
    summarize(tbl("comparisons"))
    if a.repo:
        shelltest(a.repo.resolve())
