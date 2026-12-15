# Verdict — Issue #1931 for alpha-engine-live

**Issue**: Slow MySQL sync (12.2 min per row) + masked cycle_metrics errors.

**Workflow**: `alpha-engine-live.yml` (ALPHA ENGINE - Live Autonomous Scanner)

**Verification Date**: 2026-12-15

**Run ID Reference**: Run 49498706327 (2026-12-15T08:34:34Z, conclusion: success, 47m32s)

## Run Evidence (this tick)

- Run 49498706327, schedule, main, 2026-12-15T08:34:34Z, completed success, 47m32s.
- Total log: 4938 lines.
- `##[error]` count: **1** (in Full cycle step: `##[error]27 of 451 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracem...`)
- **Full cycle (validate + generate + tweak)**: start `2026-12-15T08:36:05.7388459Z`, next step (cycle_metrics) at `2026-12-15T09:11:04.7707575Z` = **~34.9 min**
- **Compute institutional cycle metrics**: start `2026-12-15T09:11:04.7707575Z`, **0 errors** in step.
  - Verbatim log line: `2026-12-15T09:11:04.9466288Z [institutional_metrics] Computing metrics for 482 closed picks...`
  - Verbatim log line: `2026-12-15T09:11:04.9469391Z   Trades analyzed:        482`
  - Verbatim log line: `2026-12-15T09:11:04.9469671Z   Win Rate:               37.34%`
- **Full MySQL sync**: start `2026-12-15T09:11:07.5507663Z` (end not found in log; run completed at 09:19:52 in Commit results step)

## Cycle metrics step: current state vs T203 claim

The T203 verdict (`2026-12-15-tick-T203-alpha-engine-live-1966-verdict.md`) claimed:

> **Before**: `python cycle_metrics_runner.py || echo "Cycle metrics runner failed (non-fatal)"`
> **After**: `python cycle_metrics_runner.py`

**Current main** (verified from `origin/main:.github/workflows/alpha-engine-live.yml`):

```yaml
- id: cycle_metrics
  continue-on-error: true
  run: |
    cd alpha_engine
    python cycle_metrics_runner.py || { echo "::warning::Cycle metrics incomplete; results will be published before failing the job"; exit 1; }
```

Plus a follow-up step:

```yaml
- if: always() && steps.cycle_metrics.outcome == 'failure'
  run: |
    echo "::error::Cycle metrics failed; see Compute institutional cycle metrics for details"
    exit 1
```

So the T203 claim is **partially inaccurate**: the `|| echo "non-fatal"` was replaced with a two-stage masking:
1. `|| { echo "::warning::..."; exit 1; }` — Python failure → warning + exit 1
2. `continue-on-error: true` — swallows the exit 1 at the step level
3. Follow-up step — fails the job if `cycle_metrics.outcome == 'failure'`

Net effect: the job will still fail if cycle_metrics fails, but the step itself is allowed to fail without immediately killing the run. This is a **better design** than the original `|| echo "non-fatal"` (which let the step succeed even on Python failure), but the T203 verdict's "After" block does not match current main.

## Verdict

**PARTIALLY RESOLVED** for issue #1931:

- **MySQL sync (12.2 min)**: Not measured in this tick's run. The Full MySQL sync step started at 09:11:07 and the run completed at 09:19:52 (Commit results), so the sync + commit window was ~8 min 45 sec total. This is **consistent with the PR #2062 fix** (executemany chunking reducing 2,600 round trips to ~11). However, the exact MySQL sync duration was not isolated in this run's log.
- **Cycle metrics masking**: The original `|| echo "non-fatal"` was replaced with a two-stage mechanism. The job will now fail if cycle_metrics fails, which is the correct behavior. The T203 verdict's "After" block is inaccurate but the functional intent is met.
- **Full cycle (34.9 min)**: Dominant cost, irreducible without changing the scanner's scope.

## What was NOT done

- Did not re-run the workflow (structural/read-only verification per cron constraints)
- Did not merge a PR or push to findtorontoevents
- Did not address the `##[error]27 of 451 strategies failed` line (different defect class: strategy failures, not cycle_metrics)
- Did not isolate the MySQL sync duration from the commit step (both are in the same time window)
