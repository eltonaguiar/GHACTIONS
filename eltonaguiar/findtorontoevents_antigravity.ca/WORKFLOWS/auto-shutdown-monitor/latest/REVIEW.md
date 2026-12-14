# auto-shutdown-monitor — RED

**Verdict: RED**

**Run:** 49086571626 (schedule, 2026-12-13T08:21:03Z, attempt 3)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-13T08:54:02.2818035Z Auto-Shutdown Monitor — 39 sources checked
2026-12-13T08:54:02.2818856Z Problems: 30
2026-12-13T08:54:02.2819762Z   🔴 alpha_engine_fast                   n= 100 WR=33% last10_WR=50% Sharpe=-4.17 [HARD_STOP] | drawdown=50338% of cumulative profits>20%
2026-12-13T08:54:02.2835838Z   🔴 cta_replicator                      n= 100 WR=7% last10_WR=20% Sharpe=-6.33 [HARD_STOP] | drawdown=2053% of cumulative profits>20%
2026-12-13T08:54:02.2849337Z   ✅ copy_trader_polymarket              n=  86 WR=100% last10_WR=100% Sharpe=699.63 [OK]
2026-12-13T08:54:02.2956042Z ##[error]HARD_STOP sources detected - review the monitor output above
2026-12-13T08:54:02.2965367Z ##[error]Process completed with exit code 1.
```

## What this establishes

The row's previous verdict (GREEN_VERIFIED, note 'parallel review: recent runs success') is false. The latest completed run is a FAILURE: attempt 3 of 3 on the 08:21Z schedule, 39 sources checked, 30 problems, 21 of them HARD_STOP, so the `grep -q HARD_STOP` gate failed the job with exit code 1.

## Caveat

The red is correct behaviour, not a workflow bug: a preceding commit made the gate match its own comment ('this branch only ever emitted a warning, so a HARD_STOP has never turned this job red'). The open defect is the data — 21 strategies are past hard-stop thresholds, e.g. alpha_engine_fast drawdown 50338% of cumulative profits, cta_replicator WR 7%, bond_scanner WR 9%. That needs a strategy decision, not a workflow edit.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
