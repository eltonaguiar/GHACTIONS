# SILENT_FAILURE found and fixed: the hub guard was never reached — 2026-12-09 (wakeup 14)

## Verdict: SILENT_FAILURE (was PROVISIONAL_GREEN)
Workflow `strategy-exploration.yml`. **Run 48222099705, head `f44ad5d4`, concluded SUCCESS.**
The published hub did not move.

- `docs/strategy_hub/strategies_hub.json` on main: **`generated_at 2026-12-08T12:15:39.381322+00:00`,
  296 rows** — unchanged for ~16 hours across multiple scheduled runs.
- The run's own commit **`51c945ce`** ("chore: strategy exploration 2026-12-09T04:24:32Z") carried
  **nine files and none of them was the hub**: `panel_freshness.json`,
  `submissions/buffy_etf_sweep.json`, `submissions/buffy_registry_daily.json`,
  `research/theory_lab/{etf_momentum_sweep,etf_momentum_validation,explore_ledger,futures_param_sweep,registry_daily_ledger}.json`,
  `updates/strategy_exploration_2026-12-09.md`.
- **Cited log line** (runtime, not script echo):
  `Stale hub blocked from this commit (anchor/evidence gate did not pass)`

## Mechanism
`tools/check_hub_regenerated.py` is a good guard (exit 1 = stamp did not advance, 2 = cannot
evaluate). It is wired into the "Freshness + anchor gates" step and its result is summed into a
run-level verdict that exits 1. **But the flag was initialised outside the guard:**

```bash
regen_ok=true                                             # <-- before the condition
if [ "$hub_canonical" = "true" ]; then
  if ! python3 tools/check_hub_regenerated.py ... ; then
    regen_ok=false
    echo "::error title=hub not regenerated::..."
  fi
fi
```

That log line proves `hub_canonical` was **false** on this run, so the `if` body never executed and
`regen_ok` kept its literal `true`. The verdict then passed on a check that **never ran**. No
`::error` annotation was emitted anywhere in the job (verified: 0 runtime annotations), which is why
the run is green and looks clean.

**The guard was correct. It was simply unreachable on the exact path that matters** — a hub excluded
from the commit is precisely the case where the board did not move.

## Fix — `14a6246f` (default deny)
`regen_ok=false` unless the check actually passes; and when the hub is excluded from the commit the
run now fails explicitly:

```bash
regen_ok=false
if [ "$hub_canonical" = "true" ]; then
  if python3 tools/check_hub_regenerated.py ...; then regen_ok=true
  else echo "::error title=hub not regenerated::..."; fi
else
  echo "::error title=hub blocked from commit::hub_canonical was not true, so the hub was excluded
        from this run's commit and the published board did not move; this run must not read as a
        clean regen"
fi
```

## Verified by reproducing the defect, not by reading it
Replayed the verdict's three conditions in bash:

| scenario | exit |
|---|---|
| OLD init (`true`) + `hub_canonical=false` | **0 — green** (the bug) |
| NEW init (`false`) + `hub_canonical=false` | **1 — red** (fixed) |
| NEW init (`false`) + `hub_canonical=true`, guard fails | **1 — red** (unchanged) |

**Validation run dispatched: `48231151786`.** What the next run must show: either the hub's
`generated_at` advances past `2026-12-08T12:15:39Z` in the commit, or the run goes RED with
`hub blocked from commit` / `hub not regenerated`. Green-with-no-hub is now impossible.

## Two more masked failures seen in the same run (not yet fixed)
Both printed inside the successful job and neither failed it:
1. `04:22:14 FAILED (exit 1)` from `tools/futures_param_s.py` —
   `ValueError: min() arg is an empty sequence` at
   `"window": f"{min(t['entry_ts'] for t in best['trades'])}..{max(...)}"`, i.e. a sweep that selected
   a best config with **zero trades** and then tried to window it.
2. `04:24:20 CANARY FAILED: 38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger`

The corpus rubric calls this SILENT_FAILURE at the step level: green job, failed step, artefact
either missing or wrong. They are separate defects from the one fixed here.
