"""Optional independent checks of the XPORT reader and Student t quantiles."""

import argparse
from pathlib import Path

import pandas as pd
from scipy.stats import t
from extract import records, require
from jackknife import YEARS, T, FAMILY_T, thresholds, demo, classify


def main(folder):
    total = zeroes = audited = 0
    for year, letter in YEARS.items():
        for kind, fields in [("DEMO", demo), ("AUX", thresholds)]:
            name = f"{kind}_{letter}.xpt"
            plain = records(folder, name, fields)
            other = pd.read_sas(folder / name, format="xport").set_index(
                "SEQN", verify_integrity=True
            )
            require(set(other.index) == set(plain), "Source identifiers differ")
            discrepancy = 0
            for col in sorted(fields):
                for i, v in other[col].items():
                    expected = None if pd.isna(v) else float(v)
                    if plain[i][col] == 0 and expected == 2.0**-260:
                        discrepancy += 1
                        zeroes += 1
                    else:
                        require(
                            plain[i][col] == expected,
                            "Reader disagreement in " + name + " " + col,
                        )
                    total += 1
            if kind == "AUX":
                for i, vals in other[sorted(fields)].iterrows():
                    comparison = {
                        key: None if pd.isna(v) else v for key, v in vals.items()
                    }
                    require(
                        classify(plain[i]) == classify(comparison),
                        "Classification changed in " + name,
                    )
                    audited += 1
            print(
                name,
                len(plain),
                "identifiers matched,",
                len(plain) * len(fields),
                "fields,",
                discrepancy,
                "zero encodings differ",
            )
    for df, critical in T.items():
        require(abs(critical - t.ppf(0.975, df)) < 1e-10, "Student t value changed")
    require(
        abs(FAMILY_T - t.ppf(1 - 0.05 / 6, 30)) < 1e-10, "Family critical value changed"
    )
    print(
        total - zeroes,
        "of",
        total,
        "values agree exactly. The remaining",
        zeroes,
        "are zero vs 2^-260.",
    )
    print(
        "No classification discrepancies among",
        audited,
        "AUX rows. Four Student t constants match SciPy.",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    main(p.parse_args().inputs)
