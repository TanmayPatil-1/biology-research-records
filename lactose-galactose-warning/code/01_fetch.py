#!/usr/bin/env python3
"""Fetch step for lactose-galactose-warning.

The census fetch and classification are combined in 02_analyze.py
(single openFDA pull, definitions frozen in PRESTATE.md); this step
only reports the frozen frame. Raw documents stay in scratch and
are never committed. No key is needed for openFDA and none is
carried here. HTTP 429 is a hard stop for the provider.
"""
def main():
    print("Frame: openFDA drug/label, effective 2024-2026, original packager;")
    print("Rx oral + lactose in description, lactulose-active excluded;")
    print("OTC inactive-ingredient denominator field (asymmetry stated).")
    print("Live fetch+classify runs in code/02_analyze.py.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
