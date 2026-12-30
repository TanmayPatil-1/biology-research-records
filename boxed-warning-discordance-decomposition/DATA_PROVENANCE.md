# Data provenance

- Source: openFDA drug/label and drug/ndc endpoints (api.fda.gov), FDA
  Structured Product Labels and NDC directory. Snapshot meta.last_updated
  2026-12-29; queried 2026-12-30. No API key. Raw label text not redistributed.
  Submitted SPL content as parsed by openFDA; not verified by FDA as approved
  or currently distributed labeling (https://open.fda.gov/apis/drug/label).
- Eligible labels: product_type "HUMAN PRESCRIPTION DRUG",
  is_original_packager true, effective_time 20240101-20261231 -> 14,328
  distinct set_ids, 4,562 with boxed_warning field. Harvested complete via
  hex-token-prefix facet slicing; totals matched API counts exactly.
- Products: drug/ndc Rx, original packager, finished, marketing_category
  ANDA/NDA/BLA -> 32,297 pulled; 25,205 kept after joining an eligible label,
  no marketing_end_date, listing unexpired as of 2026-12-30,
  ingredient/route/form present. 12,416 distinct labels kept.
- Unit: exact active-ingredient name set (NDC strings uppercased, no salt/name
  normalization) + route tuple + dosage form (NDC fields). Discordant: >=1
  label with boxed_warning field and >=1 without (distinct set_ids) in unit
  -> 121/758 multi-label units with >=1 boxed-field label. Route-only: 120/514.
- Stub check: all 287 non-boxed labels in discordant units queried for
  indications_and_usage and warnings sections; 62 stub (neither section),
  61 Zydus Lifesciences Limited + 1 Italfarmaco SpA. Zydus was non-boxed
  labeler in 60/121 units, sole in 52. Excluding all 62 stub labels
  eliminates 53 units -> 68 units, 14 RLD-anchored (post-exclusion categories
  recomputed 2026-12-30; discordant_after_stub.json carries post-stub counts).
- Hand validation: ALL 68 post-stub units read (boxed + non-boxed label text,
  effective dates, indications), in two tranches of 34, classified real (8) /
  format-era relocation (30) / pharmacy-bulk-package (7) / legit
  indication-sub-formulation-strength split (13) / other artifact (10).
  Per-unit table: results/hand_validation_all68.csv. Real cases: liraglutide
  SC, lenalidomide oral, glipizide/metformin oral (past-grace); tranexamic
  acid IV x2 forms + fluorouracil IV (recent-addition lag); progesterone oral
  (reverse removal lag, date unestablished); fludarabine phosphate IV
  (boxed-addition date unchecked).
- Independent re-run: separate team, fresh openFDA pull 2026-12-30, snapshot
  unchanged, every census headline reproduced exactly, regenerated
  discordant_after_stub.json byte-identical before post-stub field additions.
- Exact queries are in code/pull.py, code/analyze.py, code/stubcheck.py;
  figure via code/figure.py; outputs in results/.
- Prior art: Duke et al. 2013 https://pubmed.ncbi.nlm.nih.gov/23042584/ ;
  Cheng et al. 2013 poster https://www.fdbhealth.com/-/media/documents/form-not-required/us/posters/poster---characterizing-high-risk-medications.ashx?sc_lang=en&hash=7CB124D919CD2DDEF7DA097935CC5AE5 ;
  Cheng et al. 2014 https://pubmed.ncbi.nlm.nih.gov/30227516/ ;
  FDA CDER 2019 https://www.fda.gov/media/134020/download ;
  Bindel & Seifert 2026 https://pmc.ncbi.nlm.nih.gov/articles/PMC13197949/ .
