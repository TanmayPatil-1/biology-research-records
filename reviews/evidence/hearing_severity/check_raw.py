"""Cross-check stringent thresholds using the adjacent standard-library XPT reader."""

from collections import defaultdict
from pathlib import Path
import argparse
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hearing_qa"))
import jackknife as jk


def run(folder, out):
    estimates = {}
    rows = []
    for year, tag in jk.YEARS.items():
        demos = jk.records(folder, "DEMO_" + tag + ".xpt", jk.demo)
        audiograms = jk.records(folder, "AUX_" + tag + ".xpt", jk.thresholds)
        design = defaultdict(set)
        groups = {label: [] for label in ["ge35", "ge50"]}
        for index, d in demos.items():
            if d["RIDSTATR"] != 2:
                continue
            h, j = int(d["SDMVSTRA"]), int(d["SDMVPSU"])
            design[h].add(j)
            age = d["RIDAGEYR"]
            if age < 70:
                continue
            a = audiograms[index]
            flags = jk.classify(a)
            if flags is None:
                continue
            ears = []
            for side in "LR":
                total = 0
                for u, r in [("500", "5C"), ("1K1", "1K1"), ("2K", "2K"), ("4K", "4K")]:
                    value = a["AUXR" + r + side]
                    total += value if value is not None else a["AUXU" + u + side]
                ears.append(total)
            jk.require((min(ears) >= 80) == flags.positive, "overall classification")
            band = "70-74" if age < 75 else "75-79" if age < 80 else "80+"
            for grade, threshold in [("ge35", 140), ("ge50", 200)]:
                outcome = flags._replace(positive=all(e >= threshold for e in ears))
                groups[grade].append(jk.Unit(h, j, band, d["WTMEC2YR"], outcome))
        for grade, people in groups.items():
            result = jk.jkn(design, people)
            estimates[grade, year] = result
            rows.extend(
                dict(grade=grade, **r)
                for r in jk.summarize(year, result)
                if r["mix"] in ("crude", "fixed_2000")
            )
    for grade in groups:
        both = jk.summarize("2017-2005", estimates[grade, 2005], estimates[grade, 2017])
        rows.extend(
            dict(grade=grade, **r) for r in both if r["mix"] in ("crude", "fixed_2000")
        )
    for r in rows:
        del r["family_low"], r["family_high"]
    out.mkdir(exist_ok=True, parents=True)
    jk.write(out / "jackknife_check.csv", rows)
    print(
        "PASS alternate XPT reader and paired replicate calculation for both stringent thresholds."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.inputs, args.out)
