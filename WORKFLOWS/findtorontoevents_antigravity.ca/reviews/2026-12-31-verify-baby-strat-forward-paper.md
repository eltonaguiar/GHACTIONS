# Verify baby-strat-forward-paper - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52956422987 (schedule, main, success, created 2026-12-31T11:28:26Z, head e135951435cb033464721a856abc5eda7a49999f)
- Verdict: **SILENT_FAILURE** (unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
Picks closed this run:  5
Pushed successfully on attempt 2
hub-vintage-guard: restored 2 JSON publisher(s) from origin/main: battleground/data/active_picks.json, battleground/data/closed_picks.json
```

## Mechanism

The forward monitor closed 5 picks and pushed its refresh, but the push guard restored
active_picks.json and closed_picks.json from origin/main after the commit: this run's writes to
two JSON publishers were discarded as stale (resurrecting 3 + 23 rows origin had deleted). The
run is green and the OI/liquidation strategy logged repeated HTTP 451 warnings from Binance
futures, so the data legs are degraded while nothing fails.

## Next run must show

the hub-vintage-guard no longer restores these two publishers (this run's rows survive), and the 451 warnings are gone or the strategies report a fallback source.

## Not done

No workflow fix and no issue comment for the caveats above; the verdict is documentation of
measured behaviour, not a repair.
