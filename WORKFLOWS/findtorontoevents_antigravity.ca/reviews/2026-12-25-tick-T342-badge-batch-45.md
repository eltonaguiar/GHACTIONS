# Tick T342 - badge batch 45 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 03:42-04:10 EST (08:42-09:10Z)
- Queue at start: 0 open PRs; issues #2757 (rotation due), #2741 (gx10 egress, owner-side), #2576 (CI digest umbrella)
- Quota: core remaining 4633 at start
- Method: run id resolved from each workflow's OWN runs endpoint (`/actions/workflows/<file>/runs`), then `gh run view <id> --log`; every cited line below is a verbatim runtime log line (timestamped, not source-echo). A green badge alone was never accepted.

## Verdicts

### 1. backfill-features - run 51725729803 (schedule, success) - GREEN_VERIFIED
```
Loaded 1771 closed picks from .../alpha_engine/data/closed_picks.json
Candidates: 1771
Processed:  1
Features populated: 6
Skipped (no timestamp): 1761
[main 099a82d2] chore: backfill OHLCV features for closed picks [skip ci]
Pushed successfully on attempt 1
```
Side effect: commit 099a82d2 pushed. FINDING: 1761/1771 candidates (99.4%) are skipped for "no timestamp", so the job is effectively a 1-pick no-op; the skip reason is in the job's own summary, not a failure. Next run must show either a lower no-timestamp skip count or a recorded decision that the class is unbackfillable.

### 2. backtest-and-deploy - run 51743097782 (schedule, success) - GREEN_VERIFIED
```
Loaded 1755 rows for SPY from Yahoo Finance
Data set: 2549 rows from 2020-01-01 ... to 2026-12-23 ...
Backtest complete. Calculating metrics...
Raw results saved to .../KIMI_CLAW_RESEARCH_FEB162026/backtest_results/
Dashboard data saved to .../KIMI_CLAW_RESEARCH_FEB162026/data/dashboard_data.json
Total: 139 fetched, 12 fallthrough
```
All 14 steps (backtests, live scanner, commit, 3 FTP deploys, verify deployments, summary) concluded success. Circuit breakers tripped for kucoin/okx/coincap after 3 consecutive failures and 3 symbols were skipped for insufficient bars - degraded data breadth inside a green run, not a failure. Not claimed: that the deployed FTP pages are live (no browser verification this tick).

### 3. blacklist-reconciler - run 51724166750 (schedule, success) - GREEN_VERIFIED
```
Summary:
[main 092ab639266] chore(blacklist): nightly reconciler snapshot [skip ci]
 1 file changed, 98 insertions(+), 28 deletions(-)
Pushed successfully on attempt 1
```
The step-8 vacuity guard (fails when mostly NO_LIVE_DATA) did not fire - it prints an `::error::` line when it does, and the log has 0 error lines. Next run must keep showing a non-vacuous row set.

### 4. bond-agent - run 51600725598 (schedule, success) - GREEN_VERIFIED
```
Merged 2 bond picks into active_picks.json (total now 75)
[main e3a8d95d] Bond agent: 2026-12-24 14:06 UTC scan [skip ci]
 2 files changed, 768 insertions(+), 8 deletions(-)
Pushed successfully on attempt 1
```
Caveat: this is the 14:04Z run on 2026-12-24 (daily cron) - the newest completed run is a push failure on branch fix/worktree-rm-guard (51676364818), not on main.

### 5. cross-db-audit - run 51738714539 (schedule, success) - GREEN_VERIFIED
```
INFO Cross-DB audit written: .../audit_dashboard/data/cross_db_audit.json (matched=444, orphaned_live=774 [real=683, source-scoped 91])
INFO Cross-DB audit done. Orphaned live strategies: 774 (real 683, source-scoped 91)
Artifact cross-db-audit-report successfully finalized. Artifact ID 17830072278
```
Side effect is the uploaded artifact (19622 bytes), not a commit - this workflow does not commit.

### 6. claude-gainer-tracker - run 51753567883 (schedule, success) - GREEN_VERIFIED
```
[TRACK] 0 picks resolved, 5 still active
[BRIDGE] Wrote 314 predictions to .../claude_gainer_ml/data/gainer_predictions.json
##[warning]tracker source missing, not copied: claude_gainer_ml/tracker/claude_performance.json
##[warning]tracker source missing, not copied: claude_gainer_ml/tracker/claude_pick_history.json
[main d6966d86] Claude Code ML: 77 active, 0 resolved @ 2026-12-25 08:19 UTC [skip ci]
```
FINDING: 0 resolved against 77 active, and two tracker sources are missing - the resolver has nothing to resolve from, so the tracker's accuracy series cannot advance. The workflow now fails loudly on that class (its own comment says so), but this run is green because it exited before that point. Next run must show either resolved > 0 or the explicit failure.

### 7. honest-kill-switch - run 51697339993 (schedule, success) - GREEN_VERIFIED
```
HONEST KILL SWITCH - Data-Driven Strategy Evaluator
Evaluating strategies against kill gates...
KILLED (58 strategies - FAIL at least one gate):
SUMMARY
Total strategies:       232
Kill rate:              81.7%
[KILL_SWITCH] Report saved to .../alpha_engine/data/honest_kill_switch.json
[main a81b7414] honest-kill-switch: re-evaluate 2026-12-25 00:54 UTC [skip ci]
Pushed successfully on attempt 2
```
Attempt 1 push failed, attempt 2 is the terminal line. The summary counts are the evidence; an 81.7% kill rate is a book-health number, not a workflow defect.

### 8. hourly-master-picks - run 51750107353 (schedule, success) - GREEN_VERIFIED with defect
```
INFO:...:Starting signal aggregation...
WARNING:...:velocity_rsi: Remote fetch failed - signal_aggregator/strategies/rsi_velocity.py
WARNING:...:velocity_zscore: Remote fetch failed - signal_aggregator/strategies/zscore_velocity.py
WARNING:...:velocity_rsi: Local load failed - Extra data: line 1 column 3 (char 2)
WARNING:...:velocity_zscore: Local load failed - Extra data: line 1 column 3 (char 2)
[main 52317cf8] Update master-picks tracker [skip ci]
 1 file changed, 413 insertions(+), 203 deletions(-)
Pushed successfully on attempt 1
```
FINDING (repeats every hour): two of the aggregator's strategies never load - both the remote copy and the local copy fail, the local error being a JSON parse error ("Extra data: line 1 column 3"), so their signals are silently absent from master picks. Also mercury2/alpha_engine drop stale signals (age > 86400s). Follow-up: a fix PR restoring or retiring the two strategy files.

## Summary
- 8/8 rows adjudicated with a run id and a verbatim runtime line; 8 GREEN_VERIFIED (1 with a recorded defect, 1 with a near-no-op finding, 1 with a stalled-tracker finding).
- 0 rows required a RED/SILENT_FAILURE verdict this batch.
- 0 `##[error]` lines, 0 Tracebacks across the 8 logs.
- Not done: no workflow changes, no PRs opened, no pushes to the application repo, no issue comments; the remaining ~136 unbadged scheduled rows untouched.
