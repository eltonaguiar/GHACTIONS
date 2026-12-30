# Badge batch 146 - analyst-tracker

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52710754850](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710754850) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 146)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710754850/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Scrapes analyst predictions (TradingView, Reddit, etc.), exports leaderboard/active-calls JSON and runs price validation.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T08:35:45.5970875Z Scrape complete: 0 total predictions extracted
2026-12-30T08:35:45.5975713Z No active predictions to validate (predictions table rows: 31).
2026-12-30T08:35:53.9045749Z Pushed successfully on attempt 1
```

## Caveat

The badge is green but the pipeline is functionally empty: 0 predictions extracted from every source and nothing to validate, while 31 stale rows sit in the table. Green here means "ran and pushed", not "produced data".

## What the next run must show

A non-zero `Scrape complete: N total predictions extracted` (N>0) and a validation pass over active calls.
