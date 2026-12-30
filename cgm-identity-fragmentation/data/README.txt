Raw MAUDE report records are NOT redistributed in this package. Committed
results/ contain aggregate counts only (no narratives, no contact fields,
no report-level rows). Reproduce re-queries the public openFDA API and
writes fresh counts to a scratch directory outside the package tree
(OPENBIOLOGY_SCRATCH env var, else /tmp).
Source: https://api.fda.gov/device/event.json (MAUDE via openFDA),
snapshot meta.last_updated 2026-12-09 for the frozen counts.
