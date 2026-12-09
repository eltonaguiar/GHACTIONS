# Review stub — penny-skyrocket-runner.yml (SUSPECT)

**State:** Schedule green on latest sample; Q4 sweep flagged low-tail (6 runs, 11 min, `404:2`).

## Evidence (2026-12-09, per_page=3, total_count=146)
- `48266214939` push failure 2026-12-09T08:59:54Z on `fix/ml-retrain-requirements-pin` — 0-job phantom, ignored.
- `48083820849` schedule success 2026-12-08T14:38:30Z on `main`.
- `47844291101` schedule success 2026-12-07T14:38:21Z on `main`.
- No schedule failure on `main` in sample → no job-log grep taken (lean rule).

## YAML facts
- `on`: schedule `34 14 * * 1-5` (weekdays), `workflow_dispatch` (symbols override).
- Job `scan`: `timeout-minutes: 15`, contents:write, concurrency `group: penny-skyrocket-runner`, `cancel-in-progress: false`; equity detector `alpha_engine/strategies/skyrocket_detector.py` → `alpha_engine/data/skyrocket_picks.json`.

## Disposition: KEEP
2/2 latest main schedules green; Q4 residue minimal and not reproduced. No action.
