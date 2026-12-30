# Allowlist staging checklist (build payload from THIS list, never tree-sweep)

Record: `medqa-answer-key-imbalance/` — exactly these 20 files (paths relative to record dir).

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
Any extra/missing file stops the lane. NEVER stage: scratch, raw question/option text, per-item keys, hand notes, held material, credential files, __pycache__, .DS_Store. Aggregates only.

Numbers check: README == aggregates.csv == results/key_numbers.csv == figure: test A27.7/B24.3/C27.2/D20.8 (n=1,273), train D23.4, dev D21.5, pooled D23.0, 5-option pooled E17.7.
