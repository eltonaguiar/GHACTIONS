# Tick T378 - badge batch 73

Run time: 2026-12-26 01:33 EST (2026-12-26 06:33Z)
Scope: 8 workflow rows, alphabetical continuation after `ml-staleness-watchdog` (batch 72).
Verdicts: 6 GREEN_VERIFIED, 2 GREEN_NOOP.
Method: run id resolved per workflow from its own `gh run list --workflow <file> --branch main`; every log read with `gh run view <id> --log`; only timestamped runtime lines quoted (echoed `run:` blocks rejected).

| workflow | run id | verdict |
|---|---|---|
| ml-strategy-reviver | 51908135155 | GREEN_VERIFIED (finding) |
| model-picks-emission | 51877402444 | GREEN_VERIFIED |
| momentum-catcher | 51908576127 | GREEN_NOOP |
| momentum-scanner | 51898406772 | GREEN_VERIFIED |
| momentum-tracker | 51905874388 | GREEN_NOOP |
| money-ready-registry-gate | 50778339099 | GREEN_VERIFIED (vacuous pass) |
| money-ready-snapshot | 51743138961 | GREEN_VERIFIED |
| monthly-calibrator-refit | 48268953966 | GREEN_VERIFIED (caveat) |

## ml-strategy-reviver - 51908135155 - GREEN_VERIFIED (finding)
- Runtime evidence: `[ML REVIVER] DISABLED — fabricated WRs + halted ML layer (ML_AUDIT_2026-07-04). No picks emitted.`; `No picks generated.`; `Merged 8 reviver picks into active_picks.json (owner=ml_strategy_reviver, duplicates=0, foreign preserved=67, total=75)`; `[main 3a9fccca] ML Reviver [2026-12-26 06:18 UTC]: 8 picks (bridge + standalone + inverse) [skip ci]`; `Pushed successfully on attempt 1`.
- Finding: the standalone reviver emitted zero picks (disabled by audit), yet the merger merged 8 picks under the same owner and the commit message credits "bridge + standalone + inverse". The merger does not print per-source counts, so which source supplied the 8 picks cannot be told from the log. Follow-up candidate: per-source counts in the merger output.

## model-picks-emission - 51877402444 - GREEN_VERIFIED
- Runtime evidence: `✅ Wrote 3 picks -> .../audit_dashboard/data/picks_now_model_finpredict_v4.json` (TLT score 70.0, SGOV 71.3, BND 70.0, all STRONG_BUY); `[merge_model_picks] merged 0 new picks, skipped 3 duplicates (no write needed)`; `✅ Saved 8 picks to DB (0 skipped — already tracked today)`; `[live_pnl] 186 unresolved picks to mark (5067 raw rows, deduped by symbol+direction)`; `[live_pnl] wrote 186 current_price/current_pnl_pct rows to DB`; `Avg PnL: -0.17%`; `Pushed successfully on attempt 1`.
- Note: the DB holds 5067 raw rows for 186 distinct symbol+direction picks (~27x duplication); live_pnl dedupes on read. Split-adjustment corrections were applied (`split-adjusted MBS x0.1429: ... pnl +598.2% -> -0.3%`, QUAL x4.0, MTUM x4.0), i.e. prior stored entries carried wrong prices and were fixed this run.

## momentum-catcher - 51908576127 - GREEN_NOOP
- Runtime evidence: `Found 804 USDT pairs`; `[Phase 3] Scoring 13 candidates (min score: 60)...` (6 PICK, 7 SKIP low score); `[REGIME GATE] Bearish regime detected (BTC 4h: -2.11%) -- skipping all BUY picks`; `Saved 0 picks to .../alpha_engine/data/momentum_picks.json`; `No momentum picks file`; `No changes to commit`.
- The no-op is the regime gate doing its job on a bearish tape, not a failure; the step legitimately has nothing to commit.

## momentum-scanner - 51898406772 - GREEN_VERIFIED
- Runtime evidence: `Found 117 USDT pairs with >$1M volume`; `Scanning 38 momentum symbols...`; `TOTAL: 32 momentum picks from 38 new symbols`; `TOTAL: 13 picks from 5 strategies`; `Saved 13 picks to .../genome/data/tracked_live_picks.json`; `=== Tracked Live Picks Outcome Check (2026-12-26 04:46 UTC) ===`; `Pushed successfully on attempt 1`.
- Finding (low): `[WARN] ... kline fetch failed for 币安人生USDT: 'ascii' codec can't encode characters in position 26-29` repeated for 5 Binance endpoints - the non-ASCII symbol name is passed into an HTTP header/URL unencoded and always fails. Harmless to the totals but noisy and unscannable.

## momentum-tracker - 51905874388 - GREEN_NOOP
- Runtime evidence: `Found 743 USDT pairs`; `No persistent momentum yet (need 2+ consecutive scans)`; `SCAN COMPLETE (cycle #5824)`; `Pairs scanned: 743`; `Active picks:  0`; `New this scan: 0`; `No new picks generated this cycle.`; `[main eb185964] MOMENTUM TRACKER [2026-12-26 05:56 UTC] - 0 active picks [skip ci]`.
- No picks by design (2-scan persistence requirement); the workflow still commits the state file every run with a `0 active picks` message.

## money-ready-registry-gate - 50778339099 - GREEN_VERIFIED (vacuous pass)
- Runtime evidence: `ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS`; `Money-Ready surface is consistent with the canonical pf_registry.`
- Caveat: the PASS is vacuous this run - no class is MONEY_READY, so no comparison was exercised. Also `[money_ready_verdict] WARNING: DSR gate SKIPPED for UNKNOWN -- no n_trials baseline in NB_TRIALS_BY_CLASS` (same for CHEAP_STOCKS, MUTUAL_FUND) and `all FRED backends failed for DTWEXBGS: FRED backend exceeded 30s timeout` (`FRED_API_KEY not set`).
- Note: this workflow is push/PR path-filtered (not scheduled); latest main run is 2026-12-21, i.e. no qualifying path change since.

## money-ready-snapshot - 51743138961 - GREEN_VERIFIED
- Runtime evidence: `MDD_GATE_ENFORCE: 1`; modified `audit_dashboard/data/money_ready_verdict.json` and `money_ready_archive/money_ready_2026-12-25.json`; `[main e3beed6fa] money-ready snapshot 2026-12-25 [skip ci]`; `Pushed successfully on attempt 1`.

## monthly-calibrator-refit - 48268953966 - GREEN_VERIFIED (caveat)
- Runtime evidence: `Fitted calibrators written to .../alpha_engine/data/confidence_calibrators.json`; `COMMODITY  n=    5 skipped (n<min_fit_n)`; `[main 31dfb8b2] chore(M-060): monthly confidence calibrator refit 2026-12 [skip ci]`; `Pushed successfully on attempt 1`.
- Caveat: the latest main run is a `workflow_dispatch` from 2026-12-09 (run name carries the dispatch sha), not the monthly schedule run; the receipt covers the dispatch. Five `sklearn/isotonic.py:90: UserWarning: Confidence interval of the Spearman correlation coefficient spans zero. Determination of ``increasing`` may be suspect.` - the fitted monotonic direction is not statistically supported for those classes. `Failed to save: Unable to reserve cache ... another job may be creating this cache.` is a benign cache race.
