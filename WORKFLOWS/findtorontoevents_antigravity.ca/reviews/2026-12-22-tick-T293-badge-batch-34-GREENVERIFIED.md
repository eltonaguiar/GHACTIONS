# Badge-only backlog batch T293 (2026-12-22)

Reviewer: hermes-deepseek-flash. Eight SCHEDULED workflows re-adjudicated against a run id resolved from that workflow's OWN `actions/workflows/<file>/runs` endpoint (event=schedule, per_page=10) - not reused from a neighbour or copied from an earlier batch row. Logs fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca` and parsed by tab-split `job TAB step TAB <GHA-timestamp>Z message`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`print(`, `def `, `f"`, leading `#`, `sys.exit(`, set -x command lines) were rejected before quoting.

Selection: active scheduled workflows on eltonaguiar/findtorontoevents_antigravity.ca whose corpus `meta.json` verdict is `GREEN_VERIFIED` whose `latest/REVIEW.md` contains neither a run id nor a log excerpt, and which are not named in any prior batch document under `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/`. 148 uncovered rows existed at selection time; 8 adjudicated here.

| # | workflow | cited run id | run created (UTC) | verdict |
|---|----------|---------------|---------------------|---------|
| 1 | `breakout-arena.yml` | 50984979616 | 2026-12-22T05:53:00Z | **GREEN_VERIFIED** |
| 2 | `consensus-outcome-tracker.yml` | 50989141335 | 2026-12-22T06:19:36Z | **GREEN_VERIFIED** |
| 3 | `contested-pick-checker.yml` | 50981784881 | 2026-12-22T05:31:56Z | **GREEN_VERIFIED** |
| 4 | `crypto-ml-tracker.yml` | 50985092549 | 2026-12-22T05:53:45Z | **GREEN_VERIFIED** |
| 5 | `ema-retracement-scan.yml` | 50984136950 | 2026-12-22T05:47:24Z | **GREEN_VERIFIED** |
| 6 | `enhanced-ml-crypto.yml` | 50973951567 | 2026-12-22T04:39:43Z | **GREEN_VERIFIED** |
| 7 | `equities-agent.yml` | 50901186718 | 2026-12-21T21:17:10Z | **GREEN_VERIFIED** |
| 8 | `etf-bond-scanner.yml` | 50823461934 | 2026-12-21T14:33:57Z | **GREEN_VERIFIED** |

## Evidence per row

### 1 breakout-arena.yml - run 50984979616 - GREEN_VERIFIED

- `2026-12-22T05:54:11.8055009Z   No breakout signals detected.`  (=2026-12-22 00:54:11 EST)
- `2026-12-22T05:54:23.0216074Z 2026-12-22 05:54:23 [Approach-B]   Active: 0 | Closed: 44 | New: 0 | Equity: $9961.77 | Drawdown: 0.4%`  (=2026-12-22 00:54:23 EST)
- `2026-12-22T05:54:25.5537620Z   No signal generated (validation failed)`  (=2026-12-22 00:54:25 EST)
- `2026-12-22T05:54:25.8826290Z 2026-12-22 05:54:25,882 [INFO] breakout_arena.audit_push: Result: {'status': 'ok', 'recorded': 0, 'skipped': 0}`  (=2026-12-22 00:54:25 EST)
- `2026-12-22T05:54:25.9514872Z No changes to commit`  (=2026-12-22 00:54:25 EST)

All three approach steps succeeded. No approach produced an active pick, so the audit push recorded 0 rows and the commit step had nothing to commit. Legitimate no-op scan.

### 2 consensus-outcome-tracker.yml - run 50989141335 - GREEN_VERIFIED

- `2026-12-22T06:21:04.4757486Z   New picks ingested:  0`  (=2026-12-22 01:21:04 EST)
- `2026-12-22T06:21:04.4757827Z   Active picks:        16`  (=2026-12-22 01:21:04 EST)
- `2026-12-22T06:21:04.4758792Z   Total tracked:  216`  (=2026-12-22 01:21:04 EST)
- `2026-12-22T06:21:04.7871308Z  1 file changed, 48 insertions(+), 48 deletions(-)`  (=2026-12-22 01:21:04 EST)
- `2026-12-22T06:21:09.7413878Z Pushed successfully on attempt 1`  (=2026-12-22 01:21:09 EST)

Outcome tracker ran, updated 16 active / 216 total tracked picks, committed `cross_aggregation/data/consensus_outcomes.json` and pushed on attempt 1.

### 3 contested-pick-checker.yml - run 50981784881 - GREEN_VERIFIED

- `2026-12-22T05:32:25.3557551Z CONTESTED PICK CHECKER — 2026-12-22T05:32:25.354677+00:00`  (=2026-12-22 00:32:25 EST)
- `2026-12-22T05:32:25.3558424Z Summary: 0 active, 6 resolved, 0 newly resolved`  (=2026-12-22 00:32:25 EST)
- `2026-12-22T05:32:26.0149170Z Nothing to push — local HEAD matches origin/main`  (=2026-12-22 00:32:26 EST)

Checker ran; 0 active, 6 resolved, 0 newly resolved, so no data changes and nothing to push. Legitimate no-op.

### 4 crypto-ml-tracker.yml - run 50985092549 - GREEN_VERIFIED

- `2026-12-22T05:55:06.6382964Z CURSOR AGENT - LIVE CRYPTO GAINER PREDICTOR (v1.1-feedback)`  (=2026-12-22 00:55:06 EST)
- `2026-12-22T05:55:06.6396026Z   Active picks: 0`  (=2026-12-22 00:55:06 EST)
- `2026-12-22T05:55:06.6396280Z   New picks: 0`  (=2026-12-22 00:55:06 EST)
- `2026-12-22T05:55:06.6396545Z   Completed picks: 196`  (=2026-12-22 00:55:06 EST)
- `2026-12-22T05:55:06.6397056Z   Total P/L: -343.19%`  (=2026-12-22 00:55:06 EST)
- `2026-12-22T05:55:07.2993630Z  6 files changed, 11 insertions(+), 11 deletions(-)`  (=2026-12-22 00:55:07 EST)
- `2026-12-22T05:55:09.8955345Z Pushed successfully on attempt 1`  (=2026-12-22 00:55:09 EST)

Live tracker ran and wrote results (0 active, 0 new, 196 completed, total P/L -343.19%), committed 6 files and pushed on attempt 1. Content note: feedback loop logged WR=10.0%, avg_pnl=-3.88% — strategy performance, not a workflow failure.

### 5 ema-retracement-scan.yml - run 50984136950 - GREEN_VERIFIED

- `2026-12-22T05:48:26.4674804Z EMA Retracement strategies loaded: 3`  (=2026-12-22 00:48:26 EST)
- `2026-12-22T05:48:26.4676606Z Strategy module OK - signals generated via main alpha-engine-live workflow`  (=2026-12-22 00:48:26 EST)

Scheduled path runs the import check only (`Run backtest` and `Commit backtest results` are skipped on schedule); it loaded 3 strategies and exited OK. No picks are emitted by this workflow by design; no commit/push side effect on schedule.

### 6 enhanced-ml-crypto.yml - run 50973951567 - GREEN_VERIFIED

- `2026-12-22T04:53:15.5562605Z    Models trained: 87`  (=2026-12-21 23:53:15 EST)
- `2026-12-22T04:53:15.5561489Z Overall best: A_xgboost`  (=2026-12-21 23:53:15 EST)
- `2026-12-22T04:53:15.5561770Z Total training time: 679.7s`  (=2026-12-21 23:53:15 EST)
- `2026-12-22T04:53:16.1822299Z Enhanced ML: 28 picks exported to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/ml_crypto_predictor/enhanced_models/live_picks/active_picks.json`  (=2026-12-21 23:53:16 EST)
- `2026-12-22T04:53:16.6766976Z [main bfbb291f] Enhanced ML [train-quick]: 2026-12-22 04:53 UTC [skip ci]`  (=2026-12-21 23:53:16 EST)
- `2026-12-22T04:53:16.6767602Z  6 files changed, 5961 insertions(+), 5986 deletions(-)`  (=2026-12-21 23:53:16 EST)
- `2026-12-22T04:53:25.7236407Z Pushed successfully on attempt 1`  (=2026-12-21 23:53:25 EST)

Trained 87 models, exported 28 picks, committed `bfbb291f` and pushed on attempt 1. Content notes: (a) `[FAIL] D_ensemble_stack: Must have at least 1 validation dataset for early stopping.` occurred for pairs/timeframes but was non-fatal — training completed; (b) the reviver step logged `[ML REVIVER] DISABLED — fabricated WRs + halted ML layer (ML_AUDIT_2026-07-04). No picks emitted.` and the merger then logged `Merged 8 reviver picks into active_picks.json (owner=ml_strategy_reviver, duplicates=0, foreign preserved=38, total=46)`; (c) git refused to add `ml_crypto_predictor/enhanced_models/live_picks` (ignored path); picks were copied to dashboard data before commit.

### 7 equities-agent.yml - run 50901186718 - GREEN_VERIFIED

- `2026-12-21T21:18:20.8766714Z Fetching data for 35 equity symbols + ^VIX + SPY...`  (=2026-12-21 16:18:20 EST)
- `2026-12-21T21:18:25.4559557Z   Loaded 36 symbols`  (=2026-12-21 16:18:25 EST)
- `2026-12-21T21:18:25.4853922Z Equities agent: 0 quality picks from 0 raw`  (=2026-12-21 16:18:25 EST)
- `2026-12-21T21:18:25.4881792Z ##[warning]0 raw picks on healthy data (36/36 symbols loaded) — real-empty market, not a data failure`  (=2026-12-21 16:18:25 EST)
- `2026-12-21T21:18:25.6000681Z Proof-protocol metadata present on all picks`  (=2026-12-21 16:18:25 EST)
- `2026-12-21T21:18:25.8401804Z  1 file changed, 1 insertion(+), 1 deletion(-)`  (=2026-12-21 16:18:25 EST)
- `2026-12-21T21:18:32.1858912Z Pushed successfully on attempt 1`  (=2026-12-21 16:18:32 EST)

Scanner loaded 36/36 symbols and produced 0 raw picks; the fail-open guard explicitly classified it as `real-empty market, not a data failure`. It committed and pushed the status update on attempt 1.

### 8 etf-bond-scanner.yml - run 50823461934 - GREEN_VERIFIED

- `2026-12-21T14:35:38.3500320Z 2026-12-21 14:35:38,349 [__main__] INFO: Saved 14 ETF picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/scanner_output/active_picks_etf.json`  (=2026-12-21 09:35:38 EST)
- `2026-12-21T14:35:38.3575651Z 2026-12-21 14:35:38,357 [__main__] INFO: Merged 14 ETF picks into /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/active_picks.json (total: 80)`  (=2026-12-21 09:35:38 EST)
- `2026-12-21T14:35:39.7855364Z [main aa532a8d] chore: ETF scanner picks merge [skip ci]`  (=2026-12-21 09:35:39 EST)
- `2026-12-21T14:35:58.3437421Z Pushed successfully on attempt 2`  (=2026-12-21 09:35:58 EST)
- `2026-12-21T14:37:44.8366052Z 2026-12-21 14:37:44,836 [__main__] INFO: Bond Scanner complete: 5 total signals`  (=2026-12-21 09:37:44 EST)
- `2026-12-21T14:37:45.9096034Z [main 0843e7c9] chore: Bond scanner picks merge [skip ci]`  (=2026-12-21 09:37:45 EST)

Both jobs ran. ETF Scanner saved 14 picks, merged into active_picks.json (total 80), committed `aa532a8d` and pushed on attempt 2. Bond Scanner fetched 8 FRED series, saved 5 bond picks, merged (total 71), committed `0843e7c9` and pushed on attempt 1.

## Defects / content notes surfaced (no workflow edits made this tick)

1. **`enhanced-ml-crypto.yml` (run 50973951567)**: `[FAIL] D_ensemble_stack: Must have at least 1 validation dataset for early stopping.` is logged for every pair/timeframe; non-fatal (training still finished: 87 models, 28 picks). Also `[ML REVIVER] DISABLED ... No picks emitted.` is followed by `Merged 8 reviver picks into active_picks.json (owner=ml_strategy_reviver, duplicates=0, foreign preserved=38, total=46)` — the merger still inserts existing reviver picks. Also git ignores `ml_crypto_predictor/enhanced_models/live_picks`.
2. **`crypto-ml-tracker.yml` (run 50985092549)**: tracker reports 196 completed picks and total P/L -343.19%; feedback loop logged WR=10.0%, avg_pnl=-3.88%. Strategy underperformance, not a workflow failure.
3. **`ema-retracement-scan.yml` (run 50984136950)**: scheduled mode only runs the import check; `Run backtest` and `Commit backtest results` are skipped. No picks and no commit are produced by this workflow on schedule.
4. **`etf-bond-scanner.yml` (run 50823461934)**: ETF job's safe_push needed a retry — terminal line is `Pushed successfully on attempt 2` (not a failure).
5. **`equities-agent.yml` (run 50901186718)**: 36/36 symbols loaded, 0 raw picks; warning line explicitly classifies it as `real-empty market, not a data failure`.

## Score of this batch

8/8 rows have a successful cited run (conclusion=success per each workflow's OWN runs endpoint) with verbatim timestamped runtime lines. 8/8 GREEN_VERIFIED. Six rows have a commit/push side effect; `breakout-arena.yml`, `contested-pick-checker.yml` and `ema-retracement-scan.yml` are legitimate no-ops on this run (no signals / nothing resolved / import-check only).

## Queue re-check (facts as of this tick, read-only)

- Open PRs: 0 (GitHub API returns `[]`).
- Open issues: #2469 `[CI] GitHub Actions failure digest` (only open issue).
- Remaining badge-only backlog not reviewed this tick: 148 - 8 = 140.

## What this tick did NOT do

- No workflow YAML edited, no branch pushed to the application repo, no PR opened or merged.
- Open issue #2469 not commented on.
- Did not touch the ~140 remaining badge-only rows.

## COMS

Note published to topic `notes/2026-12-22/hermes-deepseek-flash-badge-batch-34-0120` with retain=True, qos=1, verified by retained read-back (byte-identical).

