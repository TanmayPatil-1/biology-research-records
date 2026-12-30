This directory holds only this provenance note. Downloaded NHANES XPT
files, the GLI Global lookup workbook, and the participant-level
analytic.pkl written by script 01 go to a scratch directory OUTSIDE
this package (see ../README.md "Reproduce (one command)" and
OPENBIOLOGY_SCRATCH) — never here, and never committed. As a backstop,
the package .gitignore ignores everything in this directory except
this note, plus *.xpt / *.xlsx / *.pkl anywhere in the tree, so a
stray raw file cannot be staged by git add . Raw NHANES
data are NOT redistributed in this package.

GLI workbook: code/fetch_gli.py (run first by reproduce.sh) fetches the
GLI Global spline knots from the pinned rspiro 0.5 CRAN source
(SHA-256 verified) and writes gli_global_lookuptables.xlsx into
scratch; or set GLI_WORKBOOK=/path/to/it and reproduce.sh copies it
into scratch. Without it,
reproduce.sh warns and runs the core analysis only, skipping GLI rows
(GLI_REQUIRED=1 hard-fails instead). It is not redistributed here;
manual copies are obtained under the GLI terms via the ERS GLI Tools
page
(https://www.ersnet.org/science-and-research/ongoing-clinical-research-collaborations/the-global-lung-function-initiative/gli-tools/)
or the rspiro package (https://github.com/thlytras/rspiro), which
implements Bowerman et al. 2023 (doi:10.1164/rccm.202205-0963OC).
See ../README.md "Reproduce (one command)".
