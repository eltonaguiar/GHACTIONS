# Badge batch 142 - goldmine-tracker

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52648843705](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52648843705) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T00:47:24Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52648843705/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Calls the live goldmine endpoints (archive, check_health, maintenance, status, alerts) and fails only if archive/check_health return a non-`ok` payload.

## Cited runtime evidence (verbatim)

```log
Archive response: {"ok":true,"action":"archive","stats":{"consolidated":{"inserted":0},"live_signal":{"inserted":38,"updated_from_trades":0},"edge":{"inserted":0},"meme":{"inserted":0,"error":"meme DB connect failed"},"sports":{"inserted":0,"error":"lm_sports_daily_picks not found"},"horizon":{"inserted":0,"error":"horizon_picks bad response"},"top_picks":{"inserted":0,"error":"no top_picks cache"},"penny":{"inserted":1}}
Health check response: {"ok":true,"action":"check_health","result":{"health_snapshots":8,"alerts_created":11}}
Status: {"status":{"stale_sports_picks":0,"stale_meme_picks":0,"stale_penny_picks":1,"consolidated_missing_price":0,"active_alerts":11,"duplicate_alerts":0},"ok":true,"action":"status","dry_run":false,"timestamp":"2026-12-30 00:47:44"}
Goldmine tracker archive + health both ok
```

## Caveat

The step's guard checks only the top-level `ok` flag, so it prints `Goldmine tracker archive + health both ok` while 4 of 8 source systems errored inside the archive payload (`meme DB connect failed`, `lm_sports_daily_picks not found`, `horizon_picks bad response`, `no top_picks cache`). The errors are disclosed in the log but not gated - a partial-archive run still reads green. Real work did happen (`live_signal inserted 38`, `penny inserted 1`, `health_snapshots 8`, `alerts_created 11`, `other_expired 105`).

## What the next run must show

Next scheduled run: the same guard line, ideally with fewer per-source `error` entries in the archive payload - and if the owner wants it, a guard that fails when any source system reports an error instead of only when `ok` is false.
