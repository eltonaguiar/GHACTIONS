# Tick T351 - badge batch 51 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 09:23 EST (14:23Z)
- Queue at start: 1 open PR (#2762); issues #2757, #2741, #2576.
- Method: the REST quota for the account was exhausted when the tick started (every call `403 API rate limit exceeded`, reset 09:20 EST), so the batch waited for the reset and then ran. Run ids are resolved from each workflow's OWN runs endpoint (`repos/<repo>/actions/workflows/<file>/runs?per_page=5`), then job logs pulled from `/actions/jobs/<id>/logs` with `gh api --allow-escape-sequences`. Quoted lines are runtime output outside `##[group]Run ... ##[endgroup]` blocks (source echoed into the log is excluded). A green badge alone was never accepted. Rows walked alphabetically, continuing after beta-portfolio-refresh from batch 50.

## Verdicts

### 1. blacklist-reconciler - run 51724166750 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T04:27:16.5496830Z   * MUTATE_FIRST: stocks_competition             blacklist_PF=None live_PF=1.35 live_WR=44.7 live_n=1421 silent_since=2026-12-21T20:27:17Z
2026-12-25T04:27:16.5888160Z   REVERSAL: stocks_competition             blacklist_PF=None live_PF=1.35 live_WR=44.7 live_n=1421
2026-12-25T04:27:17.2945662Z [main 092ab639266] chore(blacklist): nightly reconciler snapshot [skip ci]
2026-12-25T04:27:20.0000321Z hub-vintage-guard: OK local hub 2026-12-25T00:50:45.156795+00:00 >= origin/main 2026-12-25T00:50:45.156795+00:00
2026-12-25T04:27:21.9282735Z Pushed successfully on attempt 1
```
The reconciler read live performance, decided a reversal for stocks_competition (it was on the blacklist while live PF 1.35 / WR 44.7 / n 1421), committed and pushed. Caveat carried in the log itself: `blacklist_PF=None` (no blacklist-side PF was computed) and the strategy is flagged `silent_since=2026-12-21T20:27:17Z` - the reconciler is acting on a producer that has been silent for four days. That is a data-freshness defect in the upstream producer, not in this workflow.

### 2. bond-agent - run 51796748384 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T14:05:21.2201731Z Fetching data for 14 BOND symbols + 6 ref tickers...
2026-12-25T14:05:24.9481705Z   FRED T10Y2Y: 274 obs, latest=0.19pp
2026-12-25T14:05:25.1454780Z Bond agent: 4 quality picks from 7 raw
2026-12-25T14:05:25.2908687Z Merged 2 bond picks into active_picks.json (total now 154)
2026-12-25T14:05:25.9863488Z [main acc08559] Bond agent: 2026-12-25 14:05 UTC scan [skip ci]
2026-12-25T14:05:32.0661468Z Pushed successfully on attempt 1
```
Live FRED series fetched (274 observations), strategies emitted 7 raw / 4 quality picks (MUB SELL, TLT SELL, TIP SELL, SHY BUY), 2 merged into active_picks.json, commit acc08559 pushed on attempt 1.

### 3. branch-large-file-dup-guard - latest run 51676340168 (push, failure, 0 jobs) on a branch; last main run 51095061464 (dispatch, success) - GREEN_VERIFIED on main; BY_DESIGN retained
The newest run is a startup failure on `fix/worktree-rm-guard` @ `eea0ecd228` (`jobs: []`, no log). Not a defect of this workflow - see the branch cluster below. Its last main run:
```
2026-12-22T15:44:55.6126772Z scanned 60 branches, 20.0 MB threshold
2026-12-22T15:44:55.6127450Z findings (not on main): 39
2026-12-22T15:44:55.6127881Z large blobs already on main (not a finding): 2
2026-12-22T15:44:55.6128455Z   33.25 MB x 33 branches = 1064.2 MB wasted  0e59671f3f4d  docs/strategy_hub/all_trades.json
2026-12-22T15:44:58.3958080Z ##[notice]Job health page updated with duplicate-large-file alert.
2026-12-22T15:44:59.8807792Z Artifact branch-large-blob-findings has been successfully uploaded! Final size is 3439 bytes. Artifact ID is 17562764004
```
Real detection work with a published artifact. The `meta.json` BY_DESIGN verdict is left as-is (the workflow is designed to surface findings, and a failure on findings is intended); the evidence shows the main-branch run itself is healthy.

### 4. breakout-arena - run 51795408523 (schedule, success) - GREEN_VERIFIED (thin)
```
2026-12-25T13:54:27.6392574Z [Approach A] Timeframe: 4h | Pairs: BTCUSDT, ETHUSDT, SOLUSDT, BNBUSDT, XRPUSDT, ADAUSDT, AVAXUSDT, LINKUSDT, DOGEUSDT, DOTUSDT
2026-12-25T13:54:27.6406496Z   No breakout signals detected.
2026-12-25T13:54:36.9062878Z 2026-12-25 13:54:36 [Approach-B] Fetched 4h data for 9/9 pairs
2026-12-25T13:54:37.0138138Z 2026-12-25 13:54:37 [Approach-B]   Active: 0 | Closed: 44 | New: 0 | Equity: $9961.77 | Drawdown: 0.4%
2026-12-25T13:54:37.0218340Z 2026-12-25 13:54:37 [Approach-B] Dashboard written: 0 active, 44 closed, equity=$9961.77, WR=0.0%
2026-12-25T13:54:39.4961691Z No changes to commit
```
All three approaches executed against live data (10 pairs for A, 9/9 fetched for B, C loaded 9 closed). Two caveats worth naming: the paper book shows **WR=0.0% over 44 closed picks** (equity 9961.77 from 10000, drawdown 0.4%), and Approach-B reported `funding rates for 0 pairs` while F&G=15. `No changes to commit` is the dashboard content being unchanged, not a skipped write.

### 5. bt-backtest-trades-sync - latest run 51676267483 (push, failure, 0 jobs) on a branch; last main run 50580756621 (schedule, success) - GREEN_VERIFIED on main
```
2026-12-20T04:27:28.3825925Z bt_backtest_trades: stocks MAX(id)=38632830 | backtests MAX(id)=36336832 | gap=2,295,998 rows
2026-12-20T04:36:13.8670844Z [bt_backtest_trades] resume cutoff_id=36336832
2026-12-20T04:36:13.8693981Z [bt_backtest_trades] DONE — 2295998 rows in 525s (final_id=38632830)
```
It closed the whole measured gap (2,295,998 rows) in 525 s at ~4,370 rows/s. One non-fatal warning earlier in the same run: the pip cache restore failed (`/usr/bin/tar ... exit code 2`) and the job installed from scratch - a cache defect, not a data defect. The newest run is the branch startup failure.

### 6. buy-now-analysis - run 51786081125 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T12:37:24.7231535Z Analysis complete
2026-12-25T12:37:24.7555160Z Tracking updated
2026-12-25T12:37:25.1317594Z [main 625fa86a] Update buy-now analysis [skip ci]
2026-12-25T12:37:25.1318265Z  2 files changed, 18 insertions(+), 26 deletions(-)
2026-12-25T12:37:31.5005728Z hub-vintage-guard: OK local hub 2026-12-25T00:50:45.156795+00:00 >= origin/main 2026-12-25T00:50:45.156795+00:00
2026-12-25T12:37:31.5715856Z source-reversion-guard: OK no protected source path is stale vs origin/main
2026-12-25T12:37:33.4224115Z Pushed successfully on attempt 1
```
Analysis ran, tracking was updated, both guards passed, the commit was rebased onto origin/main and pushed (d8f6a7382..a826c7c84). Side note from the same push: `remote: GitHub found 2 vulnerabilities on ... default branch (2 high)` - a dependency finding outside this workflow's scope.

### 7. cftc-cot-refresh - latest run 51676132157 (push, failure, 0 jobs) on a branch; last main run 50488110443 (schedule, success) - GREEN_VERIFIED on main
```
2026-12-19T15:19:15.7641371Z 2026-12-19 15:19:15 [INFO] refresh_cftc_cot | dry_run=False | 11 symbols | weeks=12
2026-12-19T15:19:21.7560067Z 2026-12-19 15:19:21 [INFO] ZW -> 12 weekly rows upserted
2026-12-19T15:19:21.9563525Z 2026-12-19 15:19:21 [INFO] Done | symbols ok=11 fail=0 | rows upserted=132
```
11/11 symbols upserted, 132 weekly rows, zero failures. Age caveat: this success is from 2026-12-19 (6 days old) - the workflow's only newer run is the branch startup failure, so the corpus row is stale rather than contradicted.

### 8. check-streamer-status - run 51788219232 (schedule, success) - SILENT_FAILURE (confirmed)
```
2026-12-25T12:56:21.1481259Z [2026-12-25T12:54:59.347176] Database stats: 1016 total tracked, 0 checked in last hour, 77 currently live
2026-12-25T12:56:21.1519248Z [2026-12-25T12:55:56.444394]   Status: offline (method: kick_api_failed)
2026-12-25T12:56:21.1535262Z Sending batch update for 50 streamers (single DB connection)...
2026-12-25T12:56:21.1535646Z [2026-12-25T12:56:21.147018]   Batch update successful: 18 streamers updated in one call
2026-12-25T12:56:21.1537113Z [2026-12-25T12:56:21.147525] Live: 0
2026-12-25T12:56:21.1539014Z Success: Checked 50 streamers, 0 currently live
```
The job is green while its detector is broken: the database reports **77 currently live**, the check returned **0 live / 50 offline**, with per-row methods `consensus_offline`, `fallback` and `kick_api_failed` (i.e. API failures counted as offline), and the "successful" batch update wrote only **18 rows for 50 checks** (18 distinct streamers, duplicated rows). The summary line `Success: Checked 50 streamers, 0 currently live` is exactly the green-but-lying shape. `meta.json` already carries SILENT_FAILURE; this run confirms it, no change needed.

## Branch cluster (no demotion)

The newest runs of rows 3, 5 and 7 (and beta-portfolio-refresh in batch 50) are all `push` runs on the same branch, same sha, 2026-12-24 22:11-22:13Z, each with `jobs: []` and no log:

| workflow | run | branch | sha | jobs |
|---|---|---|---|---|
| branch-large-file-dup-guard | 51676340168 | fix/worktree-rm-guard | eea0ecd228 | 0 |
| bt-backtest-trades-sync | 51676267483 | fix/worktree-rm-guard | eea0ecd228 | 0 |
| cftc-cot-refresh | 51676132157 | fix/worktree-rm-guard | eea0ecd228 | 0 |

Cause verified by the contents API at that sha: the workflow files themselves carry unresolved merge markers - `bt-backtest-trades-sync.yml` 9 markers, `cftc-cot-refresh.yml` 9, `branch-large-file-dup-guard.yml` 18 (`<<<<<<< HEAD` / `=======` / `>>>>>>>`). GitHub rejects the YAML, so every push on that branch fires the workflows and each dies at parse with zero jobs. This is one conflicted merge on one agent branch, not N workflow defects; the rows' main-branch runs are green (or, for cftc, a 6-day-old green). The branch may hold unmerged commits, so resolving the markers or rebasing is the owner's call - nothing was deleted.

## Recorded

- 8 rows adjudicated: 5 GREEN_VERIFIED, 1 GREEN_VERIFIED-with-caveats (breakout-arena), 1 main-green/branch-failed (bt), 1 SILENT_FAILURE confirmed (check-streamer-status), plus the BLFG and cftc rows as main-green/branch-failed. Count: GREEN_VERIFIED 7, SILENT_FAILURE 1, cluster rows 3.
- No `meta.json` verdict changes were needed (each row's recorded verdict already matches this adjudication), so no index rebuild.
- Not done: no PR opened or merged (#2762 not reviewed this tick), no issue comments, no workflow changes, no branch deletions.
