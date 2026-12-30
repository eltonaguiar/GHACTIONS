# Badge batch 141 - h004-backtest

- **Verdict:** GREEN_VERIFIED
- **Run:** [52240096578](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52240096578) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-28T06:31:32Z)
- **Reviewed:** 2026-12-30T05:55:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52240096578/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Weekly H-004 inventory-surprise + roll-yield backtest over real EIA/LME data; writes reports/h004_inventory_roll_yield_<date>.json and commits it to main.

## Cited runtime evidence (verbatim)

```log
# 2903 trades across 6 proxies
"n_trades": 2903,
 create mode 100644 reports/h004_inventory_roll_yield_20261228.json
Pushed successfully on attempt 1
```

## Caveat

The report is committed but the workflow's own verdict line is not gated: nothing fails the run if the trade count collapses. The GitHub push hint in the same log is a remote advisory (2 high Dependabot alerts), not a failure of this run.

## What the next run must show

The next Monday run should produce a fresh report with a comparable trade count (order 10^3 across 6 proxies) and push on attempt 1.
