# Badge batch 148 - signal-integrator

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53247606872](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53247606872) (schedule, conclusion `success`, attempt 1, head `59921399`, created 2027-01-02T04:22:12Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53247606872/jobs`; log pulled with `gh run view 53247606872 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Aggregates the isolated per-source signal JSON files, applies filters/dupes, writes the integration report and commits it via the race-safe push script.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T04:24:23.1304782Z   [INTEGRATOR] Scanned 25 sources: 117 loaded, 29 passed, 47 filtered, 36 dupes, 0 blocked
2027-01-02T04:24:23.7723647Z [main 25f1908b3ef] auto: signal integrator report 2027-01-02T04:24:23Z [skip ci]
2027-01-02T04:24:27.7563560Z Pushed successfully on attempt 1
2027-01-02T04:24:21.8261208Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
```

## Caveat

`Binance Futures ping failed` (BINANCE_FUTURES_DISABLED=True) and two sources were skipped by config (`BLOCKED_SOURCE_SYSTEMS`: quan_engine, genome_mutation_lab). 29 of 117 loaded signals passed; 36 were dupes.

## What the next run must show

The next report's passed/filtered/dupe split, and whether the two blocked sources are meant to stay blocked.
