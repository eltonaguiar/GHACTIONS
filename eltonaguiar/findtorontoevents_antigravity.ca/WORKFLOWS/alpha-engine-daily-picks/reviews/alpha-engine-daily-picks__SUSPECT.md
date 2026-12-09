# Review stub — alpha-engine-daily-picks.yml (SUSPECT)

**State:** Schedule green on latest sample; Q4 sweep flagged low-tail (7 runs, 22 min, `404:32` `timeout:4`).

## Evidence (2026-12-09, per_page=3, total_count=180)
- `48266320466` push failure 2026-12-09T09:00:29Z on `fix/ml-retrain-requirements-pin` — 0-job phantom, ignored.
- `48174734009` schedule success 2026-12-08T22:17:23Z on `main`.
- `47932538827` schedule success 2026-12-07T22:17:58Z on `main`.
- No schedule failure on `main` in sample → no job-log grep taken (lean rule).

## YAML facts
- `on`: schedule `14 22 * * 1-5` + `14 5 * * 0`, `workflow_dispatch` (universe/top_k/mode inputs).
- Job `generate-picks`: `timeout-minutes: 30`; concurrency `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`.

## Disposition: KEEP
2/2 latest main schedules green; Q4 404/timeout residue not reproduced. Re-check only on a red main schedule.
