# actions-failure-guardian.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Prior: Q2 378 runs 1161min timeout:32
Note: push failures on `fix/ml-retrain-requirements-pin` ignored per brief (known 0-job conflict-marker phantom).

## Latest failing run (main, schedule)
- Run 47556195392, schedule, failure, 2026-12-05T18:51:40Z, job `monitor-and-retry` (145786862012)
- Guardian script itself ran; failure was the **status-commit push budget**:
  > `=== Push attempt 1/8 (budget 360s) ===` … `error: failed to push some refs`
  > `Rebase failed or timed out, trying merge strategy...`
  > `##[error]Commit/push budget 360s exhausted before backoff; aborting`
  > `##[error]Process completed with exit code 1.`
- This is the exact run cited in today's YAML comment (budget raised — see below).

## Recent status (main, last 20 schedule runs checked)
- Latest completed 48271182666 success 2026-12-09T09:29:05Z; **no failure since 2026-12-05** in sample: ~15 success, 4 cancelled, 1 in_progress. Cancellations worth watching (concurrency is cancel-in-progress:false, so not self-supersession).

## YAML facts
- Cron `'19/30 * * * *'` (19,49) + workflow_dispatch; concurrency `${workflow}-${ref}`, cancel:false; job timeout-minutes:30, ubuntu-latest.
- No pip cache (setup-python without cache; only `requests` installed).
- `continue-on-error:` count = 0. Commit step now: `MAX_TOTAL_SECONDS: "1500"`, `SAFE_COMMIT_INITIAL_JITTER_MAX: "90"`, `GIT_PULL_TIMEOUT: "180"` via `safe_commit_push.sh` (comment explicitly references run 47556195392 / 360s exhaustion).

## Root cause / disposition
- **RECOVERED by budget fix** (360s→1500s + jitter), consistent with zero failures since 2026-12-05. Q2 timeout:32 plausibly the same contention showing as job timeouts.
- Residual risk: 1500s commit budget inside a 30-min job leaves little headroom after checkout+scan+reruns — a long guardian scan plus a full-budget push can still hit the job cap (the Q2 timeout bucket).
- Draft fix (hardening, low priority): raise job `timeout-minutes: 30 → 40` **or** trim `MAX_TOTAL_SECONDS` to ~1200 so budget < job cap with scan headroom; investigate the 4 recent cancelled runs' cancel source before changing cadence.
