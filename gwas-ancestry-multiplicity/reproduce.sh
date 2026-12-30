#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
curl -L -o "$tmp/ancestry.tsv" https://ftp.ebi.ac.uk/pub/databases/gwas/releases/latest/gwas-catalog-ancestry.tsv
curl -L -o "$tmp/studies.tsv" https://ftp.ebi.ac.uk/pub/databases/gwas/releases/latest/gwas-catalog-download-studies-v1.0.3.1.tsv
md5sum "$tmp"/*.tsv
python3 code/analysis.py "$tmp/ancestry.tsv" "$tmp/studies.tsv" results
echo "Compare with README: latest snapshot moves; audited release is 2026-12-08."
