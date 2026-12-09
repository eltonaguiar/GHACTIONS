# Review stub - meta-strategy.yml

**Status:** RED (corpus) / recent sweep green - reconciled below. **Verdict:** Real failure is push-race in `Commit results`, not compute. Latest schedules recover on retry within same run; 2026-12-09 00:34 run exhausted 5 retries = corpus RED tail.

## Trigger / config (local YAML)
- Crons: `20 * * * *` (validate) + `56 5,11,17,23 * * *` (intended full). `workflow_dispatch` mode choice.
- Concurrency: `auto-commit-main-${{ github.workflow }}`, `cancel-in-progress: false` (shared auto-commit group serializes only same workflow, not other writers to main).
- Job `meta-strategy`: `timeout-minutes: 30`, `contents: write`, python 3.11 `cache: pip`, `continue-on-error` count 0 (several steps use shell `|| true` instead).
- Steps: signal_validator (always, no `|| true`) -> full-only permutation/ML/unified loader (no guard) -> several `|| true` steps -> `generate_combo_dashboard || true` (validate+full) -> Commit results (stash parked changes, `git pull --no-rebase -X ours`, assert_no_conflict_markers, `safe_push.sh`, 5 retries exp backoff capped ~60s).

## Signal (given + live)
- Corpus Q2: schedule 223 runs / 994min, verdict RED. Sweep recent runs CLEAN/green.
- Latest 5: schedule success 48269718667 (2026-12-09T09:20:27Z main), 48260393082, 48251264080, 48244152669; intervening push failure 48266541159 on `fix/ml-retrain-requirements-pin` = known 0-job phantom, ignored (1-line note).

## Evidence - real failure found
- Latest failing SCHEDULE on main: `48197292055` 2026-12-09T00:34:52Z, job 147954801358 `meta-strategy` failure. Log (`probe/meta_fail48197292055.log`, 497 lines, grepped 15):
  - `##[error]Meta-strategy push failed after 5 retries`
  - `##[error]Process completed with exit code 1.`
  - Commit step ran 01:06:05Z -> 01:14:22Z (~8m17s of pull/push retries) after only ~2s of validator/dashboard compute in validate mode.
- Latest green schedule `48269718667` (job 148184135015 success) shows the same race masked by eventual retry success:
  - `! [rejected] HEAD -> main (fetch first)` / `hint: Updates were rejected because the remote contains work that you do not [have locally]`
  - `Push failed on attempt 1, backing off 6s...` (also attempts 2, 3; attempt 4: `! [remote rejected] HEAD -> main (cannot lock ref 'refs/heads/main': is at 3b9c793... but expected 05e4382...)`)
  - Errors are in log text only; GitHub conclusion stays green if a later attempt lands.

## Root cause
1. Primary: main is a high-contention merge target for dozens of hourly auto-commit writers. This workflow's concurrency group is per-workflow (`auto-commit-main-meta-strategy...`), so it does not serialize against other writers; each `pull -X ours` + push race can burn all 5 retries (48197292055) or succeed late (48269718667). Compute itself did not error.
2. Secondary bug spotted in YAML: `Determine run mode` compares `github.event.schedule` to `"0 5,11,17,23 * * *"` but the actual 6-hourly cron is `'56 5,11,17,23 * * *'`, so schedule never selects `full` - the 6-hourly cron silently degrades to validate-only (cheaper, but permutation/ML/genome steps never run on schedule).

## Recovered?
- Partially/intermittently: most recent schedules green, but only after 3-4 rejected pushes inside the run. RED corpus tail (48197292055, plus Dec 5 failures 47503949545/47498869717/47493746799 in failure-list) is the exhausted-retry case. Not a hard code crash.

## Disposition + draft fix
- Keep RED until push-race mitigated; do not chase compute logs.
- Draft: (a) fix mode check to `56 5,11,17,23 * * *` (or compare prefix); (b) move commit writers onto shared `auto-commit-main` group (single group, no workflow suffix) or use `safe_push.sh`'s queue/`queue: max` semantics consistently across hourly writers; (c) increase retries with jittered backoff and fetch-before-push inside loop (already pull, but lock-reject at attempt 4 suggests pull-then-push window still raced) - or accept merge-commit push via a dedicated serialized pusher. Verify with next 6-hourly run that mode=full actually engages.
