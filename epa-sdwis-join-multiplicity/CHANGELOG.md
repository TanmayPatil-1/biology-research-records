# Changelog

## 2026-12-30 (Preliminary)
- Independent fresh pull of EPA ECHO SDWA bulk file; byte-identical
  SHA-256 to an earlier pull (same 2026Q3 vintage), exact replication of its totals.
- Correction: 1,005,694 rows have blank VIOLATION_ID (enforcement-only,
  blank category and enforcement category). Excluding them, unique
  violations are 5,417,898 (not 5,548,512); rows-with-ID per
  violation 2.68, naive all-rows per unique violation 2.87.
- New slices: violation category/code, health flag, era (incl.
  2019+/2021+ state factors), current system size and type.
- Documentation audit with exact wording; uptake census (n=12 coded).
- Consequence: state count/rate ranks naive vs deduplicated.

## 2026-12-30 (publish lane)
- Independent rerun from fresh download: generated results identical.
- Claims/accessibility fixes applied; Preliminary publication.
