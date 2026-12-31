"""Probe Boolean metadata collation with public-format synthetic rows.

Put one ECGBench checkout first on PYTHONPATH. Prints aggregate outcomes,
exits 0 when every case succeeds and 1 if Boolean collation raises TypeError.
No network calls or patient data. Run as a separate process per dependency set.
"""

import warnings
from io import StringIO

import numpy as np
import pandas as pd
import torch
from ecgbench.dataset import ecg_collate_fn


def main():
    table = pd.read_csv(
        StringIO("signal_path,fold,is_valid,quality_issues\na,2,True,\nb,2,False,test\n")
    )
    values = [table.iloc[i]["is_valid"] for i in range(len(table))]
    if not all(isinstance(x, np.bool_) for x in values):
        raise ValueError("pandas returned a different scalar type. Check the fixture.")
    cases = {
        "no_flag": [{}, {}],
        "built_in": [{"is_valid": bool(x)} for x in values],
        "numpy": [{"is_valid": x} for x in values],
        "mixed": [{"is_valid": values[0]}, {"is_valid": False}],
    }
    print("numpy", np.__version__, "pandas", pd.__version__, "torch", torch.__version__)
    ok = True
    for kind, rows in cases.items():
        for i, row in enumerate(rows):
            row.update(signal=torch.zeros((12, 4)), labels={"synthetic": i})
        with warnings.catch_warnings(record=True) as notices:
            warnings.simplefilter("always")
            try:
                result = ecg_collate_fn(rows)
            except TypeError as ex:
                print(kind, "TypeError", str(ex))
                ok = False
                continue
        if kind != "no_flag":
            flag = result["is_valid"]
            if flag.dtype != torch.bool or flag.tolist() != [True, False]:
                raise AssertionError("Boolean metadata mismatch")
        if tuple(result["signal"].shape) != (2, 12, 4) or result["labels"] != [
            {"synthetic": 0},
            {"synthetic": 1},
        ]:
            raise AssertionError("Other batch fields changed")
        print(kind, "passed", "warnings", len(notices))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
