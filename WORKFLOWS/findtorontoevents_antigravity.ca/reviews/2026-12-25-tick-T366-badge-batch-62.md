# Tick T366 - badge batch 62 (8 rows adjudicated: 8 GREEN_VERIFIED, 0 RED; 3 carry notes)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 17:42 EST (22:42Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list -R <repo> -w <workflow>.yml --limit 3`), then `gh run view <id> --log` plus `gh run view <id> --json jobs` for per-step conclusions. Every line quoted below is timestamped runtime output; source echoed into the log (ANSI-coloured lines) was rejected. Rows continue the alphabetical walk after etf-trend-forward-month-end (batch 61): f821-gate, fast-stocks-competition, fc-crypto-pro, fc-sync-changelog-coalesce-gate, feature-signals-hourly, feature-stability-check, feed-health, fetch-movies.
- Where the latest run for a workflow was push-triggered (feature-stability-check), the row is adjudicated on the latest SCHEDULED run and the push failure is recorded separately.

## Verdicts

### 1. f821-gate - run 51857714850 (pull_request, success, 2026-12-25T22:30:17Z) - GREEN_VERIFIED
All steps success. Whole-tree AST scan ran for real:
```
2026-12-25T22:31:27.2850219Z f821_gate: scanned 6563 tracked Python files (1 git symlink(s), 4 reference fragment(s) skipped)
2026-12-25T22:31:27.2850831Z f821_gate: OK -- no undefined names
```

### 2. fast-stocks-competition - run 45875933546 (workflow_dispatch, success, 2026-11-26T18:26:27Z) - GREEN_VERIFIED (no-op; workflow is dead weight)
Job `scan` success, but the scanner does nothing because its script is gone:
```
2026-11-26T18:26:47.6785696Z === Fast Stocks Competition Scanner ===
2026-11-26T18:26:47.6786453Z run_fast_competition.py not present in repo - nothing to run
2026-11-26T18:26:48.1035681Z No changes to commit
```
Verified independently: `git ls-tree -r --name-only FETCH_HEAD | grep run_fast_competition` returns nothing, so the script is absent at HEAD, not just at that run's SHA. The workflow only exists as a green badge (last run over a month old, dispatch-only). Candidate for retirement (retire the workflow) or restoring the script - not decided here.

### 3. fc-crypto-pro - run 51846922967 (schedule, success, 2026-12-25T20:57:06Z) - GREEN_VERIFIED
All steps success. Guards suppressed every system, produced a real (empty) result file, committed and pushed:
```
2026-12-25T20:57:55.9292475Z   0 picks qualify after all gates
2026-12-25T20:57:55.9299495Z FC-CRYPTO PRO complete: 0 qualifying picks
2026-12-25T20:58:13.8995362Z Pushed successfully on attempt 2
```
Attempt 1 lost a ref-lock race (`Push failed on attempt 1 (ref-lock race), extended backoff 9s...`); the terminal line is attempt 2. Notes: 9 strategies are stale 289-304d (`gru_attention: 304d ago`, ...), and the push step printed `GitHub found 2 vulnerabilities on ... default branch (2 high)`.

### 4. fc-sync-changelog-coalesce-gate - run 51663702827 (pull_request, success, 2026-12-24T20:42:51Z) - GREEN_VERIFIED
All steps success. PHP lint plus the sync test suite:
```
2026-12-24T20:43:44.0470334Z No syntax errors detected in favcreators/docs/api/sync_log.php
2026-12-24T20:43:51.7160965Z 20 passed in 1.57s
```

### 5. feature-signals-hourly - run 51814523291 (schedule, success, 2026-12-25T16:27:51Z) - GREEN_VERIFIED
All steps success. 27 signals written and committed:
```
2026-12-25T16:29:37.8268467Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/feature_signals_latest.json picks=27
2026-12-25T16:29:47.2758653Z Pushed successfully on attempt 1
```
Binance 451 / Bybit 403 warnings are fail-open (OKX fallback attributed 558 rows as okx_swap). `alpha_engine/data/feature_signals.json` is gitignored, so only the audit_dashboard copy is committed - intended.

### 6. feature-stability-check - run 50744958021 (schedule, success, 2026-12-21T06:41:29Z) - GREEN_VERIFIED (with note)
All steps success on the self-hosted runner (eaguiar2015/runner-b). Weekly analysis ran, committed and pushed:
```
2026-12-21T09:34:39.2479074Z WARNING: 2 unstable features, 34 removals recommended
2026-12-21T09:34:39.3417569Z [main 344e0669] feature-stability: weekly analysis 2026-12-21 [skip ci]
2026-12-21T09:34:44.5724046Z Pushed successfully on attempt 1
```
34 features are dead for 37-39 consecutive reports (e.g. `orderbook_imbalance: dead for 39 consecutive reports`), removals only recommended, not applied. Separately: the latest run of this workflow, push-triggered 51676329774 at 2026-12-24T22:13:13Z, is a failure with ZERO jobs and `failed to get run log: log not found` - the workflow never created a job, so there is no per-workflow defect to read; it sits inside the 22:10-22:13Z repo-wide push storm window.

### 7. feed-health - run 51858750487 (schedule, success, 2026-12-25T22:39:20Z) - GREEN_VERIFIED (with note)
All steps success. Health check ran against real data:
```
2026-12-25T22:40:09.1108353Z OK age_s=5737 sources=139 payload_stale=False
```
Note (defect candidate): the same step logs
```
2026-12-25T22:40:08.9442481Z THRESHOLD FREEZE ACTIVE until 2026-08-18 - score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).
```
2026-08-18 is four months in the past. `audit_trail/quality_gates.py` sets `_THRESHOLD_FREEZE_UNTIL = "2026-08-18"` and only interpolates it into the message - there is no comparison against today's date, so the freeze never expires on its own and the message claims it is active until a date that has passed.

### 8. fetch-movies - run 45777474930 (workflow_dispatch, success, 2026-11-26T07:43:43Z) - GREEN_VERIFIED
Job `refresh` success. Both mirrors fetched and verified:
```
2026-11-26T07:44:15.1806237Z VERIFIED https://findtorontoevents.ca: {"added": 0, "fetched": 120, "ratings_verified": 18, "skipped": 120, "total_records": 8150}
2026-11-26T07:44:19.9871599Z VERIFIED https://torontoevent.net: {"added": 0, "fetched": 120, "ratings_verified": 18, "skipped": 120, "total_records": 8152}
```
`skipped: 120` is dedupe, not failure. The run is a month old (dispatch-only workflow) - torontoevent.net was reachable then; issue #2741 reports it unreachable since 2026-12-25 ~02:00Z, which this old run cannot confirm or deny.

## Batch summary

- 8 rows, 7 latest runs success with all steps success/skipped (checked via `--json jobs`, not just the badge); 1 row (feature-stability-check) adjudicated on its latest scheduled success because the latest run is a job-less push-storm failure.
- 8 GREEN_VERIFIED; none RED this batch.
- Notes recorded, not filed as issues: fast-stocks-competition is a green no-op (script absent at HEAD); THRESHOLD FREEZE is date-blind and 4 months past its stated expiry; feature-stability recommends 34 removals that are never applied; fc-crypto-pro has 9 strategies stale 289-304d.
- The 51676329774 failure (zero jobs, no log) is part of the repo-wide push storm, not a per-workflow defect.
