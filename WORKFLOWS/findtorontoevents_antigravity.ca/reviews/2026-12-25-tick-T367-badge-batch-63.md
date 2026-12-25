# Tick T367 - badge batch 63 (8 rows adjudicated: 8 GREEN_VERIFIED, 0 RED; notes on 3)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 18:15 EST (23:15Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list -R <repo> -w <workflow>.yml --limit 3`), then `gh run view <id> --log` plus `gh run view <id> --json jobs` for per-step conclusions. Every line quoted below is timestamped runtime output; ANSI-coloured source echoed into the log was rejected. Rows continue the alphabetical walk after fetch-movies (batch 62): fix-battleground, fix-ghost-cards, fix-survival, forex-agent, forex-smart-picks, forward_test, forward-benchmark-ledger, forward-ledger-sync.
- fix-battleground's latest run is a zero-job push failure inside the 22:10-22:13Z push-storm window, so that row is adjudicated on its latest successful run and the failure is recorded separately.

## Verdicts

### 1. fix-battleground - run 50947538344 (push, success, 2026-12-22T01:45:17Z) - GREEN_VERIFIED
Single job success, all steps success. It rebuilds the battleground bundle and pushes it to gh-pages:
```
[gh-pages 95af7912ef4] Update battleground from main
 11 files changed, 4514 insertions(+), 3677 deletions(-)
 2cd98dec60d..95af7912ef4  HEAD -> gh-pages
```
Note: the deploy branch is gh-pages, not main. Separately, the latest run of this workflow, 51676281958 (push, 2026-12-24T22:12:53Z), is a failure with ZERO jobs and no log - the workflow never created a job; it sits in the same repo-wide push-storm window as feature-stability-check's job-less failure (batch 62). Not a per-workflow defect to read.

### 2. fix-ghost-cards - run 45783171827 (workflow_dispatch, success, 2026-11-26T08:26:28Z) - GREEN_VERIFIED (dispatch-only, month old)
Job `patch` success, 12 steps all success. The patcher really applied its replacements (three target sites, repeated block):
```
[OK] Replaced thumbnail CSS (300 chars -> 891 chars)
[OK] Replaced applyThumbnails function (1322 -> 1322 chars)
Total changes: 2
[DONE] Patching complete
```
The run is a month old and dispatch-only; nothing scheduled exercises it, so it cannot regress a gate.

### 3. fix-survival - run 51861485276 (push, success, 2026-12-25T23:03:43Z) - GREEN_VERIFIED
Job `survival` success. It re-asserts that previously validated fixes are still present in the tree:
```
ok   closed-picks-provenance-handoff    ok
ok   daily-picks-snapshot-verify-gates  ok
ok   ab-analysis-outcome-gate           ok
all 18 validated fixes are still in the tree
```

### 4. forex-agent - run 51821819899 (schedule, success, 2026-12-25T17:27:13Z) - GREEN_VERIFIED (with note)
Job `Forex Scanner` success, all 11 steps success. It scanned and committed real output:
```
Fetching data for 21 forex pairs...
Loaded 23 symbols
Forex agent: 0 quality picks from 10 raw
=== FOREX AGENT SUMMARY ===
Symbols tracked : 21
Raw picks       : 10
Quality picks   : 0
[main e457596d] Forex agent: 2026-12-25 17:28 UTC scan [skip ci]
Pushed successfully on attempt 1
```
Notes: the run itself reports `Live WR: 29.9% (44/147 closed)`, and the log line `Binance Futures ping failed - BINANCE_FUTURES_DISABLED=True for this session` shows one venue is fail-open-disabled here (the run still produced a real summary, so not a masked failure).

### 5. forex-smart-picks - run 51797847900 (schedule, success, 2026-12-25T14:13:05Z) - GREEN_VERIFIED
Job success. 10 pairs scanned with 6 strategies + Portfolio C filter, 4 picks merged and committed:
```
Scanning 10 pairs with 6 strategies + Portfolio C filter...
4 smart picks generated.
Merged: 4 new picks added, 4 total fx_smart active
Saved to .../alpha_engine/data/active_picks.json
[main fe0c146d] Forex Smart Picks: 2026-12-25 14:14 UTC scan [skip ci]
Pushed successfully on attempt 1
```
Strategy scoreboard printed in the same run: `forex_rsi2_mean_reversion wr=43.5% sharpe=+1.33`, `forex_mean_reversion_200d wr=39.6% sharpe=+0.17`, `forex_tsmom_12m wr=34.0% sharpe=-1.73`.

### 6. forward_test - run 51845412286 (schedule, success, 2026-12-25T20:44:00Z) - GREEN_VERIFIED
Job success, 1185 log lines of per-strategy forward results, committed and pushed:
```
Trades: 886 | WR: 69.1% | Sharpe: 1.72 | PF: 1.8 | p=0.0
Trades: 1116 | WR: 65.5% | Sharpe: 0.51 | PF: 1.24 | p=0.0
Trades: 1308 | WR: 43.7% | Sharpe: -0.38 | PF: 0.82 | p=0.999998
Pushed successfully on attempt 1
```
The negative-Sharpe rows are strategy-level results, not workflow failures; the workflow's job is to record them.

### 7. forward-benchmark-ledger - run 51758354722 (schedule, success, 2026-12-25T08:51:59Z) - GREEN_VERIFIED
Job success. Benchmark prices refreshed, picks scored against them, report written and committed:
```
wrote .../audit_dashboard/data/benchmark_prices.json  (28.8 KB, 1162 b...
bench BTC-USD: 689 rows 2025-01-01..2026-11-20
scored 1768 picks | dropped {'no_price': 0, 'no_dates': 0, 'pnl_mismatch': 21, 'window_collapsed': 1491, 'no_bench_class': 0}
wrote reports/pick_excess_returns.json
[main 0d09a8d7131] chore(forward-benchmark): refresh benchmark ledger 2026-12-25  [skip ci]
```
Note recorded, not filed: only 256 of 1768 picks survive scoring (`window_collapsed` drops 1491) - worth an issue if the window-collapse rate is unintended.

### 8. forward-ledger-sync - run 51733431941 (schedule, success, 2026-12-25T05:39:18Z) - GREEN_VERIFIED
Job success. Ledger rows synced, committed and pushed:
```
[main ccc6f16b] chore(forward-test): ledger sync 2026-12-25 - 13 rows [skip ci]
1 file changed, 8 insertions(+), 8 deletions(-)
5e5e99eb7..8659ebc87  HEAD -> main
Pushed successfully on attempt 1
```

## Batch summary

- 8 rows; 7 latest runs success with all steps success/skipped (checked via `--json jobs`, not just the badge); fix-battleground adjudicated on its latest successful run because its latest run is a job-less push-storm failure (51676281958, zero jobs, no log).
- 8 GREEN_VERIFIED; none RED this batch.
- Notes recorded, not filed as issues: forward-benchmark-ledger drops 1491/1768 picks as window_collapsed; forex-agent has one venue disabled fail-open (BINANCE_FUTURES_DISABLED) and reports live WR 29.9%; fix-ghost-cards is dispatch-only and a month old.
