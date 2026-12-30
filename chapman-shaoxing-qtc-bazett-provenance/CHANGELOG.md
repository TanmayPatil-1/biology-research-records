# Changelog — Chapman–Shaoxing QTc Bazett provenance package

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance. Metadata audit only — no
waveforms, no model trained. Entries below record fixes, reproduction
evidence, and packaging changes only; no entry here changes the status
label, and no promotion is logged.

## 2026-12-30 — Independent re-run from public source; package hardened

- Fresh download of the three figshare workbooks (files 15653771,
  15653762, 15651293) to scratch outside the package; md5 and sha256
  match the values in the README and the figshare API. Recomputed
  independently of the original audit script: n=10,646; Bazett 100%
  within 2 ms (bias −0.88 ms, max |error| 1.78 ms, 99.1% residuals
  negative); Fridericia/Framingham/Hodges MAE 23.8/25.6/19.0 ms;
  prolonged shipped 2,275 (21.4%) vs Fridericia 910 (8.5%);
  shipped-only 1,483, Fridericia-only 118 (all rate <60); ≥500 ms
  577 vs 172; rate-strata, adult-only, sinus-subset, QTIE (58),
  fiducial ×2 ms exactness (10,646/10,646), and axis-range counts all
  reproduced. No headline number changed.
- Wording fix: "recoverable exactly" → "identified within 2 ms"; the
  −0.88 ms systematic offset and its threshold consequence (Bazett
  recomputed labels 22.2% prolonged vs shipped 21.4%) are now stated
  as a load-bearing qualifier.
- Packaging fixes: raw workbooks and the row-level derived CSV from
  the working audit are excluded from the package and are no longer
  produced by the shipped code (aggregate outputs only); download is
  hash-verified into scratch outside the tree; house README sections,
  MIT + CC BY 4.0 license files, `.gitignore`, `data/README.txt`,
  `requirements.txt`, one-command `reproduce.sh` with headline
  self-check, and a rate-strata figure were added. The figshare API
  records no license for the three workbooks (null fields, checked
  2026-12-30), so no source data are redistributed.
- Open item: a clean-venv install of the pinned `requirements.txt`
  set has not yet been verified for this record (the re-run used
  system Python 3.12.3 packages: numpy 1.26.4, pandas 2.1.4,
  openpyxl 3.1.2, matplotlib 3.6.3 for the figure). Verify before
  promotion.

## 2026-12-30 — Initial audit (Preliminary)

First audit of the shipped `QTCorrected` field against Bazett,
Fridericia, Framingham, and Hodges recomputations, with threshold,
rate-strata, and secondary provenance checks, from the open figshare
workbooks. Produced with substantial AI assistance directed by Tanmay
Patil, who holds responsibility for the work.
