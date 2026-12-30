# Badge batch 146 - daily-scrutiny-engine

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52705073686](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52705073686) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 146)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52705073686/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs the strategy scrutiny engine over the performance DB, writes findings (demotions, retirements, one-sided resolution) and commits the scrutiny JSON.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T07:45:45.8268799Z Problems: 18  Retired: 19
2026-12-30T07:45:46.5895637Z   LOST-only  won=0      lost=60     resolved=60     total=95     currents/currents:Khyathi Dalal
2026-12-30T07:45:55.0570012Z Pushed successfully on attempt 1
```

## Caveat

The engine reports 18 problems, 19 retired strategies and many one-sided resolutions (LOST-only rows like `won=0 lost=60`). That is diagnostic output, not a workflow failure - exit 0 and the JSON was committed - but the underlying strategy book is largely stale and one-sidedly losing.

## What the next run must show

`Problems:` trend and whether the one-sided LOST-only rows get resolved rather than accumulating.
