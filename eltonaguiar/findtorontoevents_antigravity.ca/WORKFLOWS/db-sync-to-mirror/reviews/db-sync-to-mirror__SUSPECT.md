# Review stub — db-sync-to-mirror.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — documented 404 export-filename bug fixed by rename; recent daily schedules all green, no runtime errors in latest log.

Prompt signal: schedule Q4 19 runs 50min db_error:4 timeout:4.

## YAML facts (`db-sync-to-mirror.yml`, 497 lines)
- Trigger: `cron: '58 6 * * *'` (daily 06:58 UTC) + `workflow_dispatch`.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true` (a new run cancels an in-flight sync — watch item, not a current failure).
- Permissions: `contents: read`. Job `sync-databases`: runner `${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`, `timeout-minutes: 45`.
- Cache: none (no setup-python / actions/cache; installs lftp in-run).
- Masking: `continue-on-error` count 0; `|| true` x2 only on response peeks (`head -c 1600 "$RESP" || true`, `head -c 500 "$RESP_FILE" || true`); temp-script cleanup is `lftp … || echo "… cleanup attempted"`.
- Steps: Checkout → Install dependencies → Deploy export runner → Deploy import runner → Preflight import permissions → Verify export script deployed → Export databases → Upload dumps via FTP → Import databases → Clean up temp scripts → Summary.
- Key env/comment in YAML: `EXPORT_SCRIPT_PATH: "db_export_tmp.php"` because the host 404s the old exact filename — probed 2026-11-26: `_db_export_tmp.php` returns 404 with an XML error body while other probe names serve 200, and "every run died at Verify export script" with the old name.

## Evidence (schedule, main)
- Latest schedules all success: 48249372975 (2026-12-09T07:07Z), 48007632586 (12-08T07:05Z), 47769351193 (12-07T07:08Z), 47621084043 (12-06T07:05Z), 47492237249 (12-05T07:05Z), 47286455534 (12-04T07:05Z), 47056198203 (12-03T07:13Z).
- Latest run job: 148115673081 `Sync databases to torontoevent.net` completed/success.
- Ignored phantom: push failure 48266466314 (2026-12-09T09:01Z) on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## Quoted log lines (latest success 48249372975)
- Targeted runtime grep (404/401/530/timeout/`##[error]`/OperationalError, script-echo/install noise excluded): no targeted runtime lines — clean run.
- YAML-documented historical error shapes now explicitly diagnosed in-step: `lftp reports "530 Login authentication failed"` is called out as wrong credential pair for the host (not a network outage), with `::error::FTP deploy … failed` hints naming which secret pair belongs to which host.

## Root cause / recovered?
- Root cause (historical): export runner was deployed to `_db_export_tmp.php`, which this host serves as HTTP 404 despite a successful FTP put, so verification/export died every run — matching the SUSPECT db_error/timeout tags. Fixed by renaming to `db_export_tmp.php` (YAML env + probed-names comment). A second historical mimic was credential-pair mixup surfacing only as lftp `530 Login authentication failed`.
- Recovered: yes — 7 sampled daily schedules (Dec 3–9) all success after the rename, and the latest log has no 404/530/timeout runtime lines.

## Disposition
- No action. Residual watch item only: `cancel-in-progress: true` can kill a long sync if schedule/manual runs overlap.
