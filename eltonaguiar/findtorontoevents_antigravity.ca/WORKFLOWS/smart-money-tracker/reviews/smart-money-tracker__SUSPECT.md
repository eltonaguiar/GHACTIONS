# Review stub — smart-money-tracker.yml (SUSPECT)

**State:** Schedule green on latest sample; Q4 sweep flagged low-tail (8 runs, 28 min, `404:20` `timeout:8`).

## Evidence (2026-12-09, per_page=3, total_count=177)
- `48266475590` push failure 2026-12-09T09:01:21Z on `fix/ml-retrain-requirements-pin` — 0-job phantom, ignored.
- `48168597774` workflow_dispatch success 2026-12-08T21:44:30Z on `fix/gha-scheduled-failures-20261208`.
- `48102277933` push failure 2026-12-08T16:08:56Z on `fix/gha-scheduled-failures-20261208` — branch push, not main schedule.
- Schedule-targeted check (top-3 push runs crowd out schedule): `48049172980` schedule success 2026-12-08T11:22:46Z main; `47809585401` schedule success 2026-12-07T11:23:18Z main; `47660579082` schedule success 2026-12-06T14:23:44Z main.
- No schedule failure on `main` → no job-log grep taken (lean rule).

## YAML facts
- `on`: schedule `20 11 * * 1-5` + `20 14 * * 0` (Sun weekly 13F), `workflow_dispatch`.
- Concurrency `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`; first job `finnhub-data` timeout 5 min, guarded via reusable `_schedule-fields.yml` (skips Sun-14:00 slot).

## Disposition: KEEP (monitor)
3/3 latest main schedules green; historical Q4 timeout/404 load not reproduced. Watch `cancel-in-progress: true` if runtimes drift up again.
