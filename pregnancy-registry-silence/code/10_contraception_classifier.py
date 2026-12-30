#!/usr/bin/env python3
"""Contraception-requirement classifier v2 (shipped; replaces v1 keyword-hit).

Version: 2.0 (2026-12-29 snapshot). Transparent deterministic rules over
ClinicalTrials.gov eligibility text; standard library only; no randomness,
no network, no participant-level data. Entry point:
``classify_contraception_v2(text) -> dict`` (tier 0-4 + components).

Provenance: rebuilt after the shipped v1 keyword classifier failed blinded
hand validation (A8 n=100: contraception-required sensitivity 0.64 event /
0.74 non-event; fresh replication n=199: 0.707 / 0.783). v2 rules were
designed from the A8 n=100 error mechanisms, so that sample is burned for
tuning and v2 performance on it (1.00) is optimistic, NOT validation.

Fresh held-out validation (the validation of record): n=199 (96 event /
103 non-event), disjoint from A8, pre-registered protocol and pass
thresholds, scored once with no tuning after. Contraception-required
sensitivity 0.988 event / 0.999 non-event, specificity 0.999 / 0.977
(population-weighted); weighted exact tier agreement 0.973 pooled
(unweighted exact 191/199 = 0.960), quadratic kappa_w 0.990. Thresholds (sens >=0.90, spec >=0.95
per cohort, tier agreement >=0.90) all passed. That held-out set is now
burned for any further tuning; any rule change needs a new fresh sample.

Limits, do not overclaim: hand labels are from a SINGLE AI coder (not
human, no second coder; human second coder still owed), excerpt-based,
coder aware of A8 error mechanisms. Component caveats on the fresh set:
dual-method sensitivity 0.716 pooled and male-partner sensitivity 0.778
pooled -- those sub-panels stay descriptive/cautioned. Full-cohort v2
required rates are 42.5% (566/1,332 event drug/biological) vs 43.9%
(1,098/2,500 non-event); the event-vs-non-event difference sign is not
established. Headline rate/bound are untouched by this classifier.

Design (fixes v1 failure modes):
 1. Anchor concept expanded: contracept* OR birth[- ]control
    (v1 anchored on contracept* only; 9/26 required false negatives).
 2. Verb inflections: agrees/agreement, commits/committed, complies,
    will take, ready and able, had to, satisfy/follow guidance.
 3. Clause/segment-level context instead of a fixed 260/340-char window
    around contracept* (method lists put the verb far from the anchor).
 4. Exclusion/fragment phrasing: without / absence of / not using /
    not protected by / failure to / bare adjective+anchor bullets
    ("Adequate contraception for male and female patients...").
 5. Prohibition no longer cancels a requirement stated in another
    clause ("hormonal contraceptives were not allowed" alongside a
    required non-hormonal method).
 6. highly[- ]effective hyphenation, anchored to the contraception
    concept (incl. birth control).
 7. Dual method: condom/barrier + spermicide, highly-effective +
    barrier, double[- ]barrier, in-combination-with, two forms/methods.
 8. Methods specified: named methods only in an anchor clause or its
    method-list expansion; sterilization/hysterectomy defining
    non-childbearing status, non-contraceptive implant/barrier/patch/
    estrogen/depot, and natural/rhythm do not count.
 9. Male-partner requirement: male actor + requirement cue, or
    both-genders / male-and-female phrasing; a sterile-partner list
    option or "male condom" alone does not count.
10. Post-treatment duration: spelled-out numbers, afterward/thereafter,
    "plus N weeks", until/for/at-least N after, tied to an anchor clause.
11. Concomitant-medication guard: "taking (allowed) hormonal
    contraceptives" on a stable dose / in a medication list, recording
    or history of contraceptive use, and local-regulations boilerplate
    with no requirement verb of its own are mentions, not requirements.

Tier: 0 no pregnancy/contraception mention; 1 pregnancy mention, no
contraception mention; 2 contraception mentioned, not required;
3 required, generic; 4 required + highly-effective / dual / methods.

Regeneration of aggregate tables 10-11 from stored eligibility text:
code/11_regenerate_contraception_tables.py (aggregates only, no NCT IDs
in outputs).
"""
import re

CLASSIFIER_VERSION = "2.0"

ANCHOR = re.compile(r"contracept\w*|birth[-\s]control", re.I)
ADJ = r"(?:highly[-\s]effective|effective|efficient|adequate|reliable|acceptable|accepted|approved|appropriate)"
STRONG = re.compile(
    r"\b(?:must|shall|agree\w*|agreement|willing|required|require[sd]?|requirement\w*|"
    r"commit\w*|willingness|unwillingness|had to|have to|has to|need(?:s)? to|obliged|ready and able|"
    r"consent(?:s|ed)? to (?:use|practice|practise)|undertake\w* to)\b", re.I)
USE = re.compile(
    r"\b(?:use|using|used|uses|practice|practicing|practising|practise|maintain\w*|"
    r"continu\w+|adher\w+|compl(?:y|ies|ied)|employ\w*|utili[sz]\w*|take|taking|"
    r"follow\w*|satisf\w+|remain on|be on|stay on)\b", re.I)
NEG_EXCL = re.compile(
    r"\b(?:without|absence of|not (?:using|practicing|practising|protected|on)|"
    r"failure to|unable|unwilling|refus\w+|lack of|no effective|not practis\w+|not regularly|not contracepting|not taking|unless on|planning to discontinue)\b", re.I)
PROHIBIT = re.compile(
    r"(?:must not use|may not use|not permitted|prohibited|refrain from using|avoid using|"
    r"discontinu\w+ (?:the )?(?:use of )?(?:hormonal )?contracept\w*|stop using|not allowed|is not allowed|no use of hormonal|"
    r"contracept\w*[^.\n]{0,40}(?:not allowed|prohibited|not permitted))", re.I)
RECORDING = re.compile(
    r"\b(?:recorded|documented|history of|stable dose|concomitant|allowed hormonal|"
    r"will be recorded|use will be)\b", re.I)
LOCAL_REG = re.compile(r"consistent with local regulations", re.I)
HIGHLY = re.compile(r"highly[-\s]effective", re.I)
GENERIC = re.compile(ADJ, re.I)

METHODS = {
    "iud": r"intrauterine|intra-uterine|\bIUD\b|\bIUS\b",
    "implant": r"implanon|nexplanon|contraceptive implant|subcutaneous implant|subdermal implant|implants? of levonorgestrel|etonogestrel implant|"
               r"implantable contracept\w*|subdermal implant|levonorgestrel implant",
    "hormonal": r"hormonal contracept\w*|oral contracept\w*|combined oral|progestin|progestogen|"
                r"injectable (?:contracept\w*|progest\w*)|depot medroxyprogesterone|"
                r"contraceptive patch\w*|percutaneous contraceptive|vaginal ring|nuvaring|"
                r"birth control pill|contraceptive pill|depo-?provera|evra patch|essure|oestrogenic vaginal|estrogenic vaginal",
    "barrier": r"barrier (?:method|contracept\w*)|condom|diaphragm|cervical cap|occlusive cap|spermicid\w*",
}
METHODS_C = {k: re.compile(v, re.I) for k, v in METHODS.items()}
BARE_IMPLANT = re.compile(r"\bimplants?\b", re.I)
STERIL = re.compile(r"sterili[sz]ation|tubal (?:ligation|occlusion)|vasectomy|vasectomized|female sterilization|surgical sterilization", re.I)
STERIL_DEF = re.compile(
    r"post-?menopausal|menopausal|non[-\s]?child-?bearing|not of child-?bearing|"
    r"physiologically incapable|pre-?menarchal|hysterectomy|oophorectomy|salpingectomy|"
    r"defined as|definition|documentation of|self[-\s]?report|not of reproductive|not of child", re.I)

DUAL = re.compile(
    r"two (?:forms|methods)|double[-\s]barrier|\bdual\b|both a barrier|"
    r"(?:condom|barrier)[^.\n]{0,90}(?:spermicid\w*|in addition|plus|together with|combined with|in conjunction)|"
    r"spermicid\w*[^.\n]{0,90}(?:condom|barrier|intrauterine|\bIUD\b)|"
    r"highly[-\s]effective[^.\n]{0,160}(?:in combination with|plus|in addition to)[^.\n]{0,40}(?:barrier|condom)|"
    r"barrier method (?:in addition|plus|and)|in addition to a barrier|"
    r"in combination with (?:one |a |an )?(?:barrier|condom)", re.I)
DUAL_OPTIONAL = re.compile(r"condom with or without spermicid", re.I)

NUM = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
NUMVAL = {w: i + 1 for i, w in enumerate(
    ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"])}
DURATION = re.compile(
    r"(?:for|until|through|up to|at least|plus|and|minimum of)\s+(?:at least\s+)?\(?(" + NUM + r")\)?"
    r"(?:\s*\(\d+\))?\s*(day|week|month|year)s?\s*(?:\([^)]{0,25}\))?\s*"
    r"(?:after|following|post|afterward|thereafter)\b|"
    r"\b(" + NUM + r")(?:\s*\(\d+\))?\s*(day|week|month|year)s?\s*(?:\([^)]{0,25}\))?\s*"
    r"(?:after|following|afterward|thereafter)\b|"
    r"plus\s+\(?(" + NUM + r")\)?\s*(day|week|month|year)s?\b|"
    r"minimum of\s+\(?(" + NUM + r")\)?\s*(day|week|month|year)s?\b", re.I)

MALE_ACTOR = re.compile(
    r"\b(?:male|males|men|man)\b[^.\n]{0,80}\b(?:must|shall|agree\w*|willing|use|using|commit\w*|"
    r"required|practice|practicing|practising|abstain\w*|condom|birth[-\s]control|contracept\w*)\b|"
    r"\b(?:both genders|male and female|males and females|males or females|men and women|"
    r"fertile men)\b|"
    r"for (?:WOCBP|women of child-?bearing potential) and males\b|"
    r"\bmale\b[^.\n]{0,40}\bbirth[-\s]control\b|"
    r"\bmale (?:patients|participants|subjects)\b[^.\n]{0,160}(?:absence of|without|not protected)[^.\n]{0,80}(?:contracept\w*|birth[-\s]control)|"
    r"\bmale (?:participant|subject|patient)\b[^.\n]{0,120}not protected by[^.\n]{0,60}(?:contracept\w*|birth[-\s]control)", re.I)
MALE_STERILE_ONLY = re.compile(r"male partner who is (?:sterile|sterili[sz]ed)", re.I)

PREG_TEST = re.compile(
    r"pregnancy test\w*|testing for pregnancy|test(?:s|ing)? to rule out pregnancy|"
    r"pregnancy testing|rule out pregnancy|serum hcg|urine hcg|β-hcg|beta-hcg|negative[^.\n]{0,30}hcg|hcg[^.\n]{0,30}pregnan", re.I)
WOCBP = re.compile(
    r"child[-\s]?bearing potential|\bWOCBP\b|women of reproductive|"
    r"(?<!loss of )reproductive potential|potential to become pregnant|"
    r"capable of becoming pregnant", re.I)
ABSTINENCE = re.compile(r"abstinen\w*|abstain\w*", re.I)


def _segments(text):
    """Clause segments: lines, further split on sentence ends for long lines.
    Returns list of (start, end, segment_text)."""
    segs = []
    pos = 0
    for line in text.split("\n"):
        start = pos
        pos += len(line) + 1
        if len(line) <= 600:
            if line.strip():
                segs.append((start, start + len(line), line))
        else:
            # split long paragraph lines into sentences
            off = 0
            for part in re.split(r"(?<=[.;])\s+(?=[A-Z0-9(])", line):
                if part.strip():
                    segs.append((start + off, start + off + len(part), part))
                off += len(part) + 1
    return segs


def _seg_index(segs, pos):
    for i, (s, e, _) in enumerate(segs):
        if s <= pos < e or (i == len(segs) - 1 and pos >= s):
            return i
    return None


def _anchor_contexts(text, segs):
    """For each anchor occurrence: (seg_idx, context_text) where context is
    the anchor segment plus a preceding segment when it introduces a list /
    requirement ('one of the following', ends with ':'), and following
    segments when the anchor segment introduces a method list."""
    out = []
    for m in ANCHOR.finditer(text):
        i = _seg_index(segs, m.start())
        if i is None:
            continue
        ctx = segs[i][2]
        if i > 0:
            prev = segs[i - 1][2]
            if re.search(r"following|one of|:\s*$", prev, re.I) and (
                    STRONG.search(prev) or USE.search(prev) or len(prev) < 200):
                ctx = prev + " " + ctx
        out.append((i, ctx))
    return out


def _segment_required(ctx):
    """Requirement verdict for one anchor context. Returns (required, cue)."""
    if PROHIBIT.search(ctx) and not re.search(
            r"\b(?:agree\w*|must|shall|required|willing\w*|had to)\b", ctx, re.I):
        # prohibition-only clause; another clause may still impose a requirement
        if not NEG_EXCL.search(ctx):
            return False, "prohibition-only"
    if LOCAL_REG.search(ctx) and not STRONG.search(ctx) and not NEG_EXCL.search(ctx):
        return False, "local-reg-boilerplate"
    if NEG_EXCL.search(ctx):
        return True, "exclusion-phrasing"
    if STRONG.search(ctx):
        # 'requirement(s)' as a noun alone ("contraception requirements")
        # still counts: it is the requirement being referenced.
        return True, "strong-verb"
    if USE.search(ctx):
        # use-verb counts when it governs a qualified anchor, a method/
        # measures/guidance object, or sits in population/duration context;
        # bare concomitant-medication use does not.
        if RECORDING.search(ctx) and not re.search(r"failure rate", ctx, re.I) and (
                re.search(r"stable dose|allowed hormonal|concomitant", ctx, re.I) or
                re.search(r"(?:recorded|documented|history of)[^.\n]{0,80}"
                          r"(?:contracept\w*|birth[-\s]control)|"
                          r"(?:contracept\w*|birth[-\s]control)[^.\n]{0,80}"
                          r"(?:recorded|documented)", ctx, re.I)):
            return False, "recording/stable-dose"
        if re.search(r"\btaking (?:allowed )?hormonal contracept", ctx, re.I):
            return False, "concomitant-medication"
        if GENERIC.search(ctx) or re.search(
                r"(?:method|measure|guidance|requirement|form|regimen)s?\b|barrier|sexually active|advised|recommended|compl\w+ with|adher\w+ to|"
                r"child-?bearing|reproductive potential|during|throughout|for the duration|"
                r"\bfor\s+(?:\d+|one|two|three|four|five|six)\b|until|abstinen", ctx, re.I):
            return True, "use-verb-qualified"
        return False, "use-verb-unqualified"
    # bare fragment: qualified anchor as an eligibility bullet
    if GENERIC.search(ctx) and (
            len(ctx.strip()) < 220 or re.search(
                r"\bfor\b|during|throughout|until|child-?bearing|male|female|women|men\b|"
                r"sexually active|after", ctx, re.I)):
        return True, "fragment"
    if re.search(r"\busage of\b|\buse of\b", ctx, re.I) and re.search(
            r"during|throughout|within \d+ (?:day|week|month)|after", ctx, re.I):
        return True, "fragment"
    if re.search(r"abstinen\w*[^.\n]{0,60}\bor\b|\bor\b[^.\n]{0,60}abstinen", ctx, re.I):
        return True, "abstinence-alternative"
    return False, "mention-only"


def classify_contraception_v2(text):
    t = text or ""
    preg_mention = bool(re.search(r"pregnan", t, re.I))
    contra_mention = bool(ANCHOR.search(t))
    segs = _segments(t)
    contexts = _anchor_contexts(t, segs)

    required = False
    cues = []
    req_seg_idx = set()
    for i, ctx in contexts:
        r, cue = _segment_required(ctx)
        cues.append(cue)
        if r:
            required = True
            req_seg_idx.add(i)

    # highly effective: phrase within 120 chars of an anchor
    highly = False
    for m in HIGHLY.finditer(t):
        if ANCHOR.search(t[max(0, m.start() - 120): m.end() + 120]):
            highly = True
            break

    # methods: anchor segments + method-list expansion after a segment
    # that introduces a list (':' or 'following' or 'methods')
    method_texts = []
    seen = set()
    for i, ctx in contexts:
        if i not in seen:
            method_texts.append(segs[i][2]); seen.add(i)
        if re.search(r":\s*$|following|methods?\s*(?:include|:)", segs[i][2], re.I):
            for j in range(i + 1, min(i + 9, len(segs))):
                if j not in seen:
                    method_texts.append(segs[j][2]); seen.add(j)
    # also: requirement segment introducing a list whose items name methods
    # but contain no anchor themselves (agree to one of the following: ...)
    for i, (s, e, seg) in enumerate(segs):
        if re.search(r"one of the following|following methods", seg, re.I) and (
                STRONG.search(seg) or USE.search(seg) or ANCHOR.search(seg)):
            for j in range(i, min(i + 9, len(segs))):
                if j not in seen:
                    method_texts.append(segs[j][2]); seen.add(j)
    for s_, e_, seg in segs:
        if re.search(r"\bcondoms?\b", seg, re.I) and (STRONG.search(seg) or USE.search(seg)) \
                and seg not in method_texts:
            method_texts.append(seg)
    methods = []
    for name, pat in METHODS_C.items():
        if any(pat.search(x) for x in method_texts):
            methods.append(name)
    if "implant" not in methods and any(
            BARE_IMPLANT.search(x) for x in method_texts
            if re.search(r"levonorgestrel|etonogestrel|contracept|birth[-\s]control|"
                         r"following|method", x, re.I)):
        methods.append("implant")
    # sterilization counts only as a named option in a requirement/list
    # context, never as a non-childbearing definition
    for x in method_texts:
        if STERIL.search(x) and not STERIL_DEF.search(x) and (
                STRONG.search(x) or USE.search(x) or
                re.search(r"\bor\b|following|method", x, re.I)):
            if "sterilization" not in methods:
                methods.append("sterilization")
            break
    specified = bool(methods) and contra_mention

    dual_texts = method_texts + [ctx for _, ctx in contexts]
    dual_hits = [x for x in dual_texts
                 if any(k in x.lower() for k in
                        ("spermicid", "barrier", "condom", "dual", "double",
                         "two form", "two method", "combination"))
                 and DUAL.search(x)]
    dual = bool(dual_hits) and contra_mention and not (
        all(DUAL_OPTIONAL.search(x) for x in dual_hits) and
        not any(re.search(r"double[-\s]barrier|two (?:forms|methods)|\bdual\b|"
                          r"in combination with", x, re.I) for x in dual_hits))

    # post-treatment duration tied to an anchor (or condom/male) clause
    dur_months = None
    dur_texts = [segs[i][2] for i in sorted(seen)] if seen else []
    if not dur_texts:
        dur_texts = [ctx for _, ctx in contexts]
    for x in dur_texts:
        if not (ANCHOR.search(x) or re.search(r"condom|abstinen", x, re.I)):
            continue
        for m in DURATION.finditer(x):
            if re.search(r"menstruation|menses|menopause|menstrual",
                         x[m.end(): m.end() + 35], re.I):
                continue
            g = [v for v in m.groups() if v is not None]
            if len(g) < 2:
                continue
            n_raw, unit = g[0].lower(), g[1].lower()
            n = NUMVAL.get(n_raw, None)
            if n is None:
                try:
                    n = int(n_raw)
                except ValueError:
                    continue
            months = n / 30.44 if unit == "day" else n * 7 / 30.44 if unit == "week" \
                else n if unit == "month" else n * 12
            if 0 < months <= 36:
                dur_months = max(dur_months or 0, round(months, 2))

    # male-partner requirement
    male_req = False
    if required or contra_mention:
        for s, e, seg in segs:
            low = seg.lower()
            if not any(k in low for k in ("male", "men", "partner", "gender")):
                continue
            if not (ANCHOR.search(seg) or re.search(r"condom|vasectomy|abstinen", seg, re.I)):
                continue
            if re.search(r"(?:intercourse|sex) with men\b", seg, re.I) and not re.search(
                    r"\bmale (?:subjects|participants|patients)\b|\bmen must\b", seg, re.I):
                continue
            if MALE_STERILE_ONLY.search(seg) and not re.search(
                    r"\b(?:must|agree\w*|willing|commit\w*)\b", seg, re.I):
                continue
            if MALE_ACTOR.search(seg):
                # segment itself must carry a requirement cue, or be a
                # both-genders/male-and-female fragment of a required trial
                r, _ = _segment_required(seg) if ANCHOR.search(seg) else (False, "")
                if r or re.search(r"\b(?:must|agree\w*|willing|commit\w*|required)\b", seg, re.I) \
                        or (required and re.search(
                            r"both genders|male and female|males and females|"
                            r"males or females|men and women|fertile men|and males\b", seg, re.I)):
                    male_req = True
                    break

    if not preg_mention and not contra_mention:
        tier = 0
    elif not contra_mention:
        tier = 1
    elif not required:
        tier = 2
    elif highly or specified or dual:
        tier = 4
    else:
        tier = 3
    return {
        "tier": tier,
        "preg_mention": preg_mention, "contra_mention": contra_mention,
        "contra_required": required,
        "highly_effective": highly, "methods_specified": ";".join(methods),
        "methods_specified_bool": specified,
        "dual_method": dual,
        "post_tx_duration_months": dur_months,
        "post_tx_duration": dur_months is not None,
        "male_partner_req": male_req,
        "pregnancy_test": bool(PREG_TEST.search(t)),
        "wocbp_mention": bool(WOCBP.search(t)),
        "abstinence_option": bool(ABSTINENCE.search(t)),
        "cues": cues,
    }
