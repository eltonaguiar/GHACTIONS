# Review stub — mysql-stale-picks-resolver.yml (SUSPECT)

**State:** Schedule green on latest sample; Q4 sweep flagged low-tail (8 runs, 19 min, `404:1`).

## Evidence (2026-12-09, per_page=3, total_count=201)
- `48266249290` push failure 2026-12-09T09:00:05Z on `fix/ml-retrain-requirements-pin` — 0-job phantom, ignored.
- `48229697398` schedule success 2026-12-09T04:36:03Z on `main`.
- `47987040133` schedule success 2026-12-08T04:30:10Z on `main`.
- No schedule failure on `main` in sample → no job-log grep taken (lean rule).

## YAML facts
- `on`: daily schedule `25 4 * * *`, `workflow_dispatch` (dry_run default `true`, max_age_days 30, batch_size 500).
- Job `resolve-stale-picks`: `timeout-minutes: 30`, contents:read (read-only token), concurrency `group: mysql-stale-picks-resolver`, `cancel-in-progress: false`.

## Disposition: KEEP
2/2 latest main schedules green; minimal Q4 residue (`404:1`). No action.
