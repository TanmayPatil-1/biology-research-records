Raw NHANES public-use data are not redistributed in this package.
This directory holds only this provenance note. One command from the
package root:  bash reproduce.sh
  (downloads .xpt files from CDC/NCHS into scratch OUTSIDE this
   package — OPENBIOLOGY_SCRATCH, see ../README.md — reruns
   code/01-04 + figure, self-checks the anti-TPO cell)
Figure only (from shipped aggregate CSVs): python3 ../code/make_figure.py
Never commit the downloaded .xpt files.
