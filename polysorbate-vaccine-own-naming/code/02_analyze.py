"""Shared SPL parsing/classification per PRESTATE.md frozen definitions.
Stdlib only. Per-doc rows are scratch-only; results/ gets aggregates only.
"""
import json, os, re, xml.etree.ElementTree as ET

NS = {"h": "urn:hl7-org:v3"}
HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.join(HERE, "..", "scratch")

REPACKAGER_RE = re.compile(r"A-S|Dispensing Solutions|repackag", re.I)
HOMEOPATH_RE = re.compile(r"homeopath", re.I)
POLY_RE = re.compile(r"\bpolysorbate\b", re.I)
TWEEN_RE = re.compile(r"\btween\b", re.I)
LATEX_RE = re.compile(r"\blatex\b", re.I)
LATEX_NEG_RE = re.compile(r"not made with (natural rubber )?latex|latex[- ]free|does not contain (natural rubber )?latex|no natural rubber latex", re.I)
# repaired 2026-12-30: original matched "not made with natural rubber latex"
LATEX_POS_RE = re.compile(r"(?<!not )contains (natural rubber )?latex|(?<!not )made with natural rubber latex|(?<!are )contains natural rubber latex", re.I)
SUBSTITUTE_RES = [re.compile(p, re.I) for p in [
    r"any (component|ingredient)",
    r"any of the components",
    # repair 2026-12-30 (hand-validation S19 miss): possessive variant
    r"any of (its|the) (components|ingredients)",
    r"components? of (the )?(vaccine|product)",
    r"ingredients? of (the )?(vaccine|product)",
    r"hypersensitiv\w* to any",
    r"allergic to any",
]]
AMOUNT_RE = re.compile(
    r"\d+(?:\.\d+)?\s*(?:mcg|µg|ug|mg|g|%|ml|iu)\b", re.I)

COMPOSITION_CODES = {"34089-3", "34069-5", "44425-7", "43678-2"}  # Desc, HowSupplied, storage, DosageForms
WARNING_CODES = {"34070-3", "43685-7", "34071-1", "34072-9"}      # Contra, Warnings&Prec, legacy Warnings, Precautions
CONTRA_CODE = "34070-3"


def labeler_of(title):
    m = re.search(r"\[(.*?)\]\s*$", title)
    return m.group(1) if m else ""


def brand_of(title):
    b = title.split("(")[0].strip()
    b = re.sub(r"\[.*?\]\s*$", "", b).strip()
    # strip trailing season/form words only when no parenthetical generic existed
    b = re.sub(r"\s+", " ", b).upper()
    return b


def _text(elem):
    if elem is None:
        return ""
    return " ".join("".join(elem.itertext()).split())


def parse_spl(setid):
    path = os.path.join(SCRATCH, "xml", setid + ".xml")
    root = ET.parse(path).getroot()
    doc_code = root.find("h:code", NS)
    eff = root.find("h:effectiveTime", NS)
    sections = {}          # code -> full text (incl nested, incl excerpt)
    section_titles = {}
    excerpts = {}          # code -> highlights excerpt text
    sb = root.find(".//h:structuredBody", NS)
    if sb is not None:
        for comp in sb.findall("h:component", NS):
            sec = comp.find("h:section", NS)
            if sec is None:
                continue
            code_el = sec.find("h:code", NS)
            code = code_el.get("code") if code_el is not None else "?"
            sections.setdefault(code, []).append(_text(sec))
            section_titles.setdefault(code, []).append(_text(sec.find("h:title", NS)))
            exc = []
            for e in sec.iter():
                if e.tag.endswith("}excerpt"):
                    exc.append(_text(e))
            if exc:
                excerpts.setdefault(code, []).append(" ".join(exc))
    sections = {k: " ".join(v) for k, v in sections.items()}
    excerpts = {k: " ".join(v) for k, v in excerpts.items()}
    # ingredient names (product data elements)
    ingredients = []
    for ing in root.findall(".//h:ingredient", NS):
        name_el = ing.find(".//h:ingredientSubstance/h:name", NS)
        if name_el is not None:
            ingredients.append(_text(name_el))
    full_text = _text(root)
    return {
        "doc_code": doc_code.get("code") if doc_code is not None else None,
        "doc_code_name": doc_code.get("displayName") if doc_code is not None else None,
        "effective": eff.get("value") if eff is not None else None,
        "sections": sections,
        "section_titles": section_titles,
        "excerpts": excerpts,
        "ingredients": ingredients,
        "full_text": full_text,
    }


def classify(entry):
    """entry: {setid,title,...} from DailyMed listing. Returns row dict (scratch)."""
    title = entry["title"]
    lab = labeler_of(title)
    spl = parse_spl(entry["setid"])
    comp_text = " ".join(spl["sections"].get(c, "") for c in COMPOSITION_CODES)
    ing_text = " ".join(spl["ingredients"])
    warn_text = " ".join(spl["sections"].get(c, "") for c in WARNING_CODES)
    contra_excerpt = spl["excerpts"].get(CONTRA_CODE, "")
    warn_excerpt = " ".join(spl["excerpts"].get(c, "") for c in WARNING_CODES)

    poly_comp = bool(POLY_RE.search(comp_text) or POLY_RE.search(ing_text))
    poly_full = bool(POLY_RE.search(spl["full_text"]))
    # amount proximity in composition territory (+ ingredient list has no amounts)
    amount = False
    amount_phrases = []
    for m in POLY_RE.finditer(comp_text):
        window = comp_text[max(0, m.start() - 200): m.end() + 200]
        am = AMOUNT_RE.search(window)
        if am:
            amount = True
            amount_phrases.append(am.group(0))
    substitute = any(r.search(warn_text) for r in SUBSTITUTE_RES)
    latex = bool(LATEX_RE.search(spl["full_text"]))
    return {
        "setid": entry["setid"],
        "title": title,
        "labeler": lab,
        "brand": brand_of(title),
        "published_date": entry.get("published_date"),
        "spl_version": entry.get("spl_version"),
        "doc_code": spl["doc_code"],
        "doc_code_name": spl["doc_code_name"],
        "effective": spl["effective"],
        "repackager": bool(REPACKAGER_RE.search(lab)),
        "homeopathic_text": bool(HOMEOPATH_RE.search(title) or HOMEOPATH_RE.search(lab)
                                 or HOMEOPATH_RE.search(spl["full_text"])),
        "poly_composition": poly_comp,
        "poly_fulltext": poly_full,
        "poly_ingredient_list": bool(POLY_RE.search(ing_text)),
        "own_named_warnings": bool(POLY_RE.search(warn_text)),
        "own_named_highlights_contra": bool(POLY_RE.search(contra_excerpt)),
        "own_named_highlights_any_warn": bool(POLY_RE.search(warn_excerpt)),
        "tween_in_warnings": bool(TWEEN_RE.search(warn_text)),
        "generic_substitute": substitute,
        "amount_proximity": amount,
        "amount_phrases": amount_phrases[:3],
        "latex_any": latex,
        "latex_negation": bool(LATEX_NEG_RE.search(spl["full_text"])),
        "latex_contains": bool(LATEX_POS_RE.search(spl["full_text"])),
        "section_codes": sorted(spl["sections"].keys()),
        "_warn_text": warn_text,
        "_comp_text": comp_text,
        "_contra_excerpt": contra_excerpt,
    }


def aggregates(rows):
    """rows: kept (original-packager, non-homeopathic) docs."""
    poly = [r for r in rows if r["poly_composition"]]
    def brands(rs):
        return len({r["brand"] for r in rs})
    return {
        "docs": len(rows),
        "brands": brands(rows),
        "poly_docs": len(poly),
        "poly_brands": brands(poly),
        "poly_fulltext_docs": sum(r["poly_fulltext"] for r in rows),
        "own_named_docs": sum(r["own_named_warnings"] for r in poly),
        "own_named_brands": brands([r for r in poly if r["own_named_warnings"]]),
        "own_named_highlights_contra_docs": sum(r["own_named_highlights_contra"] for r in poly),
        "generic_substitute_docs": sum(r["generic_substitute"] for r in poly),
        "generic_substitute_brands": brands([r for r in poly if r["generic_substitute"]]),
        "amount_docs": sum(r["amount_proximity"] for r in poly),
        "amount_brands": brands([r for r in poly if r["amount_proximity"]]),
        "latex_docs": sum(r["latex_any"] for r in rows),
        "latex_brands": brands([r for r in rows if r["latex_any"]]),
        "latex_negation_docs": sum(r["latex_negation"] for r in rows),
        "latex_contains_docs": sum(r["latex_contains"] for r in rows),
        "tween_in_warnings_poly_docs": sum(r["tween_in_warnings"] for r in poly),
    }

# --- census driver ---

frames = json.load(open(os.path.join(SCRATCH, "frames.json")))

def kept(rows):
    return [r for r in rows if not r["repackager"] and not r["homeopathic_text"]]

primary = [classify(e) for e in frames["vaccine"]["data"]]
pk = kept(primary)
print("primary hits", len(primary),
      "repackager", sum(r["repackager"] for r in primary),
      "homeopathic(non-repack)", sum(r["homeopathic_text"] and not r["repackager"] for r in primary),
      "kept", len(pk))
print("primary aggregates", json.dumps(aggregates(pk), indent=1))

prim_ids = {r["setid"] for r in primary}
audit = {}
for q in ["toxoid", "immunization"]:
    rows = [classify(e) for e in frames[q]["data"] if e["setid"] not in prim_ids]
    audit[q] = rows
    k = kept(rows)
    print(q, "misses", len(rows), "kept(non-repack,non-homeo)", len(k))
    for r in rows:
        print("  MISS", r["brand"], "|", r["labeler"], "| repack", r["repackager"],
              "| homeo", r["homeopathic_text"], "| doc", r["doc_code_name"],
              "| poly", r["poly_composition"], "| own", r["own_named_warnings"],
              "| subst", r["generic_substitute"], "| amount", r["amount_proximity"],
              "| latex", r["latex_any"])

# polysorbate doc detail (scratch print only)
print("--- poly docs (kept primary)")
for r in sorted([r for r in pk if r["poly_composition"]], key=lambda x: x["brand"]):
    print(r["brand"], "| own", r["own_named_warnings"], "| hl", r["own_named_highlights_contra"],
          "| subst", r["generic_substitute"], "| amount", r["amount_proximity"], r["amount_phrases"],
          "| inglist", r["poly_ingredient_list"], "| eff", r["effective"], "| pub", r["published_date"])
print("--- poly fulltext but not composition (kept primary)")
for r in pk:
    if r["poly_fulltext"] and not r["poly_composition"]:
        print(r["brand"])
print("--- no-substitute poly docs")
for r in pk:
    if r["poly_composition"] and not r["generic_substitute"]:
        print(r["brand"], "| warn excerpt:", r["_contra_excerpt"][:160])
print("--- effective dates kept primary: min/max",
      min(r["effective"] or "" for r in pk), max(r["effective"] or "" for r in pk))
import collections
print("doc codes kept", collections.Counter(r["doc_code_name"] for r in pk))
print("section code presence (kept): contra", sum("34070-3" in r["section_codes"] for r in pk),
      "warnprec", sum("43685-7" in r["section_codes"] for r in pk),
      "legacy34071", sum("34071-1" in r["section_codes"] for r in pk),
      "legacy34072", sum("34072-9" in r["section_codes"] for r in pk),
      "desc", sum("34089-3" in r["section_codes"] for r in pk))

def strip(rows):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]
json.dump({"primary": strip(primary), "audit": {q: strip(v) for q, v in audit.items()}},
          open(os.path.join(SCRATCH, "rows.json"), "w"), indent=1)
# full texts for hand-validation sampling (scratch only)
json.dump({r["setid"]: {"brand": r["brand"], "warn": r["_warn_text"],
                        "comp": r["_comp_text"], "contra_excerpt": r["_contra_excerpt"]}
           for r in primary + [x for v in audit.values() for x in v]},
          open(os.path.join(SCRATCH, "texts.json"), "w"))
print("wrote scratch/rows.json, scratch/texts.json")
