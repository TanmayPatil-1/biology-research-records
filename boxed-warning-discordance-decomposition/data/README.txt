Source: openFDA drug/label + drug/ndc (api.fda.gov), snapshot last_updated
2026-12-29, queried 2026-12-30, no API key. Raw openFDA responses and label
text are not redistributed here. Re-run ../reproduce.sh to regenerate census
counts from api.fda.gov (cache under ../code/data/; delete cache for a fresh
pull). Shipped ../results/ files are the snapshot artifacts: summary.json and
tables.csv (counts), discordant_after_stub.json (68 units, public FDA
metadata), hand_validation_all68.csv (per-unit classification). Attribute
openFDA/FDA as source; source data are not relicensed (see ../LICENSE-CC-BY-4.0).
