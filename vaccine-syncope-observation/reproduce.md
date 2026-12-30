# Reproduce — vaccine syncope three-document census (2026-12-30)

1. Frame A (replication): GET https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=vaccine&pagesize=100
   → 81; drop repackager/homeopathic labelers → 57.
2. Frame B (headline): GET .../spls.json?doctype=53404-0&pagesize=100 (+&page=2) → 118;
   drop repackager labelers A-S/Dispensing/AscleMed/SportPharm/Rebel (30) + Boiron (1) → 87
   original-packager labels.
3. Per setid: GET .../spls/{setid}.xml ; parse HL7 sections; full text = concatenated
   section texts. Content-bearing = ≥5,000 chars (80; 7 carton/listing-only excluded).
   Re-download truncated files (parallel fetch truncates).
4. Flags (case-insensitive): syncope_named; warnings_template = §5.x "Syncope" subsection
   title or old-format warnings syncope (YF-VAX/RABAVERT/TYPHIM VI/IPOL — regex alone
   undercounts); timed_15min_instruction = observ* or sit/seated/lie/lying within
   80 chars of literal "15 minutes" (either order), hand-read; seated_or_lying_instruction
   = sit/seated/lie/lying instruction flag from same hand-read (posture, separate from
   timed). Hand-read every syncope/faint/observe/15-min/30-min context; alternate-phrasing
   sweep ("15-minute", "15 min") via observe contexts — trial-monitoring, reconstitution,
   thawing, vial-warming hits are not instructions.
5. Dedup: newest content-bearing SPL per brand → 78. Marketed-sensitivity (72) =
   dedup minus exactly these brand strings: GARDASIL, INFLUENZA A, PREHEVBRIO, MENACTRA,
   FLUZONE HD TIV SH 2026, FLUZONE TIV SH 2026 (reasons in census.csv
   marketed_exclusion_reason; sensitivity judgment, not verified marketing; do not use
   SPL marketingAct dates as marketed status). Adolescent platform (9) and broad youth
   sensitivity (29) brand lists are the adolescent_platform / broad_youth_sensitivity
   flags in census.csv; platform brands are listed in README.
6. VIS: all 34 current VIS documents (CDC instructions list
   https://www.cdc.gov/vaccines/hcp/about-vis/instructions.html + non-NCVIA editions);
   per-VIS edition date and faint/timed flags in results/vis_census.csv; check CDC
   current-vis pages for faint sentence, "15 minutes", sit/lie.
7. Standing orders: Immunize.org templates in results/standing_orders_census.csv
   (8 checked); check for verbatim seated/lying + consider-observing-15-minutes sentence.
Expected: 38/57 & 2/57; 62/80 & 2/80; 55/72 & 1/72 marketed; platform 9/9 & 1/9;
broad 27/29 & 1/29; VIS 0/34 timed, 28/34 faint-named; standing orders 8/8 timed.
Offline check of shipped CSVs: bash reproduce.sh
