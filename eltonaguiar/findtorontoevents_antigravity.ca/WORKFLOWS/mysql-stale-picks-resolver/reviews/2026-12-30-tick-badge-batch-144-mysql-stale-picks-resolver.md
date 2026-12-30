# Badge batch 144 - mysql-stale-picks-resolver

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52679519748](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52679519748) (latest completed success from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-30T04:31:07Z = 2026-12-29 23:31:07 EST)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52679519748/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Daily schedule resolves OPEN picks older than 30 days against price history and writes exit price / WIN-LOSS back to MySQL (apply mode on schedule since 2026-12-22).

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T04:32:11.8179057Z Mode: dry_run=false | max_age_days=30 | batch_size=500
2026-12-30T04:32:13.9086200Z 2026-12-30T04:32:13Z [INFO] Found 419 stale OPEN picks older than 30 days
2026-12-30T04:32:58.5684053Z 2026-12-30T04:32:58Z [INFO] Committed 329 updates to MySQL
2026-12-30T04:32:58.5694953Z   queried                       : 419
2026-12-30T04:32:58.5697004Z   win                           : 133
2026-12-30T04:32:58.5697699Z   loss                          : 196
2026-12-30T04:32:58.5695693Z   skipped_no_price              : 90
2026-12-30T04:32:58.5699030Z   dry_run                       : False
```

## Caveat

90 of 419 queried picks were skipped for missing price (many yfinance `possibly delisted; no timezone found` / `Data doesn't exist` errors), and several AUD-USD rows resolved against a bad price (exit=0.0157) producing +/-97.8% PnL - those rows are now polluting win/loss stats. The post-step guard also printed `No stale picks to resolve on this scheduled run.` right after 329 updates were committed, because it only inspects the dry-run log that apply mode never writes - the message is wrong, the write is real.

## What the next run must show

The same `Committed N updates to MySQL` line plus a fix for the AUD-USD price source (or a sanity bound on exit price) and no `skipped_no_price` from delisted pairs.
