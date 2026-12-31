# Badge batch 144 - auto-shutdown-monitor

- **Verdict:** GREEN_VERIFIED
- **Run:** [52710363872](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710363872) (latest completed run from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-30T08:17:56Z (2026-12-30 03:17:56 EST), head 63f4ff93, attempt 1)
- **Reviewed:** 2026-12-31 02:40 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/289739990/runs`, workflow file `.github/workflows/auto-shutdown-monitor.yml`); whole-run log archive fetched once (`GET /actions/runs/52710363872/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Daily 06:06 UTC two-job run on ubuntu-latest: `backfill-pnl` runs `tools/backfill_null_pnl.py` (fills NULL pnl_pct from valid entry/exit prices and backfills closed_at), then `monitor` runs `tools/auto_shutdown_monitor.py --diagnose` and prints per-source forward performance plus shutdown readiness for every registered source.

## Cited runtime evidence (verbatim)

```log
Auto-Shutdown Monitor — 47 sources checked
Found 710 rows with NULL pnl_pct and valid entry/exit prices
Fixed: 628 rows | Skipped (no valid prices): 54 | Sign violations: 28
closed_at backfill: 659 rows
```

## Caveat (measured, not assumed)

The monitor job is diagnose-only (read-only by design); the write side effect is the backfill job: 628 pnl_pct rows fixed and 659 closed_at rows updated in this run. The preceding three scheduled runs of this workflow (52080112806, 52255538448, 52480157104) concluded failure on attempts 2-3 per the runs endpoint; this run is attempt 1 success. Their causes were not reviewed here.

## What the next run must show

The monitor still prints its source count with no error marker, and the backfill keeps reporting a nonzero `Fixed:`/`closed_at backfill:` count (or zero rows cleanly).
