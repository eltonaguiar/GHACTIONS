# fx-cost-overlap.yml — FAIL review stub (2026-12-09)

Batch context (given): schedule Q4, 36 runs, module_not_found:2. Live total_count now 64.

## Live runs checked (gh api)
- 48266013410 push completed failure 2026-12-09T08:58:34Z fix/ml-retrain-requirements-pin — PHANTOM: known 0-job conflict-marker phantom on this branch, ignore (1 line).
- 48100804769 schedule completed success 2026-12-08T16:01:51Z main
- 48099483473 schedule success 2026-12-08T15:55:22Z main
- 48088183868 schedule success 2026-12-08T15:00:23Z main
- 48086718987 schedule success 2026-12-08T14:53:01Z main
- 48076250146 schedule success 2026-12-08T13:59:54Z main
- 48074361803 schedule success 2026-12-08T13:49:31Z main (plus 2026-12-07 schedule successes 47861350290/47860129273/47848618746)
Full-history filter (per_page=100): `{"total":64,"sched_fail":0,"any_fail":1}` — the sole failure is the phantom push above. **No schedule-on-main failure exists to inspect.**

## Latest schedule job inspected (success; by-design BLOCKED)
Job 147603559895 `measure` success (run 48100804769, log 31KB grepped). Quoted lines:
> `off session (OUTSIDE_OVERLAP: weekday but 16:xx UTC is outside 13:00-16:00 UTC) - not polling; writing a BLOCKED artifact`
> `=== BLOCKED_NO_REPRESENTATIVE_SESSION (OFF_SESSION_OUTSIDE_OVERLAP) ===`
> `decision cost: None bp | verdict: BLOCKED_NO_REPRESENTATIVE_SESSION`
> `strategy chain: NOT RUN - status BLOCKED_NO_REPRESENTATIVE_SESSION (OFF_SESSION_OUTSIDE_OVERLAP)`
No `ModuleNotFound`/`##[error]` in this run. Note: cron fire intended ≤15:58Z started 16:01:51Z (GitHub scheduling delay), so sampler correctly refused out-of-window sampling.

## YAML facts (local copy)
- Triggers: schedule Mon–Fri six crons 13:48,13:56,14:52,14:57,15:54,15:58 UTC; workflow_dispatch (until_samples input). No push trigger in file.
- Concurrency: group `fx-cost-overlap`, cancel-in-progress: false.
- timeout-minutes: job 25; sampler internally bounded `--max-minutes 12`.
- Cache: none (setup-python 3.12, no pip cache declared).
- continue-on-error: 0 steps. Sampler step instead uses `|| echo "::notice::sampler exited non-zero; artifact (if any) records the reason"` — internal sampler failure does NOT red the job. Self-test step (`--self-test`) is fail-hard.
- Push: `bash .github/scripts/safe_push.sh` only if artifact staged; commit `chore(fx-cost): overlap spread sample [skip ci]`. No safe_commit_push.

## Root cause
None for schedule failures (0/64). Batch `module_not_found:2` is a log-keyword count, not a red schedule run: any ModuleNotFound inside the sampler invocation is absorbed by design (`|| echo ::notice`), while a missing module in the fail-hard `--self-test` step would red the job — and no schedule run in history is red, so the 2 hits did not come from that step (or predate current 64-run retention). Real operational weakness shown live: GitHub cron delay can push the 15:58 fire past the 16:00 window close, yielding a by-design BLOCKED artifact instead of a sample.

## Disposition: KEEP (minor REDUCE/timing fix optional)
Keep — cheap, read-only-ish, safety design (never auto-promotes, BLOCKED ≠ green-washed number) is sound. Draft fix if samples go missing:
```yaml
    - cron: '58 15 * * 1-5'   # move last fire earlier, e.g. '48 15 * * 1-5', so delay cannot cross 16:00 window end
```
And/or widen sampler window check to scheduled minute rather than wall-clock start. No dependency fix justified by current evidence (numpy+pyyaml installed explicitly; python 3.12).
