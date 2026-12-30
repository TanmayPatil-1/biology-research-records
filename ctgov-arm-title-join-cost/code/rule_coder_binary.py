#!/usr/bin/env python3
"""Deterministic BINARY rule coder Written BEFORE seeing any
sample titles (prestated PRESTATE.md L2). Applied blind to AI codes.
MATERIAL = positional pairing assigns >=1 arm to a flow group of different
identity, or mapping indeterminable from titles alone. SAFE = positional
pairing identity-correct/determinable despite wording differences.
Reads /tmp hand dump, writes NCTId->code JSON (codes only). Diff-count
trials excluded (regroup, count only)."""
import json, re, sys

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

def toks(s):
    return set(norm(s).split())

PLACEHOLDER_WORDS = {"arm", "group", "cohort", "treatment", "experimental",
                     "control", "intervention", "part", "stage", "phase"}

def is_placeholder(title):
    t = norm(title).split()
    if not t:
        return True
    if len(t) == 1 and (len(t[0]) <= 2 or t[0].isdigit()):
        return True
    return all(w in PLACEHOLDER_WORDS or len(w) <= 2 or w.isdigit()
               for w in t)

def jac(x, y):
    X, Y = toks(x), toks(y)
    return len(X & Y) / max(1, len(X | Y))

def binary_code(arm, flow):
    na, nb = [norm(x) for x in arm], [norm(x) for x in flow]
    if set(na) == set(nb):
        return "MATERIAL" if na != nb else "SAFE"
    if len(set(na)) < len(na) or len(set(nb)) < len(nb):
        return "MATERIAL"  # duplicate titles: ambiguous identity
    # placeholder/code arms facing specific flow titles: indeterminable
    ph_arm = [is_placeholder(x) for x in arm]
    ph_flow = [is_placeholder(x) for x in flow]
    if any(ph_arm) and not all(ph_flow):
        return "MATERIAL"
    if any(ph_flow) and not all(ph_arm):
        return "MATERIAL"
    # confident non-identity assignment = detected swap
    cand = sorted(((jac(x, y), i, j) for i, x in enumerate(arm)
                   for j, y in enumerate(flow)), reverse=True)
    used_a, used_b, assign = set(), set(), {}
    for score, i, j in cand:
        if i not in used_a and j not in used_b:
            used_a.add(i); used_b.add(j); assign[i] = (j, score)
    moved = [(i, j, s) for i, (j, s) in assign.items() if i != j]
    if moved and all(s >= 0.5 for _, _, s in moved) and \
            all(assign[i][1] >= 0.34 for i in assign):
        return "MATERIAL"
    # positional pairs with zero word overlap: indeterminable unless a
    # single such pair is resolvable by elimination
    zero = [i for i, (x, y) in enumerate(zip(arm, flow))
            if not (toks(x) & toks(y))]
    if len(zero) >= 2:
        return "MATERIAL"
    if len(zero) == 1 and len(arm) == 1:
        return "SAFE"  # single arm: only possible pairing
    return "SAFE"

if __name__ == "__main__":
    sample = json.load(open(sys.argv[1]))
    out = {g["nct"]: binary_code(g["arm"], g["flow"])
           for g in sample if g["kind"] in ("same", "positional")}
    with open(sys.argv[2], "w") as f:
        json.dump(out, f, indent=1)
    from collections import Counter
    print(len(out), Counter(out.values()))
