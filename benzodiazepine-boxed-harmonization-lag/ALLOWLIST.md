# Allowlist staging checklist (build payload from THIS list, never tree-sweep)

Record: `benzodiazepine-boxed-harmonization-lag/` — exactly these 20 files (paths relative to record dir).

- [ ] README.md
- [ ] DATA_PROVENANCE.md
- [ ] AI_DISCLOSURE.md
- [ ] ALLOWLIST.md
- [ ] CHANGELOG.md
- [ ] CITATION.cff
- [ ] LICENSE-MIT
- [ ] LICENSE-CC-BY-4.0
- [ ] aggregates.csv
- [ ] reproduce.sh
- [ ] requirements.txt
- [ ] code/reproduce.py
- [ ] code/make_figure.py
- [ ] results/aggregates.csv
- [ ] results/key_numbers.csv
- [ ] results/summary.json
- [ ] figures/fig1.png
- [ ] figures/fig1-alt.txt
- [ ] figures/fig1.txt
- [ ] data/README.txt

Verify: `find payload -type f | sort` diffed against this list (20 files) == empty diff.
Any extra/missing file stops the lane. NEVER stage: scratch/, raw label pulls or excerpts, per-document absence lists, hand notes, held material (named exclusion list in the lane checklist), credential files, __pycache__, .DS_Store. Aggregates only.

Numbers check before staging: README key numbers == aggregates.csv == results/key_numbers.csv == results/summary.json == figure labels == figures/fig1-alt.txt == figures/fig1.txt: harmonized 414/496, residue 82/496 (41+41); original 121/126, repackager residue 77/370; top-4 62/82.
