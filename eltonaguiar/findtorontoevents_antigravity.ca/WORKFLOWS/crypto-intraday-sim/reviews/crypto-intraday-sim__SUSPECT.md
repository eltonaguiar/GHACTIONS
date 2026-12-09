# crypto-intraday-sim.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Prior: Q2 377 runs 957min timeout:33 file_not_found:27
Note: push failures on `fix/ml-retrain-requirements-pin` ignored per brief (known 0-job conflict-marker phantom).

## Latest failing run (main, schedule) — FRESH, today
- Run 48212314416, schedule, failure, 2026-12-09T02:20:48Z, job `tick` (147991364915)
- **Verifies prior partial claim — still live, same mechanism:**
  > `=== Push attempt 1/8 (budget 600s) ===`
  > `Rebase failed or timed out, trying merge strategy...` (after ~150s pull)
  > `error: failed to push some refs to '…findtorontoevents_antigravity.ca.git'` / `Push failed on attempt 1...`
  > `backing off 3s (base=3 jitter=0 budget_left=294s)...`
  > `=== Push attempt 2/8 (budget 600s) ===` … `Pre-push rebase failed or timed out…`
  > `##[error]Commit/push budget 600s exhausted before backoff; aborting`
  > `##[error]Process completed with exit code 1.`
- Only 2 of 8 attempts fit in 600s: each attempt burns ~150–300s in pull/rebase timeouts against main's commit density, so budget dies mid-attempt-2. Tick+bridge work itself completed.
- Prior failures same shape: 48145039557 (12-08), 48004942968 (12-08), 47914295437 (12-07), 47690005808 (12-06, cited in YAML).

## Recent status
- Intermittent, not recovered: latest 48273808906 success 2026-12-09T09:44:10Z and ~15 consecutive successes after 02:20 today, but failure recurred **today** after the 600s fix (2026-12-06).

## YAML facts
- Cron `'7,37 * * * *'` + dispatch; concurrency `auto-commit-main-${workflow}`, cancel:false; job timeout-minutes:25 (comment: must exceed step budget; run 47690005808 lost attempts to job-cap kill).
- Commit step: `MAX_TOTAL_SECONDS: '600'`, `GIT_PULL_TIMEOUT: '150'` via `safe_commit_push.sh`, paths = sim state/log + `reports/forward_observations.jsonl`.
- No pip cache; `continue-on-error:` count = 0. Summarise step now tolerant JSON loader (2026-12-02 fix for Q2 file_not_found/JSONDecodeError bucket — not present in fresh log).

## Root cause / disposition
- **ACTIVE (commit contention, budget arithmetic).** 600s budget ÷ ~250s/attempt ≈ 2 attempts; timeouts cluster (Q2 timeout:33) is this, plus earlier job-cap kills.
- Draft fix: `MAX_TOTAL_SECONDS '600'→'1200'` **and** job `timeout-minutes 25→35` (keep job > budget + tick time), `GIT_PULL_TIMEOUT '150'→'60'` (fail faster into merge path, more attempts per budget), add initial jitter. Alternative structural: reduce push frequency (commit every tick → every other tick) — ticks are 30-min, state is small JSON.
