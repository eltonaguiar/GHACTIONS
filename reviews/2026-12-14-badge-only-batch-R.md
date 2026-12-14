# badge-only batch R — 2026-12-14T02:50Z

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: 8 scheduled workflows whose row rested on the self-report note 'parallel review: recent runs success' and carried no `last_verified_run_id` — the weakest class left in the corpus (319 scheduled rows still qualify; this batch takes the first 8 alphabetically after batch Q). Every run id below was resolved from that workflow's own `/actions/workflows/{file}.yml/runs` endpoint; every cited line is an exact substring of that run's own log, re-checked programmatically before writing (three of the first-draft citations carried guessed microsecond timestamps and were corrected from the log text, not retyped).

| slug | run | event | attempt | created | verdict | cited line |
|---|---|---|---|---|---|---|
| academic-strategies-daily | 49114409281 | schedule | 1 | 2026-12-13T13:17:51Z | GREEN_VERIFIED | `2026-12-13T13:23:38.2201215Z 2026-12-13 13:23:38,219 [__main__] Wrote 55 picks to alpha_engine/data/priority_picks.json` |
| audit3-evidence | 47758436650 | schedule | 1 | 2026-12-07T05:43:44Z | GREEN_VERIFIED | `2026-12-07T05:44:25.0064763Z wrote audit_dashboard/data/audit3_evidence.json: 3856 records, 240 strategies, 58 class mismatches, db=up` |
| audit3-health | 49140375795 | schedule | 1 | 2026-12-13T17:25:57Z | GREEN_VERIFIED | `2026-12-13T17:26:29.9817668Z forward rows=491 hypotheses={'H-119': 440, 'H-2026-11-19-03': 18, 'H-2026-11-19-06': 1, 'H-2026-11-19-02': 9, 'H-2026-11-19-01': 3, 'H-2026-11-19-07': 18, 'H-2026-11-19-05': 2} benchmark_leg=362/491 intrabar=491/491` |
| audit3-ledger | 49188354861 | schedule | 1 | 2026-12-14T00:56:51Z | GREEN_VERIFIED | `2026-12-14T00:57:24.5653731Z canonical view: audit.canonical.v1 rows: 9744 sha: 5af859c760eb` |
| auto-retire-daily | 49091588739 | schedule | 1 | 2026-12-13T09:15:23Z | GREEN_VERIFIED | `2026-12-13T09:15:51.5795435Z Strategies evaluated: 134` |
| auto-shutdown-monitor | 49086571626 | schedule | 3 | 2026-12-13T08:21:03Z | RED | `2026-12-13T08:54:02.2818035Z Auto-Shutdown Monitor — 39 sources checked` |
| autonomous_trading | 49189174737 | schedule | 1 | 2026-12-14T01:04:10Z | SILENT_FAILURE | `2026-12-14T01:06:00.1007461Z 2026-12-14 01:06:00,100 - __main__ - WARNING - CoinGecko history failed for BTC-USD: You are trying to merge on datetime64[ns] and int64 columns for key 'timestamp'. If you wish to proceed you should use pd.concat` |
| backfill-features | 49067950155 | schedule | 1 | 2026-12-13T04:42:29Z | GREEN_VERIFIED | `2026-12-13T04:43:17.7351470Z --- Backfill Summary ---` |

**Result: 6 GREEN_VERIFIED, 1 RED, 1 SILENT_FAILURE.**

### academic-strategies-daily — GREEN_VERIFIED (run 49114409281)
A real emission cycle: 55 picks written and merged into active_picks.json (85 total), committed and pushed, with 'hub-vintage-guard: OK' and 'source-reversion-guard: OK' both passing before the push.

Caveat: Two flagship families did not run: '[alpha_engine.eight_class_flagship_strategies] BOND flagship failed: No module named 'alpha_engine.bond_real_rate_momentum'' and the same ModuleNotFoundError twice under june2026_research_candidates. Every price series came back HTTP 451 (Binance) or 403 (Bybit) and the run fell back to OKX premiumIndex (549 rows, attributed okx_swap). The picks that were emitted are real; BOND/MEME output is absent for a packaging reason, not a market reason.

Cited lines:
```
2026-12-13T13:23:38.2201215Z 2026-12-13 13:23:38,219 [__main__] Wrote 55 picks to alpha_engine/data/priority_picks.json
2026-12-13T13:23:38.4052875Z Merged: existing=31 new_in_priority=55 added=55 total=85
2026-12-13T13:23:45.1308048Z Pushed successfully on attempt 1
```

### audit3-evidence — GREEN_VERIFIED (run 47758436650)
Registry built against a live DB (db=up: 3856 records, 240 strategies, 55 repo JSONs plus 3 MySQL tables totalling 3801 rows), committed as c40937ee and deployed by FTP to /findtorontoevents.ca/audit3/audit3_evidence.json.

Caveat: Weekly cron '41 5 * * 1' (Mondays 05:41Z), so 2026-12-07 is the current scheduled run and the next is due 2026-12-14T05:41Z — six days without a run is the cadence, not a gap. The two newer red runs in its run list (48284277758, 48265941756) are push events on branches fix/forward-trackers-20261209 and fix/ml-retrain-requirements-pin; they are not schedule evidence and are out of scope. The registry reports 58 class mismatches of its own.

Cited lines:
```
2026-12-07T05:44:25.0064763Z wrote audit_dashboard/data/audit3_evidence.json: 3856 records, 240 strategies, 58 class mismatches, db=up
2026-12-07T05:44:25.0467350Z db: {"connected": true, "tables": {"bt_backtest_runs": {"rows": 1411, "columns_seen": 15}, "at_large_backtest_results": {"rows": 1105, "columns_seen": 21}, "at_incubator_backtest_results": {"rows": 1285, "columns_seen": 20}}, "records": 3801}
2026-12-07T05:44:29.9969762Z uploaded audit_dashboard/data/audit3_evidence.json -> /findtorontoevents.ca/audit3/audit3_evidence.json
```

### audit3-health — GREEN_VERIFIED (run 49140375795)
The health report read a live ledger and a current forward file: 491 forward rows across 7 hypotheses with 362 carrying a benchmark leg and intrabar on 491/491, plus 4928 denial rows whose newest entry is 8 minutes before the run (2026-12-13T17:09:57Z).

Caveat: It also prints 'P0 E13: Stamp gate inputs at issue time (at_issue_* present on 215/3500 rows)' — a 6% coverage gap on the audit3 gate inputs. The job reports that and exits 0, so the gap is visible in the log but pages nobody.

Cited lines:
```
2026-12-13T17:26:29.9817668Z forward rows=491 hypotheses={'H-119': 440, 'H-2026-11-19-03': 18, 'H-2026-11-19-06': 1, 'H-2026-11-19-02': 9, 'H-2026-11-19-01': 3, 'H-2026-11-19-07': 18, 'H-2026-11-19-05': 2} benchmark_leg=362/491 intrabar=491/491
2026-12-13T17:26:30.0774892Z denial rows: 4928 | first 2026-11-19T21:04:52Z | last 2026-12-13T17:09:57Z
```

### audit3-ledger — GREEN_VERIFIED (run 49188354861)
The ledger rebuilt from a 9744-row canonical view (audit.canonical.v1, sha 5af859c760eb), applied 30 fresh FX bars across 15 pairs, and wrote both downstream artifacts — audit2_pods.json (12 pods) and audit2_forward.json (rows=491, hypotheses=9, orphans=[]).

Caveat: 'pods_without_rows=4' — four registered pods contributed nothing to the forward file this cycle. The run also carries deliberate `|| { echo '::error ...'; exit 0; }` backfill guards, so a vendor-install or gate failure surfaces as an annotation, not a red job.

Cited lines:
```
2026-12-14T00:57:24.5653731Z canonical view: audit.canonical.v1 rows: 9744 sha: 5af859c760eb
2026-12-14T00:58:25.6278830Z [APPLY] wrote 30 rows across 15 pairs.
2026-12-14T00:58:37.3400580Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/audit2_pods.json: 12 pods
2026-12-14T00:58:37.3874423Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/audit2_forward.json: rows=491 hypotheses=9 orphans=[] pods_without_rows=4
```

### auto-retire-daily — GREEN_VERIFIED (run 49091588739)
The retire check evaluated all 134 registered strategies and produced 10 concrete quarantine candidates with the numeric reason for each (profit factor, win rate, or max drawdown). That analysis is the workflow's deliverable and it is not empty.

Caveat: It is a DRY-RUN by design — the log prints 'AUTO_RETIRE_APPLY=0 (DRY-RUN)', so nothing is retired here. GREEN means the analysis ran, not that the 10 candidates were actioned. Three of them are SKIP-ped with 'TOUCHES FOREX; run docs/MUTATION_THREE_AXIS_PROTOCOL.md first'.

Cited lines:
```
2026-12-13T09:15:51.5795435Z Strategies evaluated: 134
2026-12-13T09:15:51.5795888Z Quarantine candidates (10):
2026-12-13T09:15:51.5796409Z   - QUARANTINE aggregated_picks: PF 0.22 < 0.5 after 52 trades
```

### auto-shutdown-monitor — RED (run 49086571626)
The row's previous verdict (GREEN_VERIFIED, note 'parallel review: recent runs success') is false. The latest completed run is a FAILURE: attempt 3 of 3 on the 08:21Z schedule, 39 sources checked, 30 problems, 21 of them HARD_STOP, so the `grep -q HARD_STOP` gate failed the job with exit code 1.

Caveat: The red is correct behaviour, not a workflow bug: a preceding commit made the gate match its own comment ('this branch only ever emitted a warning, so a HARD_STOP has never turned this job red'). The open defect is the data — 21 strategies are past hard-stop thresholds, e.g. alpha_engine_fast drawdown 50338% of cumulative profits, cta_replicator WR 7%, bond_scanner WR 9%. That needs a strategy decision, not a workflow edit.

Cited lines:
```
2026-12-13T08:54:02.2818035Z Auto-Shutdown Monitor — 39 sources checked
2026-12-13T08:54:02.2818856Z Problems: 30
2026-12-13T08:54:02.2819762Z   🔴 alpha_engine_fast                   n= 100 WR=33% last10_WR=50% Sharpe=-4.17 [HARD_STOP] | drawdown=50338% of cumulative profits>20%
2026-12-13T08:54:02.2835838Z   🔴 cta_replicator                      n= 100 WR=7% last10_WR=20% Sharpe=-6.33 [HARD_STOP] | drawdown=2053% of cumulative profits>20%
2026-12-13T08:54:02.2849337Z   ✅ copy_trader_polymarket              n=  86 WR=100% last10_WR=100% Sharpe=699.63 [OK]
2026-12-13T08:54:02.2956042Z ##[error]HARD_STOP sources detected - review the monitor output above
2026-12-13T08:54:02.2965367Z ##[error]Process completed with exit code 1.
```

### autonomous_trading — SILENT_FAILURE (run 49189174737)
The job exits 0, uploads trading-results-1247-49189174737 and commits trading_results.json, but the cycle it reports is empty: all 5 symbols (BTC/ETH/SOL/ADA/DOT-USD) failed CoinGecko — BTC with a hard pandas merge error, four with 'failed ...: 0' — and the CryptoCompare fallback logged no success line either. Equity stayed $10,000.00 with Total Trades: 0 and Return: +0.00%.

Caveat: '0 trades' is not evidence of 'no signal': no symbol shows a successful price fetch anywhere in the run, so the three strategies never had data to evaluate. The BTC-USD path additionally raises a deterministic bug — 'You are trying to merge on datetime64[ns] and int64 columns for key timestamp'. Green badge, artifact written, zero market analysis performed.

Cited lines:
```
2026-12-14T01:06:00.1007461Z 2026-12-14 01:06:00,100 - __main__ - WARNING - CoinGecko history failed for BTC-USD: You are trying to merge on datetime64[ns] and int64 columns for key 'timestamp'. If you wish to proceed you should use pd.concat
2026-12-14T01:06:01.6966245Z 2026-12-14 01:06:01,696 - __main__ - WARNING - CoinGecko failed for BTC-USD: 0, trying CryptoCompare...
2026-12-14T01:06:02.1491442Z 2026-12-14 01:06:02,148 - __main__ - INFO - Total Trades: 0
2026-12-14T01:06:07.2926619Z Pushed successfully on attempt 1
```

### backfill-features — GREEN_VERIFIED (run 49067950155)
The backfill ran its full candidate set and wrote real output: 2218 candidates scanned, 7 picks processed, 36 features populated, then committed and pushed.

Caveat: 7 of 2218 is a thin yield and 2081 candidates are skipped for a missing timestamp ('Skipped (no timestamp): 2081') — the upstream pick records, not this job, are what needs fixing. The run is honest about it: the skip reasons are itemised in the summary instead of swallowed.

Cited lines:
```
2026-12-13T04:43:17.7351470Z --- Backfill Summary ---
2026-12-13T04:43:17.7351814Z Candidates: 2218
2026-12-13T04:43:17.7352106Z Processed:  7
2026-12-13T04:43:17.7352430Z Features populated: 36
2026-12-13T04:43:17.7355038Z Backfilled 7 picks, 36 features populated
2026-12-13T04:43:22.5600990Z Pushed successfully on attempt 1
```

## Why auto-shutdown-monitor is RED, not green

The row said GREEN_VERIFIED with note 'parallel review: recent runs success' while its own `last_completed_run` was 48744203140 (2026-12-11, success). The actual latest run, 49086571626 (schedule 2026-12-13T08:21:03Z), failed on all three attempts. The failure is deliberate: a commit landed before it changed the HARD_STOP branch from a warning to `echo "::error ..."; exit 1`, with the comment 'The comment above promised a failing CI check, but this branch only ever emitted a warning, so a HARD_STOP has never turned this job red. Make the code match the comment.' So the gate is now honest, and what it reports is that **21 of 39 monitored sources are past hard-stop thresholds** (30 problems in total). That is a strategy-portfolio defect, not a workflow defect, and it is now impossible to miss.

## Why autonomous_trading is SILENT_FAILURE, not green

Run 49189174737 concluded success, uploaded its artifact and pushed `trading_results.json`. But the cycle it records is a nullity: all five symbols failed their primary source (BTC-USD with a hard pandas merge error `datetime64[ns] and int64 columns for key 'timestamp'`, the other four with `failed for X: 0`), the CryptoCompare fallback logged no success line, and the portfolio came back at `Equity: $10,000.00` / `Total Trades: 0` / `Return: +0.00%`. A zero-trade cycle with no successful price fetch is not 'no signals' — the strategies never had data. Nothing in the workflow fails when this happens, so the green badge is indistinguishable from a working bot.

## Judgement calls recorded

- **audit3-evidence** has no scheduled run since 2026-12-07 and its two newest runs are red. Both are `push` events on branches `fix/forward-trackers-20261209` and `fix/ml-retrain-requirements-pin`, i.e. other agents' PR branches — per protocol, cron evidence is read from the default branch only, so they are out of scope and were not counted against it. The workflow is weekly (`41 5 * * 1`); the next run is due 2026-12-14T05:41Z.
- **academic-strategies-daily** and **audit3-ledger** are green on their deliverable but both carry a real sub-defect that I did not promote to a verdict change: a `ModuleNotFoundError` that silently removes the BOND and MEME flagship families from every daily emit, and `pods_without_rows=4` in the forward file. Both belong in the batch-level findings below rather than in a colour flip, because the workflow still produced its primary output.
- **auto-retire-daily** is green as a *report*; it never retires anything (`AUTO_RETIRE_APPLY=0`). Recorded as green-with-caveat rather than BY_DESIGN because the deliverable (the candidate list) is real and non-empty.

## Batch-level findings worth follow-up

1. `alpha_engine.bond_real_rate_momentum` does not exist in the tree, so `eight_class_flagship_strategies` silently drops BOND (and by extension MEME generation via `june2026_research_candidates`) on every run of `academic-strategies-daily`. A missing module should not be a warning in a pick-emitting pipeline.
2. `autonomous_trading` should fail (or annotate ::error) when zero symbols fetch data; today it exits 0 with a 0-trade artifact.
3. `auto-shutdown-monitor` red is the fleet's own hard-stop report — 21 sources, including `alpha_engine_fast` (drawdown 50338% of cumulative profits), `cta_replicator` (WR 7%), `bond_scanner` (WR 9%).

## Files changed

- `WORKFLOWS/<slug>/latest/REVIEW.md` + `WORKFLOWS/<slug>/reviews/REVIEW-EVIDENCE-2026-12-14-batchR.md` for all 8 slugs.
- `WORKFLOWS/<slug>/meta.json`: verdict, verdict_note, reviewed_at, last_completed_run, last_verified_run_id, runtime_verified.
- `data/*.json` + `INDEX.json`/`INDEX.md` regenerated with `tools/refresh_page_data.py`, `tools/count_reviews.py`, `tools/build_index.py` — never hand-edited.
