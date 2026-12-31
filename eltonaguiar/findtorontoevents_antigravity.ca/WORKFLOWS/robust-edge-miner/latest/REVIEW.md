# Badge batch 4 - robust-edge-miner - 2026-12-31

- **Verdict:** RED
- **Run:** 52966823977 (newest on main; conclusion failure, created 2026-12-31T12:43:48Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow robust-edge-miner.yml --branch main`; log read with `gh run view 52966823977 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
##[warning]miner exited 1 — see summary
##[error]miner produced no parseable JSON (exit=1); previous scan left untouched
##[error]Process completed with exit code 1.
```

## Mechanism

The newest two runs on main (52966823977, 52873481616) both failed; the green badge came from the older 52752522071 success. The miner exits 1 without parseable JSON, so reports/entry_cell_scan_robust_latest.json stays frozen at the last good scan (the workflow deliberately refuses to truncate it).

## Next run must show

Miner exit 0 and `scan JSON written (exit=0)` with a fresh reports/entry_cell_scan_robust_latest.json.
