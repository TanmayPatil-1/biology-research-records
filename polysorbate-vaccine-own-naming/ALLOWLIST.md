# Allowlist staging checklist (build payload from THIS list, never tree-sweep)

Record: `polysorbate-vaccine-own-naming/` — exactly these 20 files (paths relative to record dir).
Note: `figures/fig1-alt.txt` (hyphen) replaces the template's compound-extension
alt filename, which tripped the compound-extension screen in an earlier lane.

- [ ] README.md
- [ ] PRESTATE.md
- [ ] DATA_PROVENANCE.md
- [ ] AI_DISCLOSURE.md
- [ ] ALLOWLIST.md
- [ ] STAGING_GREP.md
- [ ] CHANGELOG.md
- [ ] CITATION.cff
- [ ] LICENSE-MIT
- [ ] LICENSE-CC-BY-4.0
- [ ] reproduce.sh
- [ ] requirements.txt
- [ ] code/01_fetch.py
- [ ] code/02_analyze.py
- [ ] code/03_make_figure.py
- [ ] results/summary.json
- [ ] results/key_numbers.csv
- [ ] figures/fig1.png
- [ ] figures/fig1-alt.txt
- [ ] data/README.txt

Verify: `find payload -type f | sort` diffed against this list == empty diff.
Any extra/missing file stops the lane. NEVER stage: scratch/, raw label pulls
or excerpts, per-document absence lists, hand notes, held material (named exclusion list in the lane checklist), credential files,
__pycache__, .DS_Store. Aggregates only.

Numbers check before staging: README key numbers == results/key_numbers.csv
== results/summary.json == figure labels == figures/fig1-alt.txt (same snapshot).
