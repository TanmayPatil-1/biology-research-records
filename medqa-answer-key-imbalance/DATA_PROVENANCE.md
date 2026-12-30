# Data provenance — medqa-answer-key-imbalance

Snapshot: census pulled and canonical-verified 2026-12-30.
Numbers: USMLE 4-option test A27.7/B24.3/C27.2/D20.8 (n=1,273;
counts A353 B309 C346 D265), train D23.4 (n=10,178), dev D21.5
(n=1,272), pooled D23.0 (n=12,723); 5-option pooled E17.7, test
E15.9 (202/1,273). Whole-dataset deficit; test-vs-rest heterogeneity
p=0.050 (borderline, descriptive "worst in test").

## Sources

- Canonical: Jin et al. MedQA (arXiv:2009.13081; Applied Sciences
  2021, 11, 6421), github.com/jind11/MedQA, Drive `data_clean.zip`
  (131,741,885 bytes, Drive file 1ImYUSLk9JbgHXOemfvyiDiirluZHPeQw),
  pulled and recounted 2026-12-30; all US counts match exactly.
  Unversioned release pinned by name + size + Drive ID.
- Mirrors (identical counts; GBaker train/test byte-identical to
  canonical): GBaker/MedQA-USMLE-4-options, bigbio/med_qa,
  openlifescienceai/medqa (Hugging Face).
- Prior art: ReasonLab arXiv:2607.14109 Table 6 (500-item 5-option
  sample); Zheng et al. arXiv:2309.03882; Gupta & Chong 2024 (SIIM).

## Definitions

Unit: question in the released files. Key share = fraction whose
correct option sits at that letter. Census counts are exact for the
released files; p-values/intervals address a hypothetical
even-spread process and assume independent keys. Released 5-to-4
conversion is order-preserving deletion of one wrong option
(option-text subsequence verified 12,723/12,723, duplicate-aware),
contrary to the shuffle procedure stated by Jin et al. — unresolved
provenance discrepancy, scoped to the released files.

## What is NOT redistributed

No question text, option text, or per-item keys. Committed data =
aggregates only (`aggregates.csv`, `results/`). Source questions
remain under their sources' terms and are not relicensed here; the
upstream MIT license covers code, and mirror dataset cards do not
license the underlying questions.

## Open verification (see README gates)

Human/external review, author clarification of the shuffle
discrepancy (nobody contacted), Appendix Table A.2 check, and a
later-vintage rerun remain owed before any Settled status.
