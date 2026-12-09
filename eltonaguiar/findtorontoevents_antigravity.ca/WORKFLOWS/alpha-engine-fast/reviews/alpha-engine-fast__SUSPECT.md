# Review stub — alpha-engine-fast.yml (SUSPECT)

**State:** RECOVERED — schedule is green (25+ consecutive hourly successes). Historical timeouts/401s were addressed by the cadence + timeout changes already in the YAML.

## Trigger / schedule
- `on`: `schedule` cron `'3 * * * *'` (hourly, at :03) + `workflow_dispatch`.
- Cron was changed from `'3,33 * * * *'` (every 30 min) to hourly: measured runtime (~37-56 min) exceeded the 30-min interval, so GitHub's single-pending-slot dropped every other fire; hourly now matches runtime.

## YAML facts
- Concurrency: `group: alpha-engine-fast`, `cancel-in-progress: false` (was `true` → 100% cancellation rate on 25-min runs / 30-min cron).
- `timeout-minutes: 60` (raised 25 → 40 → 60 on 2026-11-16 to stop chronic-kill at job cap).
- Cache: `actions/setup-python@v6` `cache: 'pip'`; checkout `fetch-depth: 1`, sparse-checkout (`.github`, `alpha_engine`, `shared`).
- Run: `python alpha_engine/production_scanner.py`; commit step is pathspec-scoped (only the two fast-variant JSONs) to avoid committing stale index; push via `safe_push.sh` retry loop (5 attempts).

## Cost / reliability (ledger)
- 206 runs, 6,103 total min, 29.6 min avg; historical `timeout:176`, `401:76`.

## Evidence — current status
- Schedule runs **#7201–#7229** (2026-12-08T09:15 → 2026-12-09T09:18) are all `success`. Latest schedule #7229 `success` 2026-12-09T09:18:19Z.
- The only recent failures are `push`-event runs from the dev branch `fix/ml-retrain-requirements-pin` (e.g. #7228, 48266261599, 2026-12-09T09:00Z) — not the scheduled workflow.

## Root cause / disposition
- Historical `timeout`/`401` runs were driven by (a) job cap vs. 40+ min drift, (b) push auth/401 contention on the storm-commit repo. Both are mitigated in the current YAML (timeout 60, safe_push retry, concurrency serialize).
- **Disposition: KEEP.** No fix needed while schedule stays green. Re-check if runtime drifts toward the 60-min cap (the file's own comment says revert the hourly cadence only after the scan measures under 25 min).
