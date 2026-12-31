# Badge batch 3 - fetch-movies - 2026-12-31

- **Verdict:** GREEN_VERIFIED (confirmed)
- **Run:** 45777474930 (newest on main; conclusion success, workflow_dispatch, created 2026-11-26T07:43:43Z, head 94be968a)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow fetch-movies.yml`; log read with `gh run view 45777474930 --log`; lines asserted verbatim.

## Cited runtime evidence (verbatim)

```log
VERIFIED https://findtorontoevents.ca: {"added": 0, "fetched": 120, "ratings_verified": 18, "skipped": 120, "total_records": 8150}
VERIFIED https://torontoevent.net: {"added": 0, "fetched": 120, "ratings_verified": 18, "skipped": 120, "total_records": 8152}
```

## Mechanism

Both mirrors were refreshed and verified: 120 records fetched per site, 0 added (all already present), 18 ratings verified, totals 8150/8152. Idempotent no-op is the correct outcome when nothing is new.

## Next run must show

A run where `added` > 0 actually persists new records; watch that `skipped` does not stay 120 forever (would mean the fetch window never advances).
