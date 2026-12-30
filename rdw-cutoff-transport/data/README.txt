Downloaded NHANES XPT files do NOT go here: code/download_nhanes.py
fetches them into scratch outside this package tree
($OPENBIOLOGY_SCRATCH, else $RECORD_SCRATCH, else $NHANES_DATA_DIR,
else a temp-dir folder; reproduce.sh uses a fresh temp dir and
deletes it on exit). Raw NHANES data are NOT redistributed in this
package; this directory holds only this provenance note.
