# Allowlist staging checklist (build payload from THIS list, never tree-sweep)

Record: `levothyroxine-biotin-lag/` — exactly these 22 files (paths
relative to record dir).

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

Verify: `find payload -type f | sort` diffed against this list
(22 files) == empty diff.
Any extra/missing file stops the lane. NEVER stage: scratch/, raw
label pulls or excerpts, per-document absence lists, hand notes, held
material (named exclusion list in the lane checklist), credential
files, __pycache__, .DS_Store. Aggregates only.

Numbers check before staging: README key numbers == aggregates.csv ==
results/key_numbers.csv == results/summary.json == figure labels ==
figures/fig1-alt.txt == figures/fig1.txt (same snapshot, 2026-12-29):
oral 6/17 present, 11/17 absent; Synthroid 1/1; ANDA generics 5/7; NDA AG/unbranded 0/4;
other brands 0/5; IV 2/12.
