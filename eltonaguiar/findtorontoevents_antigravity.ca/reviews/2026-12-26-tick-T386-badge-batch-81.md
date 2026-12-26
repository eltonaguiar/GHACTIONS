# Badge batch 81 (T386) — 8 rows, alphabetical continuation after `portfolio-tracker`

Reviewed 2026-12-26 06:05 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered); run ids resolved from each
workflow's own `runs?branch=main`; logs read with `gh run view <id> --log` and only runtime lines quoted.

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| portfolio-trackers | 51937084652 | GREEN_VERIFIED | `[REAL MONEY] Equity: $8,979.69 (-1020.31) \| Realized: -183.43% ... Closed: 13W/24L` / `Wrote 21 theory rows -> .../audit_dashboard/data/theory_tracker.json` / `Pushed 1f36b865 on index-only attempt 1` |
| pre-spike-scan | 51799783393 | GREEN_VERIFIED (0 picks) | `Pre-spike scan \| stage=PRE_SPIKE \| 27 tickers \| min_score=60` / `Saved 0 picks → .../STOCKS/scanners/data/pre_spike_picks.json` / `f62224f5..745a8fbc9  HEAD -> main` / `Pushed successfully on attempt 1` |
| prediction-market-agents | 51933295309 | GREEN_VERIFIED | `Raw signals: 13 \| Consensus: 5 \| Merged to pipeline: 1` / `[PM] Saved 20 trader profiles` / `[main 94eb23ad] Prediction market agents scan 2026-12-26 10:18 UTC [skip ci]` / `Pushed successfully on attempt 2` |
| prediction-quality-tracker | 51910788561 | GREEN_VERIFIED (metric suspicion) | `[PredictionQuality] INFO Active: 67, Closed: 509, History entries: 720` / `Directional Accuracy: 19.13%` / `[main 794c6cf0] Auto-update prediction quality metrics 2026-12-26 06:43 UTC [skip ci]` / `a3c9bf913..9c52b4305  HEAD -> main` / `Pushed successfully on attempt 2` |
| prereg-denominator-guard | 48243801952 | GREEN_VERIFIED | `prereg OK: 8 test(s) - PR-2026-12-03-01, PR-2026-12-03-02, KYT-01, KYT-02, KYT-03, KYT-04, KYT-05, KYT-06` / `9 passed in 1.19s` |
| protected-path-guard | 51902747485 | GREEN_VERIFIED | `Ran 23 tests in 2.434s` / `OK` / `PROTECTED PATH GUARD: clean -- no unexplained deletions under updates/, research/theory_lab/, docs/strategy_hub/` |
| proven-strategies-scanner | 51924485139 | GREEN_VERIFIED (merge no-op note) | `✅ SHORT DOTUSDT @ 0.5380` / `Proven strategies generated 1 picks` / `Merged 1 new proven strategy picks` / `No new picks` |
| provenance-verify | 51931272160 | GREEN_VERIFIED (empty ledger) | `ALL SELFTESTS PASSED` / `GATE: PASS (no picks emitted yet -- nothing to measure)` / `Artifact provenance-status has been successfully uploaded!` / `a317e188..10eed1290  HEAD -> main` / `Pushed successfully on attempt 1` |

## Notes per finding

### portfolio-trackers (51937084652)
- Real side effect: real-money book updated, 11 theory portfolios summarised, sidecar written, index-only push succeeded.
- Defect worth flagging (not a workflow failure): `[CIRCUIT BREAKER] 48h DD = 10.68% exceeds 10.0% threshold -- CRITICAL: new entries PAUSED, manual review required`, and the book is at equity $8,979.69 with `total_pnl_pct: -183.43`. Realised -183% on a 10k book means the tracker's percentage accounting is compounding losses against equity rather than cost basis; verify before trusting any per-strategy Real% column.
- `[equity_mr] yfinance not installed -- skipping SPY/QQQ/IWM/TLT/GLD/XLE` repeated 6x: the equity mean-reversion leg silently produced nothing because its dependency is absent from this job's environment. Repeated skip is a SILENT-ish gap: the workflow stays green with one whole strategy leg idle.
- `remote: GitHub found 2 vulnerabilities ... (2 high)` is repo-level Dependabot noise, not this workflow.

### pre-spike-scan (51799783393)
- Ran for real: 27 tickers scanned, saved 0 picks (no signal crossed min_score=60), committed and pushed its 1-line data change. Zero picks is a market outcome, not a failure.
- Last run 2026-12-25T14:28Z (scheduled), ~15.5 h old at review time; in line with its cadence, not stale.

### prediction-market-agents (51933295309)
- Real work: shared scanner 8 vetted whale signals, Kalshi 5 signals, consensus 5 (2 high conviction), 1 pick merged into `active_picks.json`, 20 trader profiles + 11 live picks saved, macro emitter wrote 6 picks.
- Push attempt 1 was rejected (`cannot lock ref ... is at 49986ac but expected 311fd9c`), attempt 2 succeeded. The terminal success line is the verdict; the retry line alone is not.
- The `::warning::pm_macro_expansion emitter failed` line is command echo (the step's `run:` block), not a fired warning: the same step then printed `[pm_macro_exp] Wrote 6 picks`.

### prediction-quality-tracker (51910788561)
- Real work: read 67 active / 509 closed predictions over 720 history entries and committed a 32-line update.
- Data-quality suspicion to investigate, not a workflow defect: `Directional Accuracy: 19.13%` (worse than a coin flip) combined with `Max Drawdown: 662.16%` and `Sharpe: None` suggests the metrics are computed over mismatched or unmarked positions rather than a real performance collapse. The workflow itself did what it claims.
- Push attempt 1 rejected (`fetch first`), attempt 2 pushed `9c52b4305`.

### prereg-denominator-guard (48243801952)
- PR/push-triggered guard, no schedule: last main run is the 2026-12-09 push. It validated both Bonferroni families (`kyt_breakout` 4/4, `z_fade` 5/5, both OK) and its pytest file passed 9 tests. Nothing has changed since because nothing has pushed it.

### protected-path-guard (51902747485)
- PR/push guard: 23 unit tests OK, then a clean range check from merge base `a8740a4b57` to `f49c41db9c` with no unexplained deletions. The comment block explaining the exit-2 contract is echoed source, not output.

### proven-strategies-scanner (51924485139)
- Real work: backtests ran (TSMOM 42 trades WR 52% PnL +23.7%, VWAP 29 trades WR 66% PnL +2.3%), 1 live pick emitted (SHORT DOTUSDT) and merged.
- Worth a look: the commit step printed `No new picks` right after `Merged 1 new proven strategy picks` — i.e. the merged pick produced no staged diff (same id/content already present in `active_picks.json`). The merge counter and the git diff disagree; the merge message overstates what landed.

### provenance-verify (51931272160)
- Both selftests passed (ledger tamper detection, resolver pessimism/symbol mapping), artifact `provenance-status` uploaded (1476 B, id 17905042951), status committed and pushed `10eed1290`.
- The gate is green on an EMPTY ledger: `n_records: 0`, `GATE: PASS (no picks emitted yet -- nothing to measure)`. Correct by design, but it measures nothing until `production_scanner.py` runs with the provenance hook; a green here is not evidence the resolver works on real data.
