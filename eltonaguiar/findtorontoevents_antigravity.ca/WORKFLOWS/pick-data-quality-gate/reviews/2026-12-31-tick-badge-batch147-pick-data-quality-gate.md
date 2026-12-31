# Badge batch 147 - pick-data-quality-gate

- **Verdict:** GREEN_VERIFIED
- **Run:** [52759558720](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52759558720) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion success, created 2026-12-30T13:26:34Z, head ee1845f, run_number 232)
- **Reviewed:** 2026-12-31 04:15 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/pick-data-quality-gate.yml`); whole-run log archive fetched once (`GET /actions/runs/52759558720/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Runs the pick-data-quality gate over the picks ledger and prints PASS plus per-metric values.

## Cited runtime evidence (verbatim)

```log
PASS — pick-data-quality gate (572 rows)
"source_coverage_after_backfill_pct": 100.0,
"signal_ts_coverage_after_backfill_pct": 33.4,
```

## Caveat (measured, not assumed)

The gate passes, but signal_ts_coverage_after_backfill_pct is 33.4% - the timestamp coverage remains the weak metric even though the gate is green.

## What the next run must show

The same terminal evidence (real work line plus a push or a deliberate, explained skip) - not just a green badge.
