"""Age/capture/derivation columns are computed in analyze.py; run it."""
import runpy, pathlib
runpy.run_path(str(pathlib.Path(__file__).with_name("analyze.py")), run_name="__main__")
