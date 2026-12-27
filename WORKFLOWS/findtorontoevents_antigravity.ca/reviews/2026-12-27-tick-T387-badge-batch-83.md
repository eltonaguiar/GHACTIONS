# Tick T387 - badge batch 83

Run time: 2026-12-27 18:31 EST (2026-12-27 23:31Z)
Scope: 8 workflow rows, alphabetical continuation after `schema-drift-watchdog` (batch 82). Every row was `active` in the
live registry (`GET /repos/.../actions/workflows` -> `state: active`).
Verdicts: 6 GREEN_VERIFIED (3 with warning findings), 2 NO-OP GREEN, 0 MASKED_GREEN.

Method: run id resolved from each workflow's own `gh run list --workflow <file> --branch main`; every log pulled with
`gh run view <id> --log` and only timestamped runtime lines quoted - echoed `run:` blocks, `[command]` lines, env
blocks, source lines and git-cleanup boilerplate rejected.

| workflow | run id | state | verdict |
|---|---|---|---|
| scrape-events | 52060295065 | active | GREEN_VERIFIED |
| sec-edgar-fetch | 52067932533 | active | GREEN_VERIFIED (warning findings: 13F error masked, 0 trades inserted) |
| self_optimizing_trading | 52165576986 | active | NO-OP GREEN (0 trades; failed add of performance_history.json) |
| sidecar-status-update | 52164941539 | active | GREEN_VERIFIED |
| sign-coherence-gate | 52057740497 | active | GREEN_VERIFIED |
| signal-engine | 52186289234 | active | NO-OP GREEN (every source geo-blocked; audit push 0/2 masked) |
| signal-integrator | 52187368065 | active | GREEN_VERIFIED (warning: threshold freeze date, blocked sources uncounted) |
| signal-quality-monitor | 52186736168 | active | GREEN_VERIFIED (warning: 2 resolved picks, 0% win rate, no models) |

Not reviewed, with reason:
- `secret-rotation-check`, `secret-rotation-reminder`, `secret-scan` - secret/credential rows; owner directive closes
  leaked-key and credential-rotation work, so these were not opened or scanned.
- `send-accountability-reminders` - `disabled_manually` in the registry; no badge to verify.

## scrape-events - 52060295065 - GREEN_VERIFIED
- Latest run 2026-12-27T05:03Z, schedule, success. Gate evaluated the cron, the scraper committed 7 files, pushed on
  attempt 1, and the server-side DB sync returned `ok:true` with a real pull id:
  - `2026-12-27T05:03:25.7392034Z Proceeding: cron '58 4 * * *', occurrence 2026-12-26 23:58 EST`
  - `2026-12-27T05:10:55.4749046Z [main 7b271d81] chore: update events from scraper (GitHub Actions)`
  - `2026-12-27T05:10:55.4749821Z 7 files changed, 12898 insertions(+), 12388 deletions(-)`
  - `2026-12-27T05:11:08.0951530Z Pushed successfully on attempt 1`
  - `2026-12-27T05:11:33.9308534Z "events_synced": 17882,`
  - `2026-12-27T05:11:33.9309100Z "events_inserted": 0,`
  - `2026-12-27T05:11:33.9310362Z "total_events": 17885,`
  - `2026-12-27T05:11:33.9575809Z Database sync triggered successfully`
- The sync reports 17882 events updated and 0 inserted - consistent with a full re-sync of an unchanged set, not a
  silent no-op (the endpoint returns counts and an empty errors list).

## sec-edgar-fetch - 52067932533 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T06:18Z, schedule, success. Form 4 fetching did real work across 3 batches:
  - `2026-12-27T06:19:03.9404715Z {"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,"filings_found":37,"trades_inserted":0,"trades_skipped":80,"errors":[]}}`
  - `2026-12-27T06:19:18.7116110Z Total tickers processed across batches: 15`
  - `2026-12-27T06:19:27.4083019Z ##[error]13F response unparseable (see raw body above). Ref #2318.`
  - `2026-12-27T06:19:27.8244467Z Quarter: Q3-2026  Multi-fund overlap stocks: 0`
  - `2026-12-27T06:19:27.8252222Z ##[warning]the endpoint returned ok=true with 0 multi-fund picks for the quarter - the 13F overlap produced nothing`
- Warning findings:
  - The 13F step got a non-JSON body, printed the traceback and the `##[error]` annotation, yet the job stayed green
    because the failing command is followed by `|| echo "::error::..."` - an error annotation does not fail a step.
  - Every Form 4 batch returned `trades_inserted: 0` (80/48/60 skipped) - nothing new reached the table this run.
  - Conviction picks are empty for Q3-2026 (`0` multi-fund overlap), honestly warned rather than silently zero.

## self_optimizing_trading - 52165576986 - NO-OP GREEN
- Latest run 2026-12-27T20:16Z, schedule, success - but the bot neither traded nor optimised anything:
  - `2026-12-27T20:20:05.3315967Z 2026-12-27 20:20:05,330 - __main__ - INFO - Insufficient trades (0) for risk adjustment`
  - `2026-12-27T20:20:15.5355306Z 2026-12-27 20:20:15,534 - __main__ - INFO - 🔄 Total Trades: 0`
  - `2026-12-27T20:20:27.8711855Z Equity: $10,000.00 |  Return: +0.00% |  Win Rate: 0.0% |  Risk: 2.0%`
  - `2026-12-27T20:20:16.8853672Z [main ad990a2848f]  Auto: Self-optimized trading cycle - 2026-12-27 20:20 UTC`
  - `2026-12-27T20:20:16.8854611Z 2 files changed, 12 insertions(+), 6 deletions(-)`
  - `2026-12-27T20:20:16.6972621Z fatal: pathspec 'performance_history.json' did not match any files`
  - `2026-12-27T20:20:27.8397400Z Pushed successfully on attempt 2`
  - `2026-12-27T20:20:27.8539183Z Strategy Parameters Tweaked`
- The script prints "Performance Validated / Risk Auto-Adjusted / Strategy Parameters Tweaked" unconditionally while
  reporting 0 trades, flat $10,000 equity and "Insufficient trades (0) for risk adjustment". `performance_history.json`
  is written by nothing, so its `git add` fails with a fatal (ignored). The green badge certifies a cycle that is a
  no-op; the push-on-attempt-2 is real but carries only the no-op commit.

## sidecar-status-update - 52164941539 - GREEN_VERIFIED
- Latest run 2026-12-27T20:11Z, schedule, success. Regenerated the status doc and pushed:
  - `2026-12-27T20:12:17.5399647Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/docs/SIDECAR_STATUS.md (7 sidecar entries)`
  - `2026-12-27T20:12:27.5993216Z [main 1c6c5ad1c] chore(sidecar): refresh SIDECAR_STATUS.md 2026-12-27 20:12 UTC [skip ci]`
  - `2026-12-27T20:12:27.5993826Z 1 file changed, 1 insertion(+), 1 deletion(-)`
  - `2026-12-27T20:12:30.2955359Z Pushed successfully on attempt 1`

## sign-coherence-gate - 52057740497 - GREEN_VERIFIED
- Latest run 2026-12-27T04:37Z, schedule, success. Live DB scan over closed picks, zero sign flips, snapshot pushed:
  - `2026-12-27T04:38:55.7455226Z Scanned: 33043 rows (closed picks with valid entry+exit+pnl_pct)`
  - `2026-12-27T04:38:55.7456368Z Sign-flips found: 0`
  - `2026-12-27T04:38:55.8031225Z Sign-coherence clean (0 flips). Resolver healthy.`
  - `2026-12-27T04:38:56.5100873Z [main 20501d36] audit: sign-coherence nightly snapshot [skip ci]`
  - `2026-12-27T04:39:01.9240489Z Pushed successfully on attempt 1`
- This is the meaningful check: 33043 resolved rows scanned and 0 flips is a positive result, not an empty one.

## signal-engine - 52186289234 - NO-OP GREEN (warning findings)
- Latest run 2026-12-27T23:11Z, schedule, success. The scan ran but no external market source was reachable, and the
  audit push failed silently:
  - `2026-12-27T23:13:04.1516531Z 2026-12-27 23:13:04,151 [INFO] CRYPTO SIGNAL ENGINE — SCAN MODE`
  - `2026-12-27T23:13:05.4618428Z 2026-12-27 23:13:05,461 [INFO] Source binance_fapi_klines:fapi is geo-blocked — skipping (no breaker record)`
  - `2026-12-27T23:13:11.3003869Z 2026-12-27 23:13:11,299 [INFO]   BTCUSDT: no signal (prob=46.59%, guards not met)`
  - `2026-12-27T23:15:23.0243829Z 2026-12-27 23:15:23,024 [INFO] Scan complete: 0 new picks, 2 total active`
  - `2026-12-27T23:15:24.1956997Z 2026-12-27 23:15:24,195 [INFO] SignalEngine: 0/2 picks pushed to audit trail`
  - `2026-12-27T23:15:24.5496198Z [main 3322bc23] Signal Engine scan [2026-12-27 23:15 UTC] 2 active picks [skip ci]`
  - `2026-12-27T23:15:24.5497209Z 6 files changed, 89 insertions(+), 86 deletions(-)`
  - `2026-12-27T23:15:34.0320449Z Pushed successfully on attempt 1`
- Every data source (binance fapi/spot, bybit funding) is "geo-blocked - skipping (no breaker record)" - the same for
  each symbol - so probabilities come from whatever local state exists. 0 new picks, and 2 of 2 active picks failed
  to reach the audit trail because the push command ends with `|| echo "Signal Engine audit push failed (non-fatal)"`.
  Badge green; the engine contributed no fresh data this run.

## signal-integrator - 52187368065 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T23:21Z, schedule, success. Scanned sources, integrated new picks and pushed the report:
  - `2026-12-27T23:23:53.5817003Z [INTEGRATOR] Existing active picks: 86`
  - `2026-12-27T23:23:53.5817906Z [INTEGRATOR] Skipping source quan_engine (quan_engine/data/active_signals.json): BLOCKED_SOURCE_SYSTEMS: quan_engine`
  - `2026-12-27T23:23:53.5820308Z [INTEGRATOR] Scanned 25 sources: 142 loaded, 39 passed, 37 filtered, 65 dupes, 0 blocked`
  - `2026-12-27T23:23:53.5828108Z [INTEGRATOR] New picks to integrate: 43`
  - `2026-12-27T23:23:52.5973377Z THRESHOLD FREEZE ACTIVE until 2026-08-18 — score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).`
  - `2026-12-27T23:23:54.0080652Z [main 16b8f238f51] auto: signal integrator report 2026-12-27T23:23:53Z [skip ci]`
  - `2026-12-27T23:23:54.0081387Z 1 file changed, 101 insertions(+), 122 deletions(-)`
  - `2026-12-27T23:23:57.9503359Z Pushed successfully on attempt 1`
- Warning findings:
  - `THRESHOLD FREEZE ACTIVE until 2026-08-18` - that date is in the past (run is 2026-12-27), so the freeze message is
    stale wording or the freeze is indefinitely extended; score floors are still locked either way.
  - The summary says `0 blocked` while two sources (`quan_engine`, `genome_mutation_lab`) were skipped as
    `BLOCKED_SOURCE_SYSTEMS` before the scan - the blocked count does not include them, so a reader would think
    nothing was excluded.

## signal-quality-monitor - 52186736168 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T23:15Z, schedule, success. Produced a 7-day quality report, committed it and uploaded the
  artifact:
  - `2026-12-27T23:18:40.2925518Z "period": "7d",`
  - `2026-12-27T23:18:40.2927967Z "total": 2,`
  - `2026-12-27T23:18:40.2926833Z "avg_pnl": -1.5,`
  - `2026-12-27T23:18:40.2928192Z "win_rate": 0.0,`
  - `2026-12-27T23:18:40.2933765Z "LOW_WIN_RATE: 0.0% (target >45%)"`
  - `2026-12-27T23:18:40.2931678Z "safe_to_cite_as_performance": false,`
  - `2026-12-27T23:18:40.3185925Z No quality models found yet`
  - `2026-12-27T23:18:40.7751803Z [main 9ba0ad2a]  Signal quality report [skip ci]`
  - `2026-12-27T23:18:44.8127405Z Pushed successfully on attempt 1`
- Warning findings:
  - Only 2 resolved picks in 7 days (both `sl_hit`, avg pnl -1.5), win rate 0.0% with a `LOW_WIN_RATE` alert - the
    sample is far too small to read as performance.
  - The report is honestly self-labelled (`safe_to_cite_as_performance: false`, metrics are design targets) - good.
  - `No quality models found yet` - the model-building half of the monitor does nothing; it only aggregates.

Summary of findings worth a follow-up (no issue opened this tick):
1. self_optimizing_trading is a no-op that certifies itself ("Strategy Parameters Tweaked" with 0 trades) and commits
   that no-op every 4h; `performance_history.json` is never created.
2. signal-engine: every market source geo-blocked on the runner, and the audit push failure is masked by `|| echo`.
3. sec-edgar-fetch: 13F returned non-JSON (error annotation masked by `|| echo`), and Form 4 inserted 0 trades.
4. signal-integrator: stale threshold-freeze date; blocked-source skips not counted in "0 blocked".
5. signal-quality-monitor: 2 resolved picks in 7d, 0% win rate, no quality models.
