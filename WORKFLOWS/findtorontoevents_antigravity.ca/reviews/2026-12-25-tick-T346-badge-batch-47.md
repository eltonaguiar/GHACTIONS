# Tick T346 - badge batch 47 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 05:56-06:20 EST (10:56-11:20Z)
- Queue at start: 0 open PRs; issues #2757 (rotation due), #2741 (torontoevent.net host unreachable, owner-side), #2576 (CI digest umbrella). Core quota remaining 4609.
- Method: run id resolved from each workflow's OWN runs endpoint (`/actions/workflows/<file>/runs`), then `gh run view <id> --log`; every cited line below is a verbatim runtime log line (timestamped, not source echo). A green badge alone was never accepted.

## Verdicts

### 1. crypto-winner-scan - run 51738591825 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T06:20:25.6014229Z Pairs scanned: 106
2026-12-25T06:20:25.6015132Z Winners found: 0
2026-12-25T06:20:25.6015348Z Elapsed: 10.35s
2026-12-25T06:20:25.8299413Z Resolved: 0 signals
2026-12-25T06:20:26.1121413Z Total signals: 617
2026-12-25T06:20:26.1121824Z Win rate: 40.7%
```
Scan, resolve and stats steps all produced real output. Note (not a defect): 0 winners this run, and 617 resolved signals at a 40.7% win rate / -0.5% avg PnL is the scanner's actual state, not a failure.

### 2. daily-feed-summary - run 51768310225 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T10:10:53Z === Daily Feed Summary Generator ===
2026-12-25T10:10:53Z   Stocks: 0 | Crypto: 0 | Forex: 0
2026-12-25T10:10:53Z FTP deploy complete: daily-feed/data/summary.json
2026-12-25T10:10:53Z Skipping git commit (only on the hour). FTP deploy done.
```
FTP deploy is the real terminal line; the skipped git commit is the documented hourly guard. Note: the picks feed was empty (0/0/0) at 10:10Z - the summary is honest but carries no picks.

### 3. daily-miracle-scan - run 51683319952 (schedule, success) - GREEN_VERIFIED
```
2026-12-24T23:05:40Z === Scan completed successfully ===
2026-12-24T23:05:40Z   Scanner: scanned=66 signals=0 saved=0 time=9.83s
2026-12-24T23:05:40Z   Dashboard: total=254 today=0 win_rate=5.56% PF=0.1826
2026-12-24T23:05:40Z miracle.html: HTTP 200 (curl rc=0)
```
The scan ran and the page it feeds was verified live in the same job. Cosmetic: `New picks: N/A` / `Resolved: N/A` because the API field names don't match what the parser reads (picks_count/resolved_count) - the data exists in the same payload.

### 4. daily-picks-snapshot - run 51675881816 (schedule, success) - GREEN_VERIFIED
```
2026-12-24T22:10:16Z Total:        8
2026-12-24T22:10:16Z Wins (7d):    1
2026-12-24T22:10:16Z ##[warning]crypto check returned 0 signals
2026-12-24T22:10:17Z 4 high-conviction signals (strength 70+)
2026-12-24T22:10:17Z 1 winning trades (7d)
```
Snapshot was non-empty (8 stock picks), so the empty-snapshot guard did not fire. The crypto warning is the workflow's own by-design warning for 0 signals.

### 5. daily-prices-yf-refresh - run 51756200272 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T08:37:29Z refresh_daily_prices_yf | 153 tickers | window=30d | dry_run=False
2026-12-25T08:37:29Z Done | ok=153 fail=0 | new rows inserted=153 | daily_prices now 2026-12-24 / 153 tickers
```
All 153 tickers refreshed, 0 failures; the 3-attempt retry loop was not needed.

### 6. daily-scrutiny-engine - run 51749200059 (schedule, success) - GREEN_VERIFIED with defects (green masks findings)
```
2026-12-25T07:44:49Z Found 87 (source, class) pairs with n>=20
2026-12-25T07:45:25Z Problems: 18  Retired: 19
2026-12-25T07:45:25Z ##[warning]HARD_STOP sources detected — review auto-shutdown monitor output
2026-12-25T07:45:26Z FAIL: 31 strategies with >= 20 resolved rows are 100% one-sided (FINDING#12):
2026-12-25T07:45:26Z ##[warning]FINDING#12 one-sided WON-only/LOST-only resolution detected in at_raw_picks
2026-12-25T07:45:34Z Pushed successfully on attempt 1
```
DEFECT: the one-sided-resolution check literally prints `FAIL:` for 31 strategies, but the step wraps it in `if ! ...; then echo "::warning::..."` so the job still concludes success. The green badge therefore hides 31 strategies whose resolved rows are 100% one-sided (a data-quality problem in at_raw_picks), plus 18 HARD_STOP problems. This should be an error gate or an issue, not a warning. Report was still committed and pushed (1 file, 4117 insertions).

### 7. daily-top-picks-filter - run 51754980901 (schedule, success) - GREEN_VERIFIED, deploy unprovable
```
2026-12-25T08:27:14Z wrote audit_dashboard/data/daily_top_picks_filter.json
2026-12-25T08:27:40Z === Index-only push attempt 1/8 (budget 180s) ===
2026-12-25T08:27:40Z Pushed 0ffcab8a on index-only attempt 1
```
The filter wrote its file and the commit pushed. But the FTP deploy step (creds present, masked) emits nothing matching its `grep -E "daily_top_picks|OK.*daily"` and ends in `|| true`, so the log cannot prove the upload happened - only the 21s runtime suggests the deploy ran. Recorded as not verifiable from the log, not as success.

### 8. daily_runs - run 51694640564 (schedule, success) - GREEN_VERIFIED with silent no-ops
```
2026-12-25T00:34:07Z Detected regime: sideways (confidence: 1.00, VIX: 14.8)
2026-12-25T00:34:08Z Updated Kelly for 0 algorithm/asset combos
2026-12-25T00:34:10Z Pruned 4 to 2 picks
2026-12-25T00:34:11Z Insufficient data for training
2026-12-25T00:34:14Z 2026-12-25 00:34:14 [utils] INFO: POST update_position_sizing: OK — {'ok': True, 'inserted': 1}
```
hmm_regime posted OK, garch_vol inserted 18 sizing rows. Notes: kelly_sizer updated 0 combos and meta_label had "Insufficient data for training" - silent no-ops that still exit 0; also one hmmlearn non-convergence WARNING. Not failures, but the green badge does not mean those two models did anything.

## Cross-cutting finding: mass failed push runs on 2026-12-24 22:10-22:13Z

7 of these 8 workflows have a push-triggered run in that window, all on the same head commit, all conclusion `failure`, all with NO retained log (`failed to get run log: log not found`):
- daily-feed-summary 51676061733, daily-miracle-scan 51675926636, daily-picks-snapshot 51676273396, daily-prices-yf-refresh 51675959792, daily-scrutiny-engine 51676075093, daily-top-picks-filter 51676038846, daily_runs 51675919177
- Two sampled via the API: `51676061733` and `51675919177` both report `jobs: 0` (total_count 0) on head `eea0ecd2280737fc865dca1bfc124d3a2a06111f` ("guard_worktree_rm: add guard against deleting tracked worktree files"). A zero-job failed run is a startup failure, not a step failure.
- The scheduled runs 30-60s earlier on the previous commit succeeded, so the workflows themselves were fine.
Unresolved: why GitHub failed to start 7+ runs on that push. No log exists to say. Candidate causes (unproven): a burst limit from one push matching many workflows, or a transient GitHub incident. Needs evidence from the GitHub side or the owner; not fixed by anything in the repo.

## Summary
- 8/8 rows adjudicated with a run id from the workflow's own runs endpoint; 8 GREEN_VERIFIED (2 with recorded defects: daily-scrutiny-engine masks a FAIL as a warning, daily-top-picks-filter's deploy is unprovable from the log).
- 0 `##[error]` lines in the 8 scheduled-success logs.
- Carried forward: ~91 uncovered scheduled workflows remain in the badge backlog.
- Not done: no workflow changes, no PRs opened, no pushes to the application repo, no issue comments; issues #2757/#2741/#2576 untouched.
