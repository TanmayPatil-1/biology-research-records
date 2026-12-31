# Does the parameter comparison survive a different row cap?

**31 December 2026 · AI-assisted internal software check · Frozen HTTP responses**

A standalone reimplementation reproduced the ordered selection hashes for the two default input forms. It also matched all four default-versus-full comparisons in `cap.csv`. It reads response pages directly and never imports or executes the external caller.

| Catalog label | Name + ID, 500 per route | 600 per route (default) | 800 per route | All rows on both routes | ID only, 1,200 (default) | ID only, all |
|---|---:|---:|---:|---:|---:|---:|
| asthma | 0 | 0 | 0 | 5 | 0 | 5 |
| breast cancer | 0 | 6 | 5 | 17 | 8 | 17 |

Cells count replacements among 25 selected keys when changing `show_child_traits=True` to `show_child_trait=True` on the ID request. The name + ID cases use explicit Catalog IDs and also request the original text. Their total budgets are twice the displayed per-route caps. “All” uses every available row from each route. The [full table](selection.csv) records actual row counts and ordered selection digests.

- **Unmodified name-only input.** On both frozen lookups, the first local OLS result supplied an ID that returned zero rows with either spelling. The 600 text rows alone reproduced both name-only outputs. The exact Catalog ID appeared in the returned nonlocal OLS search results. This observation is limited to the returned pages.
- **Six replacements.** With the explicit Catalog ID and text, the plural request duplicated the text response. Changing the spelling altered the available records. The six replacements also occurred with the exact-label experiment. One entrant had already appeared in the earlier pool below the cutoff. Neither version tied at the 25th-place boundary for that default comparison.
- **Asthma membership.** The two association ID sets had 3,230 shared entries. The singular request added 920 and dropped six, for a net increase of 914. All six correspond to three study keys present in both study lists. No cause is inferred. The decoded association rows and order repeated across page sizes 200 and 300 for both labels and both spellings. At size 300 the omitted option matched the plural option.

## Offline verification

Use Python 3.10+ with assertions enabled. Set `PAGES` to the frozen URL-hash cache and `RESULTS` to the caller replay directory containing `catalog_sources.csv`, `anchor_sources.csv`, `membership_sources.csv`, `anchor_runs.csv` and `cap.csv`.

```sh
REPLAY="$(mktemp)"
python check.py --cache "$PAGES" --results "$RESULTS" > "$REPLAY"
diff -u selection.csv "$REPLAY"
```

The checker verifies the hashes of the pages it reads. It takes the first parseable key in each row, keeps the minimum supplied numeric score per key and uses first occurrence to break ties. Exact decimal reconstruction from supplied integer fields produced the same selected sets. Reversing the already capped streams changed some identities at tied boundaries but preserved the replacement counts shown. This does not test future server ordering or establish which selection is preferable. No downstream interpretation or independent external review.
