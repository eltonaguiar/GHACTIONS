# Badge batch 146 - live_spike_trading

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52710273464](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710273464) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 146)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710273464/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs the live spike trader for a bounded window, saves results, exports spike picks to data/spike_trader_active.json and commits.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T08:31:34.9726323Z Data: 55 ok / 0 failed fetches
2026-12-30T08:28:51.2416693Z Active Signals: 2
2026-12-30T08:32:17.1322736Z Exported 2 spike trader picks to data/spike_trader_active.json
2026-12-30T08:32:17.0695303Z live_spike_trader stopped (rc=124; 124 = expected timeout cap)
2026-12-30T08:32:36.7077330Z Pushed successfully on attempt 2
```

## Caveat

`rc=124` is the documented timeout cap (the trader is designed to be killed), and the run is otherwise healthy: 55/55 fetches ok, 2 active signals, 103 total trades at 33.0% win rate. The 33% win rate is worth watching.

## What the next run must show

Win rate trend and that the `rc=124` cap stays the exit path rather than a real crash.
