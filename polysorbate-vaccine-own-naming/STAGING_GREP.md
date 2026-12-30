# Held / credential grep procedure (run on staged payload, pre-commit)

Record: `polysorbate-vaccine-own-naming/`. Record exact commands + clean output in the lane report.

1. Allowlist: `find payload -type f | sort` vs ALLOWLIST.md — exact match
   (20 files) required; any extra/missing file = STOP.
2. Held-material screen (content + filenames, case-insensitive; ALLOWLIST.md
   and STAGING_GREP.md excluded from content grep only because they name the
   held list procedurally; filenames screened everywhere):
   grep -RinE --exclude=ALLOWLIST.md --exclude=STAGING_GREP.md '<held-exclusion-pattern>' payload/
   Any hit = STOP for coordinator/owner ruling, including legitimate
   excipient mentions; do not self-clear.
3. Credential screen:
   grep -RinE --exclude=ALLOWLIST.md --exclude=STAGING_GREP.md '<credential-pattern>' payload/
   plus filename screen (.env*, credentials*, *.pem, *.key, id_rsa*).
   Any hit = STOP; a real credential means rotate, never commit-then-delete.
   openFDA/DailyMed need no key; code carries no key value.
4. Identifier / raw-text screen: aggregates only, no verbatim label excerpts
   beyond short quoted template phrases:
   grep -RinE 'set_id|setid' payload/results payload/README.md   # expect none
5. Claim screen:
   grep -RinE '\bfirst\b|discovery|priority|noncomplian|unsafe|error rate' payload/README.md
   Every hit must be a negation/limit statement, human-reviewed.
6. Numbers integrity: README == key_numbers.csv == summary.json == figure
   labels == alt text, same snapshot.
