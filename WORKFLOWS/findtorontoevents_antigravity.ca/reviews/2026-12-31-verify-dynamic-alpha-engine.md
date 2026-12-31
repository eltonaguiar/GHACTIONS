# Verify dynamic-alpha-engine - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52931699411 (schedule, main, success, created 2026-12-31T08:30:03Z, head 956faac92764587614169b97e7c27859af106643)
- Verdict: **SILENT_FAILURE** (unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
##[error]27 of 449 strategies failed
[main cccfadef] ALPHA ENGINE [2026-12-31 09:03 UTC] [skip ci]
Pushed successfully on attempt 1
```

## Mechanism

Same mask as alpha-engine-fast: a line-start `##[error]` reports 27 of 449 strategies failed,
all steps conclude success, and the engine still commits and pushes (cccfadef). Coinmetrics was
disabled by its circuit breaker after 403s and CoinGecko returned 429s in the same run, so the
failed strategies are largely starved of market data while the badge stays green.

## Next run must show

the `##[error]N of 449 strategies failed` line is absent from a green run, with the per-strategy causes named and fixed rather than attributed to provider outages.

## Not done

No workflow fix and no issue comment for the caveats above; the verdict is documentation of
measured behaviour, not a repair.
