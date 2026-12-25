# Tick T344 - badge batch 46 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 04:49-05:20 EST (09:49-10:20Z)
- Queue at start: 2 open PRs (#2760 db-sync import chunks, #2759 velocity feed fix - mine, unmerged); issues #2757 (rotation due), #2741 (gx10 egress, owner-side), #2576 (CI digest umbrella)
- Quota: core remaining 4630 at start
- Method: run id resolved from each workflow's OWN runs endpoint (`/actions/workflows/<file>/runs`), then `gh run view <id> --log`; every cited line below is a verbatim runtime log line (timestamped, not source-echo). A green badge alone was never accepted.

## Verdicts

### 1. alpha-engine-bond - run 26677843557 (schedule, failure, 2026-05-30) - UNVERIFIABLE_NO_LOG
`gh run view 26677843557 --log` -> `failed to get run log: HTTP 410`. The log is past 90-day retention. Job conclusion from the runs API: `emit-bond-picks:failure`. FINDING: this workflow is still `active` and scheduled, but its newest completed run is 7 months old and failed; any badge shown for it is not backed by evidence. Needs an owner decision (repair or retire), not a re-review.

### 2. backtest-trades-import - run 51730022434 (schedule, success) - GREEN_VERIFIED with defect
```
2026-12-25T05:13:36.1187018Z   [summary unavailable] OperationalError: (3024, 'Query execution was interrupted, maximum statement execution time exceeded')
2026-12-25T05:13:36.1193145Z Total bt_backtest_runs:    1786 (approx, information_schema)
2026-12-25T05:13:36.4997547Z delta:  38 rows (marker max)
2026-12-25T05:13:36.4998621Z OK — import step completed and table is readable
```
Every step in the job concluded success (including the post-flight step) and the import really moved 38 rows. DEFECT: the post-flight summary query hit MySQL error 3024 (statement timeout) so the "after" count is `[summary unavailable]` and the 1786 total falls back to an `information_schema` approximation - the workflow reports green while its own verification half-failed. Next run must show a real after-count, or the timeout must be raised / the query bounded.

### 3. battle_test - run 27452766767 (schedule, success, 2026-06-13) - UNVERIFIABLE_NO_LOG
`gh run view 27452766767 --log` -> `failed to get run log: HTTP 410` (expired). Job conclusion `battle-test:success` from the runs API. FINDING: newest completed run is 6 months old; a green badge here asserts nothing about the current tree.

### 4. claude-gainer-ml-live - run 51755227766 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T08:33:26.2756802Z Synced 5 active picks into updates/data/antigravity_ml_performance.json
2026-12-25T08:33:26.2757396Z Wrote 72 resolved picks to updates/data/antigravity_ml_pick_history.json
2026-12-25T08:33:34.3807076Z Pushed successfully on attempt 1
```
Both guards ran in this log and passed (`hub-vintage-guard: OK`, `source-reversion-guard: OK`). 72 resolved picks this run, against 0 resolved in the sibling tracker reviewed last batch (T342 row 6) - the resolver here is working.

### 5. commodities-agent - latest scheduled run 51662247488 (success) - GREEN_VERIFIED; newest run overall is a failure
```
Successfully rebased and updated refs/heads/main.
   991e7628c..abc601215  HEAD -> main
Pushed successfully on attempt 1
```
The newest completed run of this workflow is NOT this one: it is 51676373467 (push event, 2026-12-24T22:13:31Z, conclusion `failure`), whose log returns `log not found`. So the scheduled path is healthy while the push-triggered path failed with no retained log - recorded, not explained.

### 6. copy-trader-forward-test - run 51764148662 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T09:47:10.0404141Z UNGATED COPY TRADER METRICS:
2026-12-25T09:47:10.0409212Z *** This is the UNGATED tracker. Compare with portfolio_copytrader.json (GATED) ***
2026-12-25T09:47:20.6548398Z Pushed successfully on attempt 1
```
10 steps, all success (merge picks, resolve outcomes, gated + raw portfolio trackers, commit). Guards passed in-log. The UNGATED-vs-GATED comparison is by design, not a defect.

### 7. crypto-intraday-sim - run 51764682291 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T09:44:40.8653110Z bridge: resolved=59 unresolved=0 added=0
2026-12-25T09:44:45.2929644Z index-only attempt 1 lost the race to main - retrying from a fresh base
2026-12-25T09:44:53.3840138Z Pushed 387bb00c4 on index-only attempt 2
```
The first push lost a race with main (`error: failed to push some refs`), the retry budget worked and attempt 2 is the terminal line. 59 resolved / 0 unresolved on the bridge. Not a failure.

### 8. crypto-test-portfolios - run 51755567770 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T08:37:41.2828809Z [main 33a904c1] Auto-update crypto test portfolios 2026-12-25 08:37 UTC [skip ci]
2026-12-25T08:37:49.7359710Z Pushed successfully on attempt 1
```
Guards passed in-log, token auth validated, commit 33a904c1 pushed.

## Summary
- 8/8 rows adjudicated with a run id; 5 GREEN_VERIFIED (2 with recorded defects/notes), 2 UNVERIFIABLE_NO_LOG (expired logs, stale workflows), 1 green-on-schedule with a logless failure on its push path.
- 0 `##[error]` lines and 0 Tracebacks on main in the 5 readable logs.
- Carried forward: ~99 uncovered scheduled workflows remain in the badge backlog.
- Not done: no workflow changes, no PRs opened, no pushes to the application repo, no issue comments; PRs #2760 and #2759 not reviewed or merged this tick.
