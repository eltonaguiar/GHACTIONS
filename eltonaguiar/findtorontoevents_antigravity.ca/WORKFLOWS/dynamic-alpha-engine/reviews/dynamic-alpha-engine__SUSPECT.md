# Review stub — dynamic-alpha-engine.yml (SUSPECT)

**State:** RECOVERED — schedule is green (20+ consecutive successes). Historical timeout/401/db_error signatures were addressed by the 2-hour cadence, `queue: max`, and timeout bump already in the YAML.

## Trigger / schedule
- `on`: `schedule` cron `'23 */2 * * *'` (every 2 hours, at :23) + `workflow_dispatch` (with `mode`, `runner`, `use_wsl_direct` inputs).
- Cron was moved from every 30 min to 2 hours: measured runtime is 77-80 min (~2.6× the old interval), so the single-pending-slot replaced ~62% of fires. 2h (120 min) > runtime now guarantees each fire lands.

## YAML facts
- Concurrency: `group: dynamic-alpha-engine-push`, `cancel-in-progress: false`, `queue: max` — holds up to 100 pending runs so a dropped cycle (additive output, "data is always welcome") is not lost work.
- `timeout-minutes: 90` on `alpha-engine` job (bumped 60 → 90 on 2026-11-16; full cycle routinely exceeded 60 min and was killed pre-push). `wsl-direct` job: 30 min.
- Cache: `actions/setup-python@v6` `cache: 'pip'`; checkout `fetch-depth: 1`.
- Commit step: delegated to `safe_push.sh` (each git op capped at 90s; `--deepen=150`), non-fatal — self-heals next cycle.

## Cost / reliability (ledger)
- 97 runs, 3,205 total min, 33 min avg; historical `timeout:190`, `401:57`, `db_error:31`.

## Evidence — current status
- Schedule runs **#6835–#6854** (2026-12-07T16:28 → 2026-12-09T08:34) are all `success`. Latest schedule #6854 `success` 2026-12-09T08:34:38Z.
- The only recent failure is a `push`-event run from dev branch `fix/ml-retrain-requirements-pin` (#6855, 48265907510, 2026-12-09T08:57Z) — not the scheduled workflow.

## Root cause / disposition
- Historical `timeout`/`401`/`db_error` runs came from job-cap kills mid-push, push auth contention, and DB-key gaps — each addressed (timeout 90, safe_push, secrets wired).
- **Disposition: KEEP.** No fix needed while schedule stays green. Re-check if runtime approaches the 90-min cap.
