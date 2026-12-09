# news-video-healthcheck.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Verified 2026-12-09 via `runs?per_page=3` (total 62 runs).
Note: latest run 48266318229 is a push failure on `fix/ml-retrain-requirements-pin` (2026-12-09) — non-schedule, ignored per brief.

## Recent runs (per_page=3)
- 47851454656 schedule success main 2026-12-07T15:13:46Z
- 47136902463 schedule success main 2026-12-03T15:18:11Z
- 46447971016 schedule success main (Nov, per prior evidence)
- **No failing schedule runs** found in prior sweep.

## Evidence
- Prior sweep: `404:18` = per-stream fetch noise inside otherwise-green runs, not job failures.
- API re-check 2026-12-09 confirms the same latest schedule successes/ids above.

## YAML facts (`news-video-healthcheck.yml` as on disk)
- Cron `'3 15 * * 1,4'` (Mon/Thu 15:03 UTC) + workflow_dispatch.
- Concurrency group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: true.
- Job `check-streams` timeout-minutes: 5, runs-on vars.ACTIONS_RUNNER_LABEL || ubuntu-latest.
- No `cache:` and no `continue-on-error:` lines found (grep).

## Disposition / draft fix
- **Keep SUSPECT → watch. No fix required.** Schedule is green; 5m timeout is tight but succeeding.
- Optional hardening only if 404 stream noise grows: emit a summary count / threshold warning instead of per-stream noise. Do not add continue-on-error.
