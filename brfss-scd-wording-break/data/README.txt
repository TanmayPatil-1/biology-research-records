No raw data are shipped in this record. reproduce.sh downloads the
public BRFSS files into a temporary scratch directory outside the
package tree, verifies SHA-256 against results/provenance.json, and
deletes the scratch (including raw microdata) on exit. Only aggregate
results are committed.
