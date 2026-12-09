# Review stub — backtest-trades-import.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — import itself completes and inserts rows daily; the only current error is a masked post-flight summary timeout (MySQL 3024) that the script catches and logs as unavailable.

Prompt signal: schedule Q4 22 runs 40min timeout:2 db_error:1.

## YAML facts (`backtest-trades-import.yml`, 148 lines)
- Trigger: `cron: "41 5 * * *"` (daily 05:41 UTC) + `workflow_dispatch`.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.
- Permissions: `contents: read`. Job `import`: `ubuntu-latest`, `timeout-minutes: 45`.
- Setup: `actions/setup-python@v6`, no cache.
- Masking: `continue-on-error` count 0; `|| true` count 0; no `||` fallbacks at all in the file (masking is inside the Python, see below).
- Steps: Set up Python → Install deps → Diagnose credentials (presence only) → Pre-flight record table marker → Dry run (always logged) → Import → Post-flight after-state and delta.
- YAML header context: file created 2026-12-01 because `import_backtest_trades.py` previously had no scheduler (last manual import ~2026-05-13) while tables went stale; the schedule itself was the fix for the freshness-guardian alarm.

## Evidence (schedule, main)
- Latest schedules all success: 48234733407 (2026-12-09T05:16Z), 47996560046 (12-08T05:44Z), 47758430164 (12-07T05:43Z), 47614469306 (12-06T05:43Z), 47485318334 (12-05T05:43Z) — 8/8 sampled schedule runs (Dec 2–9) green.
- Latest run job: 148066887767 `import` completed/success.
- Ignored phantom: push failure 48266452459 (2026-12-09T09:01Z) on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## Quoted log lines (latest success 48234733407, runtime)
- `INFO:   Inserted 43 trades`
- `INFO:   Inserted 256 runs`
- `[summary unavailable] OperationalError: (3024, 'Query execution was interrupted, maximum statement execution time exceeded')`
- `IMPORT COMPLETE`
- `Trades inserted this run:  43`
- `Runs inserted this run:    256`

## Root cause / recovered?
- The import (the workflow's purpose) succeeded and inserted rows; the MySQL error 3024 (max statement execution time exceeded) hit only the post-flight summary/after-state query, which the script catches (`[summary unavailable] …`) instead of failing the job. That matches the historical timeout:2 / db_error:1 SUSPECT tags: same masked-summary shape, not a failed import.
- Recovered: yes for the import path — daily schedules since Dec 2 all green with actual inserts in the latest log.

## Disposition
- No action required. Optional later cleanup: bound/index the post-flight summary query so the 3024 noise disappears; until then `[summary unavailable]` in a green log is expected, not an import failure.
