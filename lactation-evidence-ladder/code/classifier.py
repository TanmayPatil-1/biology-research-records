#!/usr/bin/env python3
"""Lactation evidence-ladder classifier v2 (standalone, stdlib only).
V1 regex patterns from HUNT-D2 worker1, plus general guard/phrasing fixes
developed on the v1 blinded sample (development set) and validated on a
fresh blinded sample excluding v1 keys. See README Validation.
Rungs: R1 explicit no-data on presence in human milk, no human milk data;
R2 human milk data + explicit no-data on infant effects/milk production;
R3 human milk data + infant information (incl. relative infant dose);
R4 human milk data, infant status unspecified; R5 residual.
Mixed labels (one component milk data, another no-data): milk-data side.
Generic IgG/class/other-agent/animal/hypothetical milk statements are not
drug milk data (sentence-level guards)."""
import re

def lactation_segment(uisp):
    t = re.sub(r"\s+", " ", uisp or "")
    m = re.search(r"8\.2\s+Lactation", t)
    if m:
        seg = t[m.start():]
        m2 = re.search(r"\b8\.[3-9]\s+[A-Z]", seg[10:])
        if m2:
            seg = seg[:m2.start() + 10]
        return seg, True
    sents = re.split(r"(?<=[.!?])\s+", t)
    keep = [s for s in sents if re.search(r"lactation|breastfeed|human milk|breast milk|nursing", s, re.I)]
    return " ".join(keep), False

R1_V1 = [
    'no (?:available )?(?:data|information)(?: are| is)? (?:available )?(?:regarding|on|about) the (?:presence|excretion|concentration|levels?)',
    'there (?:are|is) no (?:available )?(?:data|information) (?:regarding|on|about) the (?:presence|excretion)',
    'no (?:data|information) (?:are|is) available (?:regarding|on) the (?:presence|excretion)',
    '(?:not known|unknown|not been determined|has not been (?:determined|established)) whether[^.]{0,120}?(?:present|excreted|secreted|found|detected|transferred|in (?:human|breast) milk|into (?:human|breast) milk)',
    '(?:not known|unknown) if[^.]{0,120}?(?:present|excreted|in (?:human|breast) milk|into (?:human|breast) milk|breast ?milk)',
    'no (?:data|information) regarding (?:the )?excretion[^.]{0,60}?milk',
    'presence[^.]{0,40}?in (?:human|breast) milk (?:has not been|is not|remains) (?:determined|known|established|studied)',
    'has not been (?:studied|evaluated) in (?:lactating|breastfeeding|nursing)',
    'no (?:human )?(?:data|information) (?:are |is )?available to (?:evaluate|assess) the (?:presence|excretion)',
    'no human data available on whether[^.]{0,80}?milk',
    'no (?:data|information) (?:are|is) available (?:regarding|on) [^.]{0,60}?presence',
    'no (?:human )?(?:data|information) (?:are |is )?available (?:regarding|on) [^.]{0,40}?(?:human milk|breast milk|lactation)',
    'lactation studies have not been conducted to assess the presence',
    'no (?:clinical )?data (?:are|is) available to (?:assess|establish)[^.]{0,100}?(?:present in|level|presence)',
    'no available information about the pres[ce]ence',
    'no data available data on the presence',
]
MILK_V1 = [
    '(?:is|are|was|were|been|be) (?:present|detected|found|excreted|secreted) in (?:human|breast) (?:breast )?milk',
    '(?:is|are) present in milk from lactating',
    'present in (?:human|breast) milk',
    '(?:detected|found) in (?:human|breast) milk',
    '(?:excreted|secreted) in (?:human|breast) milk',
    'presence of [^.]{0,80}? in (?:human|breast) (?:breast )?milk',
    'found in the milk of lactating (?:women|mothers)',
    'in the milk of lactating women',
    'milk of lactating women at',
    '(?:detected|found|present) in the milk of lactating women',
    'milk concentrations? (?:were|was|of)',
    'transfers? (?:in)?to (?:human|breast) milk',
    'not (?:detected|present|found) in (?:human|breast) milk',
    'does not report detectable levels[^.]{0,60}?milk',
    'undetectable in (?:human|breast) milk',
    '(?:limited |available )?data (?:available )?on the presence of',
    'published (?:literature|data|reports)[^.]{0,80}?(?:human milk|breast milk|presence)',
    'excreted in (?:human )?breast milk',
    '(?:present|excreted|detected|found) in breastmilk',
    'transferred to (?:human|breast) milk',
    'transfer of [^.]{0,60}?into (?:human|breast) milk',
    'levels of [^.]{0,60}?in (?:human|breast) milk',
    'in breast milk at (?:average|concentrations|levels)',
    '(?:measured|detectable|identified) in the milk of',
    'in (?:the )?milk of nursing mothers',
    'present in (?:low |small )?(?:levels|amounts|concentrations) in (?:human|breast) milk',
    'detectable in (?:the )?milk\\b',
    '(?:excreted|transferred|secreted|passes|passed) into (?:human|breast) ?milk',
    'appear in human milk',
    '(?:amounts|levels) of [^.]{0,60}?reported in (?:human|breast) milk',
    'concentrations in (?:human|breast) milk were',
    'reported in human milk after',
    '(?:excreted|transferred|secreted) into the (?:human|breast) milk',
    '(?:excreted|transferred) into human breastmilk',
    'not detected in the breast milk of lactating women',
    'concentrations of [^.]{0,80}?low in human breast milk',
]
EFF_V1 = [
    'no (?:available )?(?:data|information)(?: are| is)? (?:available )?(?:regarding|on|about) the effects?',
    'there (?:are|is) no (?:available )?(?:data|information) (?:regarding|on) the effects?',
    'no (?:data|information) (?:are|is) available (?:regarding|on) the effects?',
    'insufficient (?:information|data) to (?:inform|determine)[^.]{0,60}?(?:effect|breastfed|infant)',
    'effects on the breastfed (?:infant|child)[^.]{0,40}?(?:unknown|not (?:known|studied|evaluated))',
    'no (?:data|information) on [^.]{0,40}?effects on milk production',
    'no clinical data on the effects??',
    'insufficient (?:information|data) on the effects??',
    'effects on the breastfed (?:infant|child)[^.]{0,60}?(?:have not been|has not been|not been) (?:assessed|studied|evaluated|determined)',
    'insufficient data to determine the effects?',
    'effects?[^.]{0,100}?(?:on the breastfed|on milk production)[^.]{0,60}?(?:are|is) unknown',
    'effect on the (?:nursing|breastfed) infant has not been determined',
    'no information regarding effects? of',
    'no available data on [^.]{0,80}?the effects? on the breastfed',
    'not known if [^.]{0,60}?(?:affects milk production|has effects on the breastfed)',
]
INF_V1 = [
    'adverse reactions in (?:the )?breastfed',
    'adverse (?:reactions|effects|events) (?:have been |were |was )?reported in (?:breastfed|nursing|infants)',
    'no (?:adverse )?(?:effects|reactions) (?:were |was )?(?:observed|reported|seen|identified) in (?:the )?breastfed',
    'there were no effects on the breastfed',
    '(?:case reports|postmarketing reports|published literature)[^.]{0,120}?(?:breastfed|infant)',
    '(?:breastfed|nursing) infants?[^.]{0,80}?(?:adverse|sedation|irritability|poor feeding|weight|diarrhea|rash|hypotonia|lethargy)',
    'effects on the breastfed (?:infant|child) (?:were|was|have been|include)',
    'infant (?:serum|plasma) (?:levels|concentrations)',
    'relative infant dose',
    'reports of [^.]{0,100}?in infants exposed',
    'postmarketing experience has not reported[^.]{0,80}?(?:breastfed|infant)',
    'adverse events? (?:that )?(?:have been|were) reported in (?:breastfed|nursing|infants)',
    '(?:harmful )?effects have not been observed in breastfed',
    'report of [^.]{0,60}?in an infant who was breastfed',
    'breastfed infants?[^.]{0,80}?did not show any adverse',
    'cases of [^.]{0,80}?in breastfed infants',
    'available data have not shown adverse reactions in breastfed',
    'no adverse effects of [^.]{0,60}?on (?:milk production|infant)',
    'relative infant dos(?:e|age|es)',
    '(?:have been|were|was) reported in (?:breastfed|nursing) infants',
    'case report of [^.]{0,80}?infant exposed',
    'no adverse (?:reactions|effects)[^.]{0,60}?(?:identified|reported) (?:in|for|on) (?:the )?breastfed',
    'reported in infants breast ?fed',
    'infant doses? of [0-9]',
    'daily infant dose',
    'no reports of adverse',
    'adverse effects on breast-?fed children',
    'infants exposed to [^.]{0,60}?(?:plasma levels|signs and symptoms)',
    'postmarketing experience has not reported',
    'case reports and pharmacovigilance reports[^.]{0,80}?milk supply',
]

R1_PATTERNS = R1_V1 + [
    r"no (?:available )?(?:data|information) (?:of|to assess) the (?:presence|absence)",
    r"no (?:data|information) to assess the presence",
    r"insufficient (?:data|information) (?:to assess|regarding) (?:the )?(?:presence|excretion)",
    r"insufficient information regarding the excretion",
    r"no information regarding the transmission of [^.]{0,60}?in human milk",
    r"presence of [^.]{0,60}?in (?:human|animal|human or animal|either human or animal) milk[^.]{0,140}?(?:are|is) unknown",
    r"no human (?:or animal )?data (?:to assess|regarding)[^.]{0,100}?(?:presence|in (?:human )?milk)",
    r"no human data regarding the effect of [^.]{0,60}?in human milk",
    r"there (?:are|is) no (?:available )?(?:data|information) on the (?:presence|effects)[^.]{0,120}?or presence in human milk",
    r"no (?:data|information) (?:are |is )?available on the presence",
    r"not known whether [^.]{0,80}?secreted in human milk",
    r"no data on the effects of [^.]{0,40}? in human milk",
]
MILK_PATTERNS = MILK_V1 + [
    r"not measurable in (?:human |breast )?milk",
    r"(?:present|detected|found|excreted|secreted|transferred) (?:in|into) breastmilk",
    r"transfer of [^.]{0,60}?into breastmilk",
    r"transferred into (?:human |breast )?milk",
    r"secreted into (?:human|breast) milk",
    r"pass(?:es)? into (?:human|breast) milk",
    r"breastmilk [^.]{0,40}?levels",
    r"levels? [^.]{0,40}?in breastmilk",
    r"recovered in human milk",
    r"amount of [^.]{0,60}?present in breast milk",
    r"content of human milk is",
    r"present in human milk as a natural component",
]
EFF_NODATA = EFF_V1 + [
    r"not known (?:whether|if) [^.]{0,80}?(?:affects|has effects|effects on)",
    r"effects on (?:the )?breastfed (?:infant|child) (?:were|was) not evaluated",
    r"no information (?:is )?available on the effects",
    r"insufficient information on the effects",
    r"there is no information on the effects",
    r"no reports? of effects of [^.]{0,60}?on the breastfed",
]
INFANT_DATA = [p for p in INF_V1 if 'published literature' not in p] + [
    r"infant doses? (?:approximately|of approximately|was|were|estimated)",
    r"(?:estimated )?(?:mean )?daily infant dose",
    r"no adverse effects[^.]{0,100}?(?:have been|has been) identified",
    r"reports of [^.]{0,80}?in infants exposed",
    r"no adverse reactions were (?:observed|seen) in (?:these |the )?infants",
    r"none of the mothers reported any adverse",
    r"no serious adverse events",
    r"adverse event of [^.]{0,40}?in (?:the )?infants?",
    r"not detected in the (?:plasma|serum) of breastfed infants",
    r"detected in the plasma of (?:most )?infants",
    r"infant urine",
    r"decrease milk production|reduced by [0-9]+%[^.]{0,40}?milk production|milk production was reduced",
    r"reported to cause irritability in breastfed infants",
    r"adverse reactions[^.]{0,80}?reported in infants",
    r"estimated infant (?:daily )?dose",
]
# Sentences matching these are NOT affirmative drug milk/infant evidence:
# negation/no-data, hypothetical, animal, generic IgG/antibody, class or
# other-agent statements, endogenous-substance boilerplate.
GUARD = re.compile(
    r"no (?:available |clinical |human )?(?:data|information)|not known|unknown whether|"
    r"whether [^.]{0,80}?(?:present|excreted|secreted)|insufficient (?:data|information) to (?:assess|determine)|"
    r"if a drug|when a drug is present in animal milk|likely that the drug will be present|"
    r"likely to (?:cross|be present)|may be present in (?:human|breast) milk|possibly present in human milk|"
    r"present in animal milk|animal (?:data|studies|milk)|\brats?\b|\bpups?\b|\bmice\b|rabbit|monkey|cynomolgus|goat milk|beagle|"
    r"maternal igg|endogenous[^.]{0,40}?igg|human igg|immunoglobulin|igg is present|igg antibodies|"
    r"monoclonal antibodies are transferred|antibodies may be excreted|antibodies can be excreted|"
    r"other (?:g bcas|gbcas|drugs|agents|products|corticosteroids|antipsychotics|filgrastim products)|"
    r"another drug in this class|analogs? are (?:excreted|present)|many drugs (?:are|including)|"
    r"corticosteroids are present|contrast agents are|nucleosides|benzyl alcohol present|"
    r"levels of glucose in human milk|limited information regarding the presence|"
    r"studies have not been conducted|not been conducted to assess|"
    r"potential for|potential adverse|monitor (?:the|for|infants)|may cause|"
    r"other atypical antipsychotics|infants exposed to benzodiazepines|"
    r"expected to be present|would be expected|\bif [^.]{0,60}?(?:transferred|present|excreted) (?:into|in) (?:human|breast) milk")
def any_pat(pats, t):
    return any(re.search(p, t) for p in pats)
def classify(seg):
    t = seg.lower()
    r1 = any_pat(R1_PATTERNS, t)
    ev = re.split(r"\bdata animal data\b", t)[0]
    sents = re.split(r"(?<=[.!?])\s+", ev)
    milk = any(any_pat(MILK_PATTERNS, s) and not GUARD.search(s) for s in sents)
    eff_nd = any_pat(EFF_NODATA, t)
    infant = any(any_pat(INFANT_DATA, s) and not GUARD.search(s) for s in sents)
    flags = dict(r1_no_milk_data=r1, milk_data=milk, eff_nodata=eff_nd,
                 infant_data=infant, mixed_r1_and_milk=bool(r1 and milk))
    if milk and infant:
        rung = "R3_milk+infant_info"
    elif milk and eff_nd:
        rung = "R2_milk_no_infant_data"
    elif milk:
        rung = "R4_milk_infant_unspecified"
    elif r1:
        rung = "R1_no_milk_data"
    else:
        rung = "R5_residual_no_milk_statement"
    return rung, flags

REPACKAGERS = ['a-s medication solutions', 'a-s medication solutions, llc', 'advanced rx of tennessee, llc', 'advanced rx pharmacy of tennessee, llc', 'american health packaging', 'american health packaging, llc', 'aphena pharma solutions', 'aphena pharma solutions - tennessee, llc', 'avpak', 'bluepoint laboratories', 'bryant ranch prepack', 'bryant ranch prepack, inc.', 'cardinal health 107, llc', 'chartwell rx, llc', 'coupler llc', 'direct_rx', 'directrx', 'golden state medical supply', 'golden state medical supply, inc.', 'henry schein, inc.', 'mckesson packaging services', 'medisca inc.', 'mpi', 'ncs healthcare of ky, llc dba vangard labs', 'northwind health company, llc', 'nucare pharmaceuticals, inc.', 'nucare pharmaceuticals,inc.', 'pd-rx pharmaceuticals, inc.', 'physician partner', 'preferred pharmaceuticals', 'preferred pharmaceuticals inc.', 'preferred pharmaceuticals, inc.', 'proficient rx', 'proficient rx lp', 'redpharm drug', 'remedyrepack', 'remedyrepack inc.', 'sportpharm llc', "st. mary's medical park pharmacy", 'unit dose services']

def is_repackager(mfrs):
    return any((m or "").strip().lower() in REPACKAGERS for m in mfrs)
def norm_key(names):
    parts = sorted({re.sub(r"\s+", " ", (n or "").strip().upper()) for n in names if n})
    return " + ".join(parts) if parts else None
