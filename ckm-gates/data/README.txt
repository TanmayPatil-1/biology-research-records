# data/ — reproduction cache only, NOT shipped

`reproduce.sh` fresh-downloads public NHANES XPT files from CDC/NCHS
into this directory (URLs + SHA-256 recorded in
`results/summary.json`). Never copy local analysis-era files here —
in particular never reuse truncated 1999–2004 MCQ copies (see README
caveat 6). Delete all `*.xpt` before any public staging: aggregates
only, no raw participant microdata may ship.
