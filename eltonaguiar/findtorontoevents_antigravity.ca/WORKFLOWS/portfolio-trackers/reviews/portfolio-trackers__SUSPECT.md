# Review stub — portfolio-trackers.yml (SUSPECT)

- **Repo / path:** `.github/workflows/portfolio-trackers.yml`
- **Prompt signature:** schedule Q2, 195 runs, 681 min, `timeout` `failed_step`
- **Trigger (YAML):** schedule `48 * * * *` (hourly; inline comment `:15` is stale) + `workflow_dispatch`
- **Concurrency:** group `portfolio-trackers`, `cancel-in-progress: false`
- **Timeout:** 15 min (job `track`)
- **Cache:** none (`setup-python` has no `cache:`)
- **continue-on-error:** 0 explicit; 2 steps mask failure via `|| echo "::warning::... failed"` (Real Money Tracker, Theory Portfolios)

## Latest-run evidence (main only)
| Run ID | Event | Conclusion | Created (UTC) |
|---|---|---|---|
| 48275147897 | schedule | **failure** | 2026-12-09T09:51:53Z |
| 48264865247 | schedule | success | 2026-12-09T08:51:25Z |
| 48255524923 | schedule | success | 2026-12-09T07:51:08Z |

Note (ignored per brief): 48265879531 push `failure` on `fix/ml-retrain-requirements-pin` = known 0-job conflict-marker phantom.

Job `track` (148202854208) on 48275147897: steps 4–6 success (`Real Money Tracker`, `Theory Portfolios`, `Build theory tracker sidecar`), step 7 `Commit and push results` **failure**. Previous main failure 48239180432 (2026-12-09T05:51:16Z) same step 7. Green run 48264865247: no failed steps, no emitted `::warning::... failed` (only command echoes in log).

Quoted errors (`portfolio-trackers_48275147897.log`):
```
Rebase failed or timed out, trying merge strategy...
error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca.git'
Push failed on attempt 1...
Rebase failed or timed out, trying merge strategy...
Pre-push rebase failed or timed out, trying merge strategy...
Push failed on attempt 2...
##[error]Commit/push budget 360s exhausted before backoff; aborting
##[error]Process completed with exit code 1.
```

## Root cause / status
**ACTIVE intermittent push-contention timeout, not tracker logic.** Trackers finish in ~30s; `safe_commit_push.sh` step consumes ~8 min in rebase/push retries on the ~500MB repo under hourly writer contention, hits its internal 360s budget and exits 1 before the 15-min job timeout. Intermittent: green and red alternate same morning.

## Disposition + draft fix
- **Disposition:** SUSPECT — ACTIVE. Data outputs for failed runs are lost (commit never lands).
- **Draft fix:** shorten per-attempt rebase timeout inside `safe_commit_push.sh` (fail-fast to merge, don't re-rebase ×2), raise job `timeout-minutes` 15→25 OR lower commit budget so backoff completes within timeout, and/or `git pull --rebase` with `--autostash` on shallow clone. Remove `|| echo warning` masking on tracker steps or add a verdict step re-failing on missing output JSON.
