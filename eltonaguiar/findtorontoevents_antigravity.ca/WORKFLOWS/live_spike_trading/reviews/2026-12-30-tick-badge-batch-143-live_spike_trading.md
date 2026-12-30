# Badge batch 143 - live_spike_trading

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52693901040](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52693901040) (latest completed success from this workflow's OWN runs endpoint, branch main, created 2026-12-30T06:21:07Z = 2026-12-30 01:21:07 EST)
- **Reviewed:** 2026-12-30T06:48:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/281992987/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52693901040/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Runs the live spike trader for a 14-minute cap, saves state, exports active picks to `data/spike_trader_active.json`, commits and pushes.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T06:35:41.5083928Z Data: 55 ok / 0 failed fetches
2026-12-30T06:36:26.9114992Z Pushed successfully on attempt 1
2026-12-30T06:22:15.6887042Z Binance https://fapi.binance.com returned HTTP 451 (geo-blocked)
```

## Caveat

Binance futures API is HTTP 451 geo-blocked on this runner (222 log occurrences) yet the run reports `0 failed fetches`, i.e. a fallback source covers it - worth knowing the fallback is what is being traded. The trader exited on its 14-minute cap (`Signal 15 received - saving state and exiting cleanly`), exported 0 active picks (0 active signals, 103 closed trades), committed 2 files and pushed attempt 1.

## What the next run must show

`Data: N ok / 0 failed fetches` with the same push line; the 451 lines will persist unless the runner location or source changes.
