# Review stub — eq-forward-tracker.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — one schedule failure on 2026-12-08 (regression-gate exit 1, no emit), next schedule on 2026-12-09 green.

Prompt signal: schedule Q3 8 runs 37min 42.86% fail failed_step:4.

## YAML facts (`eq-forward-tracker.yml`, 99 lines)
- Trigger: `cron: "47 5 * * *"` (daily 05:47 UTC) + `workflow_dispatch`.
- Concurrency: group `eq-forward-tracker`, `cancel-in-progress: false`.
- Permissions: `contents: write`. Job `track`: `ubuntu-latest`, `timeout-minutes: 25`.
- Setup: `actions/setup-python@v6`, no cache.
- Masking: `continue-on-error` count 0; `|| true` x1 only in the commit step (`git pull --rebase --autostash origin main || true`) — the replay/emit step itself is unmasked and fails the job.
- Steps: Checkout → Set up Python → Install dependencies → Replay rules, fill panel, emit forward observations → Commit state + observations when materially changed.
- YAML header context: the tracker "refuses to emit when the replay cannot reproduce the row's embedded backtest ledger (regression gate: trade count, window end, mean, profit factor)" and appends only post-`forward_start` trades; quiet days write no commit.

## Evidence (schedule, main)
- Latest failing schedule: 47997149507 (2026-12-08T05:48:36Z) — job 147244703261 `track` completed/failure.
- Recovered next schedule: 48239044536 (2026-12-09T05:50:15Z) success — job 148081277044 `track` completed/success. Prior sampled schedule 47759128411 (12-07) also success.
- Intervening same-day dispatches on `fix/forward-tracker-commit-hang-20261208` succeeded that evening: 48181343958 (12-08T22:54Z), 48179316926 (12-08T22:42Z), plus a main dispatch 48190412302 (12-08T23:49Z) success.
- Ignored phantom: push failure 48266404023 (2026-12-09T09:00Z) on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## Quoted log lines (failing schedule 47997149507, failed step only)
- Step `Replay rules, fill panel, emit forward observations`: `[NOTE] one or more rows failed the regression gate; skipped, no forward emit.`
- `##[error]Process completed with exit code 1.`
- Latest success 48239044536 targeted grep: no regression-gate/`##[error]` runtime lines (only env echo `GIT_NET_TIMEOUT: 45`).

## Root cause / recovered?
- Root cause of the 12-08 failure: at least one EQ row's bar replay no longer reproduced its embedded backtest ledger, so the intentional regression gate skipped the emit and the script exited 1 — the job goes red with no commit (the gate is a guardrail, but its exit code makes the schedule fail, matching the historical failed_step failures).
- Recovered: yes — the very next schedule (12-09) passed the gate and the job succeeded, after evening dispatch successes on the fix branch. Whether the gate passed due to new bar data or the branch fix is not determinable from the log excerpt alone; the observable fact is green again.

## Disposition
- No immediate action; monitor. If gate-skip reds recur, owner decision: keep exit-1 visibility (current) vs. downgrade gate-skip to a warning so guardrail skips don't fail the schedule.
