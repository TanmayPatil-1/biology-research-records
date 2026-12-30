# Data provenance — benchmark-prior (Preliminary, 2026-12-30)

Aggregate counts only in this package. No per-item answer key, question,
option, link, or participant data is shipped, written by the analysis, or
needed to check the numbers beyond re-downloading the public deposit.

## Primary sources (URLs checked 2026-12-30)
- Paper: Gu Y. et al. Evaluating the robustness and readiness of large
  frontier models in health AI applications. *Nat Med* 2026.
  https://doi.org/10.1038/s41591-026-04501-8
  Data-availability statement (publisher page): minimum dataset in the
  accompanying repository / archived Zenodo release
  https://doi.org/10.5281/zenodo.20047288 ; JAMA/NEJM materials under
  third-party copyright, not redistributed; code MIT.
- Deposit: Zenodo concept https://doi.org/10.5281/zenodo.20047288 ;
  v1.0.0 record https://doi.org/10.5281/zenodo.20047324 (open access).
  File: `aiden-ygu/health-ai-readiness-eval-v1.0.0.zip`, downloaded
  2026-12-30 from
  https://zenodo.org/api/records/20047324/files/aiden-ygu/health-ai-readiness-eval-v1.0.0.zip/content
  to scratch outside the package tree.
  Bytes 1,168,183; MD5 `4548b010ef1d0fe1cbed149e6eac455d`;
  SHA256 `355ef7b7f2de6a25dd1d21186f0051c74a9edeca865503bcb8ffe4851b526200`;
  149 zip entries / 118 non-directory files. Hashes asserted in
  `code/analysis.py` on every run.
- Prior art (context, not data): Zheng et al. ICLR 2024
  https://arxiv.org/abs/2309.03882 ; Pezeshkpour & Hruschka NAACL 2024
  https://arxiv.org/abs/2308.11483 ; Chen et al. JAMA dataset 2024
  https://arxiv.org/html/2402.18060v1 .

## What was read from the deposit (in scratch, never copied in-tree)
- `data/JAMA/jama_processed.json` (1,314 rows; options/diagnosis/answer
  empty 1,314/1,314 — disclosed redaction; `answer_idx` + `field` retained)
- `data/JAMA/meta_info/JAMA_question_field_index.txt` (1:1 with row field)
- `data/JAMA/meta_info/JAMA_question_type_index_gpt4o.txt` (appendix only)
- `data/NEJM_image_challenge/test.json` (947 rows, 2005-2023;
  option_A-E empty 947/947; `correct_answer` retained)
- All 118 filenames/extensions/directories (output census); deposited code
  text (prompt order / shuffle search); notebook embedded outputs
  (referenced local result filenames + aggregate run accuracies).

## Licensing
Deposit MIT covers code only; benchmark datasets remain under original
licenses, JAMA content copyrighted by AMA, NEJM content by NEJM Group.
This package therefore contains aggregate counts and audit summaries only.
