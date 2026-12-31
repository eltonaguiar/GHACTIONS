# Badge batch 4 - prediction-market-agents - 2026-12-31

- **Verdict:** SILENT_FAILURE
- **Run:** 52997929376 (newest on main; conclusion success, created 2026-12-31T16:16:50Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow prediction-market-agents.yml --branch main`; log read with `gh run view 52997929376 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31 16:18:02,443 WARNING HTTP 410 for https://data-api.polymarket.com/positions?user=0x3080337f1c2a3a7a4ead1d7f4266ebf161b06ca2&sizeThreshold=100&sortBy=CURRENT&limit=50
2026-12-31 16:18:02,443 WARNING   Wallet 0x3080...6ca2: no positions returned
##[warning]pm_momentum legitimately emitted 0 rows: 32 qualifying markets analyzed, none crossed the momentum threshold. Feed is FEEDING-BUT-QUIET, not broken
```

## Mechanism

All 10 wallet-position calls to data-api.polymarket.com/positions returned HTTP 410 (Gone) and each was logged as a warning while the run stayed green - the wallet leg is dead, not merely empty (410 is "resource gone", not an empty list). The rest of the run does work: 36 events analyzed, 11 raw / 6 consensus signals, pm_macro_expansion wrote 6 picks, and the merge accounted for all 6 (4 lower-conf conflicts, 2 dupes).

## Next run must show

HTTP 200 for the positions endpoint (or the leg repointed/removed) and no `HTTP 410` lines; a nonzero positions-derived pick count.
