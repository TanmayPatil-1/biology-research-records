# PRESTATE — LSSS monitor-first band (prestated before analysis, 2026-12-30)

## Reframe under test
The ACEi/ARB rung is NOT an exclusion. It is a monitor-first band: people
who pass WHO-exemplified narrow exclusions (kidney flag, K>5.0,
potassium-sparing diuretic / potassium supplement) but take an ACE
inhibitor and/or ARB, for whom sanctioned guidance disagrees (WHO
silent/exemplar-only; NICE should-not-use, 2004/2019 wording retained
Feb 2026; 2025 AHA/ACC monitor serum potassium). Co-headline denominator
is combined hypertension (diagnosed/medicated OR exam BP ≥130/80), not
diagnosed-only. Monitor ≠ exclude; the band is never a denied count, and
the diagnosed-only ratio is never quoted bare.

## SAVE (gated Preliminary) requires ALL:
S1 Combined-HTN monitor band ≥25M and ≥20% of the combined denominator.
S2 Pool ratio (passes narrow) / (passes narrow, no ACEi/ARB) ≥1.40 on
   the combined denominator.
S3 Guideline discordance verified in primary sources with URLs: WHO
   remarks exemplify compromised potassium excretion without naming
   ACEi/ARB; NICE says people on ACEi/ARB should not use salt
   substitutes; 2025 AHA/ACC says monitor, not avoid/exclude.
S4 No scoop: prior work does not already census the ACEi/ARB
   monitor-first band size or the denominator decomposition. Residue
   statable in one sentence.
S5 Exam-only (undiagnosed) stratum reported honestly even if the swing
   collapses there.

## KILL if ANY:
K1 Combined monitor band <15M or combined ratio <1.30.
K2 Prior work already censuses this band/denominator decomposition.
K3 Primary sources show concordance (all avoid, or all monitor).
K4 Exam-BP denominator infeasible / relative SE >10% on the band.
K5 Independent rerun from freshly downloaded source data with
   separately written code drifts >0.5pp or >1.0M on the headline band
   unexplained by a documented definition difference.
K6 Receipt census uniformly says monitor/consult-doctor for ACEi/ARB
   with no exclude/include divergence in any codable source (discordance
   guideline-text-only, no real-world fork).
K7 Headline depends on a definition an attacker can void (e.g. drug-name
   misclassification >2% of the band; creatinine-base floor mislabelled
   as the full population).

## Verdicts (2026-12-30)
No kill fired. S1: band 31.97M, 27.87% of combined. S2: ratio 1.493×
combined (2.123× diagnosed-only, 1.028× exam-only, co-reported). S3:
verified (README "The gates compared"). S4: residue sentence in README
"Prior work" (Wei 2026 own use; Xu 2024 own discordance-in-text; Huang
2026 own global modelling). S5: exam-only band 1.05M reported as
co-headline. K5: independent rerun matched 126/126 aggregate rows
exactly. K6: receipt census diverges at both poles (12 codable + payer
null). K7: explicit generic-name lists; substring false-positive audit
immaterial (2 prilocaine rows, 0 in denominator).

Diabetes rung: sensitivity only, never headline (SSaSS included
diabetics). Household rung: not estimable in public NHANES; stated, not
modelled as headline.
