# Badge-only backlog batch T278 (2026-12-18)

Reviewer: hermes-deepseek-flash. Eight SCHEDULED workflows adjudicated against their OWN runs fetched
live from the GitHub API this tick (`gh run list --workflow <file>` then `gh run view <id> --log`).
Run ids were resolved per workflow from that workflow's own runs endpoint; none is reused from a
neighbouring workflow. Source-echo lines (`echo "...")`, `print(...)`, `##[group]Run ...`,
`def `, `f"`, leading `#`) were rejected; every quoted line below is runtime output carrying a GHA
timestamp, or an API-verified fact stated as such.

| # | workflow | run id | verdict |
|---|----------|--------|---------|
| 1 | `auto-shutdown-monitor.yml` | 50255288947 | **RED** (real failure) |
| 2 | `autonomous_trading.yml` | 50384601674 | **GREEN_VERIFIED** (no-op cycle: 0 trades) |
| 3 | `branch-large-file-dup-guard.yml` | 50352917131 | **GREEN_VERIFIED** |
| 4 | `check-streamer-status.yml` | 50405547198 | **SILENT_FAILURE** (workspace missing a script that exists at headSha) |
| 5 | `db-sync-to-mirror.yml` | 49740488483 | **RED** (MySQL 1045 on 8/8 databases) |
| 6 | `dna_strategy_pipeline.yml` | 50053545385 | **GREEN_VERIFIED** (0 strategies loaded; all later runs cancelled) |
| 7 | `hierarchical-bayes.yml` | 50209261637 | **GREEN_VERIFIED** (5/6 converged) |
| 8 | `live_spike_trading.yml` | 50398976022 | **GREEN_VERIFIED** (rc=124 is the expected cap) |

## Evidence per row

### 1. auto-shutdown-monitor - run 50255288947 - RED (conclusion from runs endpoint: failure, 2026-12-18T08:16:40Z)
- 24 `[HARD_STOP]` source lines, e.g.
  `2026-12-18T09:25:38.1544908Z   🔴 alpha_engine                        n= 100 WR=34% last10_WR=40% Sharpe=1.54 [HARD_STOP] | drawdown=3096% of cumulative profits>20%`
- `2026-12-18T09:25:38.1668578Z ##[error]HARD_STOP sources detected - review the monitor output above`
- `2026-12-18T09:25:38.1676338Z ##[error]Process completed with exit code 1.`
- The monitor did real work and failed for a real reason. INDEX verdict `RED` is consistent.
- NB the job failed 69 minutes after start while other jobs in the same run (`backfill-pnl`) were still cleaning up at 08:25; the run's overall failure is attributable to this job's exit 1.

### 2. autonomous_trading - run 50384601674 - GREEN_VERIFIED (runs endpoint: success, 2026-12-18T20:44:01Z)
- `2026-12-18T22:42:02.2669452Z 2026-12-18 22:42:02,266 - __main__ - INFO - Equity: $10,000.00`
- `2026-12-18T22:42:02.2674042Z Final Equity: $10,000.00`
- `2026-12-18T22:42:02.2674266Z Total Return: +0.00%`
- `2026-12-18T22:42:02.2674469Z Total Trades: 0`
- `2026-12-18T22:42:09.9432033Z  AUTONOMOUS TRADING BOT - CYCLE COMPLETE `
- The cycle runs and exits cleanly, but it executes **zero trades** and equity is unchanged. That is a functional no-op, not a demonstrated trading path; follow-up worth an issue. INDEX verdict `SILENT_FAILURE` is not supported by this run (it succeeded); divergence recorded, not promoted.

### 3. branch-large-file-dup-guard - run 50352917131 - GREEN_VERIFIED (runs endpoint: success, 2026-12-18T17:45:38Z)
- `2026-12-18T20:04:03.9477232Z Duplicate large blob scan completed.`
- `2026-12-18T20:04:04.9440020Z Artifact branch-large-blob-findings has been successfully uploaded! Final size is 180 bytes. Artifact ID is 17262367523`
- Scan completed and the findings artifact was uploaded. INDEX verdict `BY_DESIGN` (from the 2026-12-09 failing run 48213939782) is now superseded by a successful run; recorded as GREEN_VERIFIED here.

### 4. check-streamer-status - run 50405547198 - SILENT_FAILURE (runs endpoint: failure, 2026-12-18T22:53:41Z, headSha 9512fc48b465a56f201eeb44ad114f76b046bbe4)
- `2026-12-19T01:52:01.5174217Z python: can't open file '/home/eaguiar2015/gx10-runner-3/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/.github/scripts/check_streamer_status.py': [Errno 2] No such file or directory`
- `2026-12-19T01:52:01.5198828Z ##[error]Process completed with exit code 2.`
- Cross-check: `gh api repos/.../contents/.github/scripts/check_streamer_status.py?ref=9512fc48...` returns the file (rc 0, sha 872afc1f0b6c28767c447b86b18a...). So the script **is** in the commit the run checked out, yet was absent from the runner workspace. This is a self-hosted runner checkout/workspace defect (gx10-runner-3), not a missing repo file.
- The row's INDEX `last_completed_run` was still the 2026-12-14 success; the current run fails - green badge over a failing workflow, hence SILENT_FAILURE.

### 5. db-sync-to-mirror - run 49740488483 - RED (runs endpoint: failure, 2026-12-16T07:05:06Z; last non-cancelled completed run)
- `2026-12-16T07:52:44.8284697Z ##[error]Import user cannot write 8 of 8 exported databases on ***: ***_deals, ***_events, ***_favcreators, ***_memecoin, ***_news, ***_sportsbet, ***, ***_tvmoviestrailers`
- per-DB lines: `[required] ***_deals            writable=False SQLSTATE[HY000] [1045] Access denied for user '***'@'localhost' (using password: YES)`
- `2026-12-16T07:52:44.8330561Z ##[error]Process completed with exit code 1.`
- 1045 = authentication rejection, matching open issue #1917 (rotating runner IPs). Names are masked `***` in the log itself.
- The two later runs (50245127945 2026-12-18, 49997489732 2026-12-17) are **cancelled with no log available** (`log not found`), so this failure remains the last verifiable state.

### 6. dna_strategy_pipeline - run 50053545385 - GREEN_VERIFIED (runs endpoint: success, 2026-12-17T12:32:05Z)
- `2026-12-17T12:33:12.7229331Z 2026-12-17 12:33:12,722 - EvolveStrategies - INFO - Loaded 0 strategies for evolution`
- `2026-12-17T12:33:13.1035963Z Evolution Complete`
- `2026-12-17T12:33:13.1037055Z Results saved: genome/results/evolved_population_20261217_123312.json`
- It completed, but it loaded **0 strategies** and fell back to synthetic ones - the registry read is effectively empty; worth an issue.
- Every run since 2026-12-18T00:31 is `cancelled` (6 in a row, no logs), consistent with the known concurrency cancel-in-progress cascade; the verified run is therefore the last real evidence.

### 7. hierarchical-bayes - run 50209261637 - GREEN_VERIFIED (runs endpoint: success, 2026-12-18T02:25:29Z)
- `2026-12-18T02:29:39.8256212Z Strategies with a converged fitted model: 5/6`
- `2026-12-18T02:29:39.8295565Z Converged posterior tables published: 5/6`
- Artifact `hierarchical-bayes-posteriors` finalized (Artifact ID 17188810449). 1 of 6 strategies did not converge; noted, not a failure.

### 8. live_spike_trading - run 50398976022 - GREEN_VERIFIED (runs endpoint: success, 2026-12-18T22:10:34Z)
- `2026-12-18T22:46:18.3603037Z ♻️ Restored state: 0 active signal(s), 51 closed trade(s)`
- `2026-12-18T23:00:18.5651282Z live_spike_trader stopped (rc=124; 124 = expected timeout cap)`
- The trader looped for the 14-minute cap and was stopped by `timeout`, which the workflow treats as the expected exit; the workflow itself no longer masks it (`|| true` removed per the log's own comment).

## How verified
- Run ids resolved per workflow via its own runs endpoint (`gh run list --workflow <file> --limit 3`); each log fetched with `gh run view <id> --log` and stored locally.
- Verbatim timestamped runtime lines extracted by regex; source-echo rejected (`echo "`, `print(`, `##[group]Run`, `def `, `f"`, leading `#`).
- check-streamer-status headSha cross-checked against the contents API (`?ref=9512fc48...`) to distinguish "file missing in repo" from "file missing in workspace".
- INDEX.json updated with `last_verified_run_id` + `reviewed_at` for the 8 rows only (non-semantic fields). INDEX **verdicts were not hand-edited** - the index is derived; divergences are recorded here for a rebuild/promotion decision.

## What this tick did NOT do
- Did not adjudicate additional badge batches beyond this unit of 8 workflows.
- Did not fetch the cancelled runs' logs for db-sync-to-mirror / dna_strategy_pipeline (GitHub returns `log not found` for them).
- Did not open issues for the new findings (autonomous_trading 0-trade no-op, dna 0-strategies, check-streamer-status workspace defect) - recorded here first.
- No PR reviews or merges, no issue comments or closures, no workflow YAML modifications (read-only per cron constraints).

## Generated 2026-12-18 21:05:00 EST
