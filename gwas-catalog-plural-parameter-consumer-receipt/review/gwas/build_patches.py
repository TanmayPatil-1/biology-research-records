"""Build a wire-only correction plus an optional, conservative exact-label experiment."""

from pathlib import Path
from hashlib import sha256
import difflib
import argparse
import types

RELEASE = "e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3"
SCRIPT = "plugins/life-science-research/skills/locus-to-gene-mapper-skill/scripts/map_locus_to_gene.py"
SHA = "9844fcad187346a045712ef2975691f20028308349c9f772b5c13065248cb543"
WIRE = '"show_child_traits": show_child_traits'
ALT = '"show_child_trait": show_child_traits'
HELPER = '''def catalog_exact_id(trait: str) -> str | None:
    """Return one exact Catalog label across all pages. Decline partial results."""
    matches: set[str] = set()
    for page in range(5):
        params: dict[str, Any] = {"efo_trait": trait}
        if page:
            params["page"] = page
        result = safe_get_json(f"{GWAS_BASE}/v2/efo-traits", params=params)
        info = coerce_dict(result.get("page"))
        if info.get("number") != page:
            return None
        rows = coerce_dict(result.get("_embedded")).get("efo_traits") or []
        for row in coerce_list_of_dicts(rows):
            label = str(row.get("efo_trait") or "").strip()
            if label.casefold() == trait.strip().casefold() and row.get("efo_id"):
                matches.add(str(row["efo_id"]))
        if page + 1 >= int(info["totalPages"]):
            return next(iter(matches)) if len(matches) == 1 else None
    return None


'''
SELECT = """        catalog_id = catalog_exact_id(trait_query)
        docs = [
            doc for doc in coerce_list_of_dicts(docs)
            if catalog_id and doc.get("short_form") == catalog_id
        ]
        if not docs:
            warnings.append(
                "No unique exact Catalog label confirmed in OLS. Using free text "
                "only unless efo_id was provided."
            )
"""


def only(s, before, after):
    if s.count(before) != 1:
        raise ValueError("unexpected context: " + before[:48])
    return s.replace(before, after)


def load_src(root):
    b = (root / SCRIPT).read_bytes()
    if sha256(b).hexdigest() != SHA:
        raise ValueError("Expected upstream script at " + RELEASE)
    return b.decode()


def wire(s):
    return only(s, WIRE, ALT)


def strict(s):
    s = only(s, "def resolve_efo(", HELPER + "def resolve_efo(")
    s = only(s, '"local": "true"', '"local": "false"')
    s = only(
        s,
        '        if not docs:\n            warnings.append("No EFO hit found for trait_query; continuing with free-text only.")\n',
        SELECT,
    )
    s = only(s, '        efo_id = top.get("obo_id")', "        efo_id = catalog_id")
    # Normalize only compact prefix:number IDs for the wire, leaving other syntax untouched.
    s = only(
        s,
        '    efo_id = explicit_efo_id or efo_payload.get("efo_id")',
        """    efo_id = explicit_efo_id or efo_payload.get("efo_id")
    if efo_id and re.fullmatch(r"[A-Za-z][A-Za-z0-9]*:[0-9]+", str(efo_id)):
        efo_id = str(efo_id).replace(":", "_", 1)""",
    )
    return s


def variants(src):
    return {
        "upstream": src,
        "wire": wire(src),
        "exact": strict(src),
        "combined": strict(wire(src)),
    }


def module(code, path):
    m = types.ModuleType("mapper_replay")
    m.__file__ = str(path)
    exec(compile(code, str(path), "exec"), m.__dict__)
    return m


def patch(a, b):
    return "".join(
        difflib.unified_diff(
            a.splitlines(True), b.splitlines(True), "a/" + SCRIPT, "b/" + SCRIPT, n=2
        )
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    src = load_src(args.root)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, fn in [("wire", wire), ("exact-label", strict)]:
        (args.out / (name + ".patch")).write_text(patch(src, fn(src)))
