No raw data are redistributed in this package. The census uses public
openFDA label data (https://api.fda.gov/drug/label.json) with a
DailyMed SPL-XML second check (https://dailymed.nlm.nih.gov/).
code/reproduce.py re-pulls the public data, holds raw label text in
memory only, and writes only the aggregate counts in results/.
See ../DATA_PROVENANCE.md for queries and snapshot details.
