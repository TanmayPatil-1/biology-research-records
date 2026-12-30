# Held / credential grep procedure (run on staged payload, pre-commit)

Record: `levothyroxine-biotin-lag/`. Record exact commands + clean
output in the lane report.

1. Allowlist: `find payload -type f | sort` vs ALLOWLIST.md — exact
   match required; any extra/missing file = STOP.
2. Held-material screen (content + filenames, case-insensitive;
   ALLOWLIST.md and STAGING_GREP.md excluded from content grep only
   because they name the procedure; filenames screened everywhere):
   grep -RinE --exclude=ALLOWLIST.md --exclude=STAGING_GREP.md '<held-exclusion-pattern>' payload/
   Any hit = STOP for coordinator/owner ruling; do not self-clear.
3. Credential screen:
   grep -RinE --exclude=ALLOWLIST.md --exclude=STAGING_GREP.md '<credential-pattern>' payload/
   plus filename screen (.env*, credentials*, *.pem, *.key, id_rsa*).
   Any hit = STOP; a real credential means rotate, never
   commit-then-delete. openFDA needs no key; code carries no key value.
4. Identifier / raw-text screen: aggregates only, no verbatim label
   excerpts beyond the short quoted Synthroid instruction:
   grep -RinE 'set_id|setid' payload/results payload/README.md
   # expect none
5. Claim screen:
   grep -RinE '\bfirst\b|discovery|priority|noncomplian|unsafe|error rate' payload/README.md
   Every hit must be a negation/limit statement, human-reviewed.
6. Numbers integrity: README == aggregates.csv ==
   results/key_numbers.csv == results/summary.json == figure labels
   == figures/fig1-alt.txt == figures/fig1.txt, same snapshot
   (oral 6/17, Synthroid 1/1, ANDA generics 5/7; NDA AG/unbranded 0/4, other brands 0/5,
   IV 2/12).
7. Accessibility: README image alt text == figures/fig1-alt.txt;
   figures/fig1.txt carries the same numbers in plain text; figure
   bars labeled with n/N (no color-only encoding); headings in order;
   plain-language summary before technical sections.
